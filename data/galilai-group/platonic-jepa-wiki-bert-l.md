# galilai-group/platonic-jepa-wiki-bert-l

## Resumen

Platonic JEPA Wiki BERT-L es un codificador de texto de 334 millones de parámetros desarrollado por el grupo galilai-group y presentado en el artículo *Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data* (Balestriero y LeCun, 2026). Se trata de un ajuste fino de Google BERT-large uncased entrenado con el objetivo LeJEPA (una variante auto-supervisada de la Joint Embedding Predictive Architecture) sobre 10 millones de frases de Wikipedia en inglés, cada una acompañada de dos fotografías imaginadas por Qwen2.5-7B-Instruct a partir de la propia frase, a lo largo de unos 300 millones de muestras.

El modelo no resuelve una tarea generativa, sino un problema de investigación: la convergencia representacional. Su propósito es demostrar que un codificador puramente textual puede alinear su espacio latente con el de un codificador visual como DINOv2-g sin haber visto nunca una imagen. Con 334 millones de parámetros y una ventana de solo 64 tokens, es un componente experimental dentro de un pipeline multimodal más amplio, no un embedder de propósito general.

Es relevante ahora porque ofrece la mejor alineación reportada en el benchmark WIT-1024 del artículo (0,195 de vecindad mutua 10-NN con DINOv2-g), por encima de los 30 modelos de lenguaje evaluados, incluido Qwen2.5-72B (0,169). Su licencia Apache-2.0 y su formato estándar de `transformers` facilitan la reproducción de los experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-large), ajustado con objetivo LeJEPA auto-supervisado |
| Parametros totales | 334.092.288 (aproximadamente 335M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (truncado en el uso previsto) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; compatible con cuantizacion estándar de `transformers`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, aproximadamente 1,34 GB en fp32) más `mean.safetensors` opcional para centrado |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT-large con tokenizador uncased de BERT, inicializado desde los pesos de `google-bert/bert-large-uncased` (masked LM) y reentrenado con el objetivo LeJEPA. La innovación central es el paradigma JEPA aplicado al texto: en lugar de predecir tokens enmascarados, el modelo aprende a predecir representaciones en un espacio latente. El entrenamiento utiliza pares de "vistas" generadas por Qwen2.5-7B-Instruct, que imagina dos fotografías a partir de cada frase de Wikipedia, de modo que el codificador textual aprende una estructura latente compatible con la de un codificador visual.

El corpus de entrenamiento son 10 millones de frases de Wikipedia en inglés (CC BY-SA 4.0) con sus correspondientes vistas sintéticas (Apache-2.0), publicadas como `galilai-group/platonic-views-wikipedia-10m`, y el proceso total abarca unos 300 millones de muestras. No se documenta en la información disponible el uso de RLHF o DPO. El embedding se obtiene tomando el token `[CLS]` de la última capa con `add_pooling_layer=False`, y se ofrece un vector medio (`mean.safetensors`) para centrado opcional.

## Capacidades

- Extracción de características y embeddings de frases en inglés mediante el token `[CLS]` de la última capa.
- Alineación representacional con codificadores visuales (DINOv2-g) sin entrenamiento sobre pares imagen-texto reales.
- Soporte de búsqueda de vecinos más cercanos en espacio latente (evaluado con vecindad mutua 10-NN sobre WIT-1024).
- Evaluación en tareas MTEB de similitud semántica, clasificación, clustering, reranking, retrieval y clasificación de pares.
- No soporta tool calling ni function calling: es un encoder, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades multimodales nativas (visión o audio); su vínculo con imágenes es puramente representacional.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en convergencia representacional: usar el encoder para reproducir el benchmark WIT-1024 y medir la alineación mutua 10-NN con DINOv2-g, comparando con la variante base-size y con modelos de lenguaje de gran tamaño.
- Estudio de la hipótesis de representación platónica: servir como pieza de ablación en experimentos que analizan si distintas modalidades convergen a un espacio latente común sin datos pareados.
- Generación de embeddings de frases cortas en inglés: aprovechar la salida `[CLS]` truncada a 64 tokens para tareas de similitud semántica en dominios donde las frases son breves (titulares, pies de foto, consultas).
- Recuperación de vecinos en espacio latente: indexar representaciones y realizar búsquedas por similitud para análisis exploratorio de corpus de Wikipedia.
- Evaluación comparativa de encoders: incluirlo como línea base en estudios MTEB de similitud semántica, clasificación y clustering frente a otros encoders BERT.
- Reproducción de experimentos del artículo: integrarlo en el repositorio `platonic-reasoning` para validar los resultados de decodificación de pies de foto y las comparativas con el decodificador fotográfico.
- Docencia e investigación académica: emplearlo como ejemplo didáctico de entrenamiento auto-supervisado con vistas sintéticas generadas por un LLM.

