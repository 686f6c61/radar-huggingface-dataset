# flintglass/PrismDev-v2-4B

## Resumen

PrismDev-v2-4B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en 19 dominios de DevOps, cloud-native e infraestructura como código, además de cuatro lenguajes de programación (Go, Rust, TypeScript y Python/FastAPI). El problema que aborda es la generación de configuración y código de infraestructura sintácticamente válido y verificado por compiladores reales: Kubernetes, Helm, Terraform, CloudFormation, Dockerfiles, GitHub Actions, GitLab CI, OPA Rego, CEL, PromQL, NGINX, Ansible, Proto3/gRPC y PostgreSQL 16/17 con RLS, entre otros.

El modelo se entrenó sobre 28.500 tareas sintéticas con verificación de ejecución mediante compiladores y linters reales (por ejemplo, `go vet` + `go test -race`, `rustc -D warnings`, `tsc --strict` o `cfn-lint`). Su relevancia radica en que un modelo de 4B parámetros puede alcanzar un 80,61 % de Macro All-Pass@1 en 1.140 tareas held-out, frente al 25,88 % del modelo base, lo que lo sitúa como una alternativa local y de bajo coste para asistencia en pipelines de infraestructura. La distribución de pesos ocupa 0,3 GB en el repositorio, al tratarse de un adaptador LoRA y no de un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio LoRA; existe version GGUF publicada por el autor |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio PrismDev-v2-4B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el transformer Qwen/Qwen3.5-4B. El autor declara que el entrenamiento se realizó exclusivamente sobre 28.500 tareas sintéticas con verificación de ejecución, procedentes de 19 corpus propios (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS y PrismFastAPI), con particiones `train` y `validation`/`hard_test` estrictamente disjuntas.

