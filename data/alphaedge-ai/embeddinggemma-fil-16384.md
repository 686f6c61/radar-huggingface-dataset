# alphaedge-ai/embeddinggemma-fil-16384

## Resumen

embeddinggemma-fil-16384 es un modelo de embeddings de frases en tagalo (filipino) derivado de google/embeddinggemma-300m mediante la técnica de trimming de vocabulario. Lo publica el usuario alphaedge-ai en Hugging Face y reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75 % menos), lo que rebaja el tamaño del modelo de 307.581.696 a 118.838.016 parámetros (un 61,36 % menos).

El modelo resuelve el problema de desplegar búsqueda semántica y recuperación de información en filipino con un encoder mucho más ligero que el original, manteniendo la arquitectura Gemma 3 de texto y el pipeline sentence-similarity. Es relevante porque permite ejecutar embeddings de calidad en hardware modesto o en el borde para un idioma con pocos recursos y con una ventana de contexto ampliada a 16.384 tokens, según indica el sufijo del nombre.

Al estar construido sobre EmbeddingGemma, hereda el enfoque de representaciones de texto ligeras y multilingües de Google, pero aquí el vocabulario se ha recortado y especializado en filipino usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (gemma3_text) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (según el nombre del modelo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fil (filipino/tagalo) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder basado en la arquitectura gemma3_text orientado a generar representaciones vectoriales de frases. La modificación principal es el trimming del vocabulario: se pasa de 262.144 a 16.384 tokens, lo que elimina la matriz de embeddings de gran tamaño y reduce los parámetros totales en un 61,36 %. El proceso de minería de vocabulario se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens más relevantes para el filipino.

No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo ajuste fino posterior con RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio método de trimming descrito en el blog de Hugging Face. El modelo se distribuye con la librería sentence-transformers y es compatible con text-embeddings-inference y endpoints.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (pipeline sentence-similarity).
- Codificación separada de consultas (encode_query) y documentos (encode_document).
- Cálculo de similitudes y ranking de documentos.
- Búsqueda semántica y recuperación de información en filipino.
- Ventana de contexto ampliada a 16.384 tokens para documentos largos.
- Compatibilidad con text-embeddings-inference y endpoints de inferencia.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en filipino: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos más relevantes en un motor de búsqueda vectorial, aprovechando la ventana de 16.384 tokens para indexar pasajes largos sin trocear en exceso.
- Atención al cliente en tagalo: se usa para emparejar preguntas de usuarios con respuestas de una base de conocimiento mediante similitud de embeddings, con un modelo ligero que cabe en infraestructura modesta.
- Clasificación y agrupamiento de textos: los embeddings permiten agrupar noticias, reseñas o tickets en filipino por temática o detectar duplicados sin necesidad de un LLM generativo.
- Sistemas de recomendación de contenido: se calculan similitudes entre descripciones de artículos o productos en filipino para sugerir elementos relacionados.
- Detección de duplicados y deduplicación de corpus: al ser un encoder de 118,8 M de parámetros, permite procesar grandes volúmenes de textos filipinos con coste reducido.
- RAG en filipino: como componente de recuperación en pipelines de generación aumentada, indexando documentos en tagalo y recuperando los pasajes más similares a la consulta antes de pasarlos a un modelo generador.
- Filtrado de moderación o spam: comparar mensajes entrantes con patrones conocidos mediante similitud vectorial en un idioma con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 118,8 M de parámetros; en fp32 ocupa aproximadamente 0,48 GB de pesos, y en fp16/bf16 alrededor de 0,24 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), endpoints de Hugging Face; no se indica compatibilidad explícita con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-fil-16384 | 118,8 M (model card) / 114,1 M (Hub) | 16.384 | fil | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible en la información | multilingüe (según modelo base) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings en filipino | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es frente al modelo base google/embeddinggemma-300m: el trimmed reduce el vocabulario un 93,75 % y los parámetros un 61,36 %, a cambio de especializarse únicamente en filipino. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en filipino (fil); no se garantiza su rendimiento en otros idiomas.
- Al recortar el vocabulario a 16.384 tokens se pierde cobertura léxica general del modelo original, lo que puede degradar la calidad en textos con vocabulario fuera de dominio.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la calidad de los embeddings depende de la distribución de los datos de minería (200.000 textos de fineweb-2).
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de usarlo en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan tipos de cuantización ni benchmarks, por lo que el rendimiento real en tareas concretas debe validarse empíricamente.
- El número de parámetros difiere entre la model card (118.838.016) y los metadatos del Hub (114.119.424); conviene verificar el recuento real al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fil-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
