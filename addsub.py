# Program to add, subtract, multiply, and divide two numbers

# Get input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

sum_result = num1 + num2
diff_result = num1 - num2
mult_result = num1 * num2

if num2 != 0:
    div_result = num1 / num2
else:
    div_result = "Cannot divide by zero"

# Display the results
print("Addition:", sum_result)
print("Subtraction:", diff_result)
print("Multiplication:", mult_result)
print("Division:", div_result)
