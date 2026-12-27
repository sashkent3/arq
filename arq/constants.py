default_queue_name = 'arq:queue'
job_key_prefix = 'arq:job:'
in_progress_key_prefix = 'arq:in-progress:'
result_key_prefix = 'arq:result:'
retry_key_prefix = 'arq:retry:'
abort_jobs_ss = 'arq:abort'
# age of items in the abort_key sorted set after which they're deleted, 1 minute in ms
# the set is shared by all workers, so this has to be much longer than the poll delay of any of them, otherwise
# a worker can delete an abort request before the worker running the job has seen it
abort_job_max_age = 60_000
# how long the "in_progress" key lives unless renewed by the worker running the job, 1 minute in ms
# once a worker dies its jobs can be picked up again after this time
in_progress_ttl_ms = 60_000
health_check_key_suffix = ':health-check'
# how long to keep the "in_progress" key after a cron job ends to prevent the job duplication
# this can be a long time since each cron job has an ID that is unique for the intended execution time
keep_cronjob_progress = 60

# used by `ms_to_datetime` to get the timezone
timezone_env_vars = 'ARQ_TIMEZONE', 'arq_timezone', 'TIMEZONE', 'timezone'

# extra time after the job is expected to start when the job key should expire, 1 day in ms
expires_extra_ms = 86_400_000
