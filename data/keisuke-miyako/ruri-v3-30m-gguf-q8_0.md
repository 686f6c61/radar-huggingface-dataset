# keisuke-miyako/ruri-v3-30m-gguf-q8_0

## Resumen

ruri-v3-30m-gguf-q8_0 es una conversión al formato GGUF del modelo de embeddings de texto cl-nagoya/ruri-v3-30m, publicada por el usuario keisuke-miyako. Se trata de un modelo de la familia Ruri v3 orientado a la generación de representaciones vectoriales (embeddings) de frases y documentos, basado en la arquitectura ModernBERT y con un tokenizador SentencePiece (Unigram), lo que lo hace especialmente adecuado para texto en japonés.

El modelo cuenta con 36.705.536 parámetros y se distribuye cuantizado en Q8_0, con un tamaño de repositorio de aproximadamente 0,1 GB. Su principal valor añadido frente al modelo original es la compatibilidad con el ecosistema llama.cpp: permite ejecutar inferencia de embeddings en local mediante `llama-embedding` o `llama-server` con la opción `--embedding`, sin necesidad de infraestructura GPU dedicada.

La relevancia de esta conversión radica en la corrección del tokenizador: revisiones anteriores del repositorio usaban la ruta WordPiece (`tokenizer.ggml.model = "bert"`), que tokeniza incorrectamente el japonés. La versión actual emplea `tokenizer.ggml.model = "llama"` con `tokenizer.ggml.scores` presentes, lo que permite a llama.cpp utilizar las piezas SentencePiece originales del modelo. La verificación frente a los pesos originales de Hugging Face reporta una similitud coseno media de 0,9814 en embeddings con mean-pooling y normalización L2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 36.705.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (el modelo base está orientado al japonés) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tokenizador | SentencePiece (Unigram), `tokenizer.ggml.model = "llama"` |
| Modelo base | cl-nagoya/ruri-v3-30m |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base cl-nagoya/ruri-v3-30m emplea la arquitectura ModernBERT, un encoder transformer moderno que incorpora mejoras como atención con rotatory positional embeddings (RoPE), alternancia entre atención local y global, y mayor eficiencia en el procesamiento de secuencias largas. Al tratarse de un modelo de embeddings, su salida son representaciones vectoriales obtenidas mediante mean-pooling y normalización L2, tal como se indica en la verificación de la model card.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente documenta el proceso de conversión a GGUF y la verificación de fidelidad numérica frente a los pesos originales (similitud coseno media de 0,9814). La innovación técnica destacable de esta publicación concreta es la corrección del tokenizador para preservar el comportamiento SentencePiece original en llama.cpp.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación de información, similitud semántica y búsqueda vectorial.
- Extracción de características (feature-extraction) mediante la librería sentence-transformers.
- Soporte de inferencia local mediante llama.cpp con los binarios `llama-embedding` y `llama-server --embedding`.
- Tokenización correcta de texto en japonés gracias al tokenizador SentencePiece (Unigram) preservado.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus en japonés: el modelo genera embeddings normalizados que permiten indexar documentos y recuperar los más relevantes por similitud coseno, con la ventaja de una tokenización correcta del japonés frente a conversiones WordPiece erróneas.
- Sistemas de recuperación aumentada por generación (RAG) en local: al ejecutarse con `llama-server --embedding`, puede integrarse como servicio de embeddings en pipelines RAG sin depender de APIs externas ni de GPU.
- Deduplicación y agrupación de documentos: los embeddings permiten detectar textos duplicados o casi duplicados mediante umbrales de similitud coseno, útil en limpieza de datasets.
- Clasificación de texto por similitud a prototipos: comparando el embedding de un texto con embeddings de referencia de cada clase se puede construir un clasificador ligero sin entrenamiento adicional.
- Sistemas de recomendación basados en contenido: representar ítems textuales (descripciones, títulos) como vectores para calcular recomendaciones por cercanía semántica.
- Detección de similitud entre consultas y FAQs: en atención al cliente, emparejar preguntas de usuarios con respuestas predefinidas mediante búsqueda vectorial sobre un índice de preguntas frecuentes.
- Filtrado de contenido y moderación semántica: comparar embeddings de mensajes con vectores de referencia de contenido no deseado para señalizar candidatos a revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es la verificación de fidelidad de la cuantización: similitud coseno media de 0,9814 entre los embeddings del GGUF Q8_0 y los pesos originales de Hugging Face (mean-pooled, L2-normalised).

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB para el archivo Q8_0 (tamaño de repo 0,1 GB), con margen para buffers de contexto; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU sin problema dado el tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: llama.cpp (`llama-embedding`, `llama-server --embedding`), y en el modelo base original, sentence-transformers.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 36,7 millones de parámetros en Q8_0, la inferencia en CPU es viable para cargas moderadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ruri-v3-30m-gguf-q8_0 | 36,7 M | no disponible | GGUF Q8_0 | no disponible | Conversión GGUF con tokenizador SentencePiece corregido |
| cl-nagoya/ruri-v3-30m | 36,7 M | no disponible | safetensors (original) | no disponible | Modelo base original; requiere sentence-transformers |
| Otros modelos de embeddings multilingües (p. ej. familia multilingual-e5) | no disponible | no disponible | safetensors / GGUF | no disponible | Alternativas de la misma categoría; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base cl-nagoya/ruri-v3-30m antes de usarlo en producción.
- Idiomas soportados no disponibles en los metadatos; el modelo base está orientado al japonés, por lo que el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no disponible: no se puede confirmar la ventana máxima de entrada sin consultar la documentación del modelo base.
- La cuantización Q8_0 introduce una pequeña pérdida de fidelidad (similitud coseno media de 0,9814 frente al original); para aplicaciones que requieran máxima precisión numérica, considerar los pesos originales en safetensors.
- Revisiones anteriores del repositorio usaban WordPiece y tokenizaban incorrectamente el japonés; es importante verificar que se descarga la revisión con `tokenizer.ggml.model = "llama"`.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-30m-gguf-q8_0
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
