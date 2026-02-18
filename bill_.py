# CHALLNG--BILL SPLITTER

def get_float(prompt):
      while True:
            try:
                  return float(input(prompt))
            except ValueError:
                  print("❌ enter valid number. ")

num_people = int(input("how many people are there in group? "))
names =[]

for i in range(num_people):
      name = input(f"enter name of person #{i+1}").strip()
      names.append(name)

total_bill = get_float("enter bill in number only")

share = round(total_bill/num_people, 2)

print("\n" + "*" * 40)
print(f"total bill: {total_bill}")
print(f"each person owes {share}")

for name in names:
      print(f"{name} owes {share} rupees")

print("\n" + "*" * 40)