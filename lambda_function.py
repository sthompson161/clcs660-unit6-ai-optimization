imiport boto3

optimizer = boto3.client("compute-optimizer")
sns = boto3.client("sns")

def lambda_handler(event, context):
  response = optimizer.get_ec2_instance_recommendations()
  for instance in response["instanceRecommendations"]:
      instance_id = instance["instanceArn"].split("/")[-1]
    if instance["finding"] == "OVER_PROVISIONED":
        recommended_type = instance["recommendationOptions"][0]["instanceType"]
      message = (
          f"EC2 Instance {instance_id} is over-provisioned.\n"
          f"Suggested instance type: {recommended_type}"
      )
sns.publish(
    TopicArn="SNS-Topic-Arn"
    Subject="Cloud Resource Recommendation",
    Message=message
)
