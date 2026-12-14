# alphaedge-ai/embeddinggemma-war-16384

## Resumen

embeddinggemma-war-16384 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) optimizada para el idioma waray (war), en la que se ha reducido el vocabulario del tokenizador de 262.144 a 16.384 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face. El resultado es un modelo un 61,36% mas pequeno en numero de parametros, pasando de 307.581.696 a 118.838.016 parametros, con un tamano de repositorio de 0,4 GB.

El modelo mantiene la arquitectura gemma3_text del modelo base y la libreria sentence-transformers, con el pipeline sentence-similarity. Su proposito es generar representaciones vectoriales (embeddings) para tareas de similitud semantica y recuperacion de informacion en waray, un idioma de Filipinas con recursos limitados. Al reducir drasticamente el vocabulario, el modelo disminuye el coste computacional y de almacenamiento, lo que lo hace adecuado para despliegues en entornos con recursos restringidos.

La relevancia actual radica en la tecnica de trimming como estrategia para adaptar modelos multilingues grandes a idiomas de bajos recursos, manteniendo la calidad de las representaciones mientras se reduce el tamano del modelo. El modelo fue creado el 18 de marzo de 2026 y actualizado el 14 de diciembre de 2026, con 7 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, modelo de embeddings) |
| Parametros totales | 118.838.016 (segun model card); 111.449.088 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | waray (war) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google/embeddinggemma-300m, un modelo de embeddings de texto de la familia Gemma 3 (gemma3_text) disenado para generar representaciones vectoriales densas. La adaptacion consiste en una reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens (un 93,75% de reduccion), lo que elimina los tokens menos relevantes para el idioma waray y reduce el numero de parametros del modelo en un 61,36%.

El proceso de trimming se realizo utilizando un conjunto de datos de mineria de 200.000 textos del dataset lbourdois/fineweb-2-trimming, segun indica la model card. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es la propia tecnica de trimming, documentada en el blog de Hugging Face "Introduction to Trimming", que permite reducir el vocabulario de modelos multilingues para adaptarlos a idiomas concretos sin perder calidad en las representaciones.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion (pipeline sentence-similarity).
- Soporte de codificacion diferenciada de consultas y documentos mediante los metodos encode_query y encode_document de sentence-transformers.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Capacidades multilingues limitadas al idioma waray (war), segun el campo language de la model card.
- Integracion con text-embeddings-inference y endpoints compatibles, segun los tags del modelo.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision o audio, ya que es un modelo de embeddings y no un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica en waray: el modelo puede indexar documentos en waray y recuperar los mas relevantes para una consulta dada mediante similitud de embeddings, gracias a su especializacion en este idioma y su reducido tamano.
- Sistemas de recomendacion de contenido en waray: se pueden generar embeddings de articulos o publicaciones y calcular similitudes para sugerir contenido relacionado en plataformas editoriales o redes sociales.
- Clasificacion de textos en waray: los embeddings pueden alimentar clasificadores (por ejemplo, regresion logistica o SVM) para tareas de moderacion, etiquetado tematico o analisis de sentimiento en este idioma.
- Agrupamiento (clustering) de documentos en waray: permite organizar grandes corpus de textos en waray en grupos tematicos sin necesidad de etiquetas previas, util para analisis de datos y archivado.
- Deteccion de duplicados y deduplicacion de corpus: el modelo puede comparar embeddings de documentos para identificar textos casi identicos en colecciones de datos en waray, relevante para la limpieza de datasets de entrenamiento.
- Recuperacion aumentada (RAG) para aplicaciones en waray: el modelo puede servir como componente de recuperacion en un pipeline RAG, generando embeddings de fragmentos de documentos y consultas para alimentar a un modelo generativo.
- Analisis de similitud entre consultas de usuarios: en un sistema de atencion al cliente en waray, se pueden agrupar consultas similares para enrutarlas o priorizarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 118,8 millones de parametros (aproximadamente 0,4 GB en safetensors), la inferencia en precision completa (fp32) requiere alrededor de 0,5 GB de VRAM, y en fp16 alrededor de 0,25 GB, sin contar el overhead de la libreria.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para cargas ligeras.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (segun los tags del modelo), y endpoints compatibles. No se menciona soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-war-16384 | 118.838.016 (model card) / 111.449.088 (Hub) | no disponible | waray | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/embeddinggemma-300m es la referencia directa: tiene 307.581.696 parametros frente a los 118.838.016 del modelo trimmed, y soporta multiples idiomas frente al enfoque especifico en waray. No se dispone de informacion sobre otros modelos comparables en la misma categoria para waray.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos; al derivar de un modelo multilingue podado, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, no produce texto y por tanto no alucina en el sentido tradicional; sin embargo, la calidad de las representaciones depende del corpus de mineria utilizado.
- Limitaciones de contexto o idioma: el modelo esta especializado unicamente en waray (war); su rendimiento en otros idiomas no esta garantizado y probablemente sea degradado tras el trimming del vocabulario. La longitud de contexto no esta disponible.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use; es necesario revisar dichos terminos para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene muy pocas descargas (7) y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad. No se han publicado benchmarks que respalden su calidad. La discrepancia entre el numero de parametros de la model card (118.838.016) y los metadatos del Hub (111.449.088) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-war-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
