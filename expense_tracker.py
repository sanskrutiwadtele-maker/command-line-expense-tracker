
import json
import os
import csv


if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
else:
    expenses = []

print("Previous expenses loaded:", len(expenses))


while True:
    print("\n--- EXPENSE TRACKER ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter description: ")

    if date == "" or category == "" or note == "":
        print("Error: Fields cannot be empty")
        continue

    if amount <= 0:
        print("Error: Amount must be greater than zero")
        continue

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)

    choice = input("Add another expense? (yes/no): ")

    if choice.lower() != "yes":
        break


print("\n--- ALL EXPENSES ---")

for expense in expenses:
    print(expense)


total = 0

for expense in expenses:
    total += expense["amount"]

print("\nTOTAL EXPENSE:", total)


print("\n--- CATEGORY-WISE TOTALS ---")

category_totals = {}

for expense in expenses:
    category = expense["category"]
    amount = expense["amount"]

    if category in category_totals:
        category_totals[category] += amount
    else:
        category_totals[category] = amount

for category, amount in category_totals.items():
    print(category, ":", amount)


if expenses:
    largest_expense = max(expenses, key=lambda x: x["amount"])

    print("\n--- LARGEST EXPENSE ---")
    print("Category:", largest_expense["category"])
    print("Amount:", largest_expense["amount"])
    print("Description:", largest_expense["note"])


print("\n--- MONTHLY EXPENSE SUMMARY ---")

month = input("Enter month (MM-YYYY): ")

monthly_total = 0

for expense in expenses:
    expense_month = expense["date"][3:10]

    if expense_month == month:
        monthly_total += expense["amount"]

print("Total expense for", month, ":", monthly_total)


with open("expenses.json", "w") as file:
    json.dump(expenses, file, indent=4)

print("\nExpenses saved successfully!")


with open("expenses.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["date", "category", "amount", "note"]
    )

    writer.writeheader()
    writer.writerows(expenses)

print("CSV file exported successfully!")
