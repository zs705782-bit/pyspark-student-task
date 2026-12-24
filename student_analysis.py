from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg

# 1. Create SparkSession
spark = SparkSession.builder.appName("StudentsTask").getOrCreate()

# 2. Create DataFrame
students = [
    (1, "Ziad", "CS", 92),
    (2, "Omar", "CS", 75),
    (3, "Ahmed", "IS", 85),
    (4, "Mohamed", "CS", 80),
]
df = spark.createDataFrame(students, ["id", "name", "dept", "grade"])

# 3. Display all records
df.show()

# 4. Display schema
df.printSchema()

# 5. Filter grades >= 80
high_students = df.filter(col("grade") >= 80)
high_students.show()

# 6. Total count
print("Total students:", df.count())

# 7. Average grade
df.select(avg("grade")).show()

# 8. Name and grade only
df.select("name", "grade").show()

# 9. Save filtered results to CSV
high_students.coalesce(1).write.mode("overwrite").option("header", True).csv("high_students_csv")
