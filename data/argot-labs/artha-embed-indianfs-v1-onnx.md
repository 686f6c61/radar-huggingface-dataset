# argot-labs/artha-embed-indianfs-v1-onnx

## Resumen

Artha Embed — IndianFS v1 (ONNX, int8) es la exportación optimizada para CPU del modelo de embeddings `artha-embed-indianfs-v1`, desarrollado por Argot Labs. Se trata de un modelo de representación densa (feature-extraction) especializado en recuperación de información (retrieval) para el dominio de servicios financieros de la India, con soporte para inglés (en) e hindi (hi). Su propósito es alimentar pipelines de RAG (Retrieval-Augmented Generation) en banca y finanzas sin necesidad de GPU ni de APIs de pago.

La arquitectura subyacente corresponde a la familia `embedding_gemma2_text`, según las etiquetas del repositorio, con una dimensión de embedding de 768. Esta build concreta aplica cuantización weight-only int8 sobre los pesos y se distribuye como grafo ONNX de 408 MB, pensado para ejecutarse en CPU con ONNX Runtime. El modelo base en fp32 ocupa 1,12 GB.

La relevancia de esta versión radica en su perfil de despliegue: encaja en cargas de trabajo de "muchas codificaciones pequeñas e independientes" (una consulta a la vez, indexación masiva de documentos, sin oportunidad de batching y sin presupuesto de GPU), que es la forma típica de un RAG financiero y no la de un chatbot. Según la model card, mantiene una calidad de recuperación dentro de 0,24 puntos de recall@10 respecto a fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (familia `embedding_gemma2_text`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | int8 weight-only (escalas per-output-channel); tabla de embeddings y proyección final en fp16; activaciones en fp32 |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), tokenizer incluido en el repo |
| Dimension de embedding | 768 |
| Tamano del repo | 0,4 GB (grafo ONNX: 408 MB; fp32: 1.085 MB) |
| Entradas del grafo | `input_ids`, `attention_mask` |
| Salida | embedding final (mean pooling + normalización L2 internos) |
| Runtime | ONNX Runtime >= 1.23, `tokenizers`, `numpy` |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia `embedding_gemma2_text` afinado por Argot Labs para el dominio de servicios financieros indios. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. Lo que sí se especifica es que el modelo base `artha-embed-indianfs-v1` es un fine-tune orientado a retrieval sobre un corpus financiero indio, evaluado contra 1.490 preguntas y 35.110 fragmentos dorados.

La innovación técnica de esta build es la cuantización. Se aplica cuantización weight-only int8 con escalas por canal de salida, manteniendo activaciones en fp32 y conservando en fp16 la tabla de embeddings y la proyección final. El autor documenta explícitamente que la cuantización dinámica de activaciones (receta por defecto en muchos pipelines) degrada la similitud coseno a 0,943 y rompe la estructura de vecinos, por lo que fue descartada. El grafo incorpora mean pooling y normalización L2 internamente, de modo que la salida es directamente el embedding listo para indexar.

Un requisito crítico de rendimiento es usar ONNX Runtime >= 1.23: versiones anteriores (como la 1.20) no fusionan `DequantizeLinear + MatMul`, lo que provoca desquantización de 553 MB de pesos en cada llamada y eleva la latencia de 19 ms a 210 ms por consulta. A partir de 1.23 los pesos se pliegan en `MatMulNBits`.

## Capacidades

