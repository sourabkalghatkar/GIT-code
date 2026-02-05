# Odd or Even Checker in Python

def is_even(number: int) -> bool:
    """Return True if the number is even, False if odd."""
    return number % 2 == 0

def main():
    try:
        # Take user input
        user_input = input("Enter an integer: ").strip()

        # Validate and convert to integer
        number = int(user_input)

        # Check and display result
        if is_even(number):
            print(f"{number} is Even.")
        else:
            print(f"{number} is Odd.")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()
