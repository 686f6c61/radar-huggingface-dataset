# flintglass/PrismDev-v4-4B-GGUF

## Resumen

PrismDev-v4-4B-GGUF es la version cuantizada en formato GGUF (`Q4_K_M`) del modelo flintglass/PrismDev-v4-4B, un ajuste fino de Qwen/Qwen3.5-4B de 4B parametros denso orientado a tareas de desarrollo, DevOps, infraestructura como codigo, compiladores de sistemas y ML cientifico. Lo desarrolla el usuario flintglass y se distribuye con licencia Apache 2.0.

El modelo se entrena sobre 30 corpus propios ("Hard-Corpus") con verificacion real de compiladores y validadores: GitHub Actions, Kubernetes, Dockerfiles, Terraform, Proto3/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA Rego, Helm, C, C++, Java, Go, Rust, TypeScript, FastAPI, asyncio, NumPy, PyTorch, SQLite, DuckDB, jq, Git y shell. Segun la model card, son 9.990 tareas de entrenamiento verificadas por ejecucion.

Es relevante porque demuestra que un modelo de 4B parametros, ejecutable en GPU de consumo, puede alcanzar tasas de exito muy altas en dominios estrechos de configuracion y codigo tras ajuste fino supervisado con validacion real, reduciendo el coste de despliegue frente a modelos frontera de decenas o cientos de miles de millones de parametros. El repositorio contiene unicamente el archivo GGUF `Q4_K_M` (2,55 GB) y no publica el adaptador LoRA original en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; denso, no MoE) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no aplica (denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`PrismDev-v4-4B-Q4_K_M.gguf`, 2,55 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (PEFT LoRA, segun la model card) sobre Qwen/Qwen3.5-4B, un modelo denso de aproximadamente 4,2B parametros. La version publicada aqui es el modelo fusionado y cuantizado a `Q4_K_M` en formato GGUF para su uso con llama.cpp y Ollama.

El entrenamiento se realizo sobre 30 corpus propios, cada uno asociado a un motor de verificacion real: compiladores (GCC C17 y C++20 con `-Werror` y sanitizers, OpenJDK 21, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `-D warnings` y `forbid(unsafe_code)`, TypeScript 5.7.2 `--strict` con Node 22), validadores de infraestructura (cfn-lint, crossplane, ansible-core, OPA v1.0.1, Helm v3.16.4, GitLab CI, Compose Spec, libpg_query PG17, CEL, promql-parser, protoc), runtimes de datos y CLI (DuckDB 1.5.6, SQLite 3.40+, jq 1.7.1, git, shellcheck 0.10.0 y bash `-euo pipefail`), y motores de ML cientifico (NumPy/SciPy vectorizados, PyTorch 2.x con autograd). La model card indica 9.990 tareas de entrenamiento verificadas por ejecucion y seleccion de checkpoint solo con validacion (`best_epoch=1`). No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo y configuracion en dominios verificados: CI/CD (GitHub Actions, GitLab CI), Kubernetes, Docker, Terraform HCL2, CloudFormation, Compose, Ansible, Helm, OPA Rego, NGINX y Proto3/gRPC.
- Generacion de codigo de sistemas y backend: C17, C++20, Java 21, Go, Rust, TypeScript, Python FastAPI y Python asyncio.
- Codigo de datos y CLI: SQL analitico en DuckDB y SQLite, consultas jq, scripts de shell y operaciones de git.
- Codigo cientifico: NumPy/SciPy vectorizado y definiciones de modelos PyTorch con autograd.
- Razonamiento orientado a restricciones verificables: las respuestas se evalúan con compiladores y validadores reales, penalizando errores de sintaxis o de API.
- Reduccion de verbosidad: la model card reporta una media de 688,2 tokens de salida frente a 843,4 del base en el conjunto de evaluacion.
- Capacidad conversacional y compatibilidad con endpoints, segun las etiquetas del Hub.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Validacion automatica de pipelines de CI/CD: generar ficheros de GitHub Actions o GitLab CI y validarlos con los esquemas correspondientes antes de hacer merge; el modelo alcanza 90% y 100% de exito en estos dominios segun la model card.
- Generacion de manifiestos Kubernetes y charts de Helm en una linea editorial: utiles para plantillas estandarizadas y revisiones de PR, con 100% y 85% de exito respectivamente.
- Infraestructura como codigo en Terraform y CloudFormation: asistente de PR para corregir recursos AWS/GCP/Azure y plantillas de CloudFormation someterlas a `cfn-lint`.
- Politicas y reglas declarativas: redaccion de reglas Rego para OPA, expresiones CEL y queries PromQL que se validan con parsers reales.
- Migracion y revision de codigo de sistemas: propuestas de parches en C17, C++20, Go, Java, Rust y TypeScript, integrables en un pipeline con compilacion y sanitizers antes de aceptar la sugerencia.
- Asistencia en operaciones de base de datos y CLI: redaccion de SQL analitico para DuckDB, consultas SQLite con FTS5 o CTE y pipelines de jq y bash con shellcheck en pre-commit.
- Automatizacion de tareas repetitivas de desarrolladores: generacion de scripts de shell y comandos git dentro de un flujo local con llama.cpp u Ollama para evitar enviar codigo a servicios externos.
- Generacion de pruebas y codigo FastAPI con Pydantic v2 en un servidor local: prototipado rapido de endpoints y validacion con TestClient.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto reservado de `n=1.200` tareas verificadas por ejecucion, comparando el Qwen/Qwen3.5-4B base con el modelo ajustado). Se reproduccen las cifras tal como aparecen; alguna fila queda truncada en la informacion proporcionada.

