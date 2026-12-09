# igenexxx/tabs-topic-tiny-onnx

## Resumen

Tabs Topic Tiny ONNX es un modelo BERT minúsculo derivado de `cointegrated/rubert-tiny2`, afinado por el usuario igenexxx para una doble tarea: clasificación de pestañas del navegador en 8 categorías semánticas y generación de embeddings de frase para búsqueda semántica offline. El modelo se distribuye exclusivamente en formato ONNX cuantizado en `uint8` (28,03 MB), pensado para ejecutarse dentro de una extensión de Chrome llamada Tabs & Vault Manager mediante transformers.js, sin depender de servidores externos.

La relevancia del modelo es acotada pero clara: demuestra cómo un transformer de ~11 millones de parámetros puede empaquetarse como artefacto de 28 MB y ejecutarse en el navegador del usuario para tareas de clasificación y recuperación semántica en tiempo real. La arquitectura es un encoder BERT de dos cabezas (clasificación con salida `[B, 8]` y embedding con salida `[B, 312]`), entrenado a partir del checkpoint bilingüe ruso-inglés rubert-tiny2.

El modelo tiene cero descargas y un único "me gusta" en el momento de redactar esta ficha, y no cuenta con pipeline declarado ni documentación de idiomas más allá de las etiquetas de la model card. Su licencia MIT permite uso comercial sin restricciones, aunque la validación reportada (accuracy 1.0000 sobre 589 muestras) debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (derivado de `cointegrated/rubert-tiny2`), dos cabezas: clasificacion y embedding |
| Parametros totales | no disponible (rubert-tiny2 base: ~11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (rubert-tiny2 base: 512 tokens) |
| Tipos de cuantizacion | `uint8` (ONNX quantized) |
| Idiomas soportados | ruso e ingles (segun tags de la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `cointegrated/rubert-tiny2`, un encoder BERT compacto de la familia tiny orientado a ruso e inglés. Sobre ese checkpoint se añaden dos cabezas: una capa de clasificación que produce logits `[B, 8]` sobre las categorías `dev_code`, `ai_research`, `work_comms`, `shopping`, `media_social`, `finance`, `hardware_3d` y `news_reading`, y una salida `sentence_embedding` `[B, 312]` obtenida por mean-pooling y normalización L2, destinada a búsqueda semántica offline.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (en un encoder de clasificación no serían el enfoque habitual). El proceso de compresión es una cuantización a `uint8` sobre el grafo ONNX, que reduce el artefacto a 28,03 MB. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en 8 categorías semánticas fijas mediante la salida `logits` `[B, 8]`.
- Generación de embeddings de frase de 312 dimensiones, normalizados L2, para búsqueda semántica.
- Recuperación semántica offline: la salida `sentence_embedding` permite comparar similitud coseno entre consultas y documentos almacenados localmente.
- Funcionamiento en navegador mediante transformers.js y ONNX Runtime Web, sin backend.
- Soporte bilingüe ruso-inglés heredado de rubert-tiny2 (según tags; no verificado en la model card).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Clasificación automática de pestañas del navegador: la cabeza de clasificación asigna cada pestaña abierta a una de las 8 categorías, permitiendo agrupar, colorear o archivar pestañas automáticamente dentro de la extensión Tabs & Vault Manager.
- Búsqueda semántica local en el "Vault" de la extensión: los embeddings de 312 dimensiones permiten recuperar pestañas o recursos guardados por similitud conceptual, no solo por coincidencia de palabras clave, sin enviar datos a un servidor.
- Organización de marcadores y recursos: el embedding permite agrupar marcadores por temática y generar colecciones automáticas.
- Filtrado y priorización de pestañas: la clasificación en categorías como `work_comms` o `media_social` permite silenciar o posponer grupos de pestañas según el contexto de trabajo.
- Indexación semántica de historial de navegación: los embeddings permiten construir un índice vectorial local y ofrecer búsqueda por significado sobre el historial.
- Prototipado de clasificadores de texto en el navegador: sirve como base para demos de transformers.js con clasificación y embeddings sin infraestructura de servidor.
- Clasificación de contenido bilingüe ruso-inglés en entornos con recursos limitados: el tamaño de 28 MB permite desplegarlo en dispositivos de gama baja o dentro de extensiones con cuotas de tamaño estrictas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Validation accuracy (ONNX cuantizado) | 1.0000 | 589 muestras |
| Validation macro-F1 (ONNX cuantizado) | 1.0000 | 589 muestras |
| Tamano del artefacto | 28,03 MB | `onnx/model_quantized.onnx` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El accuracy y macro-F1 de 1.0000 sobre 589 muestras de validación debe interpretarse con cautela: un resultado perfecto sugiere un conjunto de validación pequeño, posible solapamiento con el de entrenamiento o una tarea muy acotada, no una capacidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo corre en CPU dentro del navegador vía ONNX Runtime Web. En GPU, el artefacto de 28 MB ocupa una fracción mínima de memoria.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En servidor, una GPU consumer (RTX 3060 o superior) aportaría margen sobrado.
- Cabe en cualquier GPU consumer: sí, con enorme holgura (28 MB de pesos).
- Opciones de despliegue: transformers.js en navegador, ONNX Runtime (Web, Node o nativo), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en CPU para lotes pequeños, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tabs Topic Tiny ONNX | ~11,7 M (base) | no disponible | ONNX uint8 | MIT | Doble cabeza, 8 clases, 28 MB |
| cointegrated/rubert-tiny2 | ~11,7 M | 512 tokens | safetensors / PyTorch | MIT | Modelo base bilingüe ruso-inglés, sin cabezas de tarea |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | safetensors, ONNX | Apache 2.0 | Embeddings de frase en inglés, sin clasificación de categorías |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | safetensors | Apache 2.0 | Embeddings multilingües, mayor tamaño |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El conjunto de validación de 589 muestras con accuracy y macro-F1 de 1.0000 no es evidencia robusta de generalización; puede reflejar sobreajuste o una tarea demasiado simple.
- El modelo está especializado en 8 categorías fijas de pestañas de navegador; no es un clasificador de propósito general.
- Los idiomas soportados son ruso e inglés según las etiquetas; no hay garantía de rendimiento en castellano ni en otros idiomas.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos potenciales en la clasificación.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto libre), pero sí de clasificación errónea en dominios alejados de los datos de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base rubert-tiny2 también es MIT, por lo que la cadena de licencias es compatible.
- El modelo se distribuye únicamente en ONNX cuantizado; no hay pesos en safetensors ni versión sin cuantizar en el repositorio.
- El repositorio tiene 0 descargas y 1 "me gusta"; no hay evidencia de uso en producción ni de mantenimiento por parte del autor.
- No se declara pipeline en Hugging Face, lo que dificulta su uso directo con la librería `transformers` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igenexxx/tabs-topic-tiny-onnx
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado papers, blogs, repositorios de demo ni espacios adicionales en la información disponible.
