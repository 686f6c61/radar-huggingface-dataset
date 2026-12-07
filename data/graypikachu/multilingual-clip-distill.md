# GrayPikachu/multilingual-clip-distill

## Resumen

multilingual-clip-distill (también denominado Visual TriKD v2) es una familia de codificadores de texto CLIP multilingües y compactos, destilados por el autor GrayPikachu para realizar recuperación imagen-texto (image-text retrieval) en dispositivos móviles y de escritorio sin conexión. El modelo no es un CLIP completo, sino únicamente el *text encoder*: produce embeddings de 512 dimensiones L2-normalizados alineados con el espacio visual de `openai/clip-vit-base-patch32`, de modo que se pueden comparar directamente con embeddings de imagen generados por el CLIP original.

El repositorio incluye tres variantes de distinto tamaño (29,4M, 117,7M y 277,8M de parámetros), cada una basada en un backbone multilingüe distinto (`rubert-tiny2`, `paraphrase-multilingual-MiniLM-L12-v2` y `xlm-roberta-base`). Para cada variante se ofrecen pesos en formato ONNX con cuantización dinámica INT8, ONNX en FP32 y un checkpoint PyTorch, además de los ficheros de tokenizer para carga autónoma con `transformers.AutoTokenizer`.

La relevancia actual del modelo radica en su orientación a despliegue en el borde: la variante INT8 más pequeña ocupa 28,1 MB y reporta latencias de 2–4 ms en un Xiaomi Redmi Note 10S, lo que permite búsqueda semántica multimodal offline en Android. El modelo cubre nueve idiomas declarados (inglés, ruso, bielorruso, italiano, español, polaco, chino, turco y coreano) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de texto (tipo BERT/RoBERTa) destilado en el espacio CLIP ViT-B/32; tres backbones: `cointegrated/rubert-tiny2`, `paraphrase-multilingual-MiniLM-L12-v2`, `FacebookAI/xlm-roberta-base` |
| Parametros totales | 29,4M (rubert-tiny2), 117,7M (minilm-l12-multi-eu), 277,8M (xlmr-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan `max_length=64`) |
| Tipos de cuantizacion | INT8 dinámica (ONNX); FP32 (ONNX y PyTorch) |
| Idiomas soportados | en, ru, be, it, es, pl, zh, tr, ko |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 y FP32), PyTorch checkpoint (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto transformer que se entrena mediante destilación de conocimiento desde el codificador de texto de `openai/clip-vit-base-patch32`. La técnica propietaria se denomina Visual TriKD v2 (destilación de conocimiento triple con señal visual) y su objetivo es que el estudiante reproduzca el espacio de embeddings de 512 dimensiones del profesor CLIP, de forma que sus salidas sean directamente comparables con los embeddings de imagen del CLIP original. Los embeddings resultantes se L2-normalizan, lo que permite usar similitud coseno o producto escalar para la recuperación.

Cada variante parte de un backbone multilingüe preentrenado distinto, lo que explica las diferencias de rendimiento por idioma: `minilm-l12-multi-eu` es el más equilibrado en multilingüismo, `xlmr-base` destaca en bielorruso y `rubert-tiny2` prioriza tamaño y latencia. El autor publica en el repositorio de GitHub el pipeline de entrenamiento, los estudios de ablación y el informe técnico completo, aunque la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La cuantización INT8 dinámica reduce el tamaño de los pesos 3,98 veces con una caída mínima de Recall@1 según los datos reportados.

## Capacidades

- Generación de embeddings de texto de 512 dimensiones alineados con el espacio visual de CLIP ViT-B/32.
- Recuperación imagen-texto y texto-imagen (image-text retrieval) mediante similitud de embeddings.
- Búsqueda semántica multilingüe en nueve idiomas: inglés, ruso, bielorruso, italiano, español, polaco, chino, turco y coreano.
- Inferencia en CPU con ONNX Runtime, incluida cuantización INT8 para dispositivos móviles Android.
- Carga autónoma del tokenizer mediante `transformers.AutoTokenizer`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión directa, audio ni modo de pensamiento: es exclusivamente un codificador de texto para recuperación multimodal.
- Capacidad zero-shot parcial: el backbone `minilm-l12-multi-eu` reporta 56,0% de Recall@1 en chino sin entrenamiento específico en ese idioma.

## Casos de uso

- Búsqueda de imágenes por descripción textual en apps móviles: el modelo genera el embedding del texto de consulta en 2–8 ms en CPU móvil (variante INT8) y se compara contra embeddings de imagen precalculados con CLIP ViT-B/32, permitiendo búsqueda offline sin servidor.
- Etiquetado y organización automática de fototecas: se indexan las imágenes con el codificador visual de CLIP y se consultan con descripciones en cualquiera de los nueve idiomas soportados para agrupar o filtrar fotos.
- Moderación y filtrado de contenido multimodal: comparar descripciones textuales con imágenes de referencia para detectar coincidencias semánticas en pipelines de revisión.
- Recuperación en catálogos de comercio electrónico: búsqueda de productos por descripción en varios idiomas (español, italiano, polaco, turco, etc.) usando un único índice de embeddings visuales.
- Asistentes de accesibilidad: descripción texto-a-imagen invertida para localizar imágenes a partir de comandos de voz transcritos, con latencia baja en dispositivos de gama media.
- Sistemas de recomendación visual: calcular similitud entre el texto de preferencias del usuario y un corpus de imágenes para ordenar resultados, aprovechando el tamaño reducido de la variante `rubert-tiny2` (28,1 MB INT8) en entornos con memoria limitada.
- Indexación multilingüe en aplicaciones de archivo y documentación: recuperar capturas, diagramas o figuras a partir de consultas en ruso, bielorruso o chino sin necesidad de un servidor GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark XTD-10 (Recall@1, %, 1000 escenas):

| Subcarpeta | Backbone | Params | Tamano INT8 | Tamano FP32 | EN | RU | BE | ZH (zero-shot) | Latencia Redmi Note 10S |
|---|---|---|---|---|---|---|---|---|---|
| `rubert-tiny2/` | `cointegrated/rubert-tiny2` | 29,4M | 28,1 MB | 111,7 MB | 58,5% | 48,9% | 6,5% | 0,1% | 2–4 ms |
| `minilm-l12-multi-eu/` | `paraphrase-multilingual-MiniLM-L12-v2` | 117,7M | 112,9 MB | 449,3 MB | 60,8% | 54,1% | 28,5% | 56,0% | 4–8 ms |
| `xlmr-base/` | `FacebookAI/xlm-roberta-base` | 277,8M | 265,8 MB | 1060,2 MB | 58,7% | 50,6% | 36,6% | 42,3% | 8–15 ms |

Tras la cuantización INT8, el autor reporta una reducción de pesos de 3,98 veces con una caída mínima de Recall@1 (48,8% en RU para `rubert-tiny2`; 53,0% en RU y 55,0% en ZH para `minilm-l12-multi-eu`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; los modelos están pensados para CPU. En GPU, los tamaños FP32 van de 111,7 MB a 1060,2 MB, por lo que caben en cualquier GPU con más de 2 GB de VRAM.
- GPU recomendadas: no son necesarias; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutar las variantes FP32 sin problema. Para INT8 en CPU, basta con un procesador móvil de gama media (el autor cita un Xiaomi Redmi Note 10S).
- Cabe en GPU consumer: sí, todas las variantes, incluidas las de mayor tamaño.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado en la model card), PyTorch con los checkpoints `.pt`, y carga del tokenizer con `transformers`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2–4 ms (rubert-tiny2 INT8), 4–8 ms (minilm-l12-multi-eu INT8) y 8–15 ms (xlmr-base INT8) en un Redmi Note 10S. El throughput no está reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `GrayPikachu/multilingual-clip-distill` (minilm-l12-multi-eu) | 117,7M | no disponible | 9 | MIT | ONNX INT8/FP32, PyTorch | Codificador de texto destilado, alineado a CLIP ViT-B/32 |
| `openai/clip-vit-base-patch32` | ~151M (total, texto+visión) | 77 tokens | principalmente inglés | MIT | PyTorch, ONNX | CLIP completo original; no multilingüe |
| `sentence-transformers/clip-ViT-B-32-multilingual-v1` | no disponible | no disponible | multilingüe | Apache 2.0 | PyTorch, ONNX | Codificador de texto multilingüe para CLIP ViT-B/32, alternativa directa |

La comparativa con `clip-ViT-B-32-multilingual-v1` es la más pertinente por tratarse de un codificador de texto multilingüe para el mismo espacio visual; sin embargo, no se dispone de datos de rendimiento de ese modelo en la información proporcionada para establecer una comparación cuantitativa. No se dispone de datos de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- El modelo es solo el codificador de texto: requiere un codificador visual compatible (CLIP ViT-B/32) para realizar recuperación imagen-texto; no procesa imágenes por sí mismo.
- Rendimiento muy desigual por idioma: bielorruso cae al 6,5% de Recall@1 en `rubert-tiny2` y el chino es prácticamente nulo (0,1%) en esa variante; solo `minilm-l12-multi-eu` ofrece resultados aceptables en chino (56,0%).
- La longitud de contexto no está documentada; los ejemplos usan `max_length=64`, por lo que textos largos pueden truncarse y perder información.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de recuperaciones irrelevantes por desalineación de embeddings en idiomas o dominios poco representados.
- No se documentan sesgos específicos del dataset de entrenamiento ni la composición de este, lo que dificulta evaluar sesgos de género, culturales o geográficos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del benchmark XTD-10.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- Las latencias reportadas corresponden a un único dispositivo (Xiaomi Redmi Note 10S) y no se han verificado en otros hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrayPikachu/multilingual-clip-distill
- Repositorio GitHub (código, pipeline de entrenamiento, ablaciones e informe técnico): https://github.com/GreyPikachu/multilingual-clip-distill
- Backbone `cointegrated/rubert-tiny2`: https://huggingface.co/cointegrated/rubert-tiny2
- Backbone `paraphrase-multilingual-MiniLM-L12-v2`: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Backbone `FacebookAI/xlm-roberta-base`: https://huggingface.co/FacebookAI/xlm-roberta-base
- CLIP de referencia `openai/clip-vit-base-patch32`: https://huggingface.co/openai/clip-vit-base-patch32
