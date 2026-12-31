# flintglass/Gemma-4-E4B-PrismDev-v4

## Resumen

`Gemma-4-E4B-PrismDev-v4` es un adaptador LoRA (PEFT) desarrollado por el usuario `flintglass` sobre el modelo base `google/gemma-4-e4b-it`. No es un modelo completo, sino un ajuste fino orientado a un nicho muy concreto: generación y validación de artefactos de infraestructura, DevOps, cloud-native, compiladores de sistemas y herramientas de línea de comandos. El adaptador se entrenó contra 30 "engines" o dominios verificados con compiladores y validadores reales (GitHub Actions, Kubernetes, Terraform, Dockerfiles, protoc, OPA, Helm, GCC C17/C++20, OpenJDK 21, Go, Rust, TypeScript, FastAPI, NumPy, PyTorch, DuckDB, SQLite, jq, git, entre otros).

El modelo resuelve el problema de la baja fiabilidad de los LLM generalistas al producir configuración de infraestructura y código de sistemas: sintaxis incorrecta, directivas obsoletas o configuraciones que no pasan validadores estrictos. El autor reporta un incremento de Pass@1 del 28,92 % al 60,00 % en la macro media de los 30 dominios, medido sobre un conjunto held-out de 1.200 tareas con verificación real. Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste sobre un modelo pequeño (~5,1 B parámetros activos, etiqueta "E4B") puede especializarse de forma agresiva en dominios técnicos concretos sin necesidad de un modelo frontier.

El repositorio del adaptador ocupa 0,6 GB y se distribuye en formato safetensors con PEFT. Existe una versión GGUF publicada aparte para llama.cpp, Ollama y LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-e4b-it` |
| Parámetros totales | no disponible (el modelo base se etiqueta como "5.1B Active Edge (E4B)"; tamaño exacto del adaptador no disponible) |
| Parámetros activos | 5,1 B (según la model card, modelo base "Active Edge (E4B)") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador en safetensors; versión GGUF separada con `Q4_K_M` (4,94 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en el repo `flintglass/Gemma-4-E4B-PrismDev-v4-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `google/gemma-4-e4b-it`, un transformer de la familia Gemma 4 con 5,1 B parámetros activos. La arquitectura subyacente del modelo base no se detalla en la información disponible; la model card solo indica que el adaptador se entrenó sobre el modelo instruct (`-it`) y que la librería utilizada es PEFT.

