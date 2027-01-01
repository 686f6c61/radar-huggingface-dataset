# flintglass/Gemma-4-26B-A4B-PrismDev-v4-GGUF

## Resumen

Gemma-4-26B-A4B-PrismDev-v4-GGUF es una cuantización Q4_K_M en formato GGUF del modelo fine-tuneado Gemma-4-26B-A4B-PrismDev-v4, desarrollado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 26.000 millones de parámetros totales y aproximadamente 3.800 millones de parámetros activos, especializado mediante fine-tuning con PEFT LoRA en tareas de ingeniería de software, DevOps, infraestructura como código (IaC), compiladores de sistemas y análisis de datos.

El modelo resuelve el problema de la generación de código y configuraciones técnicamente verificables en dominios específicos: sus datos de entrenamiento provienen de 30 motores de validación en vivo (compiladores reales, linters, intérpretes y herramientas de verificación), con 16.500 tareas verificadas por ejecución. El resultado declarado por el autor es un incremento de 33,08 puntos porcentuales en el pass@1 macro sobre 30 dominios respecto al modelo base, junto con una reducción del 39,1% en el número de tokens de salida.

Este paquete GGUF está pensado para ejecución local con llama.cpp y Ollama, con un archivo Q4_K_M de 15,64 GB que permite desplegar el modelo en GPUs de consumo con suficiente VRAM. Su relevancia radica en que ofrece un especialista de dominio verificable en un único archivo autónomo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer; modelo base google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 (~25,2 mil millones segun metadatos del Hub; 26B-A4B segun nombrado del autor) |
| Parametros activos | ~3,8 mil millones (segun la model card: "26B-A4B MoE (3.8B Active)") |
| Longitud de contexto | No especificada en la model card; los ejemplos de ejecución usan `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo; 15,64 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MoE de Gemma 4 (variante 26B-A4B), con aproximadamente 25,2 mil millones de parámetros totales y unos 3,8 mil millones activos por token. Sobre el modelo base instructivo google/gemma-4-26b-a4b-it se aplicó un fine-tuning con adaptadores PEFT LoRA, posteriormente fusionados para producir el paquete GGUF autónomo Q4_K_M.

El entrenamiento se realizó con 16.500 tareas verificadas por ejecución ("execution-verified training tasks") distribuidas en 30 dominios, cada uno evaluado contra un motor real de compilación, validación o ejecución. Los conjuntos de datos son propios del autor (corpus `flintglass/Prism*‑Hard‑Corpus`) y cubren 15 motores de cloud, DevOps, políticas e IaC (GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, AWS CloudFormation, Compose, Ansible, GitLab CI, OPA Rego, Helm), 8 compiladores de sistemas y backend (C17, C++20, Java 21, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2, FastAPI, asyncio), 2 motores de ML científico (NumPy/SciPy, PyTorch 2.x) y 5 motores de SRE, bases de datos y CLI (shellcheck/bash, DuckDB 1.5.6, SQLite 3.40+, jq 1.7.1, git).

La selección del checkpoint se realizó únicamente sobre validación (`best_epoch=1`), y el autor reporta regresiones en 2 de los 30 dominios (docker y numpy) respecto al modelo base. No se detalla en la información disponible la composición exacta de tokens ni si hubo etapas adicionales de RLHF o DPO más allá del ajuste instructivo heredado del modelo base.

## Capacidades

- Generación de código en C17, C++20, Java 21, Go, Rust, TypeScript, shell/bash y Python (FastAPI, asyncio).
- Generación de configuraciones de infraestructura y DevOps verificables: GitHub Actions, Kubernetes YAML multi-documento, Dockerfiles multi-etapa, Terraform HCL2, CloudFormation, Ansible, Helm, Compose, GitLab CI, NGINX, OPA Rego, CEL y PromQL.
- Generación de esquemas y consultas de bases de datos: PostgreSQL 17 (incluida RLS), SQLite (FTS5, JSON1, CTEs, STRICT), DuckDB analítico y filtros jq.
- Operaciones de repositorio con el CLI de git.
- Verificación orientada a compiladores: el modelo ha sido entrenado con señales de errores y warnings reales (`-Werror`, `tsc --strict`, `go vet`, `rustc -D warnings`, `shellcheck`, `cfn-lint`).
- Programación científica con NumPy/SciPy y verificación de grafos de PyTorch 2.x (forward y autograd).
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad multimodal (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Generación de pipelines de CI/CD en GitHub Actions o GitLab CI: el modelo puede producir definiciones de flujo con pasos, dependencias y condiciones que pasan validación de esquema o lint real, lo que resulta adecuado en repositorios que exigen conformidad estricta con los esquemas de ambas plataformas.
- Revisión y escritura de manifiestos de Kubernetes y Helm charts: dado el entrenamiento con validación sobre Kubernetes multi-documento y Helm v3.16.4, puede generar despliegues multi-entorno y detectar problemas de configuración antes de aplicar en el cluster.
- Generación de plantillas de Terraform y CloudFormation para AWS/GCP/Azure: la validación con HCL2 y cfn-lint reduce la probabilidad de errores sintácticos y de propiedades no permitidas en el proveedor, útil para plataformas de autoservicio de infraestructura.
- Implementación de código en C/C++/Rust/Go para sistemas críticos: el entrenamiento con GCC `-Werror` y sanitizers, `rustc -D warnings` con `forbid(unsafe_code)` y `go vet` + `go test -race` lo hace apto para generar componentes de bajo nivel con requisitos de calidad estrictos.
- Generación de paneles y consultas SQL para analítica con DuckDB y PostgreSQL: puede escribir consultas con CTEs, funciones de ventana y, en PostgreSQL, políticas de seguridad a nivel de fila (RLS).
- Automatización de scripts de administración de sistemas con bash, jq y git: útil para construir utilidades de operación cuyo resultado se valida con `shellcheck` y ejecución en sandbox.
- Asistencia a backend en Python (FastAPI y asyncio): generación de endpoints con modelos Pydantic v2 y tareas concurrentes, validables con `TestClient`.
- Generación de código y verificaciones de ML científico con NumPy y PyTorch: útil para prototipos de pipelines numéricos o de entrenamiento con pruebas de autograd.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre 1.200 tareas retenidas (held-out) con 30 dominios, comparando el modelo base con la versión fine-tuneada (pass@1 por dominio, selección estricta en validación):

| Dominio / motor de verificación | Base Pass@1 | PrismDev-v4 Pass@1 | Delta | Referencia de frontera (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 40,00% | 82,50% | +42,50 pts | - |
| PrismK8s (Kubernetes YAML multi-doc) | 27,50% | 100,00% | +72,50 pts | - |
| PrismDocker (Dockerfiles multi-etapa) | 100,00% | 95,00% | -5,00 pts | - |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 47,50% | 67,50% | +20,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 47,50% | 90,00% | +42,50 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00% | 100,00% | +0,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL política, 12 casos) | 37,50% | 90,00% | +52,50 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser + TSDB) | 12,50% | 77,50% | +65,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 7,50% | 100,00% | +92,50 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint CloudFormation) | 5,00% | 100,00% | +95,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec 2020-12) | 60,00% | 90,00% | +30,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 45,00% | 97,50% | +52,50 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 60,00% | 100,00% | +40,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (OPA v1.0.1 Rego v1, 12 casos) | 17,50% | 67,50% | +50,00 pts | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4, 3 entornos) | 15,00% | 90,00% | +75,00 pts | Qwen3.6-35B-A3B (57,80%) |
| PrismGo (go vet + go test -race) | 52,50% | 90,00% | +37,50 pts | GPT-OSS-120B (80,40%) |
| PrismRust (rustc -D warnings + forbid(unsafe)) | 35,00% | 55,00% | +20,00 pts | - |
| PrismTS (tsc --strict + Node 22) | no disponible | no disponible | no disponible | no disponible |

Totales agregados publicados por el autor:

| Metrica | Base | PrismDev-v4 | Delta |
|---|---:|---:|---:|
| Macro Pass@1 (30 dominios) | 40,67% | 73,75% | +33,08 pts |
| Media de tokens de salida | 1206,5 | 734,9 | -39,1% |

La model card no incluye resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M (15,64 GB de pesos), se necesitan aproximadamente 16-18 GB de VRAM para cargar el modelo completo más overhead de contexto; con el contexto indicado en los ejemplos (8.192 tokens), el consumo de memoria KV suma varios GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo con contexto moderado; A6000 (48 GB), H100 (80 GB) o A100 (80/40 GB) dejan más margen para contextos largos o cuantizaciones con menos pérdida (por ejemplo, Q5_K_M o Q6_K no publicadas en este repo).
- GPUs de consumo: cabe en RTX 4090/3090 con Q4_K_M a contextos de 4K-8K; en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) la carga es ajustada y puede requerir offload parcial a CPU en llama.cpp. GPUs de 12 GB o menos no son adecuadas para este archivo.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDev-v4-GGUF:Q4_K_M`) según los comandos de la model card. vLLM y TGI no están documentados para este repo GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pass@1 en dominios verificados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDev-v4 (este) | 26B totales / 3,8B activos | No especificado (ejemplo con `-c 8192`) | Macro 73,75% en 30 dominios Prism; hasta 100% en K8s, NGINX, CFN, GitLab CI, Postgres | Apache 2.0 | HF (GGUF Q4_K_M + adaptador LoRA) |
| google/gemma-4-26b-a4b-it (modelo base) | 26B / ~3,8B activos | No disponible | Macro 40,67% en los mismos 30 dominios Prism | Gemma Terms / Apache 2.0 (segun model card del derivado) | HF oficial |
| GPT-OSS-120B (referencia del autor) | ~120B | No disponible | Terraform 87,60%; Go 80,40% | Segun su publicacion (no disponible) | No disponible |
| DeepSeek-V3.2 (referencia del autor) | No disponible | No disponible | Proto 86,60%; Compose 100,00%; GitLab CI 88,20%; CFN 49,60% | No disponible | No disponible |
| Qwen3.8-27B (referencia del autor) | 27B | No disponible | CEL 90,00%; NGINX 89,20% | No disponible | No disponible |
| Gemma-4-31B-IT (referencia del autor) | 31B | No disponible | Postgres 99,80%; PromQL 68,00%; Ansible 77,60%; OPA 50,60% | No disponible | No disponible |

