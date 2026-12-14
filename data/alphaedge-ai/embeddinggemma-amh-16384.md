# alphaedge-ai/embeddinggemma-amh-16384

## Resumen

`embeddinggemma-amh-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, publicado por `alphaedge-ai` y optimizado para el idioma amhárico mediante reducción de vocabulario (trimming). El modelo original es un transformer de tipo `gemma3_text` de aproximadamente 308 millones de parámetros con un vocabulario de 262.144 tokens; esta versión lo recorta a 16.384 tokens, lo que reduce el número de parámetros a 118.838.016 y el tamaño del modelo en un 61,36 %.

La utilidad principal es la generación de embeddings de texto para búsqueda semántica, recuperación de información y similitud de frases en amhárico, con un coste de almacenamiento y de cálculo sensiblemente menor que el modelo base. Se distribuye en formato `safetensors` compatible con `sentence-transformers` y con `text-embeddings-inference`, y está pensado para despliegues en los que el tamaño del vocabulario multilingüe original es un lastre innecesario.

El modelo se entrenó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar el vocabulario. La relevancia actual radica en que permite adaptar modelos de embeddings multilingües a un idioma concreto reduciendo drásticamente el tamaño sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (modelo de embeddings de frases) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | amhárico (`am`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reducido desde 262.144) |
| Tamano del repositorio | 0,5 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un transformer de la familia Gemma 3 orientado a la generación de representaciones vectoriales de texto. La modificación aplicada es el trimming de vocabulario: se seleccionan 16.384 tokens representativos del amhárico a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortan las matrices de embedding de entrada y de salida en consecuencia. Esto reduce el vocabulario un 93,75 % y el total de parámetros un 61,36 %, pasando de 307.581.696 a 118.838.016 parámetros.

No se detalla en la model card información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento del modelo base, ni si hubo fases de RLHF o DPO. Tampoco se especifica si el proceso de trimming incluye un ajuste fino posterior o únicamente el recorte de matrices. El modelo base cuenta con una publicación asociada en arXiv (2509.20354) titulada "EmbeddingGemma: Powerful and Lightweight Text Representations".

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información en amhárico.
- Codificación diferenciada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Compatibilidad con `sentence-transformers` y con `text-embeddings-inference`.
- Soporte de endpoints compatibles según los tags del Hub (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en amhárico: indexar un corpus de documentos en amhárico con `encode_document` y recuperar los más relevantes ante una consulta con `encode_query`, usando la similitud coseno para el ranking. El modelo es adecuado porque su vocabulario está adaptado al idioma y su tamaño reducido facilita el despliegue.
- Sistemas de preguntas y respuestas sobre documentación: generar embeddings de fragmentos de documentación en amhárico y recuperar los pasajes relevantes antes de pasarlos a un modelo generador.
- Deduplicación y agrupación de textos: calcular embeddings de un conjunto de textos en amhárico y agruparlos por similitud para detectar duplicados o clusters temáticos.
- Recomendación de contenido: representar artículos o publicaciones en amhárico como vectores y recomendar elementos similares a partir de la similitud entre embeddings.
- Clasificación de textos por similitud: usar embeddings de prototipos por categoría y asignar textos nuevos a la categoría más cercana sin entrenar un clasificador específico.
- Filtrado de spam o contenido irrelevante: comparar embeddings de mensajes entrantes con embeddings de ejemplos conocidos de spam o de contenido válido para descartar casos dudosos.
- Recuperación aumentada (RAG) para asistentes en amhárico: integrar el modelo como componente de recuperación en un pipeline RAG, aprovechando su compatibilidad con `text-embeddings-inference` para servir embeddings a baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM, incluyendo overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o L4 son válidas pero sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con 4 GB o más de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (según los tags del Hub), y exportación a otros runtimes de embeddings si se convierte el formato. No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-amh-16384` | 118.838.016 | 16.384 | no disponible | amhárico | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para amhárico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `google/embeddinggemma-300m`: esta versión reduce el vocabulario un 93,75 % y los parámetros un 61,36 %, a cambio de limitar el soporte a un único idioma (amhárico). No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en amhárico (`am`); su rendimiento en otros idiomas no está documentado y previsiblemente será muy inferior al del modelo base multilingüe.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings tras el trimming; existe riesgo de degradación de la calidad respecto al modelo original.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de usarlo en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos a indexar.
- El número de descargas (25) y de likes (0) es muy bajo, por lo que no hay evidencia comunitaria de uso en producción.
- No se documenta el proceso de cuantización ni el soporte de formatos distintos de safetensors, lo que puede limitar su despliegue en entornos con requisitos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-amh-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
