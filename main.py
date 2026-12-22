
import csv


def load_expenses(path):
    """Load expenses from a CSV file."""
    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except FileNotFoundError:
        print("Error: CSV file not found.")
    except ValueError:
        print("Error: Invalid amount in CSV file.")

    return expenses


def total_spent(expenses):
    """Calculate the total amount spent."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Calculate spending totals for each category."""
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


def biggest_expense(expenses):
    """Find the largest individual expense."""
    if not expenses:
        return None

    return max(expenses, key=lambda expense: expense["amount"])


def show_all(expenses):
    """Display all expenses."""
    print("\nDATE         CATEGORY       DESCRIPTION          AMOUNT")
    print("-" * 65)

    for expense in expenses:
        print(
            f'{expense["date"]:<12} '
            f'{expense["category"]:<14} '
            f'{expense["description"]:<20} '
            f'{expense["amount"]:>8.2f}'
        )

    print("-" * 65)
    print(f"TOTAL SPENT: KSh {total_spent(expenses):,.2f}")


def show_category_totals(expenses):
    """Display spending grouped by category."""
    totals = totals_by_category(expenses)

    print("\nCATEGORY       TOTAL")
    print("-" * 30)

    for category, amount in sorted(totals.items()):
        print(f"{category:<14} KSh {amount:>10,.2f}")

    print("-" * 30)
    print(f"{'OVERALL':<14} KSh {total_spent(expenses):>10,.2f}")


def show_biggest_expense(expenses):
    """Display the largest expense."""
    biggest = biggest_expense(expenses)

    if biggest:
        print("\nBIGGEST EXPENSE")
        print("-" * 35)
        print(f'Date:        {biggest["date"]}')
        print(f'Category:    {biggest["category"]}')
        print(f'Description: {biggest["description"]}')
        print(f'Amount:      KSh {biggest["amount"]:,.2f}')
    else:
        print("No expenses available.")


def main():
    expenses = load_expenses("data/expenses.csv")

    if not expenses:
        print("No expenses loaded. Check your CSV file.")
        return

    while True:
        print("\n========== PyAnalytics ==========")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Quit")
        print("================================")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            show_all(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            print("Thank you for using PyAnalytics. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
