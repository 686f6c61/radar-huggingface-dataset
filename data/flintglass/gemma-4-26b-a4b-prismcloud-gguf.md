# flintglass/Gemma-4-26B-A4B-PrismCloud-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCloud-GGUF es la cuantizacion Q4_K_M en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismCloud, un ajuste fino de google/gemma-4-26b-a4b-it orientado a dominios de cloud-native, DevOps e infraestructura. El modelo base emplea una arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y una designacion A4B que indica aproximadamente 4.000 millones de parametros activos por token. El ajuste cubre ocho dominios tecnicos verificados mediante compiladores y oraculos de ejecucion: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL y PromQL.

La relevancia de esta ficha radica en que el autor publica resultados de evaluacion verificados por ejecucion real (n=1.000 pruebas) que muestran una mejora de 52,60% a 90,10% en la macro media de All-Pass@1 respecto al modelo base, con incrementos especialmente marcados en Kubernetes (+68,80 puntos) y PromQL (+67,20 puntos). Al distribuirse como un unico GGUF Q4_K_M, el modelo puede ejecutarse localmente con Ollama o llama.cpp sin infraestructura de servidor dedicada, lo que resulta adecuado para flujos de trabajo de infraestructura que requieren confidencialidad o ejecucion offline.

La licencia Apache-2.0 facilita su uso comercial y su integracion en herramientas internas de plataforma. El modelo esta etiquetado como conversacional y con soporte de endpoints compatibles, y su idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la designacion A4B del nombre y la arquitectura del modelo base Gemma-4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones (designacion A4B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico GGUF publicado en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture of Experts en el que solo una fraccion de los parametros totales (aproximadamente 4.000 millones de 25.233 millones) se activa por token. Esta configuracion permite un coste computacional de inferencia cercano al de un modelo denso de 4B mientras se conserva la capacidad representacional de un modelo de 25B. La cuantizacion Q4_K_M se aplico tras fusionar los pesos en BF16, segun indica la model card.

El ajuste fino se realizo sobre ocho corpus propios del autor, todos etiquetados como "Hard-Corpus": PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus y PrismPromQL-Hard-Corpus. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO. La etiqueta "execution-verified" indica que la evaluacion se realizo contra oraculos de compilacion y ejecucion reales (protoc, promql-parser, libpg_query, etc.) en lugar de metricas de coincidencia textual, lo que constituye la innovacion metodologica mas destacable del proyecto.

## Capacidades

- Generacion de configuracion de infraestructura: YAML multi-documento de Kubernetes, Dockerfiles multi-stage, HCL2 de Terraform para AWS, GCP y Azure, flujos de GitHub Actions.
- Generacion de esquemas y contratos: Proto3 con servicios gRPC, consultas SQL para PostgreSQL 16/17 incluyendo politicas de Row-Level Security.
- Generacion de politicas y consultas: expresiones Google CEL y consultas PromQL para Prometheus.
- Razonamiento tecnico multi-paso orientado a tareas de infraestructura y CI/CD.
- Capacidad conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints de inferencia estandar (etiqueta "endpoints_compatible").
- Ejecucion local mediante llama.cpp y Ollama.
- No se declaran capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de despliegue: el modelo produce YAML multi-documento validado contra un oraculo de ejecucion con un 99,20% de All-Pass@1, lo que lo hace adecuado para plantillas de despliegue que se revisan antes de aplicar con kubectl.
- Creacion y mantenimiento de flujos de GitHub Actions: con un 87,20% de acierto en el dominio PrismGHA, puede asistir en la generacion de workflows de CI/CD con matrices, caching y jobs condicionales.
- Redaccion de Dockerfiles multi-stage endurecidos: el 95,20% de acierto en PrismDocker permite generar imagenes optimizadas para Python, Go o Node con etapas de build y runtime separadas.
- Definicion de infraestructura como codigo en Terraform: con un 73,60% en HCL2 para AWS, GCP y Azure, es util como asistente de primer borrador en modulos de red, computo y almacenamiento, siempre con revision humana.
- Diseno de APIs gRPC y contratos Proto3: el 95,20% en PrismProto lo hace apto para generar definiciones de mensajes y servicios, aunque la generacion de codigo cliente debe validarse con protoc.
- Auditoria y generacion de politicas de seguridad en PostgreSQL: el 100,00% en PrismPostgres permite asistir en la creacion de politicas RLS y consultas complejas sobre esquemas PG16/PG17.
- Redaccion de expresiones CEL para control de acceso o validacion: con un 88,80% en PrismCEL, es util en sistemas de autorizacion basados en politicas.
- Construccion de alertas y paneles de Prometheus: el 81,60% en PrismPromQL permite generar consultas de metricas y reglas de alerta, con validacion posterior mediante promql-parser.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones verificadas por ejecucion real con n=125 por dominio (n=1.000 total), comparando el modelo ajustado con el base google/gemma-4-26b-a4b-it.

| Dominio (oraculo de verificacion) | Base Gemma-4-26B-A4B-IT | PrismCloud | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 44,80% | 87,20% | +42,40 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 30,40% | 99,20% | +68,80 pts |
| PrismDocker (Dockerfiles multi-stage) | 93,60% | 95,20% | +1,60 pts |
| PrismTerraform (AWS/GCP/Azure HCL2) | 52,00% | 73,60% | +21,60 pts |
| PrismProto (protoc Proto3 + gRPC) | 41,60% | 95,20% | +53,60 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00% | 100,00% | +0,00 pts |
| PrismCEL (Google CEL, 12 casos) | 44,00% | 88,80% | +44,80 pts |
| PrismPromQL (Rust promql-parser + TSDB) | 14,40% | 81,60% | +67,20 pts |
| Macro media 8 dominios | 52,60% | 90,10% | +37,50 pts |

La model card menciona tambien referencias externas de modelos frontera en zero-shot (n=500) para algunos dominios: GPT-OSS-120B con 87,60% en Terraform, DeepSeek-V3.2 con 86,60% en Proto, Gemma-4-31B-IT con 99,80% en Postgres y 68,00% en PromQL, y Qwen3.8-27B con 90,00% en CEL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 14-16 GB para los pesos cuantizados de un modelo de 25.233 millones de parametros, mas overhead de contexto KV cache que depende de la longitud de contexto efectiva (no disponible).
- GPU de datacenter recomendadas: A100 40GB, H100, L40S o similares con al menos 24 GB de VRAM para operar con contexto amplio.
- GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con contexto reducido; en GPUs de 12 GB o menos sera necesario recurrir a cuantizaciones mas agresivas o a descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), Ollama (ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCloud-GGUF:Q4_K_M), y servidores compatibles con la API de OpenAI segun la etiqueta endpoints_compatible. No se mencionan vLLM ni TGI para este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser una arquitectura MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 25B en la misma cuantizacion, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios DevOps/cloud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-GGUF | 25,23B totales, ~4B activos | No disponible | 90,10% macro en 8 dominios (verificado por ejecucion) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 25,23B totales, ~4B activos | No disponible | 52,60% macro en los mismos 8 dominios | Apache-2.0 | Pesos originales en Hugging Face |
| GPT-OSS-120B | No disponible | No disponible | 87,60% en Terraform (zero-shot, n=500) | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60% en Proto (zero-shot, n=500) | No disponible | No disponible |
| Gemma-4-31B-IT | No disponible | No disponible | 99,80% en Postgres y 68,00% en PromQL | No disponible | No disponible |
| Qwen3.8-27B | No disponible | No disponible | 90,00% en CEL (zero-shot, n=500) | No disponible | No disponible |

