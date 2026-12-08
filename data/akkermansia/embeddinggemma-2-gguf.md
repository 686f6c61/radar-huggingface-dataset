# Akkermansia/embeddinggemma-2-gguf

## Resumen

EmbeddingGemma 2 GGUF es una conversión al formato GGUF del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, publicada por el usuario Akkermansia para su uso con `llama.cpp`. Se trata del backbone de texto de 271 millones de parámetros, diseñado específicamente para generar representaciones vectoriales densas (embeddings) de frases y documentos, no para generación de texto. El modelo produce vectores nativos de 768 dimensiones normalizados en L2, con soporte de truncamiento Matryoshka a 512, 256 y 128 dimensiones, sobre una ventana de contexto de 8.192 tokens.

La relevancia de esta conversión reside en que permite ejecutar un modelo de embeddings multilingüe de alta calidad en hardware modesto mediante `llama.cpp`, sin necesidad de infraestructura de GPU dedicada. El autor incluye además una evaluación de fidelidad de cuantización frente al modelo original en `float32`, medida sobre un corpus biomédico de PubMed, lo que aporta datos concretos sobre la degradación de calidad según el nivel de cuantización elegido.

El repositorio incluye también proyectores de visión opcionales (`mmproj`) que permiten procesar imágenes junto al backbone de texto, aunque el autor indica explícitamente que los tensores del codificador de audio han sido eliminados. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 4), arquitectura `gemma-embedding2` en llama.cpp |
| Parametros totales | 271.002.648 (backbone de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K_M (texto); F32, F16, Q8_0 (proyector de vision) |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base original) |
| Dimension de embedding | 768 (truncable a 512, 256 y 128 via Matryoshka) |
| Capas | 24 |
| Proyector de vision | 16 bloques, ~170M parametros, 211 tensores |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder basado en la familia Gemma 4, adaptado como modelo de embeddings (feature extraction) en lugar de generación autoregresiva. Consta de 24 capas y produce representaciones de 768 dimensiones que se normalizan en L2. La arquitectura incorpora soporte de representaciones Matryoshka, lo que permite truncar el vector de salida a 512, 256 o 128 dimensiones conservando la mayor parte de la información semántica, algo útil para reducir costes de almacenamiento e índice en sistemas de búsqueda vectorial.

La información proporcionada no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo base original y no se incluyen en esta conversión. El autor sí documenta un perfilado de activaciones a lo largo de las 24 capas, con una magnitud máxima de aproximadamente 1.858,5, muy por debajo del límite de `fp16` (65.504), lo que confirma que no se requiere reescalado de activaciones y que la cuantización a F16 es segura sin desbordamiento.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones normalizados en L2 para búsqueda semántica y similitud de frases.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones para índices vectoriales de menor tamaño.
- Procesamiento de contexto largo de hasta 8.192 tokens, adecuado para documentos completos o fragmentos extensos.
- Soporte multilingüe.
- Soporte de tareas diferenciadas mediante prefijos: `task: search result | query: {query}` para consultas y `title: {title} | text: {text}` para documentos.
- Capacidad de visión opcional mediante los proyectores `mmproj` incluidos (16 bloques de visión, sin audio).
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de representación.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: el modelo indexa fragmentos de hasta 8.192 tokens y genera embeddings de consulta con el prefijo `task: search result`, permitiendo recuperación por similitud vectorial en bases de datos como Qdrant, Milvus o pgvector.
- Recuperación aumentada (RAG) en local: al ejecutarse con `llama.cpp` en CPU o GPU modesta, permite montar un pipeline RAG completamente offline sin depender de APIs externas de embeddings.
- Deduplicación y agrupación de documentos: los embeddings de 768 dimensiones permiten calcular similitud coseno entre documentos para detectar duplicados o agrupar temáticamente grandes corpus.
- Búsqueda multimodal con imágenes: combinando el backbone de texto con el proyector `mmproj-embeddinggemma-2-vision-f16.gguf`, se pueden generar embeddings de imágenes para búsqueda visual o búsqueda cruzada texto-imagen.
- Clasificación y filtrado de contenido: los vectores sirven como features de entrada para clasificadores ligeros (regresión logística, SVM) en tareas de moderación o etiquetado temático.
- Búsqueda en literatura biomédica: el autor valida el modelo sobre un corpus de 3.000 resúmenes de PubMed, lo que respalda su uso en recuperación de artículos científicos con consultas clínicas.
- Indexación de soporte al cliente: embeddings de tickets y conversaciones para enrutamiento automático y búsqueda de casos similares en bases de conocimiento.

