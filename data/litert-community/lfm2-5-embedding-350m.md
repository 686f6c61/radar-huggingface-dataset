# litert-community/LFM2.5-Embedding-350M

## Resumen

LFM2.5-Embedding-350M es un modelo de embeddings denso (bi-encoder) desarrollado por LiquidAI y convertido a LiteRT por la comunidad litert-community para su ejecución en dispositivo (on-device). Se trata de un modelo de 350 millones de parámetros construido sobre la columna vertebral híbrida LFM2, que combina convoluciones cortas con compuerta (gated short-convolutions) y atención con consultas agrupadas (grouped-query attention). Genera un vector de 1024 dimensiones por texto, con pooling CLS y normalización L2 ya integrados en el grafo, pensado para recuperación de información, búsqueda semántica y RAG completamente offline sobre CPU.

El modelo soporta 11 idiomas (inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano) y una longitud máxima de contexto de 512 tokens. Su relevancia actual radica en que permite desplegar pipelines de embeddings sin conexión ni GPU, con variantes cuantizadas en int8 que ocupan 371 MB y se ejecutan en móviles y equipos de escritorio con latencias de 19 a 33 ms por texto.

La distribución incluye archivos `.tflite` (runtime LiteRT) y `.litertlm` (runtime LiteRT-LM con EmbeddingEngine desde la versión 0.17.0), con firmas estáticas para 64, 128, 256 y 512 tokens cuyo vector de salida es bit a bit idéntico independientemente de la firma elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso sobre LFM2 híbrido (convoluciones cortas con compuerta + grouped-query attention) |
| Parametros totales | 350M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 dynamic-range (linears + embedding, convs en float) y fp16 |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko (11 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine) |
| Dimension de embedding | 1024 (normalizado L2, pooling CLS) |
| Firmas disponibles | embed_64, embed_128, embed_256, embed_512 (batch-1, shapes estáticas) |
| Tamano del repo | 5.6 GB |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso construido sobre el backbone LFM2 de LiquidAI, una arquitectura híbrida que alterna convoluciones cortas con compuerta y capas de atención con consultas agrupadas (GQA). La conversión a LiteRT mantiene la arquitectura sin modificaciones: se ha verificado que un modelo PyTorch convertido con `litert_torch.convert` coincide con el original con un error de 4e-7 en un Galaxy S26.

El pipeline de inferencia integra en el propio grafo el pooling CLS (se extrae el vector del token en posición 0) y la normalización L2, de modo que el producto escalar entre dos vectores equivale directamente a la similitud coseno. El modelo emplea prompts asimétricos con espacio final: `query: ` para consultas y `document: ` para pasajes, tal como se define en el `config_sentence_transformers.json` del repositorio base. El relleno (padding) se anula dentro del grafo antes de la convolución corta y se enmascara en la atención, lo que garantiza que el vector resultante sea bit a bit idéntico independientemente de la firma de longitud utilizada (64, 128, 256 o 512 tokens).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones, normalizados L2, para similitud semántica y recuperación.
- Búsqueda semántica y recuperación densa (dense retrieval) con prompts asimétricos query/document.
- Soporte de 11 idiomas: inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano.
- Ejecución completamente offline en CPU, sin necesidad de GPU ni conexión de red.
- Inferencia por lotes (batch) mediante `compute_embedding_batch` en el EmbeddingEngine de LiteRT-LM.
- Estrategias de gestión de desbordamiento de entrada: truncado (`TRUNCATE`) o troceado con promedio (`CHUNK_AND_AVERAGE`).
- Reducción opcional de dimensionalidad de salida (por ejemplo, `output_size=256` conserva las primeras 256 dimensiones).
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica offline en aplicaciones móviles: el modelo se ejecuta en CPU de teléfonos (22-33 ms por texto en un Galaxy S26) y permite indexar y consultar documentos locales sin conexión, usando los prefijos `query: ` y `document: ` para maximizar la precisión de recuperación.
- RAG en dispositivos con recursos limitados: con la variante int8 de 371 MB y un pico de memoria de 1,2 GiB, se puede integrar un pipeline completo de recuperación aumentada por generación en un móvil o portátil sin GPU, alimentando a un LLM local con los pasajes más relevantes.
- Atención al cliente multilingüe: los 11 idiomas soportados permiten enrutar consultas de usuarios hacia bases de conocimiento o FAQ internas mediante similitud coseno entre el embedding de la consulta y los de los documentos, con contexto de hasta 512 tokens por fragmento.
- Deduplicación y agrupación de documentos: el vector de 1024 dimensiones permite calcular similitud entre textos para eliminar duplicados en corpus de noticias, tickets de soporte o registros de CRM, ejecutándose en el propio dispositivo donde residen los datos.
- Clasificación y moderación de contenido: los embeddings sirven como características de entrada para clasificadores ligeros (regresión logística, kNN) que detectan spam, toxicidad o categorías temáticas sin enviar datos a servicios externos.
- Búsqueda en bases de conocimiento técnicas: con 512 tokens de contexto por fragmento, se pueden indexar documentación de API, manuales o código y recuperar los fragmentos más relevantes para un desarrollador mediante consultas en lenguaje natural.
- Sistemas de recomendación basados en contenido: comparar el embedding de un artículo con el de los ítems del catálogo permite generar recomendaciones por similitud semántica sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

