# luxfi/zen-embedding-8B

## Resumen

Zen Embedding 8B es un modelo de embeddings densos de texto publicado por Zen LM, proyecto co-desarrollado por Hanzo AI y la Zoo Labs Foundation, y distribuido en el repositorio `luxfi/zen-embedding-8B` como edición orientada a la red Lux Network. Su tarea principal es la extracción de características (`feature-extraction`): convierte textos en vectores densos para búsqueda semántica, recuperación aumentada por generación (RAG) e indexación vectorial. Derivado mediante ajuste fino del maestro canónico `zenlm/zen-embedding-8B`, se publica con 7.567.295.488 parámetros de pesos completos y un tamaño de repositorio de 15,1 GB en formato safetensors.

El modelo se apoya en la arquitectura Qwen3, según las etiquetas del Hub, y se integra en el ecosistema `sentence-transformers`, por lo que puede cargarse directamente con `SentenceTransformer("luxfi/zen-embedding-8B")`. Está etiquetado exclusivamente para inglés y chino (`en`, `zh`) y se distribuye bajo licencia Apache-2.0. El repositorio también declara compatibilidad con Text Embeddings Inference y con `endpoints_compatible`.

Es relevante ahora porque amplía la oferta de modelos de embedding abiertos de escala 8B, un tamaño que permite mayor calidad de representación que los modelos de embedding tradicionales de 300M-600M parámetros, a cambio de requisitos de cómputo y memoria considerablemente mayores. El repositorio no registra todavía descargas ni likes y no incluye cifras de benchmark ni detalles de entrenamiento en la model card, por lo que su evaluación en producción debe basarse en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (etiqueta `qwen3` del Hub); no disponible el detalle exacto de capas y dimensiones de embedding |
| Parametros totales | 7.567.295.488 (7,57 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se distribuyen en safetensors (no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 15,1 GB) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un transformer denso asociado a la familia Qwen3 (etiqueta `qwen3` en el Hub), especializado en generación de embeddings de oración. Se trata de un ajuste fino del modelo base `zenlm/zen-embedding-8B` (`base_model_relation: finetune`), publicado como "Lux Network Edition" para nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain según la model card. No se detalla en la información proporcionada la dimensión de los vectores de salida, la estrategia de pooling, si se aplica normalización de embeddings ni la arquitectura de cabezas adicionales.

Tampoco se han publicado en la model card datos sobre el corpus de entrenamiento (número de tokens, composición del dataset, proporción de datos en inglés y chino), ni si hubo fases de ajuste supervisado, RLHF o DPO. No se documentan innovaciones técnicas específicas como atención lineal, decodificación especulativa u otras optimizaciones; la model card se limita a describir la finalidad del modelo (búsqueda semántica, RAG e indexación vectorial) y su uso mediante `sentence-transformers`.

## Capacidades

- Generación de embeddings densos de texto para búsqueda semántica y similitud entre documentos.
- Recuperación aumentada por generación (RAG): representación de consultas y pasajes para motores de recuperación.
- Indexación vectorial a escala para bases de datos vectoriales (colecciones de documentos, catálogos, corpus técnicos).
- Extracción de características (`feature-extraction`) como tarea de pipeline declarada.
- Soporte multilingüe limitado a inglés y chino (`en`, `zh`).
- Integración directa con la librería `sentence-transformers` mediante `SentenceTransformer`.
- Compatibilidad declarada con Text Embeddings Inference (TEI) y con inferencia verificable on-chain en nodos Lux Network (atestación post-cuántica según la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido; es un modelo exclusivamente de embeddings, no generativo de texto.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y guías en inglés o chino y recuperar fragmentos relevantes para una consulta del usuario mediante similitud vectorial. El tamaño de 8B permite representaciones más ricas que modelos de embedding pequeños en dominios especializados.
- RAG sobre bases de conocimiento corporativas: generar embeddings de pasajes y de preguntas para alimentar un pipeline de recuperación que suministre contexto a un LLM generador, con la ventaja de una licencia Apache-2.0 que facilita el despliegue comercial.
- Indexación vectorial de catálogos de productos: convertir descripciones de producto en embeddings para búsqueda por lenguaje natural y recomendaciones por similitud, siempre que el catálogo esté en inglés o chino.
- Deduplicación y agrupación de documentos: calcular embeddings de grandes colecciones de textos para detectar duplicados cercanos o agrupar documentos por tema mediante clustering sobre los vectores.
- Moderación y clasificación semántica: usar la similitud con textos de referencia etiquetados para clasificar contenido por categoría sin necesidad de un modelo generativo.
- Inferencia verificable en nodos Lux Network: según la model card, el modelo está pensado para nodos L0/L1 de Lux Network con atestación post-cuántica e inferencia verificable on-chain, lo que permite integrar la generación de embeddings en flujos con requisitos de auditoría criptográfica.
- Filtrado previo en pipelines de recuperación: como primera etapa de recuperación densa antes de un re-ranking con un cross-encoder, reduciendo el coste computacional del re-ranking al limitar los candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 15-16 GB solo para los pesos (7,57B parámetros × 2 bytes), más memoria para activaciones y batch; en la práctica se recomienda al menos 20-24 GB de VRAM para inferencia cómoda.
- En cuantización de 8 bits: aproximadamente 8 GB para los pesos, aunque la model card no publica variantes cuantizadas oficiales; habría que cuantizar el modelo con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; RTX 4090 (24 GB) es viable en fp16 con batches moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16; en GPUs de 12-16 GB requeriría cuantización a 8 bits o inferencia en CPU con llama.cpp/GGUF, opción no documentada por el autor.
- Opciones de despliegue: `sentence-transformers` (vía Python), Text Embeddings Inference (TEI, compatibilidad declarada en el Hub) y endpoints compatibles; no se documentan instrucciones para vLLM, llama.cpp u Ollama al tratarse de un modelo de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-embedding-8B | 7,57B | No disponible | en, zh | Apache-2.0 | Hugging Face (repositorio publicado, 0 descargas) |
| zenlm/zen-embedding-8B (modelo base) | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| Otras alternativas de embedding de escala 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado solo en inglés y chino, es previsible un rendimiento deficiente en otros idiomas, incluido el castellano.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se traslada a la calidad de la recuperación (falsos positivos por similitud semántica) que debe validarse en cada caso de uso.
- Limitación de idiomas: la model card declara únicamente `en` y `zh`; no hay evidencia de soporte multilingüe general.
- Longitud de contexto no documentada: no se especifica la ventana máxima de entrada, lo que dificulta planificar el troceado de documentos largos.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por si incluyen atribuciones o condiciones adicionales.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación de entrenamiento; el modelo base es de terceros (`zenlm/zen-embedding-8B`) y esta versión es un ajuste fino de la edición Lux Network.
- Tamaño del repositorio (15,1 GB) y de los pesos (7,57B parámetros): requiere infraestructura de inferencia considerable y no es adecuado para entornos con VRAM limitada sin cuantización.
- Advertencia de procedencia: la model card incluye referencias a atestación post-cuántica e inferencia verificable on-chain; estas afirmaciones provienen del autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-embedding-8B
- Modelo base: https://huggingface.co/zenlm/zen-embedding-8B
- Colección de embeddings de Zen LM: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
