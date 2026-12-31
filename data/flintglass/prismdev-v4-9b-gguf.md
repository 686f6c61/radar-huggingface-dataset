# flintglass/PrismDev-v4-9B-GGUF

## Resumen

PrismDev-v4-9B-GGUF es la version cuantizada en formato GGUF (`Q4_K_M`, 5,29 GB) del modelo flintglass/PrismDev-v4-9B, un ajuste fino de tipo "super-especialista" derivado de Qwen/Qwen3.5-9B y distribuido bajo licencia Apache 2.0. Lo desarrolla el usuario flintglass y su proposito es cubrir de forma especializada tareas de ingenieria de plataforma, DevOps, infraestructura como codigo, compiladores de sistemas, bases de datos y CLI, con enfasis en salidas que pasan validadores y compiladores reales.

El modelo tiene 8.953.803.264 parametros (arquitectura densa de aproximadamente 9B) y se ha entrenado sobre 30 motores de verificacion reales (compiladores, linters y runtimes), con 9.990 tareas verificadas por ejecucion. La model card reporta una mejora de pass@1 macro de 29,75% a 53,67% en una evaluacion held-out de 1.200 casos, con una reduccion del 21,8% en tokens de salida.

Es relevante ahora porque demuestra un patron util: ajustar un modelo pequeno de ~9B sobre dominios muy acotados con verificacion automatica real (compilador, linter, schema) puede acercar su precision en tareas de configuracion e infraestructura a modelos frontera de decenas de veces mas tamano, y hacerlo desplegable en una GPU de consumo mediante cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B; detalles de capas no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en la informacion disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `PrismDev-v4-9B-Q4_K_M.gguf`, 5,29 GB) |

Otros datos del repositorio: tamano del repo 5,7 GB; 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 31 de diciembre de 2026; pipeline no disponible; etiquetado como `conversational` y compatible con endpoints.

## Arquitectura y entrenamiento

Es un ajuste fino mediante PEFT LoRA (adaptador publicado en `flintglass/PrismDev-v4-9B`) sobre el modelo base Qwen/Qwen3.5-9B, posteriormente fusionado y exportado a GGUF en cuantizacion Q4_K_M. El resultado es un modelo denso de ~9B parametros, conversacional y orientado a generacion de codigo y configuracion.

El entrenamiento se realizo sobre 30 corpus "Hard" del autor, uno por dominio, con 9.990 tareas verificadas por ejecucion. Los dominios se agrupan en: 15 motores de cloud, DevOps, politicas e IaC (GitHub Actions, Kubernetes YAML, Dockerfiles, Terraform HCL2, protoc Proto3/gRPC, PostgreSQL 17 con `libpg_query`, Google CEL, PromQL, NGINX `crossplane`, AWS `cfn-lint`, Compose Spec, `ansible-core`, GitLab CI, OPA Rego v1.0.1 y Helm v3.16.4); 8 compiladores de sistemas, JVM y backend asincrono (GCC C17 con `-Werror -fsanitize=undefined`, GCC C++20 con `-D_GLIBCXX_DEBUG`, OpenJDK 21 con `-Xlint:all -Werror` y `java -ea`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `-D warnings` y `forbid(unsafe_code)`, TypeScript 5.7.2 con `tsc --strict` y Node 22, Python FastAPI con `TestClient` y Pydantic v2, y `asyncio` en Python 3.10); 2 motores de ML cientifico y tensores (NumPy/SciPy vectorizado y PyTorch 2.x con forward y autograd); y 5 motores de SRE, bases de datos y CLI (ShellCheck v0.10.0 con `bash -euo pipefail` en sandbox, DuckDB 1.5.6, SQLite 3.40+ con FTS5/JSON1/CTEs/STRICT/triggers, jq 1.7.1 y operaciones de repositorio con git).

