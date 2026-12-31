# flintglass/PrismDev-v4-9B

## Resumen

PrismDev-v4-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. El adaptador convierte al modelo base en un especialista de pila completa en DevOps, cloud native, infraestructura como codigo (IaC), compiladores de sistemas, ML cientifico, bases de datos y CLI, cubriendo 30 dominios tecnicos verificados con compiladores, validadores y runtimes reales.

El entrenamiento se realizo sobre 9.990 tareas de ejecucion verificadas, repartidas en 30 corpus especificos (Kubernetes, Terraform, Docker, Proto3/gRPC, PostgreSQL 17, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA Rego, Helm, Go, Rust, TypeScript, FastAPI, C++20, Bash, DuckDB, jq, C17, Java 21, NumPy, PyTorch, SQLite, asyncio y git). Segun la model card, la tasa de exito macro en 30 dominios pasa del 29,75% al 53,67% manteniendo el mismo modelo base, con una reduccion del 21,8% en tokens de salida.

Su relevancia actual reside en que ofrece mejoras muy marcadas en dominios donde los modelos generalistas fallan de forma sistematica (Proto3 +70 puntos, CloudFormation +77,5, Ansible +77,5, GitLab CI +100, OPA +50, Helm +75) sin cambiar el modelo base ni el coste de inferencia, y con licencia Apache 2.0. El adaptador pesa 0,5 GB en el repositorio, por lo que se puede aplicar sobre el modelo base de forma directa con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe variante GGUF Q4_K_M (5,29 GB) en flintglass/PrismDev-v4-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en el repo -GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA sobre Qwen/Qwen3.5-9B, un transformer denso de 9B. No se introduce ningun cambio arquitectonico: el adaptador modifica los pesos del modelo base mediante capas de bajo rango, y se distribuye como libreria PEFT en formato safetensors. El tag "compiler-verified" indica que las tareas de entrenamiento se validaron con compiladores y validadores reales.

El entrenamiento se realizo en una unica epoca (best_epoch=1), seleccionando el checkpoint exclusivamente con el conjunto de validacion. Los datos provienen de 30 corpus "Hard" publicados por el mismo autor (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS, PrismFastAPI, PrismCpp, PrismShell, PrismDuckDB, PrismJQ, PrismC, PrismJava, PrismNumPy, PrismPyTorch, PrismSQLite, PrismAsync y PrismGit). Cada tarea se verifico contra una herramienta real: GCC con -Werror y sanitizadores, OpenJDK 21 con -Xlint:all, go vet y go test -race, rustc -D warnings, tsc --strict, shellcheck v0.10.0, cfn-lint, crossplane, ansible-core, promql-parser, libpg_query o crossplane. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de configuracion cloud y DevOps validada por herramientas reales: GitHub Actions, Kubernetes YAML multi-documento, Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), CloudFormation, Compose, Ansible, GitLab CI, OPA Rego v1, Helm v3 y NGINX.
- Generacion de codigo en lenguajes de sistemas y backends: C17, C++20, Java 21, Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2.
- Razonamiento sobre esquemas y APIs de infraestructura: Proto3/gRPC con protoc, CEL, PromQL, SQL analitico en DuckDB y SQLite (FTS5, JSON1, CTEs, STRICT, triggers).
- Programacion asincrona en Python (asyncio).
- ML cientifico y computacion tensorial: NumPy/SciPy vectorizado y PyTorch 2.x con forward y autograd.
- Operaciones de CLI y control de versiones: shellcheck + bash -euo pipefail, jq 1.7.1 y comandos git.
- Reduccion de tokens de salida (21,8% menos que el base) gracias al ajuste especifico de dominio.
- Capacidades de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de manifiestos Kubernetes y Helm charts en pipelines de despliegue: el adaptador alcanza 90,0% en YAML multi-documento y 75,0% en charts Helm con tres entornos, por lo que puede generar y corregir plantillas en un flujo de GitOps antes de pasar el validador de cluster.
- Redaccion de Dockerfiles multi-stage: 92,5% de exito verificado en Dockerfiles, util para estandarizar imagenes base, cacheo de capas y condiciones de seguridad en repositorios corporativos.
- Infraestructura como codigo en AWS: 85,0% en CloudFormation (frente al 7,5% del base) y 70,0% en Terraform HCL2, adecuado para generar plantillas y corregir errores antes de un terraform plan o un cfn-lint en CI.
- Definicion de roles IAM y politicas con OPA Rego: 50,0% frente al 0,0% del base, util para crear politicas de admision y tests de autorizacion policy-as-code en entornos Kubernetes.
- Configuracion de CI/CD en GitLab: 100,0% de exito en esquemas Draft-07 con DAG, ideal para migrar pipelines existentes a .gitlab-ci.yml validos.
- Aprovisionamiento automatizado con Ansible: 77,5% frente al 0,0% del base, aplicable a playbooks de hardening y despliegue de configuracion en servidores Linux.
- Ingenieria de APIs gRPC: 77,5% en Proto3 validado con protoc, util para generar .proto y stubs en revisiones de diseno de microservicios.
- Optimizacion de Dockerfiles y Compose en entornos de desarrollo local: 97,5% en Compose Spec, sirve para mantener ficheros docker-compose.yml actualizados y conformes al esquema.
- Codigo de herramientas de linea de comandos en Go, Rust y TypeScript: baja el tiempo dedicado a depuracion de errores de compilacion y ajusta el output a las restricciones del linter (go vet, rustc -D warnings, tsc --strict).
- Generacion de consultas analiticas en DuckDB y SQLite para pipelines de datos: 53,67% macro en 30 dominios, con verificacion de ejecucion real.
- Automatizacion de tareas de shell en Linux con ShellCheck: reduce el riesgo de scripts inseguros o con fallos de manejo de errores.
- Asistencia en verificacion de modelos de PyTorch y NumPy: comprobacion de formas, dtypes y gradientes en codigo cientifico.
- Soporte de operaciones de repositorio con git desde la CLI: generacion de comandos seguros frente a errores tipicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=1.200, comparativa entre modelo base y adaptador con la misma configuracion). Macro media en 30 dominios: 29,75% base -> 53,67% adaptado (+23,92 puntos). Tokens de salida medios: 885,4 -> 692,0 (-21,8%). Regresiones en 3 de 30 dominios: K8s, jq y PyTorch.

