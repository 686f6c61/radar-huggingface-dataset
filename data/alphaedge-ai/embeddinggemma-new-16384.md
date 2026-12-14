# alphaedge-ai/embeddinggemma-new-16384

## Resumen

embeddinggemma-new-16384 es una version recortada del modelo de embeddings google/embeddinggemma-300m, publicada por alphaedge-ai y optimizada para el idioma newari (new). El recorte se ha realizado mediante la tecnica de trimming de vocabulario, reduciendo el vocabulario original de 262.144 tokens a 16.384 tokens, lo que supone una reduccion del 93,75 % en el tamano del vocabulario y del 61,36 % en el numero total de parametros (de 307.581.696 a 118.838.016 segun la model card; los metadatos del Hub indican 114.119.424 parametros de pesos completos).

El modelo se distribuye con la libreria sentence-transformers y el pipeline sentence-similarity, por lo que su proposito es generar representaciones vectoriales de texto para busqueda semantica, recuperacion de informacion y similitud entre frases. Su relevancia radica en que permite desplegar un modelo de embeddings derivado de EmbeddingGemma en entornos con recursos limitados y para una lengua de bajos recursos como el newari, con un tamano de repositorio de 0,5 GB.

Al derivar de EmbeddingGemma, hereda la arquitectura gemma3_text y la licencia Gemma, y esta pensado para integrarse en Text Embeddings Inference y en endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, modelo de embeddings) |
| Parametros totales | 118.838.016 segun la model card (114.119.424 parametros de pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | new (newari) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificacion aplicada es el trimming de vocabulario: se reduce el vocabulario de 262.144 a 16.384 tokens, eliminando los tokens menos relevantes para el idioma objetivo. Segun la model card, el proceso de minado utilizo 89.471 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales mas alla del propio procedimiento de trimming. El modelo se etiqueta como relacionado con el modelo base mediante cuantizacion (base_model_relation: quantized).

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Codificacion diferenciada de consultas y documentos mediante encode_query y encode_document.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Soporte del pipeline sentence-similarity en sentence-transformers.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Capacidad multilingue limitada al idioma new (newari) segun los metadatos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Busqueda semantica en newari: el modelo genera embeddings de consultas y documentos en newari para recuperar pasajes relevantes mediante similitud coseno, aprovechando que el vocabulario recortado esta optimizado para ese idioma.
- Sistemas de recomendacion de contenido: se pueden codificar articulos o documentos en newari y comparar embeddings para sugerir contenido relacionado con un coste computacional reducido.
- Deduplicacion de corpus: al codificar grandes colecciones de textos en newari, se detectan duplicados o near-duplicates comparando embeddings, con un modelo de solo 118 millones de parametros.
- Clasificacion de textos por similitud: se pueden construir prototipos de clase como embeddings y asignar etiquetas a nuevos textos en newari segun su similitud.
- RAG en entornos con recursos limitados: el modelo puede actuar como codificador de recuperacion en un pipeline de generacion aumentada por recuperacion para newari, desplegado en infraestructura modesta gracias a su tamano reducido.
- Agrupamiento de documentos: se pueden generar embeddings de un corpus en newari y aplicar clustering para organizar tematicamente la coleccion.
- Integracion en APIs de embeddings: al ser compatible con Text Embeddings Inference y endpoints compatibles, puede servirse como microservicio de embeddings para aplicaciones downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118.838.016 parametros, en precision completa (fp32) serian aproximadamente 0,48 GB de pesos, y en fp16 aproximadamente 0,24 GB, sin contar overhead de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,5 GB del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-new-16384 | 118.838.016 (model card) | no disponible | new | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | no disponible | gemma | Hugging Face |
| Otros modelos de embeddings para newari | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente a su modelo base google/embeddinggemma-300m: el recorte reduce parametros un 61,36 % y vocabulario un 93,75 %, a cambio de especializarse en newari. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo esta especializado en newari; su rendimiento en otros idiomas no esta documentado y previsiblemente sera degradado tras el recorte de vocabulario.
- El recorte de vocabulario puede degradar la cobertura de tokens poco frecuentes incluso en newari si no estaban representados en los 89.471 textos de minado.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings frente al modelo original.
- Riesgo de alucinacion no aplicable directamente por ser un modelo de embeddings, pero la calidad de la recuperacion depende de la representacion; embeddings degradados pueden producir rankings erroneos.
- Uso comercial sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- La etiqueta de idioma "new" y el campo base_model_relation: quantized deben interpretarse con cautela, ya que la model card no detalla el procedimiento de cuantizacion.
- El modelo tiene muy pocas descargas y likes (3 descargas, 0 likes), sin evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-new-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