## Benchmarks y rendimiento

El autor publica una evaluación de fidelidad de cuantización frente al modelo original en `float32` (vía SentenceTransformer), sobre un corpus de 3.000 documentos biomédicos de PubMed con 200 consultas reservadas y vectores de 768 dimensiones:

| Fichero | Cuantizacion | Tamano | Similitud coseno media vs. FP32 | Recall@10 | Recall@100 | GT10 en Top100 |
|---|---|---|---|---|---|---|
| `embeddinggemma-2-f32.gguf` | F32 | 1,1 GB | 1,000000 | 1,0000 | 0,9994 | 1,0000 |
| `embeddinggemma-2-f16.gguf` | F16 | 533 MB | 0,999999 | 0,9985 | 0,9966 | 1,0000 |
| `embeddinggemma-2-q8_0.gguf` | Q8_0 | 308 MB | 0,999885 | 0,9750 | 0,9823 | 1,0000 |
| `embeddinggemma-2-q4_k_m.gguf` | Q4_K_M | 186 MB | 0,992853 | 0,8385 | 0,8842 | 1,0000 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, MTEB u otros) para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB con Q4_K_M, 0,3 GB con Q8_0, 0,55 GB con F16 y 1,1 GB con F32, más el overhead de contexto (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo es lo bastante pequeño para ejecutarse íntegramente en CPU.
- Cabe holgadamente en cualquier GPU de consumo actual e incluso en sistemas integrados.
- Opciones de despliegue: `llama.cpp` (binario `llama-embedding`), y por extensión cualquier wrapper compatible con GGUF como Ollama o servidores basados en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño (271M parámetros) y la cuantización F16, se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato |
|---|---|---|---|---|---|
| EmbeddingGemma 2 (este GGUF) | 271M | 8.192 | 768 (Matryoshka a 128) | Apache 2.0 | GGUF |
| Modelos de embeddings de la familia BGE (m3) | no disponible | no disponible | no disponible | no disponible | safetensors/GGUF |
| Modelos de embeddings de la familia E5 | no disponible | no disponible | no disponible | no disponible | safetensors/GGUF |

No se dispone en la información proporcionada de datos de rendimiento comparativo con alternativas concretas; la comparativa anterior se limita a señalar la categoría. No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- El modelo es exclusivamente de extracción de características: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización Q4_K_M reduce el Recall@10 a 0,8385 frente al 1,0000 de F32; para aplicaciones de recuperación sensibles a la precisión conviene usar F16 o Q8_0.
- El proyector de visión incluido carece de codificador de audio (todos los tensores de audio fueron eliminados), por lo que no procesa audio.
- No se documentan sesgos específicos del modelo base en la información disponible; al ser multilingüe, puede heredar sesgos de los datos de entrenamiento originales de Google DeepMind.
- Riesgo de alucinación no aplica directamente al no generar texto, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados de los datos de entrenamiento.
- La evaluación de fidelidad se realizó únicamente sobre un corpus biomédico en inglés; el comportamiento en otros idiomas y dominios no está validado en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base original de Google DeepMind.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (5 de diciembre de 2026), lo que indica que es una conversión reciente y con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akkermansia/embeddinggemma-2-gguf
- Modelo base original: https://huggingface.co/google/embeddinggemma-2