| Dominio / motor de verificacion | Base Pass@1 | PrismDev-v4-4B Pass@1 | Delta |
|---|---:|---:|---:|
| GitHub Actions CI/CD | 57,50% | 90,00% | +32,50 pts |
| Kubernetes multi-documento YAML | 17,50% | 100,00% | +82,50 pts |
| Dockerfiles multi-stage | 87,50% | 92,50% | +5,00 pts |
| Terraform HCL2 | 35,00% | 77,50% | +42,50 pts |
| Proto3 + gRPC | 15,00% | 82,50% | +67,50 pts |
| PostgreSQL 17 (`libpg_query`) | 70,00% | 90,00% | +20,00 pts |
| CEL (Google) | 17,50% | 77,50% | +60,00 pts |
| PromQL (`promql-parser`) | 17,50% | 55,00% | +37,50 pts |
| NGINX (`crossplane`) | 50,00% | 100,00% | +50,00 pts |
| CloudFormation (`cfn-lint`) | 0,00% | 100,00% | +100,00 pts |
| Compose Spec | 95,00% | 97,50% | +2,50 pts |
| Ansible (`ansible-core`) | 7,50% | 100,00% | +92,50 pts |
| GitLab CI | 0,00% | 100,00% | +100,00 pts |
| OPA v1.0.1 Rego | 0,00% | 70,00% | +70,00 pts |
| Helm v3.16.4 | 0,00% | 85,00% | +85,00 pts |
| Go 1.23.4 (`go vet`, `go test -race`) | 17,50% | 57,50% | +40,00 pts |
| Rust 1.84.0 (`-D warnings`, `forbid(unsafe_code)`) | 5,00% | 15,00% | +10,00 pts |
| TypeScript 5.7.2 (`tsc --strict`, Node 22) | 0,00% | 17,50% | +17,50 pts |
| FastAPI (`TestClient` + Pydantic v2) | 22,50% | 52,50% | +30,00 pts |

Metricas agregadas reportadas: macro Pass@1 de 30 dominios del 20,00% al 57,92% (+37,92 pts); media de tokens de salida de 843,4 a 688,2 (-18,4%, denominado en la ficha original "+18,4% token reduction"). No se han publicado resultados en benchmarks generales estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con el archivo `Q4_K_M` de 2,55 GB: aproximadamente 3 a 4 GB incluyendo cache de contexto, dependiendo de la longitud de secuencia; la model card solo documenta una ejecucion con `-c 8192`.
- GPU recomendadas: cualquier GPU con al menos 6 a 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) ejecuta holgadamente el modelo; tambien cabe en GPU de datacenter (A100, H100, L40S) aunque el modelo es pequeno para ellas.
- Cabe en GPU de consumo: si, incluidas RTX 3060 12 GB, RTX 4060 8 GB y superiores.
- Opciones de despliegue documentadas: `llama-server -hf flintglass/PrismDev-v4-4B-GGUF:Q4_K_M --port 8080 -c 8192` y `ollama run hf.co/flintglass/PrismDev-v4-4B-GGUF:Q4_K_M`. Otras opciones basadas en GGUF (llama.cpp CLI, servidores compatibles con formato GGUF) son aplicables, aunque la model card solo cita llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card incluye referencias de rendimiento en un subconjunto (`n=500`) de algunos dominios para modelos frontera, lo que permite comparar en esos dominios especificos. Los datos provienen de la ficha original; no se dispone de cifras de otros modelos en el resto de dominios.

