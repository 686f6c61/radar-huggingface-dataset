# flintglass/PrismDev-v3-9B

## Resumen

PrismDev-v3-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass que se aplica sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es especializar un modelo de propósito general de 9.000 millones de parámetros en tareas de ingeniería de software para DevOps, infraestructura como código, compiladores de sistemas, shell y datos analíticos. La ficha del autor lo describe como un "23-Engine Full-Stack Cloud, IaC, Systems Compiler, Shell & Data Super-Specialist", es decir, un modelo afinado para generar y corregir artefactos que se validan con herramientas reales (Kubernetes, Terraform, Docker, protoc, PostgreSQL, Go, Rust, TypeScript, C++, FastAPI, Bash/ShellCheck, DuckDB y jq, entre otros).

La relevancia del modelo está en su enfoque de verificación: el autor declara que el entrenamiento se realizó sobre 34.500 tareas de ejecución verificadas por compiladores o validadores reales, y presenta resultados de evaluación sobre 1.150 tareas reservadas, con mejoras de 33,74 % a 68,61 % de Pass@1 en la media macro de los 23 dominios. Es un modelo de tamaño medio (9B), por lo que cabe en GPUs de consumo en cuantización de 4 bits, y se distribuye bajo licencia Apache-2.0.

El repo contiene 0,5 GB de pesos en safetensors, coherente con un adaptador LoRA y no con un modelo completo. El autor indica que existe una versión lista para ejecutar con llama.cpp, Ollama y LM Studio bajo el nombre flintglass/PrismDev-v3-9B-GGUF en cuantización Q4_K_M de 5,29 GB. La información de la ficha no incluye la longitud de contexto del modelo base ni los parámetros totales exactos de Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; arquitectura exacta del modelo base no disponible |
| Parametros totales | No disponible (repo de 0,5 GB compatible con adaptador LoRA); modelo base de 9B |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No indicados en esta ficha; version GGUF Q4_K_M (5,29 GB) disponible en flintglass/PrismDev-v3-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); GGUF disponible en el repo separado PrismDev-v3-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-9B mediante la librería PEFT. No se publican en la información disponible detalles de rango LoRA, módulos objetivo, número de épocas completas ni hiperparámetros de entrenamiento más allá de la selección de checkpoint indicada por el autor: selección estricta sobre validación con best_epoch=1 y sin regresiones en ninguno de los 23 motores.

El entrenamiento se realizó sobre 34.500 tareas ejecutivamente verificadas, procedentes de 23 corpus sintéticos del propio autor (prismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus, PrismFastAPI-Hard-Corpus, PrismCpp-Hard-Corpus, PrismShell-Hard-Corpus, PrismDuckDB-Hard-Corpus y PrismJQ-Hard-Corpus). Los corpus se describen como de licencia Apache-2.0 y generados de forma sintética, con verificación por compilador o validador real: por ejemplo, GCC C++20 con -Werror y sanitizadores, Go 1.23.4 con go vet y go test -race, Rust 1.84.0 con -D warnings y forbid(unsafe_code), TypeScript 5.7.2 con tsc --strict, protoc, libpg_query, crossplane, cfn-lint, OPA v1.0.1, Helm v3.16.4, shellcheck v0.10.0, DuckDB 1.5.6 y jq-1.7.1. No se documentan fases de RLHF, DPO u otras técnicas de alineación en la información proporcionada. El autor también declara una reducción media de tokens de salida del 23,8 % (de 867,8 a 660,9 tokens), observada en la misma evaluación.

## Capacidades

