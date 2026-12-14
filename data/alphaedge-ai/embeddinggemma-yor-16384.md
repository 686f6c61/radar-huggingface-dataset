# alphaedge-ai/embeddinggemma-yor-16384

## Resumen

embeddinggemma-yor-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y optimizado específicamente para el idioma yoruba (código ISO `yo`). Se ha obtenido mediante la técnica de *trimming* de vocabulario, que reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que supone una reducción del 93,75 % en vocabulario y del 61,36 % en parámetros totales (de 307,6 M a 118,8 M). El resultado es un modelo de 114,1 M de parámetros en formato safetensors con un tamaño de repositorio de 0,5 GB.

El modelo mantiene la arquitectura gemma3_text del modelo base y se distribuye a través de la librería sentence-transformers con la tarea `sentence-similarity`. Su propósito es generar representaciones vectoriales densas para búsqueda semántica, recuperación de información y agrupamiento de textos en yoruba, un idioma de bajos recursos donde los modelos multilingües generalistas suelen tener un vocabulario sobredimensionado e ineficiente. La reducción de vocabulario hace que el modelo sea más ligero y adecuado para despliegue en entornos con recursos limitados.

La relevancia actual radica en que ejemplifica una estrategia práctica de adaptación de modelos multilingües a idiomas concretos: en lugar de reentrenar desde cero, se recorta el vocabulario a los tokens realmente útiles para el idioma objetivo, reduciendo el coste computacional y de almacenamiento sin cambiar la arquitectura subyacente. El modelo se publicó en diciembre de 2025 y su licencia es la Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, modelo de embeddings) |
| Parametros totales | 114.119.424 (metadatos Hub); 118.838.016 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `quantized` en la relación con el base_model) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | Gemma Terms of Use (etiqueta `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura gemma3_text heredada de google/embeddinggemma-300m, un transformer encoder diseñado para producir embeddings de frases. La modificación principal respecto al modelo base es el *trimming* de vocabulario: se seleccionaron 16.384 tokens relevantes para el yoruba a partir de 67.447 textos del dataset lbourdois/fineweb-2-trimming, frente a los 262.144 tokens del vocabulario original. Esta reducción afecta principalmente a la matriz de embeddings de entrada, que es la que concentra la mayor parte de la reducción de parámetros (de 307,6 M a 118,8 M).

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de ajuste fino adicionales tras el trimming. La model card no documenta procesos de RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con un modelo de embeddings orientado a similitud semántica y no a generación. La innovación técnica destacable es precisamente el método de trimming descrito en el blog de Hugging Face referenciado, que permite adaptar modelos multilingües de gran vocabulario a idiomas específicos con una fracción del coste original.

## Capacidades

- Generación de embeddings de frases y documentos en yoruba para tareas de similitud semántica.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite pipelines de recuperación asimétricos.
- Cálculo de similitudes y ranking entre consultas y documentos mediante la API de sentence-transformers.
- Soporte de búsqueda semántica y recuperación de información (retrieval) en yoruba.
- Capacidad de agrupamiento (clustering) y deduplicación de textos en yoruba.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en yoruba: el modelo permite indexar documentos en yoruba y recuperar los más relevantes para una consulta mediante similitud de embeddings, aprovechando su vocabulario reducido específico para el idioma.
- Sistemas de preguntas y respuestas sobre corpus en yoruba: se usaría como componente de recuperación (retriever) en arquitecturas RAG, codificando pasajes y consultas para seleccionar el contexto más pertinente antes de pasarlo a un modelo generador.
- Deduplicación y agrupamiento de contenidos en yoruba: la similitud entre embeddings permite detectar documentos casi idénticos o agrupar noticias y textos por temática en un corpus yoruba.
- Moderación y clasificación de contenido: los embeddings pueden alimentar clasificadores ligeros para categorizar textos en yoruba por tema o intención.
- Recomendación de contenidos: en una plataforma con artículos o publicaciones en yoruba, el modelo permite calcular similitud entre ítems para sugerir lecturas relacionadas.
- Análisis de encuestas y opiniones en yoruba: agrupar respuestas abiertas por similitud semántica para identificar temas recurrentes sin necesidad de etiquetado previo.
- Despliegue en entornos con recursos limitados: al tener 114 M de parámetros y un repositorio de 0,5 GB, puede ejecutarse en CPU o GPU de gama media para servicios de búsqueda en yoruba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 114 M de parámetros en safetensors, la inferencia en precisión completa requiere aproximadamente 0,5 GB de memoria; en cuantización de 8 bits o 4 bits el requisito sería aún menor (estimación basada en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también GPU de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (librería principal), text-embeddings-inference (etiqueta `text-embeddings-inference`), endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-yor-16384 | 114,1 M | no disponible | yoruba | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m (base) | 307,6 M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para yoruba | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base google/embeddinggemma-300m: el modelo trimmed reduce parámetros en un 61,36 % y vocabulario en un 93,75 %, a costa de perder cobertura multilingüe y quedarse solo en yoruba. No se dispone de información sobre otros modelos de embeddings específicos para yoruba con los que comparar.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en yoruba; su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente tras el recorte de vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings frente al modelo base ni frente a alternativas.
- La reducción de vocabulario puede degradar la representación de términos poco frecuentes o préstamos lingüísticos que no estuvieran entre los 16.384 tokens seleccionados.
- Riesgo de sesgo y alucinación: al ser un modelo de embeddings no genera texto, pero los sesgos del corpus de minería (fineweb-2) pueden reflejarse en las representaciones.
- Restricciones de licencia: el uso está sujeto a la Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y de redistribución. El modelo no está afiliado ni respaldado por Google.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos (chunks) en pipelines de recuperación.
- El modelo tiene muy poca tracción en el Hub (22 descargas, 0 likes en el momento de la consulta), lo que reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-yor-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
