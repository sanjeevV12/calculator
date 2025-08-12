# print("Welcome to the tip calculator!")
# bill = float(input("What was the total bill? $"))
# tip = int(input("What percentage tip would you like to give? 10 12 15 "))
# people = int(input("How many people to split the bill? "))
#
#
print("welcome to the tip calculator!")
Bill=float(input("enter the bill"))
tip=int(input("enter the tip percentage"))
people=int(input("enter the number of people"))
a=round((150.00 / 5) *1.12,2)
print("Each person should get" + str(a))