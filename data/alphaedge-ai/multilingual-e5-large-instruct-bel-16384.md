# alphaedge-ai/multilingual-e5-large-instruct-bel-16384

## Resumen

`multilingual-e5-large-instruct-bel-16384` es un modelo de embeddings de frases (sentence-transformers) derivado de `intfloat/multilingual-e5-large-instruct` mediante la técnica de *trimming* de vocabulario, especializado en bielorruso. Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 250.037 tokens a 16.384 (una reducción del 93,44%), lo que se traduce en un 42,73% menos de parámetros: pasa de 559.890.432 a 320.665.600. El objetivo es ofrecer un encoder más ligero y con menor huella de memoria para tareas de similitud semántica y recuperación de información en bielorruso.

El modelo conserva la arquitectura y los pesos del E5 original (familia XLM-RoBERTa) y solo recorta la matriz de embeddings y la cabeza de salida a los tokens realmente frecuentes en bielorruso, seleccionados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No es un modelo generativo: produce vectores densos para búsqueda semántica, clustering, reranking y RAG.

Es relevante para desarrolladores que necesiten un encoder multilingüe de tamaño contenido desplegable en CPU o GPU modesta, con licencia MIT y compatibilidad con `sentence-transformers` y Text Embeddings Inference. La contrapartida es clara: al eliminar tokens de otras lenguas, su rendimiento fuera del bielorruso se degrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, familia E5) |
| Parametros totales | 320.665.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base E5 soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de sentence-transformers, no documentada) |
| Idiomas soportados | bielorruso (be); otras lenguas degradadas por el recorte de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, heredado de `intfloat/multilingual-e5-large-instruct`. La intervención consiste en el recorte (*trimming*) del vocabulario: se conservan 16.384 tokens considerados relevantes para el bielorruso y se eliminan el resto de los 250.037 originales. Esto reduce la matriz de embeddings y la proyección de salida, que en modelos encoder de vocabulario grande suponen una fracción significativa de los parámetros totales.

La selección de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en bielorruso. No se realizó un reentrenamiento completo: los pesos del transformer se conservan y solo se ajusta la dimensión del vocabulario, por lo que el modelo mantiene el comportamiento del E5 original en las lenguas cubiertas por los tokens conservados. El modelo base E5 se entrenó con objetivos de contraste y datos multilingües, e incluye variantes *instruct* con instrucciones prefijadas para tareas de retrieval; esta ficha no dispone de detalles adicionales sobre el proceso de entrenamiento original más allá de la referencia al paper arXiv:2402.05672.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), con prefijos de instrucción heredados del E5 instruct.
- Búsqueda semántica y ranking de documentos en bielorruso.
- Clustering y deduplicación de textos bielorrusos.
- Reranking dentro de pipelines RAG.
- Compatibilidad con `sentence-transformers` y con Text Embeddings Inference (endpoints compatibles).
- No soporta generación de texto, tool calling, agentes ni visión: es exclusivamente un encoder.
- Capacidad multilingüe reducida: el recorte de vocabulario limita el rendimiento fuera del bielorruso.

## Casos de uso

- Búsqueda semántica en corpus bielorrusos: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar pasajes relevantes en un motor vectorial; el tamaño reducido (0,6 GB de repo) abarata el almacenamiento de vectores y el despliegue.
- RAG sobre documentación en bielorruso: usar el modelo como retriever en un pipeline de generación aumentada, con la ventaja de que el encoder cabe en CPU y no compite por VRAM con el modelo generativo.
- Deduplicación de datasets bielorrusos: calcular embeddings y agrupar por similitud coseno para eliminar near-duplicates en corpus de entrenamiento o crawls web.
- Clasificación de textos por similitud a prototipos: asignar etiquetas comparando el embedding del texto con embeddings de frases de referencia, útil para moderación o triaje de tickets en bielorruso.
- Reranking en motores de búsqueda: reordenar los resultados de un retriever léxico (BM25) con similitud semántica, mejorando la precisión en consultas coloquiales.
- Sistemas de recomendación de contenido: representar artículos o noticias en bielorruso y recomendar por similitud temática sin depender de metadatos.
- Despliegue en entornos con recursos limitados: al tener 320 M de parámetros y licencia MIT, es viable en servidores sin GPU o en GPUs de gama baja para servicios de embeddings a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de tamaño (reducción de vocabulario del 93,44% y de parámetros del 42,73%) y afirma que el modelo "debería comportarse de forma similar al original" en bielorruso, sin cifras de MMLU, MTEB ni retrieval.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 1,3 GB (320 M parámetros × 4 bytes) más overhead de activaciones; en FP16, unos 0,65 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para throughput alto, una RTX 4090, A10 o A100 ofrecen latencias muy bajas, pero el cuello de botella no es la VRAM.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más (GTX 1650, RTX 3060, etc.).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints compatibles del Hub; también puede servirse con ONNX Runtime o cuantizarse a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-bel-16384 | 320.665.600 | no disponible | be (recortado) | MIT | Versión trimmed del E5 large instruct |
| intfloat/multilingual-e5-large-instruct | 559.890.432 | no disponible | multilingüe | MIT | Modelo base, mayor vocabulario y cobertura |
| intfloat/multilingual-e5-large | 559.890.432 | no disponible | multilingüe | MIT | Variante no instruct del E5 large |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingüe | MIT | Alternativa más ligera de la familia E5 |

La comparativa se limita a la familia E5 por ser el origen directo del modelo; no se dispone de benchmarks para contrastar rendimiento con alternativas especializadas en bielorruso.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en lenguas distintas del bielorruso; no debe usarse como encoder multilingüe general.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de falsos positivos en similitud si los textos contienen tokens eliminados del vocabulario.
- No se han publicado evaluaciones de retrieval ni MTEB para esta variante; la afirmación de "rendimiento similar al original" no está cuantificada.
- La longitud máxima de contexto no está documentada en la model card; conviene verificar la configuración del tokenizer antes de usarlo con textos largos.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Al ser un encoder, no sustituye a un LLM generativo; debe combinarse con otro modelo para tareas de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-bel-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