Las comparativas de frontera provienen de las referencias citadas en la model card, con `n=500` por dominio y sin especificar prompts ni configuración de muestreo.

## Limitaciones y advertencias

- Especialización estrecha: su rendimiento superior se ha medido únicamente en los 30 dominios Prism; fuera de esos dominios puede degradarse respecto al modelo base y no hay benchmarks generales (MMLU, matemáticas, conversación) publicados.
- Regresiones documentadas: en 2 de 30 dominios el modelo fine-tuneado obtiene peor pass@1 que el base (Docker: -5 pts; NumPy no se detalla en la información disponible).
- Solo inglés: la model card indica `en` como único idioma; no hay evidencia de calidad multilingüe.
- Riesgo de alucinación: los resultados medidos por compilador mitigan errores sintácticos, pero no garantizan corrección semántica ni seguridad de las configuraciones generadas; las salidas requieren revisión humana antes de aplicar en producción.
- Cuantización Q4_K_M: reduce la huella de memoria a costa de una posible pérdida de precisión frente a BF16/FP8; no se publican mediciones de degradación por cuantización en la información disponible.
- Licencia heredada: aunque el repositorio declara Apache 2.0, el modelo base es Gemma; conviene verificar los términos aplicables del modelo original antes de uso comercial en producción.
- Uso de contexto: la longitud máxima no está documentada; los ejemplos usan `-c 8192`. No se recomienda asumir ventanas superiores sin prueba empírica.
- Repositorio reciente: la ficha del Hub tiene 0 descargas y 0 likes en el momento de la consulta y fue creada el 2026-12-31; no hay validación independiente de los resultados publicados por el autor.
- No se especifica en la model card el uso de tool calling ni de modos de razonamiento extendido.

## Enlaces

- [Hugging Face: flintglass/Gemma-4-26B-A4B-PrismDev-v4-GGUF](https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v4-GGUF)
- [Adaptador LoRA: flintglass/Gemma-4-26B-A4B-PrismDev-v4](https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v4)
- [Modelo base: google/gemma-4-26b-a4b-it](https://huggingface.co/google/gemma-4-26b-a4b-it)
- Conjuntos de datos Prism: [PrismGHA-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus), [PrismK8s-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus), [PrismDocker-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus), [PrismTerraform-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus), [PrismProto-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus), [PrismPostgres-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus), [PrismCEL-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus), [PrismPromQL-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus), [PrismNginx-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus), [PrismCFN-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus), [PrismCompose-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus), [PrismAnsible-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus), [PrismGitLabCI-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus), [PrismOPA-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus), [PrismHelm-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus), [PrismGo-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus), [PrismRust-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus), [PrismTS-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus), [PrismFastAPI-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus), [PrismCpp-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus), [PrismShell-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus), [PrismDuckDB-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus), [PrismJQ-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus), [PrismC-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus), [PrismJava-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus), [PrismNumPy-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus), [PrismPyTorch-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus), [PrismSQLite-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus), [PrismAsync-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus), [PrismGit-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus)
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