- Generación de embeddings de texto para recuperación densa (retrieval) y búsqueda semántica.
- Soporte de RAG: pensado para indexar corpus documentales y recuperar fragmentos relevantes.
- Codificación de consultas y de documentos con el mismo espacio vectorial de 768 dimensiones.
- Prefijos de tarea en el texto de entrada (`task: search result | query: ...`), según el ejemplo de la model card.
- Multilingüe limitado a inglés e hindi.
- Ejecución en CPU sin GPU, sin API key y sin coste por token.
- Procesamiento local: los documentos no salen de la máquina donde se construye el índice.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- **RAG sobre documentación bancaria en India**: indexar contratos, tarifas, condiciones y circulares regulatorias en inglés e hindi, y recuperar los fragmentos relevantes para responder consultas de clientes. El modelo está afinado específicamente para este dominio y mantiene recall@10 de 0,6966 con vectores de 768 dimensiones.
- **Atención al cliente automatizada**: alimentar un pipeline de preguntas frecuentes sobre comisiones, tipos de interés o requisitos de cuenta. La latencia de 19 ms por consulta en CPU permite respuestas interactivas sin infraestructura GPU.
- **Búsqueda semántica en portales financieros**: sustituir búsqueda por palabras clave en sitios de bancos o fintechs indias, con índice de 108 MB para 35.000 fragmentos, lo que reduce el coste de almacenamiento vectorial frente a alternativas de 1.536 o 3.072 dimensiones.
- **Despliegue en entornos regulados sin salida de datos**: bancos que no pueden enviar documentos a APIs externas pueden construir el índice y servir consultas en su propio hardware, ya que el modelo no requiere GPU ni conexión a servicios de terceros.
- **Indexación masiva en CPU**: construcción de índices sobre corpus grandes a 11,9 documentos por segundo (35.110 fragmentos en 49 minutos) en un Apple M1 Pro, sin necesidad de aprovisionar GPU.
- **Sistemas de soporte a agentes internos**: recuperación de políticas y procedimientos financieros para asistentes internos de empleados, con despliegue vía `optimum` o `onnxruntime` directamente.
- **Prototipado y evaluación de pipelines RAG**: al ser Apache 2.0 y ejecutable en portátil, permite iterar sobre estrategias de chunking y recuperación sin coste de API.

## Benchmarks y rendimiento

Resultados sobre 1.490 preguntas y 35.110 fragmentos dorados, mismo orden de índice:

| Proveedor | Modelo | Dims | Índice / 35k | r@1 | r@3 | r@5 | r@10 | r@30 |
|---|---|---|---|---|---|---|---|---|
| Google | `embeddinggemma2` | 768 | 108 MB | .243 | .403 | .493 | .583 | .697 |
| OpenAI | `text-embedding-3-small` | 1536 | 216 MB | .297 | .427 | .486 | .566 | .691 |
| Google | `gemini-embedding-2` (ancho nativo) | 3072 | 431 MB | .371 | .548 | .617 | .695 | .805 |
| Google | `gemini-embedding-2` (MRL truncado) | 768 | 108 MB | .363 | .536 | .617 | .691 | .802 |
| Argot Labs | `artha-embed-indianfs-v1` (fp32) | 768 | 108 MB | .377 | .552 | .618 | .699 | .796 |
| Argot Labs | `artha-embed-indianfs-v1-onnx` (int8) | 768 | 108 MB | .3799 | .5517 | .6168 | .6966 | .7966 |

Métricas de despliegue (Apple M1 Pro, ARM64, solo CPU, 4-6 hilos, ONNX Runtime CPU EP):

| Métrica | Valor |
|---|---|
| Codificación de consulta p50 / p90 | 19,2 ms / 24,3 ms |
| Construcción de índice | 11,9 docs/s (35.110 fragmentos en 49 min) |
| RSS pico sirviendo | 2,3 GB |
| Tamaño de fichero | 408 MB (grafo fp32: 1.085 MB) |
| Pérdida de recall@10 frente a fp32 | −0,24 puntos (.6966 vs .699) |
| Coseno de documentos frente a fp32 | 0,99934 (mínimo 0,99875) |
| Solapamiento de vecinos top-10 | 96,6 % |

## Requisitos de hardware

