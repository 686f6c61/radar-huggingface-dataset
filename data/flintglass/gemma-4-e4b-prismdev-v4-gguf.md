# flintglass/Gemma-4-E4B-PrismDev-v4-GGUF

## Resumen
`flintglass/Gemma-4-E4B-PrismDev-v4-GGUF` es un conjunto de pesos GGUF cuantizados del fine-tune `flintglass/Gemma-4-E4B-PrismDev-v4`, derivado de `google/gemma-4-e4b-it`. El autor, flintglass, lo presenta como un modelo especializado en "full-stack" DevOps, infraestructura como código, compiladores de sistemas, bases de datos, CLI y ML científico, entrenado sobre 16.500 tareas verificadas por ejecución frente a 30 entornos reales (GitHub Actions, Kubernetes, Terraform, PostgreSQL, Go, Rust, TypeScript, DuckDB, SQLite, jq, git, PyTorch, NumPy, entre otros). Resuelve un problema muy concreto: la baja tasa de acierto de los modelos generalistas de talla pequeña en lenguajes declarativos y manifiestos de infraestructura que requieren sintaxis exacta y validación por esquema.

El repositorio incluye una única entrega Q4_K_M de 4,94 GB (el repositorio completo ocupa 5,3 GB) con ficha de 7.463.013.674 parámetros según los metadatos del Hub, y se ejecuta con llama.cpp u Ollama. Es relevante ahora porque demuestra que un ajuste LoRA compacto sobre un modelo "edge" puede superar en tareas de verificación por compilador o validador a modelos frontera mucho mayores en dominios concretos, con un 60 % de Pass@1 macro en 30 dominios frente al 28,92 % de la base y una reducción del 31,7 % en tokens de salida.

