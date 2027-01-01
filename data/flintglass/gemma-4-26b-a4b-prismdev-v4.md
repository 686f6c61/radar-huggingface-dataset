# flintglass/Gemma-4-26B-A4B-PrismDev-v4

## Resumen

`Gemma-4-26B-A4B-PrismDev-v4` es un adaptador LoRA (formato PEFT) desarrollado por el usuario `flintglass` sobre el modelo base `google/gemma-4-26b-a4b-it`, un transformer de mezcla de expertos (MoE) de 26.000 millones de parámetros totales con 3.800 millones activos. El adaptador especializa al modelo base en tareas de ingeniería de plataforma: DevOps, infraestructura como código (IaC), compiladores de sistemas, ML científico, bases de datos y herramientas de línea de comandos.

La propuesta diferencial es la verificacion por compilador: los datos de entrenamiento (16.500 tareas de ejecucion verificada, repartidas en 30 corpus `Prism*-Hard-Corpus`) se generaron y validaron contra herramientas reales como GCC C17/C++20 con `-Werror`, `go vet`, `rustc -D warnings`, `tsc --strict`, `shellcheck`, `protoc`, `libpg_query`, `cfn-lint`, `ansible-core`, OPA Rego y Helm. El autor reporta un incremento de 33,08 puntos en Pass@1 macro sobre 30 dominios (de 40,67 % a 73,75 %) con una reduccion del 39,1 % en tokens de salida.

Es relevante ahora porque propone una alternativa Apache-2.0, ejecutable en local con cuantizacion Q4_K_M (15,64 GB), para tareas de configuracion e infraestructura donde los modelos generalistas fallan de forma sistematica: en varios dominios el modelo base apenas alcanzaba entre el 5 % y el 17,5 % de Pass@1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); adaptador LoRA sobre el base |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | 3.800 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio principal; version GGUF con Q4_K_M (15,64 GB) publicada aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador); GGUF en el repositorio -GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre `google/gemma-4-26b-a4b-it`, un modelo MoE con 26.000 millones de parametros totales y 3.800 millones activos por token. El repositorio principal solo contiene los pesos del adaptador (0,3 GB), por lo que es imprescindible cargar el modelo base para la inferencia; los pesos completos cuantizados se distribuyen en el repositorio hermano `-GGUF`.