La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=1`). No se menciona en la model card el uso de RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens de entrenamiento. La innovacion tecnica destacable es la verificacion automatica mediante herramientas reales durante la construccion del dataset y la evaluacion, no una arquitectura nueva: la comparacion base frente a entrenado se realizo con el mismo modelo base y el mismo conjunto held-out.

## Capacidades

- Generacion de codigo en C (C17), C++ (C++20), Java 21, Go, Rust, TypeScript y Python, orientada a que la salida pase compiladores y linters estrictos.
- Generacion y correccion de infraestructura como codigo: Terraform HCL2, CloudFormation, Compose, tunes de Helm, playbooks de Ansible y pipelines de GitHub Actions y GitLab CI.
- Configuracion de sistemas y redes: manifiestos de Kubernetes, Dockerfiles multi-etapa y NGINX.
- Politicas y consultas: Rego (OPA v1), Google CEL, PromQL y SQL analitico sobre DuckDB y SQLite.
- Trabajo con PostgreSQL 17, incluidas consultas y politicas a nivel de fila (RLS), con verificacion mediante `libpg_query`.
- Automatizacion de shell y CLI: scripts `bash` validados con ShellCheck y `set -euo pipefail`, y procesamiento de datos con `jq`.
- Operaciones de repositorio git mediante CLI.
- Backend asincrono en Python: FastAPI con Pydantic v2 y programacion con `asyncio`.
- Computo cientifico: NumPy/SciPy vectorizado y modelos PyTorch 2.x con forward y autograd.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Revision de pipelines CI/CD: dado un flujo de GitHub Actions o GitLab CI y el error de ejecucion, el modelo reescribe el YAML para que cumpla el esquema y la DAG de dependencias; es adecuado porque fue entrenado con el esquema Draft-07 y el validador de GitLab CI y con los runners reales de GitHub Actions, donde obtiene 70% y 100% de pass@1 respectivamente.
- Generacion de manifiestos de Kubernetes y Helm: a partir de una especificacion de despliegue, el modelo produce YAML multi-documento y charts de tres entornos; encaja porque domina los manifiestos de K8s (90% pass@1) y los charts de Helm v3.16.4 (75%).
- Provision de infraestructura en cloud: convertir requisitos en HCL2 de Terraform o plantillas de CloudFormation validas para `cfn-lint`; util para equipos que quieren borradores que pasen validacion antes de revision humana, dado el 85% en CloudFormation y el 70% en Terraform.
- Migracion de APIs a gRPC: definicion de archivos Proto3 comprobados con `protoc`, un dominio donde el modelo sube de 7,5% a 77,5% de pass@1, por lo que sirve para generar contratos de servicio consistentes.
- Politicas de acceso y consultas de observabilidad: redaccion de reglas Rego con OPA v1, expresiones CEL y consultas PromQL validas contra `promql-parser`, utiles para automatizar guardrails de admision y alertas.
- Desarrollo backend asistido: generacion de endpoints FastAPI con modelos Pydantic v2 y codigo `asyncio` verificado con `TestClient` (57,5% pass@1), integrable en editores o en revision de pull requests.
- Analisis de datos local: consultas de SQL analitico sobre DuckDB y SQLite, y filtrado con jq, con la ventaja de que las consultas se validan contra motores reales en lugar de generarse a ciegas.
- Scripts de administracion de sistemas: scripts de `bash` que pasan ShellCheck y operaciones git por linea de comandos, para automatizar tareas de mantenimiento con menos revision manual.
- Generacion de codigo de sistemas con correccion de errores de compilacion: el modelo produce C17, C++20, Go o Java que pasa `-Werror` y sanitizers, aunque el rendimiento cae en Rust (20%) y TypeScript (22,5%), donde es mas adecuado como asistente que como generador autonomo.

## Benchmarks y rendimiento

Evaluacion held-out de 1.200 casos por dominio, comparando el modelo base frente a `PrismDev-v4-9B` (pass@1) y, donde la model card la reporta, una referencia frontera de un solo dominio sobre n=500:

| Dominio (motor de verificacion) | Base | PrismDev-v4-9B | Delta | Referencia frontera (n=500) |
|---|---:|---:|---:|---|
| GitHub Actions | 70,00% | 70,00% | +0,00 | - |
| Kubernetes YAML | 92,50% | 90,00% | -2,50 | - |
| Dockerfiles | 92,50% | 92,50% | +0,00 | - |
| Terraform HCL2 | 55,00% | 70,00% | +15,00 | GPT-OSS-120B (87,60%) |
| Proto3 + gRPC | 7,50% | 77,50% | +70,00 | DeepSeek-V3.2 (86,60%) |
| PostgreSQL 17 (RLS) | 60,00% | 95,00% | +35,00 | Gemma-4-31B-IT (99,80%) |
| Google CEL | 55,00% | 80,00% | +25,00 | Qwen3.8-27B (90,00%) |
| PromQL | 22,50% | 47,50% | +25,00 | Gemma-4-31B-IT (68,00%) |
| NGINX crossplane | 100,00% | 100,00% | +0,00 | Qwen3.8-27B (89,20%) |
| CloudFormation (cfn-lint) | 7,50% | 85,00% | +77,50 | DeepSeek-V3.2 (49,60%) |
| Compose Spec | 82,50% | 97,50% | +15,00 | DeepSeek-V3.2 (100,00%) |
| Ansible | 0,00% | 77,50% | +77,50 | Gemma-4-31B-IT (77,60%) |
| GitLab CI | 0,00% | 100,00% | +100,00 | DeepSeek-V3.2 (88,20%) |
| OPA Rego v1 | 0,00% | 50,00% | +50,00 | Gemma-4-31B-IT (50,60%) |
| Helm | 0,00% | 75,00% | +75,00 | Qwen3.6-35B-A3B (57,80%) |
| Go | 50,00% | 67,50% | +17,50 | GPT-OSS-120B (80,40%) |
| Rust | 7,50% | 20,00% | +12,50 | - |
| TypeScript | 7,50% | 22,50% | +15,00 | Gemma-4-31B-IT (59,20%) |
| FastAPI | 40,00% | 57,50% | +17,50 | No disponible en la informacion proporcionada |

Resumen agregado reportado en la model card:

| Metrica | Base | PrismDev-v4-9B | Variacion |
|---|---:|---:|---:|
| Pass@1 macro (30 dominios) | 29,75% | 53,67% | +23,92 puntos |
| Tokens de salida promedio | 885,4 | 692,0 | -21,8% |

Los dominios C++, Java, NumPy, PyTorch, ShellCheck, DuckDB, SQLite, jq, git y asyncio no tienen fila individual en la informacion proporcionada. La model card indica regresiones en 3 de los 30 dominios: Kubernetes, jq y PyTorch. No se reportan resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: para el archivo Q4_K_M (5,29 GB) se necesitan aproximadamente 5,5-6,5 GB de VRAM, incluyendo overhead de contexto; con una ventana de 8192 tokens el uso tipico se situa en torno a 6-7 GB.
- GPU de consumo: cabe en GPUs de 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070/4080/4090). En GPUs de 8 GB hay que vigilar la longitud de contexto; en 12 GB o mas el margen es amplio.
- GPU de datacenter: A100, H100, L40S o similares sobran para esta cuantizacion y permiten mayor contexto y batching.
- CPU: ejecutable en CPU con llama.cpp, aunque con latencias significativamente mayores; no se proporcionan cifras de throughput en la informacion disponible.
- Despliegue: `llama-server -hf flintglass/PrismDev-v4-9B-GGUF:Q4_K_M --port 8080 -c 8192`, o bien `ollama run hf.co/flintglass/PrismDev-v4-9B-GGUF:Q4_K_M`. El repositorio esta marcado como compatible con endpoints. No se documentan integraciones con vLLM o TGI para esta version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como dato indirecto, el modelo reduce un 21,8% los tokens de salida respecto al base, lo que reduce el tiempo total de generacion en tareas de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v4-9B-GGUF | ~9B densos (Q4_K_M, 5,29 GB) | No disponible (ejemplo con 8192) | 53,67% pass@1 macro en 30 dominios DevOps/IaC/sistemas | Apache 2.0 | Hugging Face, GGUF lista para llama.cpp/Ollama |
| Qwen/Qwen3.5-9B (base) | ~9B densos | No disponible | 29,75% pass@1 macro en la misma evaluacion | No disponible en la informacion proporcionada | Hugging Face |
| Gemma-4-31B-IT | ~31B | No disponible | Referencia de un solo dominio: hasta 99,80% en PostgreSQL, 77,60% en Ansible | No disponible en la informacion proporcionada | Hugging Face |
| DeepSeek-V3.2 | No disponible en la informacion proporcionada | No disponible | Referencia de un solo dominio: 100% en Compose, 88,20% en GitLab CI, 86,60% en Proto3 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La comparacion relevante es frente a su propio base: el ajuste fino triplica aproximadamente el pass@1 macro en el conjunto de dominios evaluado. Frente a referencias frontera de mayor tamano, PrismDev-v4-9B queda por debajo en general pero es competitivo en dominios concretos (Compose 97,5% frente a 100%, Ansible 77,5% frente a 77,6%, OPA 50% frente a 50,6%, NGINX 100% frente a 89,2%) con un coste de despliegue mucho menor.

## Limitaciones y advertencias

- Rendimiento bajo en Rust (20% pass@1) y TypeScript (22,5%), muy por debajo de referencias de mayor tamano; no debe usarse como generador autonomo sin revision en esos lenguajes.
- Regresiones documentadas frente al modelo base en Kubernetes YAML (-2,50 puntos), jq y PyTorch.
- Los pass@1 absolutos en dominios como PromQL (47,5%), OPA Rego (50%) o Rust (20%) implican que una fraccion sustancial de las salidas no pasa la verificacion; es obligatorio validar la salida en los motores reales antes de usarla en produccion.
- Riesgo de alucinacion en APIs, nombres de campos y versiones de herramientas, aunque los datos de verificacion por compilador mitigan el problema en los dominios cubiertos.
- Modelo entrenado unicamente para ingles: la salida en otros idiomas no esta garantizada ni evaluada.
- La longitud de contexto maxima no se documenta en la informacion proporcionada; el ejemplo de despliegue usa 8192 tokens y no debe asumirse un contexto mayor sin comprobarlo.
- El ajuste fino cubre 30 dominios muy concretos; fuera de ellos (por ejemplo, vision, audio, razonamiento general o matematicas sin relacion con ingenieria) el comportamiento heredado del base no esta evaluado.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y conservacion del aviso de licencia, pero el modelo base Qwen/Qwen3.5-9B tiene condiciones propias que conviene verificar y cumplir tambien.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta y la model card esta truncada en la fuente disponible, por lo que faltan resultados de varios dominios (C++, Java, NumPy, PyTorch, ShellCheck, DuckDB, SQLite, jq, git y asyncio).
- La evaluacion la publica el propio autor; no se han encontrado validaciones independientes.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismDev-v4-9B-GGUF
- Adaptador PEFT LoRA del modelo original: https://huggingface.co/flintglass/PrismDev-v4-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (30 repositorios), por ejemplo:
  - https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- No se han encontrado papers, blogs ni demos publicas adicionales en la informacion disponible.
