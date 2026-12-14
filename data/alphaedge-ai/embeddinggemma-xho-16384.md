# alphaedge-ai/embeddinggemma-xho-16384

## Resumen

embeddinggemma-xho-16384 es una version reducida mediante la tecnica de trimming del modelo google/embeddinggemma-300m, desarrollada por alphaedge-ai y optimizada para el idioma xhosa (xh). El proceso de trimming reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que se traduce en una reduccion del 93,75% en el tamano del vocabulario y del 61,36% en el numero total de parametros, pasando de 307.581.696 a 118.838.016 parametros.

El modelo esta disenado para tareas de similitud textual y generacion de embeddings, con una arquitectura gemma3_text y una ventana de contexto de 16.384 tokens (segun el sufijo del nombre del modelo). Al estar especializado en xhosa, resulta relevante para aplicaciones de recuperacion de informacion, busqueda semantica y sistemas RAG en ese idioma, donde los modelos multilingues generalistas suelen tener un rendimiento inferior y un coste computacional mayor.

La reduccion de parametros y vocabulario permite desplegar el modelo en hardware mas modesto manteniendo la funcionalidad de embeddings para el idioma objetivo, lo que facilita su integracion en pipelines de produccion con requisitos de latencia y memoria restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer) |
| Parametros totales | 118.838.016 (modelo trimmed); 307.581.696 (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | xh (xhosa) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura gemma3_text de google/embeddinggemma-300m, un transformer disenado para generar representaciones vectoriales de texto. La innovacion principal de esta variante es la aplicacion de la tecnica de trimming, que consiste en reducir el vocabulario del tokenizador y eliminar las filas correspondientes de la matriz de embeddings, conservando solo los tokens relevantes para el idioma objetivo (xhosa).

El proceso de minado de vocabulario utilizo 99.567 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes y relevantes en xhosa. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si se aplicaron tecnicas de RLHF o DPO. El modelo base fue entrenado por Google y este derivado no ha sido reentrenado, sino podado a nivel de vocabulario.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion en xhosa.
- Soporte de codificacion diferenciada de consultas y documentos mediante los metodos encode_query y encode_document de sentence-transformers.
- Compatibilidad con pipelines de text-embeddings-inference y endpoints compatibles.
- Capacidad de calcular similitudes entre embeddings para ranking de documentos.
- Especializacion en el idioma xhosa, con un vocabulario reducido optimizado para ese idioma.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en xhosa: el modelo genera embeddings de consultas y documentos que permiten recuperar pasajes relevantes en corpus en xhosa, aprovechando su vocabulario especializado para mejorar la precision frente a modelos multilingues generalistas.
- Sistemas RAG (Retrieval-Augmented Generation) para xhosa: integrado como componente de recuperacion en un pipeline RAG, el modelo indexa documentos en xhosa y recupera los fragmentos mas relevantes para alimentar a un modelo generativo.
- Clasificacion de textos en xhosa: los embeddings generados pueden alimentar clasificadores lineales o modelos de clustering para categorizar documentos, resenas o noticias en xhosa.
- Deduplicacion y agrupamiento de documentos: la similitud entre embeddings permite detectar documentos duplicados o agrupar textos similares en grandes corpus en xhosa.
- Motores de recomendacion de contenido en xhosa: el modelo puede calcular la similitud entre el perfil de un usuario y articulos o recursos en xhosa para generar recomendaciones personalizadas.
- Moderacion de contenido en xhosa: los embeddings permiten comparar mensajes con patrones conocidos de contenido inapropiado, facilitando la deteccion automatica en plataformas que operan en xhosa.
- Despliegue en entornos con recursos limitados: al tener 118 millones de parametros y un vocabulario reducido, el modelo puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para aplicaciones edge o servidores con presupuesto computacional restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (118 millones de parametros), y alrededor de 0,25 GB en FP16. El tamano del repositorio es de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; se puede ejecutar en GPUs consumer como GTX 1060, RTX 2060, RTX 3060 o superiores. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TGI), y cualquier runtime compatible con safetensors y la arquitectura gemma3_text.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-xho-16384 | 118.838.016 | 16.384 tokens | xh | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue | gemma | Hugging Face |
| Modelos de embeddings multilingues (p. ej. paraphrase-multilingual-MiniLM) | no disponible | no disponible | multilingue | no disponible | Hugging Face |

El modelo trimmed ofrece una reduccion del 61,36% en parametros frente a su modelo base, manteniendo la especializacion en xhosa. Frente a modelos multilingues generalistas, su ventaja es un vocabulario y unos parametros mucho mas reducidos, aunque su cobertura se limita al idioma xhosa.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en xhosa (xh); no debe utilizarse para otros idiomas, ya que el vocabulario reducido eliminara tokens necesarios para ellos.
- Al ser un derivado podado del modelo base, puede haber perdido capacidades de representacion para terminos poco frecuentes en xhosa que no se incluyeron en el vocabulario de 16.384 tokens.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de las representaciones depende de la cobertura del vocabulario reducido.
- La licencia Gemma Terms of Use impone restricciones para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se dispone de informacion sobre cuantizacion, latencia ni rendimiento en benchmarks, lo que limita la evaluacion previa a su uso en produccion.
- La longitud de contexto de 16.384 tokens se infiere del nombre del modelo; no se ha confirmado explicitamente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-xho-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
