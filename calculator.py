#!/usr/bin/env python3
"""
A simple command-line calculator application.
Supports basic arithmetic operations: addition, subtraction, multiplication, and division.
"""

def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract two numbers."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers."""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def main():
    """Main function to run the calculator."""
    print("=== Simple Calculator ===")
    print("Operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit (q)")
    print()

    while True:
        try:
            # Get user input
            operation = input("Enter operation (+, -, *, /, or q to quit): ").strip()

            # Exit condition
            if operation.lower() == 'q':
                print("Thank you for using the calculator!")
                break

            # Validate operation
            if operation not in ['+', '-', '*', '/']:
                print("Invalid operation. Please use +, -, *, / or q to quit.\n")
                continue

            # Get numbers
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            # Perform calculation
            if operation == '+':
                result = add(num1, num2)
            elif operation == '-':
                result = subtract(num1, num2)
            elif operation == '*':
                result = multiply(num1, num2)
            elif operation == '/':
                result = divide(num1, num2)

            # Display result
            print(f"Result: {num1} {operation} {num2} = {result}\n")

        except ValueError:
            print("Error: Please enter valid numbers.\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")


if __name__ == "__main__":
    main()
