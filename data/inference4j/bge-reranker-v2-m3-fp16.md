# inference4j/bge-reranker-v2-m3-fp16

## Resumen

bge-reranker-v2-m3-fp16 es una conversión a ONNX en precisión fp16 del modelo bge-reranker-v2-m3 desarrollado por BAAI. Se trata de un cross-encoder multilingüe basado en XLM-RoBERTa large (24 capas, dimensión oculta 1024, 568 millones de parámetros) que puntúa la relevancia de un pasaje respecto a una consulta. El modelo original se inicializa a partir de bge-m3 y está diseñado para la segunda fase de pipelines de recuperación de información (retrieval-augmented generation, búsqueda semántica), donde reordena los candidatos devueltos por un retriever vectorial.

Esta variante concreta ha sido publicada por inference4j, un proyecto de librería de inferencia para Java, y replica sin cambios el grafo fp16 del export de onnx-community. Su interés radica en que permite integrar un reranker multilingüe de calidad en aplicaciones Java sin depender de PyTorch, con un único fichero ONNX de 1,14 GB y una concordancia prácticamente exacta con la versión fp32 de referencia (diferencia máxima de logit de 0,0054 y de score de 0,0006, mismo ranking en todas las consultas evaluadas).

La relevancia actual del modelo está en su combinación de multilingüismo (vocabulario XLM-RoBERTa de 250.002 tokens), licencia Apache 2.0 permisiva y formato ONNX listo para producción, lo que lo hace adecuado tanto para despliegues en servidores como para entornos con requisitos de portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForSequenceClassification (cross-encoder), 24 capas, hidden 1024 |
| Parametros totales | 568 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por par consulta-pasaje (las posiciones del modelo llegan a 8192) |
| Tipos de cuantizacion | fp16 (este repo); int8 disponible en inference4j/bge-reranker-v2-m3 (571 MB) |
| Idiomas soportados | multilingüe (vocabulario XLM-RoBERTa de 250.002 tokens); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, fp16, fichero único); tokenizer.json en formato SentencePiece Unigram |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa large con 24 capas y dimensión oculta 1024, configurado como XLMRobertaForSequenceClassification con una cabeza de clasificación que produce un único logit de relevancia por par. La entrada se construye como par de secuencias con la plantilla `<s> query </s></s> passage </s>` (ids `[0, query..., 2, 2, passage..., 2]`), sin `token_type_ids`. La salida es `logits` de forma `[batch, 1]` en float32; el score final se obtiene aplicando sigmoid al logit, tal como recomienda la model card original (FlagEmbedding con `normalize=True`).

El modelo se inicializa desde bge-m3 y, según la model card upstream, los rerankers v2 se entrenan sobre una mezcla de datasets multilingües que incluye bge-m3-data, los datos de entrenamiento de Quora y FEVER, entre otros. No se especifican en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La conversión ONNX y la cuantización las realiza onnx-community; inference4j replica el grafo fp16 sin modificaciones. La inferencia requiere truncar el par a 512 tokens (priorizando el pasaje) y enmascarar el padding con `attention_mask = 0`.

## Capacidades

