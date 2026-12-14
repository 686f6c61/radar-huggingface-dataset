# alphaedge-ai/embeddinggemma-arb-32768

## Resumen

embeddinggemma-arb-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y optimizado para el idioma arabe (codigo ISO `arb`). Se ha obtenido mediante la tecnica de trimming —reduccion del vocabulario— aplicada sobre el modelo original, pasando de 262.144 tokens de vocabulario a 32.768 (una reduccion del 87,50%) y de 307.581.696 parametros a 131.420.928 (un 57,27% menos). El resultado es un modelo de 126,7 millones de parametros efectivos en el Hub, con un repositorio de 0,5 GB en formato safetensors.

La relevancia de este modelo radica en su especializacion: al recortar el vocabulario a los tokens mas frecuentes en arabe, se reduce drasticamente el tamano del modelo y los requisitos de memoria, manteniendo la funcionalidad de similitud semantica para la que fue disenado el modelo base. Esto lo hace adecuado para despliegues en entornos con recursos limitados o para aplicaciones de busqueda semantica y recuperacion de informacion en arabe.

El modelo se distribuye bajo licencia Gemma y esta pensado para su uso con la libreria sentence-transformers, con compatibilidad con text-embeddings-inference y endpoints. Su pipeline es `sentence-similarity`, es decir, genera representaciones vectoriales de texto para calcular similitudes y rankings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer) |
| Parametros totales | 126.702.336 (metadatos Hub); 131.420.928 segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | arabe (arb) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version reducida de google/embeddinggemma-300m, que a su vez se basa en la arquitectura gemma3_text. La innovacion principal es la aplicacion de la tecnica de trimming, que reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens, eliminando aquellos menos relevantes para el arabe. Para determinar que tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming.

No se dispone de informacion detallada sobre el proceso de entrenamiento posterior al trimming, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base EmbeddingGemma se describe en el articulo arXiv:2509.20354, pero los detalles especificos de esta variante recortada no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte de codificacion diferenciada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite calcular similitudes y rankings.
- Especializacion en el idioma arabe (arb).
- Compatibilidad con la libreria sentence-transformers.
- Compatible con text-embeddings-inference y endpoints.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Busqueda semantica en arabe: el modelo genera embeddings de consultas y documentos en arabe, permitiendo construir un motor de busqueda semantica que recupera documentos relevantes aunque no compartan palabras exactas con la consulta. Su tamano reducido (126,7 millones de parametros) facilita el despliegue en servidores modestos.
- Sistemas de preguntas y respuestas (RAG) en arabe: se puede integrar en un pipeline de recuperacion aumentada por generacion para indexar una base de conocimiento en arabe y recuperar los fragmentos mas relevantes antes de pasarlos a un modelo generativo.
- Clasificacion y agrupamiento de textos en arabe: los embeddings generados permiten agrupar documentos por similitud tematica o entrenar clasificadores ligeros sobre las representaciones.
- Deduplicacion de contenido en arabe: comparando embeddings de documentos se pueden detectar duplicados o contenidos casi identicos en grandes corpus.
- Recomendacion de contenido en arabe: calculando la similitud entre el perfil de un usuario y los embeddings de articulos o noticias se pueden generar recomendaciones personalizadas.
- Moderacion de contenido en arabe: comparando el embedding de un mensaje con embeddings de referencia de contenido problematico se puede detectar y filtrar material no deseado.
- Analisis de similitud entre consultas de atencion al cliente: agrupar y enrutar consultas de usuarios en arabe hacia el departamento o respuesta adecuada segun su similitud semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 126,7 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 0,5 GB de VRAM; en fp16 aproximadamente 0,25 GB. No se dispone de datos especificos de cuantizacion para este modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente dado el reducido tamano del modelo. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles. No se dispone de informacion sobre soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-arb-32768 | 126,7 M | no disponible | arabe (arb) | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/embeddinggemma-300m es la referencia directa: tiene 307,6 millones de parametros y un vocabulario de 262.144 tokens, frente a los 126,7 millones y 32.768 tokens de esta variante recortada. La reduccion de tamano es del 57,27%, lo que facilita el despliegue en entornos con menos recursos, a costa de una especializacion exclusiva en arabe.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion especifica sobre sesgos del modelo.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, el riesgo de alucinacion no aplica de la misma forma, pero la calidad de las representaciones puede degradarse en dominios o registros poco representados en los 200.000 textos usados para el trimming.
- Limitaciones de contexto o idioma: el modelo esta especializado exclusivamente en arabe (arb); su rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente tras el recorte de vocabulario.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar dichos terminos antes de un uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene solo 6 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada. No se han publicado benchmarks que avalen su rendimiento tras el trimming. Se recomienda validar su calidad en el caso de uso concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-arb-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
