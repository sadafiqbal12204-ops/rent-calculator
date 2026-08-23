######## Rent Calculator ########
# Total Monthly Rent
# Food
# Electricity bills
# Charge Per Units
# Number of people sharing the rent
 
total_rent = int(input("enter the total rent: "))
food = int(input("enter the food expenses: "))
electricity_bill = int(input("enter the electricity bills: "))
charge_per_unit = int(input("enter the charge per unit: "))
number_of_people = int(input("enter the number of people sharing the rent: "))
print()
electricity_Charge = electricity_bill * charge_per_unit
print("Electricity Charge By Person: ", electricity_Charge)
Total_expenses = total_rent + food + electricity_Charge
print()
print("\033[1m")
print("Total Expenses: ", Total_expenses)
print()
Rent_per_person = Total_expenses / number_of_people
print("Rent per person: ", Rent_per_person)
print("\033[0m")
print()
print("Thank you for using the Rent Calculator!")
print()