La información disponible es escasa (contenido parcial de la model card, sin pipeline declarado ni resultados completos de la tabla de benchmarks), y las cifras de evaluación son las publicadas por el propio autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (modelo base `google/gemma-4-e4b-it`); diseño interno detallado no disponible |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el autor describe la variante E4B como "5.1B Active Edge", sin aclarar si es MoE ni el número de expertos |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información de la model card (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada: `Gemma-4-E4B-PrismDev-v4-Q4_K_M.gguf`, 4,94 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante LoRA PEFT (el adaptador está publicado aparte en `flintglass/Gemma-4-E4B-PrismDev-v4`) y después se fusiona y cuantiza a GGUF Q4_K_M. El entrenamiento se apoya en 30 corpus de dificultad alta del autor (`PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, `PrismProto-Hard-Corpus`, `PrismPostgres-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus`, `PrismDuckDB-Hard-Corpus`, `PrismSQLite-Hard-Corpus`, entre otros), con 16.500 tareas cuya corrección se valida ejecutando compiladores, linters o motores reales: GCC C17/C++20 con `-Werror` y sanitizers, OpenJDK 21 con `-Xlint:all -Werror`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `-D warnings` y `forbid(unsafe_code)`, TypeScript 5.7.2 con `--strict`, `shellcheck 0.10.0`, `libpg_query` de PostgreSQL 17, `protoc`, `cfn-lint`, `promql-parser`, `ansible-core`, OPA v1.0.1, Helm v3.16.4, DuckDB 1.5.6, SQLite 3.40+, `jq 1.7.1`, git CLI, NumPy/SciPy y PyTorch 2.x con autograd.

La innovación destacable no es arquitectónica sino de metodología de datos: recompensa verificable por ejecución sobre el motor correspondiente a cada dominio, selección de checkpoint únicamente por validación (`best_epoch=1`) y control explícito de regresiones (se reporta 1 de 30 dominios con caída, PostgreSQL). No hay información sobre volumen total de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades
- Generación de código y configuración para DevOps e IaC: GitHub Actions, Kubernetes YAML multi-documento, Dockerfiles multi-stage, Terraform HCL2, Compose, Ansible, GitLab CI, Helm y CloudFormation.
- Generación de políticas y consultas: Rego v1 (OPA), CEL, PromQL, SQL analítico en DuckDB, SQLite con FTS5/JSON1/CTEs, expresiones `jq` y scripts de shell.
- Código de sistemas y backend: C17, C++20, Java 21, Go, Rust, TypeScript, Python con FastAPI/Pydantic v2 y `asyncio`.
- ML científico: cálculo vectorizado con NumPy/SciPy y código de PyTorch validado en forward y autograd.
- Definiciones de API: Proto3 y gRPC validados con `protoc`.
- Conversación multi-turno (etiqueta `conversational` declarada en el Hub); compatibilidad con endpoints.
- Capacidad de tool calling / function calling y modo agente: no disponible en la información proporcionada.
- Capacidad multimodal (visión, audio) o modo de razonamiento extendido: no disponible en la información proporcionada.
- Multilingüismo: limitado al inglés declarado.

## Casos de uso
- Revisión y autogeneración de pipelines de CI/CD: el modelo produce YAML de GitHub Actions o GitLab CI con sintaxis y DAG validados por esquema; el autor reporta 80 % y 100 % de Pass@1 respectivamente, adecuado para un bot que abre pull requests con correcciones de workflow.
- Generación de infraestructura como código en Terraform, Helm, Ansible y CloudFormation: útil en plantillas parametrizadas por entorno (por ejemplo, charts de Helm para tres entornos K8s), aprovechando validadores reales en el bucle de entrenamiento.
- Gestión de clústeres Kubernetes y contenedores: generación de manifiestos multi-documento y Dockerfiles multi-stage, caso donde el modelo alcanza el 100 % y el 95 % en la evaluación del autor.
- Definiciones de API y contratos gRPC: escritura de ficheros Proto3 con paquetes, opciones y servicios, con un salto reportado de 7,5 % a 82,5 % frente a la base.
- Asistencia a SRE y observabilidad: redacción de reglas Rego, expresiones CEL, consultas PromQL y scripts de shell o `jq` para automatización operativa, revisadas por linters y parsers reales.
- Consultas y migraciones de datos: generación de SQL analítico en DuckDB, esquemas y triggers en SQLite y migraciones sobre PostgreSQL 17 con RLS.
- Generación de código backend y de sistemas en Go, Rust, TypeScript, Java, C/C++ y Python asíncrono, pensada para insertarse en pipelines de compilación estricta (`-Werror`, `--strict`, `-D warnings`).
- Notebooks de análisis numérico y prototipos de PyTorch: el modelo escribe código con verificación de formas y autograd.
- Operaciones de repositorio con git y automatización CLI: scripts de bash y `jq` destinados a tareas de liberación o mantenimiento.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 1.200 tareas retenidas, comparando el modelo base con el ajustado y con referencias de frontera de un solo dominio (n=500). No hay verificación independiente.

| Metrica agregada | Base | PrismDev-v4 | Delta |
|---|---:|---:|---:|
| Macro Pass@1 en 30 dominios | 28,92 % | 60,00 % | +31,08 puntos |
| Tokens de salida medios | 1093,0 | 746,8 | -31,7 % |

| Dominio (motor de verificación) | Base | PrismDev-v4 | Delta | Referencia de frontera |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 60,00 % | 80,00 % | +20,00 | - |
| PrismK8s (Kubernetes YAML) | 82,50 % | 100,00 % | +17,50 | - |
| PrismDocker (Dockerfiles) | 90,00 % | 95,00 % | +5,00 | - |
| PrismTerraform (HCL2) | 35,00 % | 55,00 % | +20,00 | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc + gRPC) | 7,50 % | 82,50 % | +75,00 | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17) | 100,00 % | 92,50 % | -7,50 | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (CEL) | 37,50 % | 82,50 % | +45,00 | Qwen3.8-27B (90,00 %) |
| PrismPromQL | 22,50 % | 65,00 % | +42,50 | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 67,50 % | 100,00 % | +32,50 | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 0,00 % | 100,00 % | +100,00 | DeepSeek-V3.2 (49,60 %) |
| PrismCompose | 82,50 % | 95,00 % | +12,50 | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 20,00 % | 100,00 % | +80,00 | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI | 42,50 % | 100,00 % | +57,50 | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (Rego v1) | 0,00 % | 65,00 % | +65,00 | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (v3.16.4) | 2,50 % | 77,50 % | +75,00 | Qwen3.6-35B-A3B (57,80 %) |
| PrismGo | 42,50 % | 82,50 % | +40,00 | GPT-OSS-120B (80,40 %) |
| PrismRust | 5,00 % | 27,50 % | +22,50 | - |
| PrismTS | 5,00 % | 27,50 % | +22,50 | Gemma-4-31B-IT (5… truncado en la fuente) |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas en la información disponible. Los dominios restantes de los 30 (Java, C, C++, Python, PyTorch, NumPy, SQLite, DuckDB, jq, bash, git) no aparecen en la parte de la tabla disponible, aunque el macro de 60,00 % incluye los 30.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 5-6 GB con Q4_K_M (pesos de 4,94 GB más caché KV y overhead de runtime); el contexto configurado influye directamente en el consumo de KV.
- GPU recomendadas: cualquier GPU con 8 GB o más; configuraciones de 24 GB o más permiten contexto amplio y mayor carga concurrente. GPU de datacenter (A100, H100) no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en modelos de 8 GB el margen es ajustado si se amplía el contexto.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/Gemma-4-E4B-PrismDev-v4-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismDev-v4-GGUF:Q4_K_M`); el Hub lo marca como compatible con endpoints. No se indica soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el autor reporta una reducción del 31,7 % en tokens de salida medios debido al entrenamiento, lo que reduce el coste por petición con carga equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados clave (según el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDev-v4 (este) | 7,46 B (metadatos) | No disponible | Macro 30 dominios 60,00 % | Apache 2.0 | GGUF Q4_K_M + adaptador LoRA |
| google/gemma-4-e4b-it (base) | 7,46 B | No disponible | Macro 30 dominios 28,92 % | Apache 2.0 (según base) | Modelo base oficial |
| Gemma-4-31B-IT (referencia del autor) | No disponible | No disponible | Mejor en PromQL (68,00 %), Postgres (99,80 %); peor en OPA (50,60 %) y Ansible (77,60 %) | No disponible | No disponible |
| DeepSeek-V3.2 (referencia del autor) | No disponible | No disponible | Mejor en Compose (100,00 %) y Proto (86,60 %); peor en CloudFormation (49,60 %) | No disponible | No disponible |
| Qwen3.8-27B / GPT-OSS-120B / Qwen3.6-35B-A3B (referencias del autor) | No disponible | No disponible | Mejores en CEL (90,00 %), Terraform (87,60 %) y Helm (57,80 %) | No disponible | No disponible |

La ventaja de este modelo frente a las referencias de frontera aparece en dominios de verificación estricta muy específicos (GitLab CI, Ansible, Nginx, CloudFormation, Go), y las desventajas en Terraform, PromQL y CEL frente a modelos de decenas o cientos de miles de millones de parámetros.

## Limitaciones y advertencias
- Datos de evaluación autopublicados: las cifras proceden del autor, con n=1.200 en la evaluación principal y n=500 en las referencias de un solo dominio; no hay replicación independiente.
- Regresión conocida en PostgreSQL: el Pass@1 baja de 100,00 % a 92,50 % respecto a la base; el autor lo admite como único dominio con caída entre los 30.
- Dominios situados por debajo del 30 % de Pass@1: Rust y TypeScript, lo que aconseja revisión humana y uso de compiladores en bucle antes de aceptar salidas en producción.
- Sesgos: no hay información sobre evaluación de sesgos ni de seguridad; al estar entrenado solo en inglés, el comportamiento en castellano u otros idiomas es imprevisible.
- Riesgo de alucinación: elevado en configuración de infraestructura donde la sintaxis parece correcta pero los campos, versiones o parámetros no existen; el propio autor recomienda verificación con linters y compiladores.
- Licencia: Apache 2.0 declarada en el repositorio; conviene verificar los términos efectivos del modelo base `google/gemma-4-e4b-it`, que en la información disponible no se detallan.
- Un solo formato disponible: únicamente Q4_K_M; no hay IQ, Q5, Q6 ni FP16 publicados, lo que limita el control fino de la relación calidad/peso.
- Contexto máximo no documentado: la ejecución de ejemplo usa 8192 tokens; no debe asumirse una ventana mayor sin confirmación del modelo base.
- Especificidad alta: el ajuste está orientado a tareas de DevOps y compiladores; el rendimiento en conversación general o razonamiento abierto no se ha evaluado.
- Repositorio sin tracción pública: 0 descargas y 0 "likes" en el momento de la consulta, con fecha de creación el 2026-12-31; se trata de un artefacto recién publicado y sin validación comunitaria.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v4-GGUF
- Adaptador LoRA y fine-tune: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v4
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento (ejemplos citados): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Otros enlaces (papers, blogs, repos, demos): no disponible en la información proporcionada.
