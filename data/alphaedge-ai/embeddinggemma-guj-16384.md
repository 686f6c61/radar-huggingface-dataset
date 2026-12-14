# alphaedge-ai/embeddinggemma-guj-16384

## Resumen

embeddinggemma-guj-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por el usuario alphaedge-ai y optimizado específicamente para el idioma guyaratí (código `gu`). Se ha obtenido mediante la técnica de "trimming", que reduce el vocabulario original de 262.144 tokens a solo 16.384 tokens, lo que supone una reducción del 93,75% en el tamaño del vocabulario y del 61,36% en el número de parámetros (de 307,6 millones a 118,8 millones).

El modelo conserva la arquitectura Gemma 3 de texto del modelo base y está pensado para tareas de similitud semántica y recuperación de información en guyaratí, con una huella mucho menor que el original. Es relevante porque permite desplegar un modelo de embeddings multilingüe de calidad en entornos con recursos limitados, reduciendo el coste de almacenamiento e inferencia sin perder la capacidad de representar texto en ese idioma.

La reducción de vocabulario se realizó a partir de 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, seleccionando los tokens más relevantes para el guyaratí. El modelo se distribuye en formato safetensors y es compatible con la librería sentence-transformers y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 de texto (transformer decoder) |
| Parametros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relación `quantized`) |
| Idiomas soportados | guyaratí (`gu`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura Gemma 3 de texto. La innovación principal de esta variante es el proceso de trimming: se analizaron 200.000 textos en guyaratí del dataset lbourdois/fineweb-2-trimming para identificar qué tokens del vocabulario original de 262.144 eran realmente relevantes para ese idioma. A continuación se recortó el vocabulario a 16.384 tokens, eliminando las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida, lo que redujo el número de parámetros de 307,6 millones a 118,8 millones.

No se dispone de información sobre el número de tokens de entrenamiento adicionales, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste con RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal; el modelo hereda las características del modelo base, pero la model card no las describe.

## Capacidades

- Generación de embeddings de frases y documentos en guyaratí para tareas de similitud semántica.
- Recuperación de información y ranking de documentos mediante similitud coseno entre embeddings de consulta y de documento.
- Soporte de la API de sentence-transformers (`encode_query`, `encode_document`, `similarity`).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingües limitadas al guyaratí (el vocabulario reducido está optimizado para ese idioma).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en guyaratí: el modelo permite indexar documentos en guyaratí y recuperar los más relevantes para una consulta mediante similitud de embeddings, con un tamaño de modelo reducido que facilita el despliegue en servidores modestos.
- Sistemas de recomendación de contenido: se pueden generar embeddings de artículos, noticias o productos en guyaratí y calcular similitudes para sugerir contenido relacionado.
- Clasificación de textos por similitud: comparando el embedding de un texto con embeddings de referencia de cada categoría se puede clasificar documentación en guyaratí sin entrenar un clasificador específico.
- Deduplicación de documentos: calcular la similitud entre embeddings de documentos permite detectar duplicados o near-duplicates en corpus en guyaratí.
- Búsqueda en bases de conocimiento internas: integrar el modelo en un pipeline de RAG para recuperar fragmentos relevantes de documentación en guyaratí antes de pasarlos a un modelo generativo.
- Filtrado de contenido y moderación: usar la similitud con embeddings de referencia de contenido no deseado para detectar textos similares en guyaratí.
- Análisis de agrupaciones temáticas: generar embeddings de un corpus en guyaratí y aplicar clustering para descubrir temas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 118,8 millones de parámetros en safetensors (repo de 0,5 GB), la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM; con cuantización a 8 bits o 4 bits podría reducirse por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para cargas ligeras.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-guj-16384 | 118,8 M | no disponible | guyaratí | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para guyaratí | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base google/embeddinggemma-300m: esta variante reduce el tamaño un 61,36% y el vocabulario un 93,75%, a cambio de especializarse en guyaratí y perder cobertura de otros idiomas. No se dispone de información sobre otros modelos comparables específicos para guyaratí.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens está optimizado para guyaratí; el rendimiento en otros idiomas será previsiblemente mucho peor que el del modelo base.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; el rendimiento real en tareas downstream es desconocido.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación puede degradarse si el texto contiene caracteres o términos fuera del vocabulario reducido.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de usar el modelo en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos a indexar.
- El número de descargas (19) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-guj-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
