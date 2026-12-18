# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer causal con vision encoder, arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, 256 expertos (8 enrutados mas 1 compartido), atencion hibrida (Gated DeltaNet lineal combinada con Qwen Sparse Attention) y una ventana de contexto nativa de 1.048.576 tokens. Esta variante aplica una cuantizacion STQ orientada a Apple Silicon Metal (sushi 1.9.2+) y un proceso de abliteration (ortogonalizacion direccional de rango 3 en las capas 14-39) para reducir los rechazos.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 35B con vision y contexto de un millon de tokens en equipos Apple Silicon con 24 GB o mas de memoria unificada, gracias a una representacion de 14,92 GiB en GPU (tronco de 3,15 GiB, drafter MTP de 387,8 MiB, vision tower en BF16) mas una tabla PLE de n-gramas de 38,15 GiB transmitida por streaming. El repo ocupa 57,0 GB en disco. El modelo esta pensado para entornos con memoria limitada donde no cabe una cuantizacion de 4,5 bpw o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido Gated DeltaNet (atencion lineal) y Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 35B (mas 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | STQ 3bpw (tronco 3,15 GiB); vision tower en BF16; PLE n-gram table en BF16 con streaming |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida disenada para eficiencia en secuencias largas: 40 capas con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, presupuesto de 512 bloques o 2048 tokens y un indexer MQA de 4 cabezas de query y 1 cabeza de key compartida. El MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incluye embedding de n-gramas (bigramas y trigramas en la capa 2, 10 millones de entradas) y una capa MTP entrenada con multi-steps para decodificacion especulativa. La dimension oculta es 2048 y el vocabulario de 248.320 tokens (padded).

Esta variante concreta ha sido modificada por hletrd: cuantizacion STQ a 3bpw del tronco, mantencion del vision tower en BF16, drafter MTP derivado del checkpoint e45bb9529f, y una tabla PLE de n-gramas en BF16 transmitida por streaming. La abliteration aplica ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos embeddings, capas 0-13, tabla PLE y vision tower. Segun la model card, los rechazos en HarmBench-200 bajan del 97,5% al 7,5%, en thinking refusal del 96,7% al 8,3% y en Alpaca-200 del 0,5% al 0,0%. No se detallan los datos de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el vision tower en BF16.
- Capacidad de codigo y matematicas segun las caracteristicas del modelo base Qwen4.
- Modo de razonamiento con etiquetas think, con niveles de esfuerzo separados segun la model card del base.
- Soporte de tool calling y function calling (el modelo base se sirve con herramientas integradas en Qwen Cloud).
- Capacidades agenticas de largo horizonte y razonamiento multi-paso, con contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa mediante drafter MTP de una capa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos (uncensored/abliterated) en las categorias evaluadas.

## Casos de uso

- Asistente local en Apple Silicon: ejecucion en un Mac con 24 GB o mas de memoria unificada mediante `sushi serve`, aprovechando los 14,9 GiB de pesos en GPU y el streaming de la tabla PLE de n-gramas para tareas conversacionales privadas sin salida a la nube.
- Analisis de documentos extensos: la ventana nativa de 1.048.576 tokens permite cargar libros completos, informes o bases de codigo y hacer preguntas sobre ellos sin troceado, con un coste de cache reducido gracias a la atencion lineal de Gated DeltaNet.
- Agentes de largo horizonte en local: tareas multi-paso con uso de herramientas donde el contexto crece de forma sostenida; la combinacion de contexto de un millon de tokens, MTP para acelerar la generacion y tool calling lo hace viable en equipos de escritorio.
- Desarrollo de frontend y activos visuales: el vision tower permite pasar capturas o disenos y generar codigo HTML/CSS o componentes; el modelo base destaca segun su model card en frontend, modelado 3D y desarrollo de juegos.
- Atencion al cliente y soporte tecnico automatizado: conversaciones multi-turno con historial largo, donde la memoria de contexto evita perder informacion de interacciones previas y el modo de razonamiento conciso reduce el coste por turno.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo con tasas de rechazo muy bajas (7,5% en HarmBench-200) en entornos controlados, comparando con el modelo base.
- Generacion de codigo asistida en pipelines locales: integracion en flujos de CI/CD o editores mediante function calling, con la ventaja de no requerir GPU de datacenter y usar cuantizacion de 3bpw para caber en memoria consumer.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo abliterated en BF16 (contexto 512):

| Metrica | STQ 3bpw |
|---|---|
| Mean KL | 0,072168 |
| WikiText-2 KL / top-1 | 0,090446 / 88,04% |
| Chat KL / top-1 | 0,043285 / 90,45% |
| Held-out KL / top-1 | 0,082774 / 85,36% |
| Routed experts | 12,23 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los benchmarks de MTP se remiten a BENCHMARKS.md, no incluido en la informacion proporcionada.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas en Apple Silicon (14,9 GiB de pesos en GPU y 38,1 GiB de tabla PLE en streaming).
- Disco: 53,07 GiB de pesos; el repositorio ocupa 57,0 GB.
- GPU recomendadas: Apple Silicon con Metal y sushi 1.9.2+; no se indica soporte para GPU NVIDIA en esta cuantizacion.
- Cabe en GPU consumer: si, en equipos Apple Silicon de 24 GB o mas de memoria unificada.
- Opciones de despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ esta orientada a sushi en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 35B totales / 3B activos | 1.048.576 | STQ 3bpw | Apache 2.0 | Hugging Face, 134 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | BF16 original | Apache 2.0 | Hugging Face, formato Transformers |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog |

La diferencia principal frente al base es la cuantizacion a 3bpw y la abliteration; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3bpw introduce perdida de calidad: mean KL de 0,072 y top-1 de 85,36% en texto held-out frente al BF16 abliterated.
- La abliteration reduce los rechazos a niveles muy bajos (7,5% en HarmBench-200), lo que implica riesgo de generar contenido danino o no apropiado; no debe desplegarse en produccion sin filtros externos.
- Requiere Apple Silicon Metal y sushi 1.9.2+; no es directamente ejecutable en GPU NVIDIA con las herramientas habituales.
- La tabla PLE de 38,15 GiB se transmite por streaming, por lo que el rendimiento depende del almacenamiento y de la memoria disponible; con menos de 24 GB puede degradarse.
- Idiomas soportados no disponibles en la informacion; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificacion deben cumplir las condiciones de atribucion (LICENSE y NOTICE).
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: no disponible como enlace directo en la informacion proporcionada
