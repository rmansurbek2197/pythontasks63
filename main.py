class Auction:
    def __init__(self, item_name, start_price):
        self.item_name = item_name
        self.start_price = start_price
        self.bids = []
        self.current_price = start_price

    def place_bid(self, user, bid):
        if bid > self.current_price:
            self.bids.append((user, bid))
            self.current_price = bid
            return True
        return False

    def get_current_price(self):
        return self.current_price

    def get_bids(self):
        return self.bids

class User:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def get_balance(self):
        return self.balance

    def place_bid(self, auction, bid):
        if bid <= self.balance:
            self.balance -= bid
            return auction.place_bid(self.name, bid)
        return False

def main():
    auction = Auction("Car", 10000)
    user1 = User("John", 20000)
    user2 = User("Alice", 15000)

    print("Auction started for item: ", auction.item_name)
    print("Start price: ", auction.start_price)

    while True:
        print("\n1. Place bid")
        print("2. Get current price")
        print("3. Get bids")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bid = int(input("Enter your bid: "))
            if user1.place_bid(auction, bid):
                print("Bid placed successfully")
            else:
                print("Insufficient balance or invalid bid")
        elif choice == "2":
            print("Current price: ", auction.get_current_price())
        elif choice == "3":
            print("Bids: ")
            for bid in auction.get_bids():
                print(bid)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()