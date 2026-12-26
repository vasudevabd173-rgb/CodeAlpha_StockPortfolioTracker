
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []

total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)

print("\nEnter DONE when you finish adding stocks.")


while True:

    stock_name = input("\nEnter stock symbol: ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Please enter a valid whole number!")
        continue


    price = stock_prices[stock_name]

    investment = price * quantity

    total_investment += investment

    # Store stock details

    portfolio.append({
        "stock": stock_name,
        "price": price,
        "quantity": quantity,
        "investment": investment
    })

    print("Stock added successfully!")


print("\n====================================")
print("          PORTFOLIO SUMMARY")
print("====================================")

if portfolio:

    for item in portfolio:

        print("\nStock:", item["stock"])
        print("Price:", item["price"])
        print("Quantity:", item["quantity"])
        print("Investment:", item["investment"])

    print("\n------------------------------------")
    print("TOTAL INVESTMENT:", total_investment)
    print("------------------------------------")

    # Save portfolio to a text file

    with open("portfolio.txt", "w") as file:

        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=======================\n")

        for item in portfolio:

            file.write(
                f"\nStock: {item['stock']}"
                f"\nPrice: {item['price']}"
                f"\nQuantity: {item['quantity']}"
                f"\nInvestment: {item['investment']}\n"
            )

        file.write("\nTOTAL INVESTMENT: " + str(total_investment))

    print("\nPortfolio saved successfully!")

else:

    print("No stocks were added to your portfolio.")

print("\nThank you for using Stock Portfolio Tracker!")
