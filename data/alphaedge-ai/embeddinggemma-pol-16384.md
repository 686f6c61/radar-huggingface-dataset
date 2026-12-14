# alphaedge-ai/embeddinggemma-pol-16384

## Resumen

`embeddinggemma-pol-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, desarrollado por el usuario `alphaedge-ai`. El objetivo es reducir drásticamente el tamaño del modelo adaptándolo específicamente al idioma polaco: el vocabulario pasa de 262.144 a 16.384 tokens (una reducción del 93,75%), lo que se traduce en una reducción del 61,36% en el número de parámetros (de 307.581.696 a 118.838.016 parámetros).

El modelo se publica bajo la librería `sentence-transformers` con pipeline `sentence-similarity`, pensado para tareas de búsqueda semántica, recuperación de información y clustering de documentos en polaco. Su relevancia radica en que ofrece una alternativa mucho más ligera que el modelo original manteniendo la arquitectura `gemma3_text`, lo que facilita el despliegue en entornos con recursos limitados y reduce los costes de almacenamiento e inferencia.

El proceso de selección de vocabulario se realizó con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y el modelo se distribuye en formato `safetensors` con un tamaño de repositorio de aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder de embeddings, derivado de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (118,8 M) en el modelo trimmeado; 307.581.696 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl (polaco) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de `google/embeddinggemma-300m`, un modelo de embeddings de frases basado en transformer. La innovación principal no está en la arquitectura sino en el proceso de *trimming*: se reduce el vocabulario de 262.144 a 16.384 tokens seleccionando los tokens más relevantes para el polaco, lo que elimina la matriz de embeddings asociada a tokens no utilizados y reduce el número total de parámetros en un 61,36%.

La minería del vocabulario se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición exacta del dataset, ni si hubo fases de RLHF o DPO posteriores al trimming. El modelo base cuenta con el paper `EmbeddingGemma: Powerful and Lightweight Text Representations` (arXiv:2509.20354) como referencia técnica.

## Capacidades

- Generación de embeddings de frases y documentos en polaco para tareas de similitud semántica.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), orientada a recuperación de información.
- Cálculo de similitudes entre consultas y documentos para ranking.
- Soporte de búsqueda semántica y recuperación aumentada (RAG) en polaco.
- Integración con la librería `sentence-transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.
- Capacidades multilingües: limitadas al polaco según los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en polaco: el modelo genera embeddings de consultas y documentos para construir índices vectoriales que permitan recuperar los fragmentos más relevantes de una base documental en polaco, aprovechando su reducido tamaño para desplegarse en infraestructura modesta.
- RAG sobre corpus polacos: integrado en pipelines de recuperación aumentada, el modelo codifica chunks de documentos y consultas de usuario para alimentar un LLM generador con contexto relevante en polaco.
- Clustering y deduplicación de documentos: al generar representaciones vectoriales compactas, permite agrupar noticias, reseñas o tickets de soporte en polaco por similitud temática y detectar duplicados.
- Sistemas de recomendación basados en contenido: se pueden codificar descripciones de productos o artículos en polaco y calcular similitudes para sugerir ítems relacionados.
- Moderación y clasificación de contenido: los embeddings sirven como entrada a clasificadores ligeros para detectar contenido similar a patrones conocidos en polaco.
- Búsqueda interna empresarial: despliegue en entornos con recursos limitados (el modelo ocupa ~0,5 GB) para indexar documentación interna en polaco y ofrecer búsqueda semántica sin depender de APIs externas.
- Análisis de similitud entre consultas de atención al cliente: agrupar preguntas frecuentes en polaco para construir bases de conocimiento y automatizar respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~118,8 M de parámetros en `safetensors` (repo de ~0,5 GB), la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM; con cuantización a 8 bits o 4 bits podría reducirse por debajo de 0,5 GB, aunque no se documentan formatos de cuantización publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU para cargas por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (según los tags del Hub), endpoints de Hugging Face; no se documenta soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-pol-16384 | 118,8 M | no disponible | pl | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | gemma | Hugging Face |
| Modelos de embeddings para polaco (p. ej. sentence-transformers basados en multilingual-e5 o paraphrase-multilingual) | no disponible en la informacion proporcionada | no disponible | multilingüe | variable | Hugging Face |

La comparativa directa con alternativas específicas para polaco no está disponible en la información proporcionada. Frente al modelo base `google/embeddinggemma-300m`, la versión trimmeada reduce parámetros en un 61,36% y vocabulario en un 93,75%, a cambio de perder cobertura multilingüe y quedarse solo en polaco.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos web (fineweb-2) puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero la calidad de las representaciones puede degradarse en dominios muy alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: el modelo está optimizado exclusivamente para polaco; su rendimiento en otros idiomas no está garantizado y el vocabulario reducido puede penalizar textos con muchos préstamos o caracteres fuera del vocabulario seleccionado.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveat para producción: el modelo tiene muy pocas descargas (19) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad; conviene evaluar su calidad en el dominio concreto antes de desplegarlo.
- No se documenta la longitud de contexto soportada, dato crítico para planificar pipelines de chunking.
- No se documentan formatos de cuantización ni benchmarks que permitan comparar su rendimiento frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-pol-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