- Puntuación de relevancia consulta-pasaje: devuelve un logit crudo y su sigmoid en [0, 1] para reordenar resultados de un retriever.
- Reranking multilingüe: vocabulario XLM-RoBERTa que cubre numerosos idiomas, aunque la lista concreta no está disponible.
- Integración en pipelines RAG: segunda fase de recuperación tras búsqueda vectorial o léxica.
- Clasificación de pares de texto: la cabeza de clasificación permite adaptar el uso a tareas de matching semántico.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- Inferencia sin PyTorch: grafo ONNX ejecutable con runtimes ONNX (onnxruntime, etc.) y con la librería Java inference4j.
- No soporta tool calling, function calling, agentes ni modos de razonamiento extendido: es un modelo de scoring, no generativo.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N candidatos con un modelo de embeddings (por ejemplo bge-m3), el cross-encoder puntúa cada par consulta-pasaje y se reordenan los resultados antes de pasarlos al LLM generador. Adecuado por su precisión de cross-encoder frente a la similitud vectorial pura.
- Búsqueda empresarial multilingüe: en un buscador corporativo con documentos en varios idiomas, el modelo reordena los resultados de la búsqueda inicial aprovechando su vocabulario XLM-RoBERTa y su entrenamiento multilingüe.
- Atención al cliente con base de conocimiento: dado un corpus de artículos de soporte, el reranker selecciona los fragmentos más relevantes para la consulta del usuario antes de que un LLM componga la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Sistemas de preguntas y respuestas sobre documentación técnica: reordenar pasajes recuperados de manuales o wikis internas para mejorar la precisión del contexto entregado al modelo generativo.
- Filtrado de duplicados y near-duplicates semánticos: usar el score de relevancia para descartar pasajes redundantes o poco relacionados antes de la generación.
- Integración en aplicaciones Java: mediante inference4j, el modelo se puede desplegar en servicios JVM sin dependencias de Python, con el builder `BgeSearchReranker` y el preset fp16.
- Evaluación offline de retrievers: puntuar pares consulta-documento para medir la calidad de un sistema de recuperación con una métrica continua en [0, 1].

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta la comparación de fidelidad frente a la versión fp32 de PyTorch: diferencia máxima de logit de 0,0054, diferencia máxima de score de 0,0006 y el mismo ranking para todas las consultas evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX fp16 ocupa 1,14 GB; en ejecución con onnxruntime se puede estimar un consumo en torno a 1,5-2,5 GB de VRAM según tamaño de batch y longitud de secuencia (estimación orientativa, no publicada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para batch pequeño; A100, H100 o L4 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores; también en GPUs integradas o CPU con la variante int8 (571 MB).
- Opciones de despliegue: onnxruntime (Python, C++, Java), inference4j (Java), text-embeddings-inference y endpoints compatibles según los tags del repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| inference4j/bge-reranker-v2-m3-fp16 | 568 M | 512 tokens por par | ONNX fp16 | Apache 2.0 | Este modelo; cross-encoder multilingüe |
| inference4j/bge-reranker-v2-m3 (int8) | 568 M | 512 tokens por par | ONNX int8 (571 MB) | Apache 2.0 | Misma arquitectura, cuantización int8, menor huella |
| BAAI/bge-reranker-v2-m3 | 568 M | 512 tokens por par (posiciones hasta 8192) | PyTorch (safetensors) | Apache 2.0 | Modelo original de referencia |
| onnx-community/bge-reranker-v2-m3-ONNX | 568 M | 512 tokens por par | ONNX (varias precisiones) | Apache 2.0 | Export ONNX upstream del que deriva este repo |

## Limitaciones y advertencias

- Es un modelo de scoring, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Ventana efectiva de 512 tokens por par: pasajes más largos se truncan, lo que puede perder información relevante al final del documento.
- Riesgo de sesgo: al entrenarse sobre mezclas de datasets multilingües (Quora, FEVER y otros), puede heredar sesgos de esas fuentes; no se documentan evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación no aplica directamente (no genera texto), pero un score alto no garantiza que el pasaje contenga la respuesta correcta.
- Idiomas: aunque es multilingüe, no se publica la lista concreta de idiomas evaluados ni su rendimiento por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento upstream si se redistribuye el modelo.
- La variante fp16 tiene una diferencia mínima frente a fp32, pero en entornos con requisitos estrictos de reproducibilidad conviene validar el ranking en el dominio propio.
- Repositorio con pocas descargas (17) y sin likes: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/inference4j/bge-reranker-v2-m3-fp16
- Modelo original BAAI: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Export ONNX upstream: https://huggingface.co/onnx-community/bge-reranker-v2-m3-ONNX
- Variante int8: https://huggingface.co/inference4j/bge-reranker-v2-m3
- Librería inference4j: https://github.com/inference4j/inference4j
- FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Dataset bge-m3-data: https://huggingface.co/datasets/Shitao/bge-m3-data
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
