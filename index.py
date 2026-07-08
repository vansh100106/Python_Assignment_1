# #ADD TWO NUMBERS

a = float(input("Enter value of 1st number: "))
b = float(input("Enter value of 2nd number: "))
sum = a + b
print("Sum = ",sum)


# CHECK THE CONDITION

a = int(input("ENTER THE VALUE OF a: "))
b = int(input("ENTER THE VALUE OF b: "))
if a % 10 == 0 and b % 10 == 0:
    print(True)
elif a % 10 == 0 or b % 10 == 0:
    print(True)
else:
    print(False)


#FIND THE FIRST DIGIT OF A 4 DIGIT NUMBER

a = int(input("Enter a 4 digit number: "))
ans = a // 1000
print("The first digit is: ",ans)


#FIND THE LAST DIGIT OF A 4 DIGIT NUMBER

a = int(input("Enter a 4 digit number: "))
ans = a % 10
print("The last digit is: ",ans)


#FIND THE REMAINDER

A = int(input("Enter the divisor: "))
B = int(input("Enter the dividend: "))
remainder = B % A
print(remainder)


#MULTIPLY TWO NUMBERS

A = int(input("Enter number A: "))
B = int(input("Enter number B: "))
result = A * B
print(result)


#MARKS CALCULATOR

A = float(input("Enter marks for subject A: "))
B = float(input("Enter marks for subject B: "))
C = float(input("Enter marks for subject C: "))
total = A + B + C
average = total / 3
print("Total marks: ",total)
print("Average marks: ",average)