- **VRAM**: no requiere GPU; ejecución en CPU con ONNX Runtime CPU Execution Provider.
- **RAM**: RSS pico de 2,3 GB durante el servicio.
- **Disco**: 408 MB para el grafo ONNX int8 (1.085 MB para el grafo fp32).
- **CPU**: probado en Apple M1 Pro (ARM64) con 4-6 hilos; también re-medido en contenedor Linux ARM64 sobre la misma máquina.
- **GPU**: no necesaria; no se documentan cifras para GPU.
- **Cabe en hardware de consumo**: sí, en cualquier portátil o servidor con ~2,5 GB de RAM libre.
- **Despliegue**: `onnxruntime` (>= 1.23 obligatorio), `optimum.onnxruntime.ORTModelForFeatureExtraction`, o carga directa del grafo con `tokenizers` + `numpy`.
- **Latencia**: 19,2 ms p50 / 24,3 ms p90 por consulta en batch 1.
- **Throughput de indexación**: 11,9 documentos/s.
- **Advertencia de rendimiento**: con ONNX Runtime 1.20 la latencia sube a ~210 ms por consulta por falta de fusión `DequantizeLinear + MatMul`.

## Comparativa con modelos similares

| Modelo | Dims | Índice / 35k | r@10 | Licencia | Despliegue |
|---|---|---|---|---|---|
| `artha-embed-indianfs-v1-onnx` (int8) | 768 | 108 MB | .6966 | Apache 2.0 | Local, CPU, ONNX |
| `artha-embed-indianfs-v1` (fp32) | 768 | 108 MB | .699 | Apache 2.0 | Local, torch/GPU o CPU |
| `gemini-embedding-2` (nativo) | 3072 | 431 MB | .695 | Propietaria | API alojada |
| `gemini-embedding-2` (truncado MRL) | 768 | 108 MB | .691 | Propietaria | API alojada |
| `text-embedding-3-small` | 1536 | 216 MB | .566 | Propietaria | API alojada |
| `embeddinggemma2` | 768 | 108 MB | .583 | no disponible | no disponible |

El modelo iguala a `gemini-embedding-2` en su punto fuerte (r@1 y r@10) con cuatro veces menos ancho de vector, y pierde en recall@30 (.7966 frente a .805). Frente a `text-embedding-3-small` y `embeddinggemma2` la ventaja es clara en este dominio específico. La diferencia principal es de despliegue: las alternativas de Google y OpenAI son APIs alojadas, mientras que esta build es local y de licencia permisiva.

## Limitaciones y advertencias

- **Dominio restringido**: afinado para servicios financieros indios; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de modelos generales.
- **Idiomas**: solo inglés e hindi; no cubre otras lenguas de la India ni el castellano.
- **Contexto**: la longitud máxima de contexto no se especifica en la documentación; el ejemplo trunca a 256 tokens, lo que sugiere secuencias cortas en la práctica.
- **Dependencia de versión**: requiere ONNX Runtime >= 1.23; con versiones anteriores la latencia se multiplica por más de 10.
- **Pérdida por cuantización**: −0,24 puntos de recall@10 y coseno de documentos de 0,99934, con solapamiento de vecinos top-10 del 96,6 %; aceptable para la mayoría de pipelines pero no idéntico a fp32.
- **Riesgo de alucinación**: como modelo de embeddings no genera texto, pero un RAG construido sobre él hereda los sesgos y errores del generador que consuma los fragmentos recuperados.
- **Sesgos**: no se documentan evaluaciones de sesgo; el corpus financiero indio puede reflejar sesgos regionales o de género presentes en los documentos fuente.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `artha-embed-indianfs-v1` y de `embedding_gemma2_text` subyacente.
- **Madurez**: 47 descargas y 1 like en el momento de la consulta; proyecto reciente (diciembre de 2026) con poca validación comunitaria.

## Enlaces

- [Hugging Face: argot-labs/artha-embed-indianfs-v1-onnx](https://huggingface.co/argot-labs/artha-embed-indianfs-v1-onnx)
- [Modelo base: argot-labs/artha-embed-indianfs-v1](https://huggingface.co/argot-labs/artha-embed-indianfs-v1)
- [Documentación de Optimum ONNX Runtime](https://huggingface.co/docs/optimum)
- [ONNX Runtime](https://onnxruntime.ai/)
