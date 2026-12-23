create database if not exists companyDB;
use companyDB;
CREATE TABLE Department (
    dept_id INT,
    dept_name VARCHAR(50),
    location VARCHAR(50)
);
INSERT INTO Department VALUES
(101, 'HR', 'Chennai'),
(102, 'IT', 'Bangalore'),
(103, 'Finance', 'Mumbai'),
(104, 'Sales', 'Hyderabad'),
(105, 'Marketing', 'Delhi');
select * from department;

for employee in employee:
    print(employee)