| Dominio | Base Pass@1 | PrismDev-v4-9B | Delta | Ref. frontier (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 70,00% | 70,00% | +0,00 | - |
| PrismK8s (YAML multi-doc) | 92,50% | 90,00% | -2,50 | - |
| PrismDocker (multi-stage) | 92,50% | 92,50% | +0,00 | - |
| PrismTerraform (HCL2) | 55,00% | 70,00% | +15,00 | GPT-OSS-120B 87,60% |
| PrismProto (Proto3 + gRPC) | 7,50% | 77,50% | +70,00 | DeepSeek-V3.2 86,60% |
| PrismPostgres (PG17 + RLS) | 60,00% | 95,00% | +35,00 | Gemma-4-31B-IT 99,80% |
| PrismCEL (Google CEL) | 55,00% | 80,00% | +25,00 | Qwen3.8-27B 90,00% |
| PrismPromQL | 22,50% | 47,50% | +25,00 | Gemma-4-31B-IT 68,00% |
| PrismNginx | 100,00% | 100,00% | +0,00 | Qwen3.8-27B 89,20% |
| PrismCFN (cfn-lint) | 7,50% | 85,00% | +77,50 | DeepSeek-V3.2 49,60% |
| PrismCompose | 82,50% | 97,50% | +15,00 | DeepSeek-V3.2 100,00% |
| PrismAnsible | 0,00% | 77,50% | +77,50 | Gemma-4-31B-IT 77,60% |
| PrismGitLabCI | 0,00% | 100,00% | +100,00 | DeepSeek-V3.2 88,20% |
| PrismOPA (Rego v1) | 0,00% | 50,00% | +50,00 | Gemma-4-31B-IT 50,60% |
| PrismHelm (v3.16.4) | 0,00% | 75,00% | +75,00 | Qwen3.6-35B-A3B 57,80% |
| PrismGo (go vet, -race) | 50,00% | 67,50% | +17,50 | GPT-OSS-120B 80,40% |
| PrismRust (rustc -D warnings) | 7,50% | 20,00% | +12,50 | - |
| PrismTS (tsc --strict) | 7,50% | 22,50% | +15,00 | Gemma-4-31B-IT 59,20% |
| PrismFastAPI (TestClient) | 40,00% | 57,50% | +17,50 | Qwen3.8-27B 61,40% |
| PrismCpp (C++20 -Werror) | 5,00% | 35,00% | +30,00 | Gemma-4-31B-IT 61,40% |
| PrismShell (ShellCheck) | No disponible en el extracto | No disponible en el extracto | No disponible | - |

Nota: el extracto de la model card corta la tabla tras PrismShell; no se dispone del resto de dominios ni de resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada. Las cifras del bloque de "Ref. frontier" corresponden a modelos externos con n=500 comparadas en la propia model card.

## Requisitos de hardware

- VRAM para inferencia del modelo base 9B: aproximadamente 18-22 GB en FP16 (no indicado por el autor, estimacion habitual para un transformer denso de 9B). El adaptador LoRA anade 0,5 GB en el repositorio y muy poca memoria adicional en inferencia.
- Variante cuantizada: existe flintglass/PrismDev-v4-9B-GGUF en Q4_K_M con un peso de 5,29 GB, que cabe en GPUs de consumo con 8 GB de VRAM (p. ej. RTX 3060 8 GB, RTX 4060 Ti 8 GB) y en Apple Silicon con 16 GB unificados.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con batch alto; RTX 4090 (24 GB) valida para FP16 con contexto moderado; RTX 3090/4080/4090 de 16-24 GB recomendables para la variante GGUF a mayor velocidad.
- Opciones de despliegue: llama.cpp, Ollama o LM Studio con la variante GGUF; vLLM o TGI con el modelo base Qwen/Qwen3.5-9B y el adaptador LoRA cargado (los autores no publican configuracion de despliegue).
- Latencia y throughput: no disponibles. El autor solo reporta reduccion del 21,8% en tokens de salida medios, lo que reduce de forma proporcional el tiempo de generacion en dominios cubiertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento referenciado |
|---|---|---|---|---|---|
| PrismDev-v4-9B | 9B (base 9B + LoRA) | No disponible | Apache 2.0 | Hugging Face (adaptador PEFT y GGUF) | Macro 30 dominios 53,67%; Proto3 77,50%; CFN 85,00% |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache 2.0 | Hugging Face | Macro 30 dominios 29,75%; Proto3 7,50%; CFN 7,50% |
| Gemma-4-31B-IT | 31B | No disponible | No disponible | Referenciado en la model card | Postgres 99,80%; Rust/Ts no disponibles en el extracto |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible | Referenciado en la model card | Compose 100%; CFN 49,60%; Terraform 86,60% |
| GPT-OSS-120B | 120B | No disponible | No disponible | Referenciado en la model card | Terraform 87,60%; Go 80,40% |

La comparativa directa: el modelo base Qwen/Qwen3.5-9B es la alternativa mas inmediata y comparte licencia y requisitos; los modelos frontier de la model card son de mayor tamano y, aunque en algunos dominios puntuan mas alto (Gemma-4-31B-IT en Postgres), el adaptador supera a DeepSeek-V3.2 en CloudFormation (85,00% frente a 49,60%) y a Qwen3.6-35B-A3B en Helm (75,00% frente a 57,80%).

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado en castellano ni en otros idiomas; las respuestas a prompts en castellano pueden degradar su rendimiento.
- Contexto no documentado: no se especifica la longitud maxima de contexto del adaptador; conviene fijar una cota segura en produccion.
- Regresiones en tres dominios: Kubernetes (-2,50), jq y PyTorch. Si el uso principal es K8s, jq o PyTorch, el adaptador no aporta mejora y puede requerir un control de calidad adicional.
- Tasa de exito en algunos dominios todavía baja: Rust 20,00%, TypeScript 22,50% y C++ 35,00% siguen muy lejos de un uso autonomo sin supervision; cualquier salida debe validarse con el compilador correspondiente.
- Riesgo de alucinacion en APIs y configuraciones: aunque las tareas se verificaron con herramientas reales, el adaptador puede inventar opciones o campos no existentes; se recomienda siempre ejecutar el validador indicado (protoc, cfn-lint, shellcheck, terraform validate, etc.) antes de aplicar cambios.
- Licencia Apache 2.0 del adaptador y del modelo base; se deben cumplir las condiciones del modelo base y mantener los avisos de atribucion.
- Fuente con poca actividad: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-31; no existe evidencia externa de uso en produccion.
- Track record limitado: los resultados provienen de un unico conjunto de evaluacion (n=1.200) y de los corpus del propio autor, por lo que pueden presentar sesgo hacia el formato de esos datasets.
- Licencia del GGUF: no se indica; asumir Apache 2.0 por herencia del base, pero verificarlo.
- No se documentan capacidades de tool calling, function calling ni agentes; no asumir que el adaptador las hereda del modelo base sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDev-v4-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismDev-v4-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets del autor (30 corpus Prism*-Hard-Corpus): https://huggingface.co/flintglass (los 30 repos listados en la model card)
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