- Generación de configuración de infraestructura y CI/CD: GitHub Actions, GitLab CI, Kubernetes YAML multi-documento, Helm, Dockerfiles multi-etapa, Compose, Ansible y CloudFormation.
- Generación de infraestructura como código en Terraform HCL2 para AWS, GCP y Azure.
- Generación de definiciones Proto3 y gRPC compatibles con protoc.
- Generación de SQL para PostgreSQL 17 (incluido RLS) y SQL analítico para DuckDB 1.5.6.
- Lenguajes de política y consulta: Rego de OPA v1.0.1, Google CEL y PromQL con el parser de Rust y TSDB.
- Configuración de NGINX validada con crossplane.
- Escritura de código en Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2, C++20 y Python con FastAPI y Pydantic v2, orientada a pasar compiladores y linters estrictos.
- Scripts de shell validados con shellcheck v0.10.0 y ejecución en bash con -euo pipefail.
- Transformaciones JSON con jq-1.7.1.
- El modelo base Qwen3.5-9B aporta capacidades generales de generación de texto, razonamiento y multilingüismo, pero el adaptador está orientado al inglés (idioma declarado: en).
- No se declara en la información disponible soporte explícito de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Revisión y generación de pipelines de CI/CD: el modelo puede producir y corregir workflows de GitHub Actions y GitLab CI con sintaxis validada por las herramientas de referencia del autor; en la evaluación, GitLab CI alcanza un 100 % de Pass@1 y GitHub Actions un 80 %.
- Generación de manifiestos de Kubernetes y charts de Helm: se usaría para escribir YAML multi-documento y charts con valores para varios entornos, validados con crossplane y Helm v3.16.4, donde el modelo obtiene 100 % en K8s y 84 % en Helm en la evaluación.
- Infraestructura como código en Terraform: para generar módulos HCL2 para AWS, GCP o Azure y corregir errores de sintaxis o de proveedor, con un 80 % de Pass@1 en la evaluación del dominio.
- Pipeline de análisis de datos y consultas: generación de SQL analítico para DuckDB y scripts jq para transformación de JSON; los resultados del autor son más discretos en estos dominios (26 % en DuckDB y 8 % en jq), por lo que conviene usarlo como asistente y no como generador autónomo.
- Migración y modernización de infraestructura: combinación de CloudFormation y Ansible con Compose y Kubernetes para proyectos que cambian de un proveedor a otro, donde los saltos del adaptador son mayores (CloudFormation pasa de 10 % a 98 % y Ansible de 0 % a 96 %).
- Generación de código de backend con requisitos de compilación estricta: TypeScript con tsc --strict, Go con go vet y race detector, Rust con forbid(unsafe_code) o C++20 con -Werror y sanitizadores, útil en pipelines de integración continua que necesitan que el código generado pase las pruebas del proyecto.
- Auditoría y reparación de scripts de shell y configuración de servidores: revisión de scripts bash que deban pasar shellcheck y ejecutarse con -euo pipefail, y de configuración de NGINX validada con crossplane.
- Asistencia a equipos de SRE para políticas y observabilidad: redacción de reglas Rego para OPA, políticas CEL y consultas PromQL para paneles y alertas.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre 1.150 tareas reservadas (n=1.150) comparando el modelo base Qwen/Qwen3.5-9B con el adaptador entrenado. La media macro de 23 dominios pasa de 33,74 % a 68,61 % (+34,87 puntos), con una reducción media de tokens de salida del 23,8 % (de 867,8 a 660,9). El autor indica que hubo cero regresiones en los 23 motores.

