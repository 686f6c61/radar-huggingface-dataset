# flintglass/PrismDev-v3-9B-GGUF

## Resumen
PrismDev-v3-9B-GGUF es una versión cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismDev-v3-9B, un ajuste fino de Qwen/Qwen3.5-9B publicado por el autor flintglass. Su objetivo es especializar un modelo de ~8,95 mil millones de parámetros en tareas de DevOps, infraestructura como código, compiladores de sistemas, shell y datos analíticos, cubriendo 23 dominios que van desde GitHub Actions, Kubernetes, Terraform, Helm o Rego hasta C++20, Go, Rust, TypeScript, FastAPI, DuckDB, jq y Bash.

El modelo se entrena con datos verificados por compiladores y validadores reales (34.500 tareas de entrenamiento, según la model card), lo que le permite generar configuraciones y código que superan comprobaciones automáticas como `cfn-lint`, `ansible-core`, `tsc --strict`, `shellcheck` o `go vet`. La versión GGUF está empaquetada en un único archivo de 5,29 GB, lista para ejecutarse localmente con llama.cpp u Ollama.

Es relevante ahora porque ofrece una alternativa de ~9B parámetros, con licencia Apache-2.0, que en los benchmarks publicados por el autor alcanza un 68,61% de Pass@1 macro en 23 dominios (frente al 33,74% del modelo base), superando en varios dominios a referencias fronterizas como GPT-OSS-120B, DeepSeek-V3.2 o Gemma-4-31B-IT, a pesar de su menor tamaño.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismDev-v3-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento
No se ha publicado en la información disponible el detalle arquitectónico más allá de que el modelo base es Qwen/Qwen3.5-9B (según los metadatos del Hub, con 8.953.803.264 parámetros). El ajuste fino se realizó con un adaptador LoRA PEFT (flintglass/PrismDev-v3-9B) sobre los 23 dominios de especialización, y posteriormente se fusionó y cuantizó a GGUF Q4_K_M.

