# flintglass/PrismDev-v2-9B

## Resumen

PrismDev-v2-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en 19 dominios independientes de DevOps, cloud-native y desarrollo de software, que abarcan desde infraestructura como código (Terraform, CloudFormation, Ansible, Helm) hasta configuración de plataformas (Kubernetes, Docker, NGINX, GitHub Actions, GitLab CI) y lenguajes de programación (Go, Rust, TypeScript, FastAPI/Pydantic v2), además de lenguajes de consulta y políticas (PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, Prometheus PromQL, Proto3 + gRPC).

El modelo se entrena sobre 28.500 tareas sintéticas verificadas por ejecución real con compiladores y validadores (por ejemplo, `go vet` + `go test -race`, `rustc -D warnings`, `tsc --strict`, `protoc`, `cfn-lint`, `ansible-core`, esquemas de Compose y GitLab CI). La propuesta es ofrecer un único modelo local de 9B parámetros con licencia Apache-2.0 que cubra todo el stack de infraestructura y desarrollo, en lugar de recurrir a modelos frontera de mayor tamaño.

Su relevancia radica en la mejora medida sobre el modelo base: la macro media de acierto en los 19 dominios pasa de 37,98% a 82,46% (+44,48 puntos) en 1.140 tareas held-out de dificultad alta. El repo contiene únicamente los pesos del adaptador LoRA (0,5 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B (modelo base); tamano del adaptador LoRA: no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo LoRA; existe una version GGUF publicada por el autor (flintglass/PrismDev-v2-9B-GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repo separado |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. El adaptador se entrenó sobre 28.500 tareas sintéticas con licencia Apache-2.0, procedentes de 19 corpus independientes del autor (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS y PrismFastAPI). Los splits de entrenamiento y de validación/hard_test son estrictamente disjuntos.

La innovación principal es la verificación por ejecución real: cada tarea se valida con el compilador, linter o motor de políticas correspondiente al dominio (por ejemplo, `protoc` para Proto3 + gRPC, `cfn-lint` para CloudFormation, `libpg_query` para PostgreSQL 17 con RLS, `promql-parser` para PromQL, `crossplane` para NGINX, `ansible-core` para playbooks, esquemas JSON de Compose y GitLab CI, y `rustc -D warnings` con `forbid(unsafe)` para Rust). No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineación adicionales.

## Capacidades

- Generación de infraestructura como código: Terraform HCL2 (AWS/GCP/Azure), AWS CloudFormation, Helm charts v3 multi-entorno y Ansible playbooks.
- Configuración de plataformas cloud-native: manifiestos multi-documento de Kubernetes, Dockerfiles multi-stage, Docker Compose v2, NGINX y pipelines de GitHub Actions y GitLab CI con DAG.
- Políticas y consultas: OPA Rego v1, Google CEL, Prometheus PromQL y PostgreSQL 16/17 con Row-Level Security.
- Definición de APIs: Proto3 con gRPC.
- Generación de código en cuatro lenguajes: Go 1.23 (verificado con `go vet` y `go test -race`), Rust 1.84 (`rustc -D warnings`, `forbid(unsafe)`), TypeScript 5.7 (`tsc --strict` sobre Node 22) y Python con FastAPI/Pydantic v2.
- Capacidad de razonamiento multi-paso orientada a tareas de configuración e infraestructura, con verificación por ejecución de compiladores en el conjunto de evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: únicamente inglés (`en`).

## Casos de uso

- Generación de pipelines de CI/CD: el modelo produce workflows de GitHub Actions y ficheros de GitLab CI con DAG que superan validación de esquema (100% de acierto en las tareas held-out de ambos dominios), lo que permite integrarlo en un flujo de revisión de PRs para proponer o corregir pipelines.
- Infraestructura como código en AWS: generación de plantillas CloudFormation que pasan `cfn-lint` (100% en hard_test) y de módulos Terraform HCL2 (88,33%), útil para equipos de plataforma que necesitan borradores validados antes de pasar por revisión humana.
- Gestión de clústeres Kubernetes con Helm: creación de charts multi-entorno (85%) y manifiestos multi-documento (100%), adecuado para automatizar el scaffolding de despliegues y la parametrización de entornos de staging y producción.
- Definición de APIs y contratos: generación de ficheros Proto3 con servicios gRPC que compilan con `protoc` (86,67%), útil para acelerar la creación de contratos entre microservicios.
- Políticas de seguridad y consultas de observabilidad: redacción de políticas OPA Rego v1 (68,33%), expresiones CEL (86,67%) y consultas PromQL (78,33%) para validación de acceso, reglas de admisión y alertas de monitorización.
- Automatización de configuración de servidores: playbooks de Ansible (100%) y configuraciones de NGINX (98,33%) para aprovisionamiento y proxy inverso, con verificación previa mediante `ansible-core` y el parser de NGINX.
- Desarrollo de servicios backend: generación de endpoints FastAPI con modelos Pydantic v2 (70%) y código Go (70%) o TypeScript (35%) que pasa las comprobaciones estrictas del compilador, como asistente local en el IDE o en tareas de refactorización acotadas.
- Migraciones y consultas de base de datos: redacción de SQL para PostgreSQL 17 con políticas RLS (98,33%), útil para generar migraciones y consultas con control de acceso a nivel de fila.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.140 tareas held-out de dificultad alta (`hard_test`, n=60 por dominio), comparando el modelo base con el adaptador:

| Dominio (compilador de verificacion) | Base Qwen3.5-9B | PrismDev-v2-9B | Ganancia |
|---|---:|---:|---:|
| GitHub Actions CI/CD | 68,33% | 83,33% | +15,00 pts |
| Kubernetes multi-doc YAML | 91,67% | 100,00% | +8,33 pts |
| Dockerfiles multi-stage | 93,33% | 96,67% | +3,34 pts |
| Terraform HCL2 | 60,00% | 88,33% | +28,33 pts |
| Proto3 + gRPC | 10,00% | 86,67% | +76,67 pts |
| PostgreSQL 17 + RLS | 51,67% | 98,33% | +46,66 pts |
| Google CEL | 51,67% | 86,67% | +35,00 pts |
| PromQL | 21,67% | 78,33% | +56,66 pts |
| NGINX | 98,33% | 98,33% | +0,00 pts |
| CloudFormation (cfn-lint) | 6,67% | 100,00% | +93,33 pts |
| Docker Compose v2 | 80,00% | 100,00% | +20,00 pts |
| Ansible Playbooks | 0,00% | 100,00% | +100,00 pts |
| GitLab CI | 0,00% | 100,00% | +100,00 pts |
| OPA Rego v1 | 0,00% | 68,33% | +68,33 pts |
| Helm v3 | 0,00% | 85,00% | +85,00 pts |
| Go 1.23 (`go vet` + `-race`) | 35,00% | 70,00% | +35,00 pts |
| Rust 1.84 (`-D warnings`) | 6,67% | 21,67% | +15,00 pts |
| TypeScript 5.7 (`--strict`) | 8,33% | 35,00% | +26,67 pts |
| FastAPI / Pydantic v2 | 38,33% | 70,00% | +31,67 pts |
| **Macro media 19 dominios** | **37,98%** | **82,46%** | **+44,48 pts** |

El autor incluye además referencias de modelos frontera en zero-shot (n=500), entre ellas GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B, Qwen3.6-35B-A3B y Qwen3.8-27B. No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 9B: no disponible en la información proporcionada; como referencia orientativa, un modelo de 9B en FP16 ronda los 18 GB de pesos, en cuantización de 8 bits unos 9-10 GB y en 4 bits unos 5-6 GB, más el overhead de contexto y caché KV.
- GPU recomendadas: no indicadas por el autor. El modelo base de 9B es desplegable en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en cuantizaciones de 8 o 4 bits, y en GPUs de datacenter (A100, H100) en precisión completa o para mayor concurrencia.
- Cabe en GPU de consumo: sí, en cuantizaciones reducidas a través de la versión GGUF publicada por el autor.
- Opciones de despliegue: el repo LoRA requiere cargar el adaptador sobre Qwen/Qwen3.5-9B con PEFT; para Ollama, llama.cpp y LM Studio el autor publica flintglass/PrismDev-v2-9B-GGUF. No se indica soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas comparables | Licencia |
|---|---|---|---|---|
| PrismDev-v2-9B | 9B (base) + LoRA | no disponible | 82,46% macro en 19 dominios (hard_test) | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 37,98% macro en los mismos 19 dominios | Apache-2.0 (segun la informacion disponible) |
| Gemma-4-31B-IT | 31B | no disponible | Referencia zero-shot citada por el autor en Postgres (99,80%), PromQL (68,00%), Ansible (77,60%), OPA (50,60%) y TS (59,20%) | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Referencia zero-shot citada en Proto (86,60%), CFN (49,60%), Compose (100,00%) y GitLab CI (88,20%) | no disponible |

La comparativa directa con modelos de tamaño similar solo es posible frente al modelo base, ya que los modelos frontera citados son de mayor tamaño y se evalúan en zero-shot sin fine-tuning específico del dominio.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: los 19 corpus proceden de datos sintéticos verificados por ejecución, con licencia Apache-2.0. El autor recomienda validar en staging o CI toda IaC, chart de Helm, SQL, política o configuración generada antes de llevarla a producción.
- Idioma: solo inglés (`en`); no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar configuraciones sintácticamente válidas pero semánticamente incorrectas; la verificación por compilador reduce pero no elimina este riesgo.
- Rendimiento desigual por dominio: en Rust (21,67%) y TypeScript (35,00%) los aciertos son bajos incluso tras el fine-tuning, por lo que no son adecuados como generadores autónomos en esos lenguajes sin revisión humana intensiva.
- Sesgos conocidos: no disponibles.
- Limitación de contexto: la longitud de contexto del modelo no está documentada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3.5-9B, cuyas condiciones deben verificarse por separado.
- El repo contiene solo el adaptador LoRA (0,5 GB); no es un modelo autónomo y requiere cargar el modelo base para su uso.
- Modelo recién publicado (creado el 24 de diciembre de 2026) sin descargas ni valoraciones en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador LoRA: https://huggingface.co/flintglass/PrismDev-v2-9B
- Versión GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/PrismDev-v2-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (19 repositorios): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus, flintglass/PrismGitLabCI-Hard-Corpus, flintglass/PrismOPA-Hard-Corpus, flintglass/PrismHelm-Hard-Corpus, flintglass/PrismGo-Hard-Corpus, flintglass/PrismRust-Hard-Corpus, flintglass/PrismTS-Hard-Corpus, flintglass/PrismFastAPI-Hard-Corpus (todos bajo https://huggingface.co/datasets/)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