| Dominio / motor de verificacion | Base Pass@1 | PrismDev-v3-9B Pass@1 | Delta |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 66,00 % | 80,00 % | +14,00 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 88,00 % | 100,00 % | +12,00 pts |
| PrismDocker (Dockerfiles multi-etapa) | 96,00 % | 96,00 % | +0,00 pts |
| PrismTerraform (HCL2) | 66,00 % | 80,00 % | +14,00 pts |
| PrismProto (protoc Proto3 + gRPC) | 8,00 % | 68,00 % | +60,00 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 52,00 % | 94,00 % | +42,00 pts |
| PrismCEL (Google CEL) | 52,00 % | 90,00 % | +38,00 pts |
| PrismPromQL (promql-parser + TSDB) | 22,00 % | 74,00 % | +52,00 pts |
| PrismNginx (crossplane AST) | 100,00 % | 100,00 % | +0,00 pts |
| PrismCFN (cfn-lint CloudFormation) | 10,00 % | 98,00 % | +88,00 pts |
| PrismCompose (Compose Spec) | 84,00 % | 84,00 % | +0,00 pts |
| PrismAnsible (ansible-core) | 0,00 % | 96,00 % | +96,00 pts |
| PrismGitLabCI (Draft-07 Schema + DAG) | 0,00 % | 100,00 % | +100,00 pts |
| PrismOPA (OPA v1.0.1 Rego v1) | 0,00 % | 68,00 % | +68,00 pts |
| PrismHelm (Helm v3.16.4) | 0,00 % | 84,00 % | +84,00 pts |
| PrismGo (go vet + go test -race) | 38,00 % | 66,00 % | +28,00 pts |
| PrismRust (rustc -D warnings) | 4,00 % | 18,00 % | +14,00 pts |
| PrismTS (tsc --strict + Node 22) | 8,00 % | 30,00 % | +22,00 pts |
| PrismFastAPI (TestClient + Pydantic v2) | 40,00 % | 52,00 % | +12,00 pts |
| PrismCpp (GCC C++20 -fsanitize=undefined) | 0,00 % | 32,00 % | +32,00 pts |
| PrismShell (ShellCheck + bash -euo pipefail) | 12,00 % | 34,00 % | +22,00 pts |
| PrismDuckDB (DuckDB 1.5.6) | 22,00 % | 26,00 % | +4,00 pts |
| PrismJQ (jq-1.7.1) | 8,00 % | 8,00 % | +0,00 pts |
| Media macro 23 dominios | 33,74 % | 68,61 % | +34,87 pts |

El autor también publica referencias de modelos frontera de dominio único (n=500) para algunos dominios, sin especificar los modelos completos:

| Dominio | Referencia frontera citada | Pass@1 |
|---|---|---:|
| Terraform | GPT-OSS-120B | 87,60 % |
| Proto | DeepSeek-V3.2 | 86,60 % |
| Postgres | Gemma-4-31B-IT | 99,80 % |
| CEL | Qwen3.8-27B | 90,00 % |
| PromQL | Gemma-4-31B-IT | 68,00 % |
| Nginx | Qwen3.8-27B | 89,20 % |
| CloudFormation | DeepSeek-V3.2 | 49,60 % |
| Compose | DeepSeek-V3.2 | 100,00 % |
| Ansible | Gemma-4-31B-IT | 77,60 % |
| GitLab CI | DeepSeek-V3.2 | 88,20 % |
| OPA | Gemma-4-31B-IT | 50,60 % |
| Helm | Qwen3.6-35B-A3B | 57,80 % |
| Go | GPT-OSS-120B | 80,40 % |
| TypeScript | Gemma-4-31B-IT | 59,20 % |
| FastAPI | Qwen3.8-27B | 61,40 % |
| C++ | Gemma-4-31B-IT | 61,40 % |
| Shell | Qwen3.6-35B-A3B | 35,20 % |
| DuckDB | Gemma-4-31B-IT | 37,40 % |
| jq | Qwen3.8-27B | 13,20 % |