| Modelo (referencia en la model card) | Dominio | Pass@1 |
|---|---|---:|
| PrismDev-v4-4B | Terraform HCL2 | 77,50% |
| GPT-OSS-120B | Terraform HCL2 | 87,60% |
| PrismDev-v4-4B | Proto3 + gRPC | 82,50% |
| DeepSeek-V3.2 | Proto3 + gRPC | 86,60% |
| PrismDev-v4-4B | PostgreSQL 17 | 90,00% |
| Gemma-4-31B-IT | PostgreSQL 17 | 99,80% |
| PrismDev-v4-4B | CEL | 77,50% |
| Qwen3.8-27B | CEL | 90,00% |
| PrismDev-v4-4B | PromQL | 55,00% |
| Gemma-4-31B-IT | PromQL | 68,00% |
| PrismDev-v4-4B | NGINX | 100,00% |
| Qwen3.8-27B | NGINX | 89,20% |
| PrismDev-v4-4B | CloudFormation | 100,00% |
| DeepSeek-V3.2 | CloudFormation | 49,60% |
| PrismDev-v4-4B | Compose | 97,50% |
| DeepSeek-V3.2 | Compose | 100,00% |
| PrismDev-v4-4B | Ansible | 100,00% |
| Gemma-4-31B-IT | Ansible | 77,60% |
| PrismDev-v4-4B | GitLab CI | 100,00% |
| DeepSeek-V3.2 | GitLab CI | 88,20% |
| PrismDev-v4-4B | OPA Rego | 70,00% |
| Gemma-4-31B-IT | OPA Rego | 50,60% |
| PrismDev-v4-4B | Helm | 85,00% |
| Qwen3.6-35B-A3B | Helm | 57,80% |
| PrismDev-v4-4B | Go 1.23.4 | 57,50% |
| GPT-OSS-120B | Go 1.23.4 | 80,40% |
| PrismDev-v4-4B | TypeScript 5.7.2 | 17,50% |
| Gemma-4-31B-IT | TypeScript 5.7.2 | 59,20% |

Observacion: en los dominios con menos referencias (Rust, TypeScript, Go) el modelo se queda por debajo de referencias frontera; en dominios de infraestructura (CloudFormation, GitLab CI, Ansible, Helm) supera a referencias muy superiores en parametros. Es un patron caracteristico de ajuste fino sobre dominios con verificacion formal: muy alto en lo entrenado, mas limitado fuera de distribucion.

## Limitaciones y advertencias

- Cobertura linguistica: solo se ha entrenado/detectado para ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Dominios no cubiertos: el modelo esta super-especializado en 30 dominios verificados; en tareas genericas o en lenguajes de programacion no incluidos (por ejemplo Python sin FastAPI/asyncio, Kotlin, Swift, Scala) probablemente se comporte cerca del Qwen/Qwen3.5-4B base.
- Riesgo de alucinacion: en dominios donde Pass@1 es bajo (Rust 15%, TypeScript 17,5%, Go 57,5%), las tasas de fallo son altas; en produccion conviene validar siempre con el compilador o linter correspondiente.
- Tamano y fecha: el repositorio publicado tiene 0 descargas y 0 likes (fecha de creacion 2026-12-31); no hay senales publicas de uso extendido ni validacion independiente. Las metricas provienen exclusivamente de la model card.
- Modelo base: Qwen/Qwen3.5-4B; hereda las limitaciones y sesgos del base, que no se documentan en esta ficha.
- Licencia: Apache 2.0, permite uso comercial, modificacion y redistribucion con atribucion; conviene verificar las condiciones de los datasets "Hard-Corpus" utilizados si se planea redistribuir derivados.
- Cuantizacion Q4_K_M: introduce perdida de calidad frente al modelo de precision completa; para tareas con verifiacion estricta (Rust, TypeScript) puede ser preferible usar el modelo base sin cuantizar o una cuantizacion de mayor precision.
- No se documentan garantias de no alucinacion, filtros de seguridad, ni pruebas de robustez frente a prompts adversarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismDev-v4-4B-GGUF
- Adaptador LoRA / modelo original citado en la model card: https://huggingface.co/flintglass/PrismDev-v4-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets de entrenamiento (mencionados en la model card): `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus`, `flintglass/PrismGitLabCI-Hard-Corpus`, `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismHelm-Hard-Corpus`, `flintglass/PrismGo-Hard-Corpus`, `flintglass/PrismRust-Hard-Corpus`, `flintglass/PrismTS-Hard-Corpus`, `flintglass/PrismFastAPI-Hard-Corpus`, `flintglass/PrismCpp-Hard-Corpus`, `flintglass/PrismShell-Hard-Corpus`, `flintglass/PrismDuckDB-Hard-Corpus`, `flintglass/PrismJQ-Hard-Corpus`, `flintglass/PrismC-Hard-Corpus`, `flintglass/PrismJava-Hard-Corpus`, `flintglass/PrismNumPy-Hard-Corpus`, `flintglass/PrismPyTorch-Hard-Corpus`, `flintglass/PrismSQLite-Hard-Corpus`, `flintglass/PrismAsync-Hard-Corpus`, `flintglass/PrismGit-Hard-Corpus` (URLs base: `https://huggingface.co/datasets/` + identificador).
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales.
