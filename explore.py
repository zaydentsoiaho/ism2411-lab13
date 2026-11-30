#Self-Assessment

#1. A boolean filter checks each row against a condition and keeps
# only the rows where the condition is True. For example, filtering for 
# South keeps only sales from the South region. 

#2. df["revenue"] returns a Series, which is one-dimesional. 
# df[["revenue"]] returns a DataFrame with one column, which 
# is two-dimensional. This matters when an operation requires 
#a Series or a DataFrame. 

#3. I would choose pandas because I can reuse the same code on 
# updated sales data without repeating all the steps manually. 
# This makes the analysis easier to repeat consistently. 

import pandas as pd

#Exercise 1: Load it 

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2: Filter by region 

south = df[df["region"] == "South"]

print("\nExercise 2")
print(len(south))
print(south.head())

#Exercise 3: Top 5 from Revenue 

top_five = df.sort_values("revenue", ascending=False).head(5)

print("\nExercise 3")
print(top_five)

#Exercise 4: Two-condition filter 

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print("\nExercise 4")

print(len(big_south))
print(big_south.head())

#Exercise 5: A new column 

df["per_unit"] = df["revenue"] / df ["quantity"]
print("\nExercise 5")
print(df.head())
print(df["per_unit"].mean())

#Exercise 6: Unique values
print("\nExercise 6")
print(df["region"].unique())
print(df["region"].value_counts())

#Exercise 7: Select columns

selected_columns = df[["region", "product", "revenue"]]

print("\nExercise 7")
print(selected_columns.shape)


#Exercise 8: Save

df.to_csv("data/explored.csv", index=False)
print("\nExercise 8")
print("Saved data/explored.csv")