El entrenamiento se basó en 34.500 tareas verificadas por ejecución, procedentes de 23 corpus propios (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS, PrismFastAPI, PrismCpp, PrismShell, PrismDuckDB, PrismJQ). Cada dominio se validó con compiladores y herramientas reales: GCC 14 con C++20 (`-Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`), Go 1.23.4 (`go vet` + `go test -race`), Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`), TypeScript 5.7.2 (`tsc --strict` + Node 22), ShellCheck v0.10.0, DuckDB 1.5.6, jq-1.7.1, `cfn-lint`, `ansible-core`, Helm v3.16.4, OPA v1.0.1, NGINX `crossplane`, `promql-parser`, `protoc`, PostgreSQL 17 `libpg_query`, entre otros. La selección de checkpoint se hizo solo con el conjunto de validación (`best_epoch=1`), y el autor indica que no se produjeron regresiones en ninguno de los 23 dominios. No se especifica el uso de técnicas como RLHF o DPO.

## Capacidades
- Generación de configuración de infraestructura como código: GitHub Actions, Kubernetes YAML multipista, Dockerfiles multi-stage, Terraform HCL2, CloudFormation, Compose, Ansible playbooks, GitLab CI, Helm charts.
- Generación de políticas y reglas: OPA Rego v1, Google CEL, PromQL, NGINX.
- Generación de código de sistemas y backend: C++20, Go, Rust, TypeScript, Python FastAPI (Pydantic v2).
- Generación de scripts de shell con verificación ShellCheck y ejecución Bash `-euo pipefail`.
- Generación de SQL analítico para DuckDB y transformaciones JSON con jq.
- Generación de definiciones Proto3 y servicios gRPC.
- Orientación a resultados verificables por compilador o validador, por lo que el modelo está entrenado para producir salidas que superen `-Werror`, `tsc --strict`, `cfn-lint` y validadores similares.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.
- Modelo conversacional (`conversational` en los tags) y compatible con endpoints.
- Etiquetas think: la model card no las menciona, por lo que no se confirma un modo de razonamiento explícito.

## Casos de uso
- Generación de pipelines de CI/CD: el modelo puede producir flujos de GitHub Actions o GitLab CI verificados contra validadores de esquema y DAG, útil para equipos que necesitan plantillas de pipeline reutilizables y sin errores de sintaxis.
- IaC revisada automáticamente en repositorios: generación de módulos de Terraform HCL2, charts de Helm y playbooks de Ansible que pasan `cfn-lint`, `ansible-core` y validaciones de Helm antes de una PR.
- Revisión de manifiestos de Kubernetes: el modelo alcanzó un 100% de Pass@1 en K8s multi-documento en los benchmarks del autor, útil para generar manifiestos con recursos, servicios, RBAC y configuraciones afinadas.
- Definición de contratos de API en Proto3 y gRPC: pasa del 8% base al 68% tras el ajuste, adecuado para equipos que generan idl y stubs a partir de especificaciones.
- Escritura de consultas analíticas con DuckDB: consultas SQL complejas con agregaciones, ventanas y JOINs susceptibles de verificarse contra una instancia real de DuckDB 1.5.6.
- Generación de transformaciones JSON con jq: pipelines jq para preprocesar logs, normalizar respuestas de API o transformar ficheros de evidencia.
- Políticas de seguridad y cumplimiento: reglas Rego para OPA y expresiones CEL para validaciones de acceso, con verificación frente a OPA v1.0.1 y CEL.
- Scripting de SRE y automatización de sistemas: scripts Bash que pasan `shellcheck` y ejecución real con `-euo pipefail`.
- Generación y corrección de código de sistemas en C++, Go, Rust y TypeScript en contextos donde las compilaciones estrictas (`-Werror`, `tsc --strict`, `forbid(unsafe_code)`) son requisito.
- Backend ligero en Python: creación de endpoints FastAPI con modelos Pydantic v2 verificados con `TestClient`.

## Benchmarks y rendimiento
La model card reporta resultados sobre un conjunto held-out con `n=1.150` (50 tareas por dominio), comparando el modelo base Qwen/Qwen3.5-9B con PrismDev-v3-9B. Pass@1 en cada dominio verificado por su motor de compilación o validación:

| Dominio / motor de verificacion | Base Pass@1 | PrismDev-v3 Pass@1 | Delta |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 66,00% | 80,00% | +14,00 pts |
| PrismK8s (Kubernetes YAML) | 88,00% | 100,00% | +12,00 pts |
| PrismDocker (Dockerfiles) | 96,00% | 96,00% | +0,00 pts |
| PrismTerraform (HCL2) | 66,00% | 80,00% | +14,00 pts |
| PrismProto (protoc Proto3 + gRPC) | 8,00% | 68,00% | +60,00 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 52,00% | 94,00% | +42,00 pts |
| PrismCEL (Google CEL Policy) | 52,00% | 90,00% | +38,00 pts |
| PrismPromQL (promql-parser + TSDB) | 22,00% | 74,00% | +52,00 pts |
| PrismNginx (crossplane AST) | 100,00% | 100,00% | +0,00 pts |
| PrismCFN (cfn-lint) | 10,00% | 98,00% | +88,00 pts |
| PrismCompose (Compose Spec) | 84,00% | 84,00% | +0,00 pts |
| PrismAnsible (ansible-core) | 0,00% | 96,00% | +96,00 pts |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 pts |
| PrismOPA (OPA v1.0.1 Rego v1) | 0,00% | 68,00% | +68,00 pts |
| PrismHelm (Helm v3.16.4) | 0,00% | 84,00% | +84,00 pts |
| PrismGo (go vet + go test -race) | 38,00% | 66,00% | +28,00 pts |
| PrismRust (rustc -D warnings + forbid unsafe) | 4,00% | 18,00% | +14,00 pts |
| PrismTS (tsc --strict + Node 22) | 8,00% | 30,00% | +22,00 pts |
| PrismFastAPI (TestClient + Pydantic v2) | 40,00% | 52,00% | +12,00 pts |
| PrismCpp (C++20 -Werror -fsanitize=undefined) | 0,00% | 32,00% | +32,00 pts |
| PrismShell (ShellCheck + Live Bash) | 12,00% | 34,00% | +22,00 pts |
| PrismDuckDB (DuckDB 1.5.6 SQL) | 22,00% | 26,00% | +4,00 pts |
| PrismJQ (jq-1.7.1) | 8,00% | 8,00% | +0,00 pts |
| **Macro average (23 dominios, n=1.150)** | **33,74%** | **68,61%** | **+34,87 pts** |

Además, la model card indica una reducción de tokens de salida: de 867,8 a 660,9 de media (+23,8% de reducción), lo que se traduce en menor coste computacional en inferencia y respuestas más concisas. También proporciona referencias por dominio de modelos fronterizos (n=500) —entre ellos GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.6-35B-A3B y Qwen3.8-27B— para contextualizar los resultados. No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM aproximada en Q4_K_M: en torno a 5,5-6,0 GB para cargar el archivo de 5,29 GB más overhead de contexto y KV cache.
- Cabe en GPUs de consumo: confirmado en el rango de los 8 GB de VRAM (RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4070 Super, RTX 4080, RTX 4090). En GPUs con 6 GB puede requerir reducción de longitud de contexto.
- GPUs profesionales recomendadas: A100, H100 y L40S para despliegues con mayor concurrencia, contexto largo o mayor paralelismo.
- Cabe en Apple Silicon con al menos 8 GB de memoria unificada mediante llama.cpp o Ollama (por ejemplo, M1/M2 con 8 GB y superiores).
- Opciones de despliegue documentadas: llama.cpp (llama-cli, llama-server) y Ollama (`ollama run hf.co/flintglass/PrismDev-v3-9B-GGUF:Q4_K_M`). No se mencionan otras herramientas como vLLM o TGI para esta versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño de 5,29 GB en Q4_K_M es compatible con throughput interactivo en GPUs de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares
La model card incluye referencias por dominio frente a modelos de mayor tamaño; no hay una comparativa directa a nivel de modelo global en la información disponible. Tabla con las referencias publicadas por el autor (Pass@1 por dominio, n=500):

| Modelo | Tamaño | Licencia | PrismTerraform | PrismGo | PrismRust | PrismTS | PrismAnsible | Presencia en GGUF |
|---|---|---|---|---|---|---|---|---|
| PrismDev-v3-9B (este) | 8,95B | Apache-2.0 | 80,00% | 66,00% | 18,00% | 30,00% | 96,00% | Sí (Q4_K_M) |
| GPT-OSS-120B | 120B | no disponible | 87,60% | 80,40% | no disponible | no disponible | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | no disponible | no disponible | no disponible | 59,20% | 77,60% | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas por dominio: Gemma-4-31B-IT obtiene 99,80% en Postgres, 68,00% en PromQL, 61,40% en C++ y 37,40% en DuckDB; DeepSeek-V3.2 obtiene 86,60% en Proto, 49,60% en CloudFormation, 100,00% en Compose y 88,20% en GitLab CI; Qwen3.8-27B obtiene 90,00% en CEL, 89,20% en NGINX, 61,40% en FastAPI y 13,20% en jq; Qwen3.6-35B-A3B obtiene 57,80% en Helm y 35,20% en Shell. En dominios de IaC y DevOps (CloudFormation, Ansible, GitLab CI, Helm, OPA), PrismDev-v3-9B supera a referencias de mayor tamaño.

## Limitaciones y advertencias
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Alucinación: a pesar de la verificación por compilador en entrenamiento, el modelo puede generar configuraciones sintácticamente correctas pero semánticamente incorrectas o incompletas; conviene ejecutar los validadores correspondientes en producción.
- Idiomas: solo inglés; no se documenta soporte multilingüe. El castellano no está soportado explícitamente.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligaciones de atribución y avisos; no hay restricciones adicionales documentadas.
- Longitud de contexto: no disponible en la información; el modelo no debe desplegarse con contextos largos sin validar comportamiento en contexto extendido.
- Tipo de modelo: versión cuantizada Q4_K_M; puede presentar ligeras pérdidas de calidad respecto al modelo original en fp16/bf16 (flintglass/PrismDev-v3-9B).
- Dominios débiles: los benchmarks publicados muestran rendimiento bajo en jq (8,00%), Rust (18,00%), DuckDB (26,00%) y TypeScript (30,00%); no deben considerarse dominios fiables para producción sin verificación manual o uso de un modelo mayor.
- Modelo especializado: no está orientado a tareas generales de conversación, MMLU, matemáticas o visión, que no se han evaluado en la información disponible.
- Repo sin descargas ni likes en el momento de la consulta: el modelo es reciente y no cuenta con validación externa de terceros; la fiabilidad de los benchmarks reportados depende del autor.
- No se documentan capacidades de tool calling, agentes o etiquetas think en la información disponible; no deben asumirse.

## Enlaces
- Hugging Face (versión GGUF): https://huggingface.co/flintglass/PrismDev-v3-9B-GGUF
- Adaptador LoRA base: https://huggingface.co/flintglass/PrismDev-v3-9B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (23 datasets, prefijo `flintglass/Prism*-Hard-Corpus`): https://huggingface.co/flintglass
- Ejecución con Ollama: `ollama run hf.co/flintglass/PrismDev-v3-9B-GGUF:Q4_K_M`
- Ejecución con llama.cpp: `llama-cli -hf flintglass/PrismDev-v3-9B-GGUF:PrismDev-v3-9B-Q4_K_M.gguf`
