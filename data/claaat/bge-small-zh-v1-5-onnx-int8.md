# claaat/bge-small-zh-v1.5-onnx-int8

## Resumen

`claaat/bge-small-zh-v1.5-onnx-int8` es una versión cuantizada a int8 y exportada a ONNX del modelo de embeddings `BAAI/bge-small-zh-v1.5`, publicada por el usuario claaat. Su propósito es convertir textos en chino en vectores de 512 dimensiones para búsqueda semántica y recuperación de información (RAG), sin necesidad de GPU: el archivo pesa 44 MB frente a los 96 MB de la versión ONNX completa.

Se trata de un modelo BERT small con 24 millones de parámetros, ventana de contexto de 512 tokens y pooling CLS con normalización L2. Está pensado para entornos de CPU, despliegues en el navegador vía transformers.js y pipelines de recuperación de bajo coste.

Su relevancia radica en que mantiene, según el autor, el 99,3 % y el 99,8 % de la calidad de búsqueda en dos pruebas con datasets en chino, es 1,2 veces más rápido que el ONNX completo en una CPU con 12 hilos y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 24 millones (modelo base bge-small-zh-v1.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | ONNX (safetensors del modelo base no incluidos en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 512 dimensiones de salida. La inferencia extrae el vector del primer token (CLS) y lo normaliza L2, de modo que la similitud entre textos se calcula como producto escalar. La tokenización y truncado a 512 tokens se gestionan mediante `tokenizer.json` incluido en el repositorio.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO en el modelo base `BAAI/bge-small-zh-v1.5`; la model card solo indica que se trata de una cuantización int8 del original y que las preguntas usadas para las pruebas de calidad no se emplearon en la creación del archivo. El uso recomendado en recuperación consiste en anteponer a la consulta la instrucción `为这个句子生成表示以用于检索相关文章：` y no añadir prefijo a los documentos.

## Capacidades

- Generación de embeddings de 512 dimensiones para similitud semántica y búsqueda de texto en chino.
- Extracción de características (pipeline `feature-extraction`), no generación de texto.
- Recuperación de documentos relevantes para sistemas RAG.
- Ejecución en CPU sin PyTorch mediante `onnxruntime`.
- Compatibilidad con Sentence Transformers, FastEmbed, LangChain y transformers.js.
- Tokenización interna sin necesidad de convertir manualmente a minúsculas el texto de entrada.
- Soporte multilingüe limitado al chino.

## Casos de uso

- Búsqueda semántica de documentación interna en chino: indexación de artículos y consulta por significado mediante vectores de 512 dimensiones normalizados.
- Sistemas RAG sobre corpus chinos: recuperación de fragmentos relevantes para un chatbot que responde a partir de documentos propios.
- Atención al cliente automatizada: recuperación de preguntas frecuentes o cláusulas de política de devoluciones aplicando el prefijo recomendado a la consulta.
- Despliegue en navegador con transformers.js: cálculo de embeddings en el cliente con `dtype: "q8"` sin backend de GPU.
- Deduplicación y agrupación de textos: comparación de similitud por producto escalar para agrupar tickets o reseñas.
- Filtrado y clasificación de contenidos: uso de la similitud con textos prototipo para enrutar consultas a categorías.
- Reranking ligero de resultados: reordenación de candidatos por similitud semántica en etapas previas a modelos más grandes.

## Benchmarks y rendimiento

La model card solo reporta dos métricas relativas de calidad respecto al modelo base en dos datasets en chino: retención del 99,3 % y del 99,8 % de la calidad de búsqueda, además de una velocidad 1,2 veces superior frente al archivo ONNX completo en una CPU con 12 hilos. No se detallan los nombres de los datasets ni se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de embeddings.

| Metrica | Valor |
|---|---|
| Calidad retenida frente al base (test 1) | 99,3 % |
| Calidad retenida frente al base (test 2) | 99,8 % |
| Velocidad frente al ONNX completo | 1,2x (CPU, 12 hilos) |
| Tamano del archivo | 44 MB (frente a 96 MB del ONNX completo) |

## Requisitos de hardware

- Inferencia exclusivamente en CPU con ONNX Runtime (`CPUExecutionProvider`); no requiere GPU.
- Tamaño de pesos de 44 MB, por lo que cabe en cualquier equipo y en el navegador.
- Recomendaciones de GPU: no aplica; el modelo no está pensado para aceleración gráfica.
- Despliegue mediante `sentence-transformers` con `backend="onnx"`, FastEmbed, LangChain, `onnxruntime` directo o transformers.js.
- Latencia y throughput: solo se indica una mejora de 1,2x frente al ONNX completo en CPU con 12 hilos; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/bge-small-zh-v1.5-onnx-int8 | 24 M | 512 | 512 | MIT | HF, ONNX int8 |
| BAAI/bge-small-zh-v1.5 | 24 M | 512 | 512 | MIT | HF, PyTorch/ONNX |
| Versión ONNX completa del base | 24 M | 512 | 512 | MIT | HF, ONNX 96 MB |

La cuantización int8 reduce el tamaño a 44 MB con una retención de calidad del 99,3-99,8 % según el autor y una velocidad 1,2x superior en CPU, a cambio de una pequeña pérdida de precisión numérica.

## Limitaciones y advertencias

- Solo soporta chino; el rendimiento en otros idiomas no está evaluado.
- Ventana máxima de 512 tokens: los documentos más largos se truncan, por lo que conviene trocearlos antes de indexar.
- La cuantización int8 introduce una pérdida de precisión no cuantificada en tareas fuera de la búsqueda semántica.
- El prefijo de instrucción para consultas es necesario para replicar las condiciones de evaluación; omitirlo puede degradar la recuperación.
- No es un modelo generativo: no produce respuestas ni razonamiento, solo vectores.
- El repositorio aparece con 0 descargas y 0 likes, creado el 2026-12-31, por lo que la validación comunitaria es nula.
- Con Sentence Transformers 6 el backend ONNX presenta problemas de instalación (diciembre de 2026); se recomienda la serie 5.7-5.x o FastEmbed.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/bge-small-zh-v1.5-onnx-int8
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Paper referenciado (arXiv:2309.07597): https://arxiv.org/abs/2309.07597
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
- FastEmbed: https://github.com/qdrant/fastembed