El entrenamiento se realizó sobre 30 corpus "Hard" publicados por el mismo autor (`PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, etc.), con un total declarado de 16.500 tareas verificadas por ejecución. La verificación no es heurística: cada dominio se valida con la herramienta oficial correspondiente (por ejemplo, `shellcheck v0.10.0` y `bash -euo pipefail` para shell, `protoc` para Proto3/gRPC, `libpg_query` para PostgreSQL 17, `ansible-core` para playbooks, `OPA v1.0.1` para Rego, `Helm v3.16.4` para charts, `rustc -D warnings` con `forbid(unsafe_code)` para Rust, `tsc --strict` sobre Node 22 para TypeScript, `javac --release 21 -Xlint:all -Werror` para Java, `go vet` y `go test -race` para Go, `cfn-lint` para CloudFormation, `crossplane` para NGINX, `promql-parser` para PromQL, y NumPy/SciPy y PyTorch 2.x para los dominios de ML científico). La selección de checkpoint se hizo exclusivamente sobre validación (`best_epoch=1`). No se mencionan fases de RLHF o DPO específicas para el adaptador. La etiqueta `compiler-verified` resume la innovación principal: recompensa o filtrado basado en la ejecución real de compiladores y validadores, no en juicios humanos o de modelo.

## Capacidades

- Generación de configuración y código para 30 dominios técnicos: CI/CD (GitHub Actions, GitLab CI), orquestación (Kubernetes YAML, Helm, Compose), IaC (Terraform HCL2, CloudFormation), contenedores (Dockerfiles multi-stage), redes (NGINX), políticas (OPA Rego, Google CEL), bases de datos (PostgreSQL 17, SQLite, DuckDB), mensajería/protocolos (Proto3/gRPC), y CLIs (jq, git, bash).
- Generación de código de sistemas con verificación de compilador: C17, C++20, Java 21, Go 1.23, Rust 1.84, TypeScript 5.7, Python con FastAPI/Pydantic v2 y `asyncio`.
- Código científico y tensorial: NumPy/SciPy vectorizado y PyTorch 2.x con forward y autograd verificados.
- Consultas analíticas SQL (DuckDB 1.5.6) y SQL transaccional con FTS5, JSON1, CTEs, modo STRICT y triggers (SQLite 3.40+).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información; el modelo base `gemma-4-e4b-it` es instruct, pero el adaptador no documenta capacidades de agente.
- Capacidades multilingües: limitadas al inglés según metadatos del repositorio.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información.

## Casos de uso

- Generación de pipelines de CI/CD: el adaptador puede producir workflows de GitHub Actions y GitLab CI que pasan las validaciones de esquema oficiales (Draft-07 y DAG en GitLab), útil para equipos que migran pipelines entre plataformas o que necesitan plantillas válidas sin revisión manual.
- Infraestructura como código en AWS, GCP y Azure: generación de módulos Terraform HCL2 y plantillas CloudFormation que pasan `cfn-lint`, con un salto medido de 0 % a 100 % en CloudFormation respecto al base.
- Manifiestos de Kubernetes y charts de Helm: el modelo alcanza 100 % de Pass@1 en Kubernetes multi-documento YAML y 77,5 % en charts Helm de tres entornos, lo que permite generar despliegues multi-entorno consistentes.
- Políticas de seguridad y acceso: generación de reglas OPA Rego v1 y expresiones Google CEL que validan contra las versiones oficiales (OPA v1.0.1, CEL 12 casos), aplicable a gateways de API y admission controllers.
- APIs de backend en Python: generación de endpoints FastAPI con modelos Pydantic v2 verificados con `TestClient`, útil para prototipado rápido de servicios REST validados.
- Definición de APIs con gRPC: generación de archivos Proto3 que compilan con `protoc` (82,5 % Pass@1 frente a 7,5 % del base), lo que reduce iteraciones de compilación en equipos de microservicios.
- Automatización de operaciones Linux: redacción de scripts bash que pasan `shellcheck v0.10.0` y se ejecutan bajo `bash -euo pipefail`, útil en runbooks y tareas de mantenimiento.
- Análisis de datos ad hoc: consultas SQL en DuckDB y SQLite que aprovechan FTS5, JSON1 y CTEs, para exploración rápida sobre datasets locales sin salir del entorno.
- Generación de Dockerfiles multi-stage: 95 % Pass@1, aplicable a pipelines de build que necesitan imágenes mínimas y reproducibles.
- Automatización de repositorios con git: operaciones CLI verificadas en repositorio real, para scripts de mantenimiento, liberación y migración de historial.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a un conjunto held-out de `n=1.200` tareas con verificación real, comparando el modelo base frente al adaptador entrenado. La macro media por dominio sube de 28,92 % a 60,00 % (+31,08 puntos). El número medio de tokens de salida baja de 1.093,0 a 746,8 (−31,7 %).

| Dominio | Base Pass@1 | PrismDev-v4 Pass@1 | Delta |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 60,00 % | 80,00 % | +20,00 |
| PrismK8s (Kubernetes YAML) | 82,50 % | 100,00 % | +17,50 |
| PrismDocker (Dockerfiles) | 90,00 % | 95,00 % | +5,00 |
| PrismTerraform (HCL2) | 35,00 % | 55,00 % | +20,00 |
| PrismProto (Proto3 + gRPC) | 7,50 % | 82,50 % | +75,00 |
| PrismPostgres (PG17 + RLS) | 100,00 % | 92,50 % | −7,50 |
| PrismCEL (Google CEL) | 37,50 % | 82,50 % | +45,00 |
| PrismPromQL (promql-parser) | 22,50 % | 65,00 % | +42,50 |
| PrismNginx (crossplane) | 67,50 % | 100,00 % | +32,50 |
| PrismCFN (cfn-lint) | 0,00 % | 100,00 % | +100,00 |
| PrismCompose | 82,50 % | 95,00 % | +12,50 |
| PrismAnsible (ansible-core) | 20,00 % | 100,00 % | +80,00 |
| PrismGitLabCI | 42,50 % | 100,00 % | +57,50 |
| PrismOPA (Rego v1) | 0,00 % | 65,00 % | +65,00 |
| PrismHelm (v3.16.4) | 2,50 % | 77,50 % | +75,00 |
| PrismGo (go vet + race) | 42,50 % | 82,50 % | +40,00 |
| PrismRust (rustc -D warnings) | 5,00 % | 27,50 % | +22,50 |
| PrismTS (tsc --strict) | 5,00 % | 27,50 % | +22,50 |
| PrismFastAPI (Pydantic v2) | 25,00 % | 52,50 % | +27,50 |
| PrismCpp (C++20 -Werror) | 7,50 % | 32,50 % | +25,00 |

La model card incluye además referencias "frontier" por dominio (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B, Qwen3.6-35B-A3B) con valores de Pass@1 sobre `n=500`, que sirven como techo comparativo por dominio. Por ejemplo, en PrismTerraform el frontier de referencia es GPT-OSS-120B con 87,60 %, y en PrismProto, DeepSeek-V3.2 con 86,60 %. No se publican resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el modelo base se etiqueta con 5,1 B parámetros activos y la versión GGUF `Q4_K_M` del adaptador fusionado ocupa 4,94 GB en disco.
- GPU recomendadas: no disponibles en la información. Para un modelo de ~5 B en `Q4_K_M`, cabría esperar un rango de 6–8 GB de VRAM en consumer GPU (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); el autor no confirma estas cifras.
- Cabe en consumer GPU: presumiblemente sí con cuantización Q4_K_M (4,94 GB de pesos), aunque no está documentado de forma explícita.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante el repo `flintglass/Gemma-4-E4B-PrismDev-v4-GGUF`; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismDev-v4` | Adaptador LoRA sobre Gemma-4-E4B-IT | 5,1 B activos (modelo base) | no disponible | Apache 2.0 | 30 dominios DevOps/cloud/sistemas verificados |
| `google/gemma-4-e4b-it` | Modelo base instruct | 5,1 B activos | no disponible | Apache 2.0 (según el adaptador) | Punto de partida; Pass@1 macro 28,92 % en el mismo conjunto |
| `DeepSeek-V3.2` (referencia frontier citada) | Modelo frontier | no disponible | no disponible | no disponible | Supera al adaptador en Terraform, Proto, Compose y GitLabCI; referencia usada por el autor |
| `Gemma-4-31B-IT` (referencia frontier citada) | Modelo frontier | no disponible | no disponible | no disponible | Mejor resultado en PromQL, Postgres y TS; superior en tamaño al adaptador |

El adaptador compite contra modelos frontier en dominios muy acotados: gana en CloudFormation (100 % vs 49,60 % de DeepSeek-V3.2), Ansible (100 % vs 77,60 % de Gemma-4-31B-IT) y OPA (65 % vs 50,60 % de Gemma-4-31B-IT), y pierde en Terraform, Proto, PromQL y TypeScript frente a los frontier citados. En tamaño, es un caso de especialización sobre un modelo pequeño.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés (`en`); no se documenta soporte multilingüe.
- No es un modelo generalista: los benchmarks publicados cubren solo los 30 dominios del autor; no hay datos de MMLU, HumanEval o tareas abiertas.
- Una regresión conocida: PrismPostgres cae de 100,00 % a 92,50 % tras el ajuste, según la propia model card.
- Los dominios Rust y TypeScript quedan en 27,50 % de Pass@1: útiles como asistencia, insuficientes para generación fiable sin revisión humana.
- No se documenta capacidad de tool calling, uso como agente ni modo de razonamiento extendido (etiquetas think); si se necesita, conviene contrastar con el modelo base.
- La licencia Apache 2.0 se declara para el adaptador, pero el modelo base `google/gemma-4-e4b-it` puede tener sus propios términos que el usuario final debe revisar antes de uso comercial.
- El adaptador es PEFT: para servirlo en producción hay que fusionar los pesos con el modelo base o servir ambos en paralelo (por ejemplo, vía vLLM con `--enable-lora`), lo que no está documentado en la información disponible.
- Riesgo de alucinación: los benchmarks están limitados a verificación sintáctica/ejecución; el modelo puede generar configuraciones que compilan pero son semánticamente incorrectas o inseguras. Conviene revisión humana en entornos productivos.
- El autor publica 30 corpus y una versión GGUF separada; quien use el adaptador debe asegurarse de usar la versión GGUF si quiere despliegue en llama.cpp/Ollama/LM Studio.
- No hay información sobre longitud de contexto, latencia, throughput ni VRAM mínima documentada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v4
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento (30 datasets): `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus`, `flintglass/PrismGitLabCI-Hard-Corpus`, `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismHelm-Hard-Corpus`, `flintglass/PrismGo-Hard-Corpus`, `flintglass/PrismRust-Hard-Corpus`, `flintglass/PrismTS-Hard-Corpus`, `flintglass/PrismFastAPI-Hard-Corpus`, `flintglass/PrismCpp-Hard-Corpus`, `flintglass/PrismShell-Hard-Corpus`, `flintglass/PrismDuckDB-Hard-Corpus`, `flintglass/PrismJQ-Hard-Corpus`, `flintglass/PrismC-Hard-Corpus`, `flintglass/PrismJava-Hard-Corpus`, `flintglass/PrismNumPy-Hard-Corpus`, `flintglass/PrismPyTorch-Hard-Corpus`, `flintglass/PrismSQLite-Hard-Corpus`, `flintglass/PrismAsync-Hard-Corpus`, `flintglass/PrismGit-Hard-Corpus`.
- Paper, blog, repo de código o demo adicionales: no disponibles en la información proporcionada.