El entrenamiento se realizo sobre 30 corpus propios (`PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismDocker-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, `PrismProto-Hard-Corpus`, `PrismPostgres-Hard-Corpus`, `PrismCEL-Hard-Corpus`, `PrismPromQL-Hard-Corpus`, `PrismNginx-Hard-Corpus`, `PrismCFN-Hard-Corpus`, `PrismCompose-Hard-Corpus`, `PrismAnsible-Hard-Corpus`, `PrismGitLabCI-Hard-Corpus`, `PrismOPA-Hard-Corpus`, `PrismHelm-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus`, `PrismFastAPI-Hard-Corpus`, `PrismCpp-Hard-Corpus`, `PrismShell-Hard-Corpus`, `PrismDuckDB-Hard-Corpus`, `PrismJQ-Hard-Corpus`, `PrismC-Hard-Corpus`, `PrismJava-Hard-Corpus`, `PrismNumPy-Hard-Corpus`, `PrismPyTorch-Hard-Corpus`, `PrismSQLite-Hard-Corpus`, `PrismAsync-Hard-Corpus` y `PrismGit-Hard-Corpus`), con un total de 16.500 tareas verificadas por ejecucion. Cada tarea se valida con la herramienta real correspondiente: `protoc` (Proto3/gRPC), `libpg_query` (PostgreSQL 17), `promql-parser`, `crossplane` (NGINX), `cfn-lint`, `ansible-core`, OPA v1.0.1 (Rego), Helm v3.16.4, GCC C17 y C++20 con `-Werror -fsanitize=undefined`, OpenJDK 21 con `javac --release 21 -Xlint:all -Werror`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc -D warnings` y `forbid(unsafe_code)`, TypeScript 5.7.2 con `tsc --strict`, FastAPI con `TestClient` y Pydantic v2, NumPy/SciPy y PyTorch 2.x con autograd, `shellcheck v0.10.0`, DuckDB 1.5.6, SQLite 3.40+ (FTS5/JSON1/CTEs/STRICT/Triggers), `jq-1.7.1` y el CLI de `git`.

La seleccion de checkpoint fue estricta sobre `validation` (`best_epoch=1`). No se documenta el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento. Dos de los 30 dominios empeoraron respecto al base: Docker (-5 puntos) y NumPy.

## Capacidades

- Generacion de manifiestos y configuraciones de infraestructura: GitHub Actions, Kubernetes (YAML multidocumento), Dockerfiles multi-stage, Terraform HCL2, CloudFormation, Compose Spec, playbooks de Ansible, pipelines de GitLab CI y charts de Helm.
- Generacion de politicas y consultas: Rego (OPA v1.0.1), Google CEL, PromQL y SQL analitico (DuckDB y SQLite).
- Generacion de codigo en lenguajes de sistemas y backends: C17, C++20, Java 21, Go 1.23, Rust 1.84, TypeScript 5.7, Python con FastAPI/asyncio y Bash.
- Definiciones de interfaz: proto3 y gRPC.
- Codigo cientifico y de tensores: NumPy/SciPy vectorizado y PyTorch 2.x con autograd.
- Operaciones de linea de comandos: `jq`, `git` y scripts de shell con `shellcheck`.
- Salidas mas concisas que el modelo base: reduccion media del 39,1 % en tokens de salida.
- Capacidad de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidad multilingue: no documentada; el modelo declara solo ingles.

## Casos de uso

- Generacion de pipelines de CI/CD: el adaptador sube el Pass@1 en GitHub Actions del 40 % al 82,5 % y en GitLab CI del 60 % al 100 %, por lo que resulta adecuado para redactar workflows que deben pasar validacion de esquema y DAG sin intervencion manual.
- Provision de infraestructura como codigo: con 67,5 % en Terraform HCL2 y 100 % en CloudFormation, puede generar y corregir modulos de provisioning para AWS, GCP y Azure que luego pasan `cfn-lint` o `terraform validate`.
- Manifiestos de Kubernetes y Helm: 100 % en Kubernetes multidocumento y 90 % en charts de Helm con tres entornos, util para equipos de plataforma que mantienen plantillas YAML complejas.
- Politicas de seguridad y autorizacion: 67,5 % en Rego (OPA) y 90 % en CEL, aplicable a la redaccion de reglas de admision, cuotas y control de acceso que se evaluan en admission controllers.
- Observabilidad y monitorizacion: 77,5 % en PromQL con parser Rust, util para construir consultas de alertas y dashboards a partir de descripciones en lenguaje natural.
- Generacion de codigo backend verificado: 90 % en Go (con `go vet` y `go test -race`), 92,5 % en FastAPI con Pydantic v2 y 65 % en TypeScript estricto, adecuado para esqueletos de servicios que deben compilar sin warnings.
- Administration de bases de datos: 100 % en PostgreSQL 17 sobre `libpg_query`, ademas de DuckDB y SQLite con CTEs y JSON1, para migraciones, consultas analiticas y esquemas con RLS.
- Automatizacion de operaciones con shell: scripts validados con `shellcheck v0.10.0` y ejecucion en sandbox con `bash -euo pipefail`, orientado a tareas de mantenimiento y wrappers de despliegue.
- Despliegue local en estaciones de trabajo: la version GGUF Q4_K_M (15,64 GB) permite ejecutar el modelo sin GPU de datacenter, algo relevante para entornos con requisitos de confidencialidad del codigo de infraestructura.

## Benchmarks y rendimiento

Resultados del autor sobre un conjunto held-out de `n=1.200` tareas, evaluando el mismo modelo base antes y despues del adaptador. La columna de referencia muestra el mejor resultado publicado de un modelo frontier en ese dominio concreto (`n=500`), segun la model card.

| Dominio (motor de verificacion) | Base Pass@1 | PrismDev-v4 Pass@1 | Delta | Mejor referencia frontier |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 40,00 % | 82,50 % | +42,50 | no disponible |
| PrismK8s (Kubernetes YAML) | 27,50 % | 100,00 % | +72,50 | no disponible |
| PrismDocker (Dockerfiles) | 100,00 % | 95,00 % | -5,00 | no disponible |
| PrismTerraform (HCL2) | 47,50 % | 67,50 % | +20,00 | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 47,50 % | 90,00 % | +42,50 | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query) | 100,00 % | 100,00 % | 0,00 | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL) | 37,50 % | 90,00 % | +52,50 | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser + TSDB) | 12,50 % | 77,50 % | +65,00 | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 7,50 % | 100,00 % | +92,50 | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 5,00 % | 100,00 % | +95,00 | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec) | 60,00 % | 90,00 % | +30,00 | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 45,00 % | 97,50 % | +52,50 | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (schema Draft-07 + DAG) | 60,00 % | 100,00 % | +40,00 | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (OPA v1.0.1 Rego) | 17,50 % | 67,50 % | +50,00 | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4) | 15,00 % | 90,00 % | +75,00 | Qwen3.6-35B-A3B (57,80 %) |
| PrismGo (go vet + race) | 52,50 % | 90,00 % | +37,50 | GPT-OSS-120B (80,40 %) |
| PrismRust (rustc -D warnings) | 35,00 % | 55,00 % | +20,00 | no disponible |
| PrismTS (tsc --strict) | 40,00 % | 65,00 % | +25,00 | Gemma-4-31B-IT (59,20 %) |
| PrismFastAPI (TestClient + Pydantic v2) | 67,50 % | 92,50 % | +25,00 | Qwen3.8-27B (61,40 %) |
| PrismCpp (GCC C++20) | 40,00 % | no disponible en el extracto | no disponible | no disponible |