No se han publicado resultados de benchmarks generalistas tipo MMLU, HumanEval o GSM8K en la información disponible; los datos anteriores son evaluaciones propias del autor sobre corpus sintéticos verificados.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco y debe cargarse junto con el modelo base Qwen/Qwen3.5-9B; no se puede ejecutar de forma aislada.
- El tamaño de VRAM para inferencia depende del modelo base de 9B: se estima que en FP16 requiere alrededor de 18-20 GB de VRAM (cálculo aproximado a partir del tamaño del modelo, no dato publicado); en cuantización GGUF Q4_K_M la versión distribuida en PrismDev-v3-9B-GGUF ocupa 5,29 GB en disco, lo que permite ejecutarla en GPUs de consumo con 8 GB de VRAM o más.
- GPUs recomendadas: no hay recomendaciones explícitas en la información disponible. Por tamaño, un modelo de 9B en FP16 encaja en A100 40/80 GB, H100 80 GB o RTX 4090 (24 GB); en Q4_K_M encaja en una RTX 4060 Ti de 16 GB o incluso 8 GB, con margen para contexto.
- El autor menciona ejecución con llama.cpp, Ollama y LM Studio usando los pesos GGUF del repo PrismDev-v3-9B-GGUF.
- Para el adaptador PEFT (safetensors) se requiere cargar el modelo base con Transformers y PEFT; no se documentan integraciones con vLLM o TGI en la información disponible, aunque deberían ser posibles fusionando el LoRA con el base.
- Latencia y throughput: no disponibles. El único dato relacionado es la reducción media de tokens de salida en generación del 23,8 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v3-9B (adaptador sobre Qwen3.5-9B) | Repo 0,5 GB (LoRA); base 9B | No disponible | 68,61 % media macro en 23 dominios (evalautor) | Apache-2.0 | HF: flintglass/PrismDev-v3-9B y -GGUF |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | 33,74 % media macro en 23 dominios (eval autor) | No indicada en la ficha | HF |
| GPT-OSS-120B (referencia del autor) | 120B | No disponible | 87,60 % Terraform, 80,40 % Go | No indicada | Citado en la model card |
| DeepSeek-V3.2 (referencia del autor) | No disponible | No disponible | 100,00 % Compose, 88,20 % GitLab CI, 86,60 % Proto | No indicada | Citado en la model card |
| Gemma-4-31B-IT (referencia del autor) | 31B | No disponible | 99,80 % Postgres, 77,60 % Ansible | No indicada | Citado en la model card |

Las referencias frontera se han obtenido de la propia model card y corresponden a evaluaciones de dominio único (n=500); no son comparaciones completas de los 23 dominios. No se dispone de datos de otros modelos afines al adaptador (por ejemplo, otros LoRA para DevOps con el mismo base).

## Limitaciones y advertencias

- Es un adaptador LoRA (0,5 GB) que necesita cargar Qwen/Qwen3.5-9B; no funciona como modelo autónomo.
- Idioma declarado únicamente inglés: no hay garantía de rendimiento en español u otros idiomas.
- No se publica longitud de contexto ni parámetros del modelo base en la información disponible.
- Los resultados de benchmark proceden exclusivamente de evaluaciones propias del autor sobre corpus sintéticos propios; no hay validación externa independiente. La naturaleza sintética del entrenamiento puede reducir el rendimiento en código o configuraciones reales poco representadas.
- Dominios con menor rendimiento absoluto y escaso margen sobre el base: jq (8 %, sin mejora), DuckDB (26 %, +4 pt), Rust (18 %), TypeScript (30 %), C++ (32 %) y shell (34 %). En estos casos conviene tratar la salida como borrador a validar.
- Riesgo de alucinación en sintaxis de configuración y APIs: aunque el entrenamiento esté verificado por compiladores, no se han publicado análisis de conmutación o de tasas de error fuera del dominio entrenado.
- Licencia Apache-2.0 declarada, pero el autor indica que el modelo base es Apache-2.0; deben verificarse las condiciones reales del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- El autor declara entrenamiento 100 % con corpus sintéticos Apache-2.0 y "zero GPL/proprietary code"; esa afirmación no es verificable con la información disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y se creó el mismo día (2026-12-28), por lo que la comunidad no ha validado los resultados de forma independiente.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-9B
- Pesos GGUF compatibles con llama.cpp, Ollama y LM Studio: https://huggingface.co/flintglass/PrismDev-v3-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets de entrenamiento citados: https://huggingface.co/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/flintglass/PrismGHA-Hard-Corpus
- Papers, blogs y demos: no disponibles en la información proporcionada.