Resultados medidos frente a la referencia PyTorch fp32 (`Lfm2BidirectionalModel` + CLS + normalize) sobre las mismas entradas:

| Variante | STS17 Spearman (11 pares) | NanoSciFact nDCG@10 | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia) | 0.6720 | 0.8540 | 0.920 | 0.780 |
| fp16 | 0.6720 | 0.8540 | 0.920 | 0.780 |
| int8 (wi8fc) | 0.6721 | 0.849 | no disponible | no disponible |

La variante fp16 es bit a bit idéntica a la referencia en todas las métricas. La variante int8 mantiene una degradación mínima (0.6721 frente a 0.6720 en STS17; 0.849 frente a 0.8540 en NanoSciFact nDCG@10).

Rendimiento medido (CPU, texto único, conjunto de comprobación de 10 textos de 6-70 tokens, mediana):

| Dispositivo | Runtime | Inicialización | Por texto |
|---|---|---|---|
| Galaxy S26 (SM-S942Q, Android 16) | litertlm-android 0.17.0, Kotlin EmbeddingEngine | 1.86 s | 22-33 ms |
| Mac (M4 Max) | litert-lm 0.17.0, Python | 0.3 s | 19 ms (wi8fc) / 28 ms (fp16) |

## Requisitos de hardware

- VRAM/memoria para inferencia: la variante int8 (wi8fc) requiere un pico de 1,2 GiB de memoria; la variante fp16 necesita 5,8 GiB de pico (carga en un iPhone de 12 GB pero con ese consumo elevado).
- GPU: no requiere GPU; está diseñado para ejecución en CPU. No se especifican GPU recomendadas en la información disponible.
- Cabe en GPU de consumo: no aplica como requisito; el modelo está orientado a CPU en dispositivos móviles y de escritorio.
- Opciones de despliegue: runtime LiteRT (`.tflite`), LiteRT-LM EmbeddingEngine ≥ 0.17.0 (Python con `pip install litert-lm>=0.17.0`, C y Kotlin con `com.google.ai.edge.litertlm:litertlm-android:0.17.0`, que requiere un proyecto Kotlin 2.4).
- Latencia y throughput: 22-33 ms por texto en Galaxy S26 con int8; 19 ms (wi8fc) y 28 ms (fp16) por texto en Mac M4 Max. Tiempo de inicialización de 1,86 s en Galaxy S26 y 0,3 s en Mac M4 Max.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es `LiquidAI/LFM2.5-Embedding-350M`, del que esta conversión LiteRT hereda pesos y comportamiento numérico (fp16 bit a bit idéntico a la referencia PyTorch).

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Embedding-350M | 350M | 512 tokens | 1024 | lfm1.0 | tflite, litertlm |
| LiquidAI/LFM2.5-Embedding-350M | 350M | 512 tokens | 1024 | lfm1.0 | safetensors (PyTorch) |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Longitud máxima de contexto de 512 tokens: las entradas más largas producen error por defecto; es necesario activar `TRUNCATE` o `CHUNK_AND_AVERAGE` en `EmbeddingOptions`.
- Los prompts asimétricos deben incluir el espacio final exacto (`query: ` y `document: `); si no coinciden con el `config_sentence_transformers.json` del repositorio base, los resultados se degradan silenciosamente.
- El pooling CLS y la normalización L2 ya están integrados en el grafo: no deben aplicarse de nuevo, o la similitud coseno será incorrecta.
- En la ruta `.litertlm`, la opción `insert_special_tokens` debe mantenerse en su valor por defecto (`True`); desactivarla devuelve vectores incorrectos porque el tokenizador del runtime no ejecuta el post-procesador propio del tokenizador.
- Las firmas aceptan únicamente batch-1 con formas estáticas: `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]`.
- La licencia lfm1.0 es de tipo "other": deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar en producción.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación (el modelo no genera texto, solo embeddings).
- El tamaño del repositorio (5.6 GB) incluye todas las variantes; conviene descargar solo el archivo necesario para el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Embedding-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- Medición de LiteRT en Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
