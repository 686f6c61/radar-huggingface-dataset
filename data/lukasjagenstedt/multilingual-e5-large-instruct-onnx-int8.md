# LukasJagenstedt/multilingual-e5-large-instruct-onnx-int8

## Resumen

Multilingual-e5-large-instruct-onnx-int8 es una versión cuantizada del modelo de embeddings `intfloat/multilingual-e5-large-instruct`, publicada por el usuario LukasJagenstedt. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del export ONNX del modelo original a formato ONNX con cuantización dinámica int8 (QUInt8), realizada con `quantize_dynamic` de onnxruntime. Su propósito es permitir la ejecución de un modelo de embeddings multilingüe de tamaño grande directamente en el navegador mediante transformers.js, usando `dtype: "q8"`.

El modelo base es un transformer de la familia XLM-RoBERTa con aproximadamente 560 millones de parámetros, diseñado para generar embeddings de texto (feature-extraction) en tareas de recuperación y similitud semántica. Esta variante int8 reduce el peso del repositorio a unos 0,6 GB, lo que la hace viable para despliegues ligeros y entornos web. La licencia es MIT, heredada del modelo original.

La relevancia de esta ficha radica en que documenta una pieza de infraestructura práctica: un artefacto de despliegue para búsqueda semántica multilingüe en cliente, más que un modelo con benchmarks propios. No se ha realizado entrenamiento adicional ni ajuste fino sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) |
| Parametros totales | Aproximadamente 560 M (modelo base, no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base E5 admite hasta 512 tokens) |
| Tipos de cuantizacion | Int8 dinamica (QUInt8, onnxruntime `quantize_dynamic`) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

El modelo base `intfloat/multilingual-e5-large-instruct` es un encoder de la familia XLM-RoBERTa entrenado para producir embeddings de texto. Esta variante no introduce cambios arquitectónicos: es el mismo grafo exportado a ONNX y posteriormente cuantizado de forma dinámica a int8 con `quantize_dynamic` de onnxruntime. La cuantización dinámica aplica la reducción de precisión principalmente a los pesos de las capas lineales, manteniendo las activaciones en punto flotante durante la inferencia.

No se ha realizado entrenamiento adicional, ajuste fino ni destilación sobre esta versión. El autor indica explícitamente que la conversión se hizo para una prueba en navegador con transformers.js y que todo el crédito corresponde a los autores originales. El uso previsto requiere mean pooling y normalización de los vectores resultantes, y las consultas deben ir precedidas de una instrucción con el formato `Instruct: <task>\nQuery: <text>`.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud entre frases.
- Recuperación de información (retrieval) en configuraciones de pregunta-respuesta sobre corpus documentales.
- Soporte multilingüe heredado del modelo base (no detallado en la información proporcionada).
- Uso con instrucciones de tarea mediante el prefijo `Instruct:` para adaptar el embedding a la consulta.
- Ejecución en navegador mediante transformers.js con `dtype: "q8"`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en aplicaciones web: el modelo se carga en el cliente con transformers.js y genera embeddings de consultas y documentos sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Clasificación y agrupamiento de textos: los embeddings normalizados permiten calcular similitud coseno para clustering de tickets, correos o reseñas directamente en el navegador.
- Recuperación aumentada (RAG) ligera en el cliente: indexación de documentación pequeña o media en IndexedDB y recuperación de fragmentos relevantes antes de llamar a un LLM remoto.
- Deduplicación de contenidos: comparación de embeddings para detectar artículos o mensajes duplicados en pipelines de moderación.
- Búsqueda multilingüe en catálogos: alinear consultas en distintos idiomas con descripciones de producto usando un único espacio vectorial.
- Prototipado rápido sin infraestructura: al ser un artefacto ONNX int8 de 0,6 GB, permite validar flujos de embeddings en demos y entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de recuperación (por ejemplo, MTEB) para esta versión cuantizada, y la información proporcionada no contiene comparaciones con el modelo original en precisión o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,6 GB, por lo que en CPU el consumo de memoria ronda ese orden de magnitud.
- GPU recomendadas: no aplica de forma específica; el modelo está pensado para ejecución en navegador y CPU mediante onnxruntime.
- Cabe en GPU de consumo: sí, por tamaño, aunque no es el escenario objetivo.
- Opciones de despliegue: transformers.js (dtype `q8`), onnxruntime (web y nativo), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LukasJagenstedt/multilingual-e5-large-instruct-onnx-int8 | Aproximadamente 560 M | No disponible | ONNX int8 | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct | Aproximadamente 560 M | No disponible | Safetensors | MIT | Hugging Face |
| intfloat/multilingual-e5-base | Aproximadamente 278 M | No disponible | Safetensors | MIT | Hugging Face |

La comparativa se limita a la familia E5 por ser la referencia directa; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas por sí mismo, solo embeddings.
- La cuantización int8 puede introducir una pérdida de precisión en los vectores respecto al modelo original; no se han publicado evaluaciones que la cuantifiquen.
- El formato de instrucción (`Instruct: <task>\nQuery: <text>`) es obligatorio para las consultas; omitirlo degrada la calidad de la recuperación.
- Es necesario aplicar mean pooling y normalización; usar otro pooling produce embeddings no comparables.
- Los idiomas soportados no están documentados en esta ficha; deben verificarse contra el modelo base.
- La licencia MIT permite uso comercial, pero conviene conservar la atribución a los autores originales.
- Repositorio con muy pocas descargas y sin mantenimiento documentado; no se garantiza soporte ni actualizaciones.

## Enlaces

- https://huggingface.co/LukasJagenstedt/multilingual-e5-large-instruct-onnx-int8
- https://huggingface.co/intfloat/multilingual-e5-large-instruct
