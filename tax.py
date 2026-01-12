# Prompt user for filing status and taxable income
status = int(input("Enter filing status (0=Single, 1=Married Jointly, 2=Married Separately, 3=Head of Household): "))
income = float(input("Enter taxable income: "))

tax = 0

if status == 0:  # Single
    brackets = [8350, 33950, 82250, 171550, 372950]
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

elif status == 1:  # Married Filing Jointly
    brackets = [16700, 67900, 137050, 208850, 372950]
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

elif status == 2:  # Married Filing Separately
    brackets = [8350, 33950, 68525, 104425, 186475]
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

elif status == 3:  # Head of Household
    brackets = [11950, 45500, 117450, 190200, 372950]
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

else:
    print("Invalid filing status")
    exit()

previous_limit = 0

for i in range(len(brackets)):
    if income > brackets[i]:
        tax += (brackets[i] - previous_limit) * rates[i]
        previous_limit = brackets[i]
    else:
        tax += (income - previous_limit) * rates[i]
        break
else:
    tax += (income - previous_limit) * rates[-1]

print(f"Total tax is: ${tax:.2f}")