Agregados reportados: Pass@1 macro de 30 dominios, 40,67 % -> 73,75 % (+33,08 puntos); tokens de salida medios, 1.206,5 -> 734,9 (-39,1 %). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio principal contiene solo el adaptador LoRA (0,3 GB); es obligatorio descargar el modelo base `google/gemma-4-26b-a4b-it` para la inferencia.
- Version cuantizada GGUF Q4_K_M: 15,64 GB de pesos, segun la model card del repositorio hermano.
- VRAM estimada para inferencia con el adaptador en precision completa (BF16/FP16): no disponible en la informacion proporcionada; con 26.000 millones de parametros totales se requeriria un rango de 48-52 GB si se cargan todos los pesos en memoria, valor no confirmado por el autor.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo; con 15,64 GB en Q4_K_M cabe en GPU consumer de 16-24 GB, como RTX 4090 o RTX 5090, siempre que quepa el contexto adicional.
- Opciones de despliegue: la model card menciona `llama.cpp`, Ollama y LM Studio a traves del repositorio GGUF; el adaptador PEFT puede servirse con cualquier stack compatible con PEFT/LoRA (vLLM o TGI no se mencionan explicitamente).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en dominios Prism | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismDev-v4` | 26B totales / 3,8B activos | no disponible | 73,75 % macro (30 dominios) | Apache-2.0 | PEFT LoRA + GGUF Q4_K_M |
| `google/gemma-4-26b-a4b-it` (modelo base) | 26B totales / 3,8B activos | no disponible | 40,67 % macro (30 dominios) | Apache-2.0 (segun la model card del adaptador) | Peso completo en Hugging Face |
| Gemma-4-31B-IT (referencia en la model card) | 31B | no disponible | 50,60 % (OPA) a 99,80 % (PostgreSQL) segun dominio | no disponible | no disponible |
| DeepSeek-V3.2 (referencia en la model card) | no disponible | no disponible | 49,60 % (CFN) a 100 % (Compose) segun dominio | no disponible | no disponible |
| Qwen3.8-27B (referencia en la model card) | 27B | no disponible | 61,40 % (FastAPI) a 90,00 % (CEL) segun dominio | no disponible | no disponible |

Las cifras de los modelos de referencia proceden exclusivamente de la tabla comparativa de la model card del autor y corresponden a subconjuntos de 500 casos por dominio, no al conjunto agregado de 30 dominios.

## Limitaciones y advertencias

- El modelo declara exclusivamente ingles; no hay garantia de comportamiento correcto en castellano u otros idiomas.
- Solo se distribuyen los pesos del adaptador LoRA: la inferencia sin cuantizar requiere el modelo base completo y una GPU de gran capacidad de memoria; el despliegue practico pasa por la version GGUF.
- Dos dominios regresan respecto al modelo base: Dockerfile multi-stage (-5 puntos, al 95 %) y NumPy.
- Los dominios con peor resultado absoluto son Rust (55 %) y TypeScript (65 %), por debajo de las referencias frontier de esas areas en lo que se conoce.
- El conjunto de evaluacion held-out (`n=1.200`) procede de los mismos corpus de entrenamiento del autor; no hay validacion independiente ni resultados en benchmarks estandar como HumanEval o MMLU.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica ni evaluacion de seguridad del modelo base. La verificacion por compilador reduce errores de sintaxis, pero no garantiza correccion semantica de la configuracion generada.
- No se documentan sesgos conocidos, limitaciones de contexto ni comportamiento en conversaciones multiturno.
- Licencia Apache-2.0 segun la metadata del repositorio; conviene verificar que la licencia del modelo base `google/gemma-4-26b-a4b-it` sea compatible, ya que la model card declara Apache-2.0 para el conjunto.
- El modelo publica 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.
- El pipeline de Hugging Face no esta informado, por lo que no se garantiza integracion automatica con `transformers` sin configuracion manual de PEFT.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v4
- Hugging Face (pesos GGUF Q4_K_M): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento (ejemplos citados en la model card): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Paper, blog o demo adicionales: no disponible