La innovación técnica principal es el uso de compiladores y linters reales como verificadores durante la construcción del dataset: cada tarea se valida con herramientas como `go test -race`, `rustc -D warnings`, `tsc --strict`, `cfn-lint`, `ansible-core`, `protoc`, `libpg_query` o el parser de PromQL en Rust. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de configuración de infraestructura como código verificada por compiladores reales en 19 dominios.
- Generación de código en Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2.
- Generación de manifiestos Kubernetes multi-documento, charts de Helm v3, Dockerfiles multi-stage y ficheros Docker Compose v2.
- Generación de Terraform HCL2 y AWS CloudFormation validados con `cfn-lint`.
- Generación de pipelines de CI/CD para GitHub Actions y GitLab CI con grafos DAG.
- Generación de políticas OPA Rego v1 y expresiones Google CEL.
- Generación de consultas PromQL y configuración de NGINX.
- Generación de playbooks de Ansible y definiciones Proto3 con gRPC.
- Generación de SQL para PostgreSQL 16/17 con políticas de Row-Level Security.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (etiqueta `en`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de manifiestos Kubernetes en pipelines de despliegue: el modelo alcanza un 98,33 % de Pass@1 en Kubernetes multi-documento YAML, por lo que puede generar deployments, services y configmaps que pasan validación sintáctica antes de aplicarse en clústeres de staging.
- Autoría de charts de Helm: con un 85 % de Pass@1 en charts de tres entornos, puede generar plantillas de Helm v3 y values.yaml que se validan con `helm lint` y `helm template` en CI.
- Revisión y generación de Terraform: con un 68,33 % de Pass@1 en HCL2 para AWS, GCP y Azure, es adecuado para generar módulos y recursos que se validan con `terraform validate` antes de aplicar.
- Generación de pipelines de CI/CD: alcanza el 100 % en GitLab CI y el 85 % en GitHub Actions, por lo que puede generar workflows YAML con grafos DAG y jobs condicionales validados contra esquemas Draft-07.
- Generación de políticas de seguridad: con un 75 % en OPA Rego v1 y un 85 % en CEL, puede ayudar a redactar políticas de autorización que se validan con `opa test` antes de desplegarse.
- Generación de Dockerfiles multi-stage: con un 100 % de Pass@1, puede producir Dockerfiles optimizados para builds reproducibles que se validan con `docker build` en pipelines.
- Generación de SQL con RLS para PostgreSQL: con un 95 % de Pass@1 validado con `libpg_query`, puede asistir en la creación de tablas, políticas de seguridad a nivel de fila y consultas.
- Generación de código Go, Rust y TypeScript: con un 63,33 % en Go, un 16,67 % en Rust y un 38,33 % en TypeScript, es útil como asistente de primera pasada en tareas de código que se validan con `go vet`, `rustc` o `tsc` en CI.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.140 tareas held-out (`hard_test`, n=60 por dominio):

| Dominio | Base Qwen3.5-4B | PrismDev-v2-4B | Ganancia |
|---|---:|---:|---:|
| GitHub Actions CI/CD | 51,67 % | 85,00 % | +33,33 pts |
| Kubernetes multi-doc YAML | 16,67 % | 98,33 % | +81,66 pts |
| Dockerfiles multi-stage | 81,67 % | 100,00 % | +18,33 pts |
| Terraform HCL2 | 31,67 % | 68,33 % | +36,66 pts |
| Proto3 + gRPC | 11,67 % | 86,67 % | +75,00 pts |
| PostgreSQL 17 + RLS | 63,33 % | 95,00 % | +31,67 pts |
| Google CEL | 15,00 % | 85,00 % | +70,00 pts |
| PromQL | 16,67 % | 70,00 % | +53,33 pts |
| NGINX | 48,33 % | 100,00 % | +51,67 pts |
| CloudFormation | 0,00 % | 100,00 % | +100,00 pts |
| Docker Compose | 90,00 % | 100,00 % | +10,00 pts |
| Ansible | 10,00 % | 96,67 % | +86,67 pts |
| GitLab CI | 0,00 % | 100,00 % | +100,00 pts |
| OPA Rego v1 | 0,00 % | 75,00 % | +75,00 pts |
| Helm v3 | 0,00 % | 85,00 % | +85,00 pts |
| Go 1.23 | 20,00 % | 63,33 % | +43,33 pts |
| Rust 1.84 | 3,33 % | 16,67 % | +13,34 pts |
| TypeScript 5.7 | 0,00 % | 38,33 % | +38,33 pts |
| FastAPI + Pydantic v2 | 31,67 % | 68,33 % | +36,66 pts |
| **Macro media 19 dominios** | **25,88 %** | **80,61 %** | **+54,73 pts** |

El autor incluye además referencias de modelos frontera zero-shot evaluados sobre 500 tareas: GPT-OSS-120B (Terraform 87,60 %, Go 80,40 %), DeepSeek-V3.2 (Proto3 86,60 %, CloudFormation 49,60 %, Compose 100 %, GitLab CI 88,20 %), Gemma-4-31B-IT (PostgreSQL 99,80 %, PromQL 68,00 %, Ansible 77,60 %, OPA 50,60 %, TypeScript 59,20 %), Qwen3.8-27B (CEL 90,00 %, NGINX 89,20 %, FastAPI 61,40 %) y Qwen3.6-35B-A3B (Helm 57,80 %).

## Requisitos de hardware

- VRAM para inferencia del modelo base 4B en FP16: aproximadamente 8-9 GB.
- VRAM en cuantización 4-bit (GGUF Q4_K_M): aproximadamente 3-4 GB.
- VRAM en cuantización 8-bit: aproximadamente 5-6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6 GB de VRAM usando cuantización 4-bit.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante el repositorio PrismDev-v2-4B-GGUF; vLLM o TGI cargando el modelo base más el adaptador LoRA; también es posible fusionar el adaptador con el modelo base para despliegue estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominios DevOps/IaC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v2-4B | 4B (LoRA sobre Qwen3.5-4B) | no disponible | Macro 80,61 % en 19 dominios (n=1.140) | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Macro 25,88 % en los mismos 19 dominios | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | PostgreSQL 99,80 %, PromQL 68,00 %, Ansible 77,60 %, OPA 50,60 %, TypeScript 59,20 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Proto3 86,60 %, CloudFormation 49,60 %, Compose 100 %, GitLab CI 88,20 % | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | Terraform 87,60 %, Go 80,40 % | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos sintéticos; el autor recomienda validar toda salida (IaC, charts, SQL, políticas, configuración y código) en staging o CI antes de desplegarla en producción.
- Riesgo de alucinación en configuraciones de infraestructura: aunque la verificación por compilador reduce errores sintácticos, no garantiza corrección semántica ni idoneidad operativa.
- Rendimiento bajo en Rust (16,67 %) y TypeScript (38,33 %), por lo que no es fiable como generador autónomo en esos lenguajes sin revisión humana.
- El modelo solo soporta inglés; no hay soporte multilingüe declarado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen3.5-4B para su uso; no es un modelo autocontenido salvo en la versión GGUF.
- No se dispone de información sobre tool calling, agentes, contexto máximo ni latencias en producción.
- Los benchmarks proceden del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismDev-v2-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismDev-v2-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento (19 repositorios): https://huggingface.co/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/flintglass/PrismAnsible-Hard-Corpus, https://huggingface.co/flintglass/PrismGitLabCI-Hard-Corpus, https://huggingface.co/flintglass/PrismOPA-Hard-Corpus, https://huggingface.co/flintglass/PrismHelm-Hard-Corpus, https://huggingface.co/flintglass/PrismGo-Hard-Corpus, https://huggingface.co/flintglass/PrismRust-Hard-Corpus, https://huggingface.co/flintglass/PrismTS-Hard-Corpus, https://huggingface.co/flintglass/PrismFastAPI-Hard-Corpus
