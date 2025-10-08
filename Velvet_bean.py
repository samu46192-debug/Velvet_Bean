class Coffee:
    def __init__(self,name,price):
        self.name=name
        self.price=price
class Order:
    def __init__(self):
        self.items=[]
    def add_item(self,coffee):
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")
    def total(self):
        return sum(item.price for item in self.items)
    def show_order(self):
        if not self.items:
            print("No Items In Order.")
            return 
        print("\nYour Order :")

        for i, item in enumerate(self.items,1):
            print(f"{i},{item.name}-${item.price}")
        print(f"Total:${self.total()}\n")
    def checkout(self):
        if not self.items:
            print("your cart is empty.")
            return
        self.show_order()
        confirm=input("proceed to checkout? (yes/no):").strip().lower()
        if confirm == "yes":
            print("your order is confirmed! Thank you!!")
            self.items.clear()
        else:
            print("Checkout Cancelled")
def main():
    menu = [

        Coffee("Espresso", 2.5),
        Coffee("Latte ", 3.5),
        Coffee("Cappuccino ", 3.0),
        Coffee("americano ", 2.5)
    ]
    order = Order()
    while True:
        print("\n--- Coffee Menu ----")
        for i,coffee in enumerate(menu,1):
            print(f"{i}.{coffee.name} - ${coffee.price}")
        print("5.View Order")
        print("6.Checkout")
        print("7.Exit")
        choice=input("choose an option:")
        if choice in ['1','2','3','4']:
            order.add_item(menu[int(choice)-1])
        elif choice == '5':
            order.show_order()
        elif choice == '6':
            order.checkout()
        elif choice == '7':
            print("Thanks For visiting.  Goodbye!!")
            break
        else:
            print("Invalid choice.Try again.")
if __name__=="__main__":
    main()