La comparativa directa mas informativa es frente al modelo base google/gemma-4-26b-a4b-it, del que hereda arquitectura y licencia. Frente a modelos frontera de mayor tamano, PrismCloud queda por debajo en Terraform (73,60% frente al 87,60% de GPT-OSS-120B) y en CEL (88,80% frente al 90,00% de Qwen3.8-27B), pero supera a Gemma-4-31B-IT en PromQL (81,60% frente al 68,00%) y a DeepSeek-V3.2 en Proto (95,20% frente al 86,60%), todo segun los datos declarados por el autor.

## Limitaciones y advertencias

- El modelo esta etiquetado exclusivamente en ingles; no se declara soporte multilingue y su uso en castellano u otros idiomas no esta verificado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas que requieran ventanas largas.
- Los benchmarks publicados son propios del autor y se basan en oraculos de ejecucion sobre sus propios corpus; no han sido replicados de forma independiente ni comparados en suites estandar como MMLU o HumanEval.
- El ajuste fino esta muy especializado en ocho dominios concretos; el rendimiento fuera de ellos (por ejemplo, en programacion general o razonamiento abstracto) puede degradarse respecto al modelo base y no se reporta.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it por si impone restricciones adicionales.
- Riesgo de alucinacion en configuraciones de infraestructura: aunque los porcentajes de acierto son altos, entre un 0,8% y un 26,4% de las salidas fallan segun el dominio, por lo que toda configuracion generada debe validarse con las herramientas reales (kubectl, terraform validate, protoc, promtool) antes de aplicarse en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16 original; no se publican metricas comparativas entre la version cuantizada y el modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card; URL no proporcionada)
- Datasets de entrenamiento (todos bajo el perfil flintglass en Hugging Face): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus (URLs individuales no proporcionadas)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