## Benchmarks y rendimiento

| Benchmark | Este encoder | Platonic JEPA base-size |
|---|---|---|
| WIT-1024 mutual 10-NN, DINOv2-g (seed 0 / seed 1) | 0,195 / 0,195 | 0,188 |
| Flickr30k test R@1 (rotación, DINOv2-g) | 0,343 | 0,355 |
| MTEB STS | 61,7 | 62,3 |
| MTEB classification | 58,9 | 59,2 |
| MTEB clustering | 32,0 | 31,7 |
| MTEB reranking | 49,4 | 49,5 |
| MTEB retrieval | 12,3 | 13,6 |
| MTEB pair classification | 47,6 | 50,6 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en fp16/bf16: alrededor de 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve dada la escala; para lotes grandes se recomienda A100, H100 o RTX 4090. Para inferencia puntual basta una GTX 1650 o superior.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: `transformers` (referencia oficial), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles; también es viable exportarlo a ONNX o cuantizarlo con las herramientas estándar de `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder BERT-large de 64 tokens, la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Alineación WIT-1024 (10-NN con DINOv2-g) | MTEB STS | Licencia |
|---|---|---|---|---|---|
| Platonic JEPA Wiki BERT-L (este) | 335M | 64 tokens | 0,195 | 61,7 | Apache-2.0 |
| Platonic JEPA base-size | No disponible (menor que 335M) | 64 tokens | 0,188 | 62,3 | Apache-2.0 |
| Qwen2.5-72B (mejor de 30 LLM en el artículo) | 72B | No disponible en la ficha | 0,169 | No disponible | No disponible en esta ficha |
| BERT-large uncased (inicialización) | 340M | 512 tokens | No evaluado en el artículo | No disponible | Apache-2.0 |

La comparativa con BERT-large uncased es relevante porque comparte arquitectura e inicialización, pero el objetivo de entrenamiento difiere por completo: BERT-large es un masked LM de propósito general, mientras que este modelo está especializado en alineación representacional.

## Limitaciones y advertencias

- No es un embedder de frases competitivo para uso general; el propio autor recomienda la variante base-size para embeddings y decodificación de pies de foto.
- Es "ciego al color" como su ancla representacional, según la model card.
- Solo procesa inglés y trunca la entrada a 64 tokens, lo que limita su uso a frases cortas.
- Es tres veces más grande que la variante base-size a cambio de una mejora pequeña en alineación (0,195 frente a 0,188).
- El decodificador fotográfico entrenado a través de este encoder obtiene peor resultado (CIDEr 85,9 en test COCO frente a 92,0 con la variante base-size, ambos con 3 haces y 32 muestras).
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero las vistas sintéticas generadas por Qwen2.5-7B-Instruct pueden introducir sesgos del generador en el espacio latente aprendido.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento combinan Wikipedia (CC BY-SA 4.0) y vistas sintéticas (Apache-2.0); conviene revisar las obligaciones de atribución de la CC BY-SA si se redistribuyen derivados.
- Para producción, verificar que la tarea objetivo esté dentro del dominio de frases cortas en inglés; no es adecuado para documentos largos ni para generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galilai-group/platonic-jepa-wiki-bert-l
- Repositorio de código: https://github.com/galilai-group/platonic-reasoning
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/galilai-group/platonic-reasoning
- Colección de modelos Platonic Reasoning: https://huggingface.co/collections/galilai-group/platonic-reasoning-6b0b044858bd6cabd5247b07
- Artículo (arXiv:2611.41696): https://arxiv.org/abs/2611.41696
- Dataset de vistas: https://huggingface.co/datasets/galilai-group/platonic-views-wikipedia-10m
- Modelo base: https://huggingface.co/google-bert/bert-large-uncased
- Modelo relacionado (captioner con variante base-size): https://huggingface.co/galilai-group/platonic-captioner-photo
