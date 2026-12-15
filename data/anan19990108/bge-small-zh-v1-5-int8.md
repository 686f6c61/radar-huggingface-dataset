# anan19990108/bge-small-zh-v1.5-int8

## Resumen

`anan19990108/bge-small-zh-v1.5-int8` es una exportación cuantizada a INT8 del modelo de embeddings de frases `BAAI/bge-small-zh-v1.5`, orientada a la inferencia en dispositivos con acelerador neuronal Qualcomm Hexagon (HTP). El modelo produce vectores de 512 dimensiones para texto en chino y se distribuye en tres formatos: QNN nativo (`context_qnn.bin`), ONNX QDQ (`model.onnx`) y TFLite (`model.tflite`). La cuantización es W8A8 y se ejecuta en el HTP, con tokenización y normalización L2 en el host.

El interés de esta ficha radica en que es un ejemplo de despliegue edge de un modelo de embeddings: reduce el modelo base a unos 22-28 MiB por exportación y consigue latencias de inferencia de entre 3,6 y 4,0 ms p50 en un Qualcomm QCS8550, frente a los 57-58 ms de las variantes en punto flotante equivalentes. La calidad de similitud semántica se degrada de forma moderada (por ejemplo, Spearman de 0,76728 a 0,73750 en el split de test de C-MTEB/STSB con QNN nativo y ONNX QNN EP).

No es un modelo generativo: es un encoder de tipo BERT orientado a `feature-extraction`, pensado para búsqueda semántica, recuperación y clustering en chino sobre hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-zh-v1.5) |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en las exportaciones (tamaño de entrada fijado a batch 1 y 128 tokens) |
| Tipos de cuantizacion | INT8 W8A8 (activaciones y pesos) en el HTP |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | QNN nativo (`context_qnn.bin`), ONNX QDQ (`model.onnx`), TFLite (`model.tflite`) |
| Dimension de embedding | 512 |
| Tamano de ficheros | QNN 24,96 MiB; ONNX 22,63 MiB; TFLite 28,06 MiB |
| Modelo base | BAAI/bge-small-zh-v1.5 (revisión 7999e1d3359715c523056ef9478215996d62a620) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint original `BAAI/bge-small-zh-v1.5`, un encoder transformer de la familia BGE-small orientado a generación de embeddings de frases en chino. Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO); esa información corresponde a la model card de BAAI y no se incluye en la información proporcionada.

La aportación de esta versión es la cadena de cuantización y exportación: conversión a INT8 W8A8 con ejecución en el HTP de Qualcomm, con tres artefactos de despliegue. Las exportaciones usan batch size 1, entrada de 128 tokens y empaquetado de tokens específico por formato (tokens INT32 en QNN nativo, tokens empaquetados en bytes en FP32 para ONNX y bytes de token UINT8 para TFLite). La tokenización y la normalización L2 se realizan en el host, fuera del grafo acelerado. El autor validó el despliegue sobre QTI Linux aarch64 con QCS8550 HTP v73 y QAIRT 2.47.0.260601.

## Capacidades

- Generación de embeddings de frases en chino de 512 dimensiones para tareas de similitud semántica.
- Extracción de características (`feature-extraction`) y recuperación semántica.
- Ejecución acelerada en el Hexagon Tensor Processor (HTP) de Qualcomm con cuantización INT8 W8A8.
- Tres formatos de despliegue: QNN nativo, ONNX con QNN Execution Provider y TFLite con delegado QNN.
- Similitud por coseno entre vectores normalizados L2 (la normalización se hace en el host).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un encoder, no un modelo generativo.
- Contexto limitado a 128 tokens por entrada en las exportaciones publicadas.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles o embebidas en chino: el modelo genera embeddings de 512 dimensiones en unos 3,6-4,0 ms p50 en QCS8550, lo que permite indexar y consultar catálogos locales sin salida a la nube.
- Deduplicación y clustering de textos cortos en dispositivo: con entradas de hasta 128 tokens y vectores normalizados, se pueden agrupar titulares, consultas o mensajes por similitud de coseno en tiempo real.
- Clasificación zero-shot por similitud: comparar la embedding de una consulta con embeddings de etiquetas precalculadas para enrutar peticiones o moderar contenido en local.
- Recuperación aumentada (RAG) en el edge: usar el modelo como retriever sobre un índice vectorial local en chino, aprovechando la latencia de milisegundos y el tamaño reducido de los artefactos (22-28 MiB).
- Filtrado previo en pipelines de atención al cliente: calcular similitud entre la consulta del usuario y respuestas frecuentes antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Detección de duplicados en ingesta de datos: procesar lotes de documentos cortos en chino en un dispositivo con NPU Qualcomm para marcar registros repetidos antes de enviarlos a un sistema central.
- Validación de calidad de embeddings en producción: usar las métricas de Spearman publicadas (C-MTEB/STSB) como referencia para monitorizar deriva tras cambios de SDK o de runtime.

## Benchmarks y rendimiento

| Export | Split C-MTEB/STSB | Spearman original → INT8 |
|---|---|---|
| QNN nativo / ONNX QNN EP | Test, 1.361 pares | 0,76728 → 0,73750 |
| TFLite QNN delegate | Validación reservada, 1.061 pares | 0,80410 → 0,77702 |

| Runtime y alcance de la medición | p50 / p95 ms, float → INT8 |
|---|---|
| QNN native backend execute | 57,772 / 58,061 → 3,615 / 3,628 |
| ONNX QNN EP `Session.Run` | 58,1208 / 58,4633 → 3,64188 / 3,65453 |
| TFLite QNN `Invoke` | 5,83104 / 5,85052 → 3,97099 / 3,99474 |

Notas del autor: cada comparativa de latencia usa el build en punto flotante correspondiente, 10 calentamientos y una inferencia cronometrada por frase; la tokenización y la normalización quedan fuera del tramo cronometrado. La exportación nativa perdió 0,02978 de Spearman frente al límite de 0,03. Las filas de TFLite usan un split y una línea base en punto flotante distintos, por lo que no constituyen una comparación entre runtimes.

## Requisitos de hardware

- Hardware de referencia: Qualcomm QCS8550 con HTP v73, sobre QTI Linux aarch64.
- Runtime de referencia: QAIRT 2.47.0.260601; ONNX Runtime 1.24.4 con QNN EP; TFLite C 2.11.1 con delegado QNN.
- VRAM/RAM: no se publica un requisito explícito de memoria; los artefactos ocupan entre 22,63 y 28,06 MiB, por lo que la huella es reducida.
- GPU de escritorio: no aplica; las exportaciones están orientadas al HTP de Qualcomm, no a CUDA.
- Despliegue: QNN nativo con `qnn-net-run`, ONNX Runtime con QNN EP y TFLite con delegado QNN. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 3,615 ms (QNN nativo), 3,64188 ms (ONNX QNN EP) y 3,97099 ms (TFLite QNN Invoke) para INT8; p95 de 3,628, 3,65453 y 3,99474 ms respectivamente.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| anan19990108/bge-small-zh-v1.5-int8 | no disponible | 128 tokens (exportaciones) | QNN, ONNX, TFLite | MIT | Cuantizado INT8 W8A8 para HTP Qualcomm |
| BAAI/bge-small-zh-v1.5 | no disponible | no disponible | safetensors | MIT | Modelo base en punto flotante, para GPU/CPU |
| Otras variantes cuantizadas de BGE-small-zh | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de otros modelos de embeddings en chino comparables.

## Limitaciones y advertencias

- Solo soporta chino; no se documenta multilingüismo.
- Contexto limitado a 128 tokens por entrada en las exportaciones publicadas; textos más largos requieren truncado o segmentación.
- La cuantización INT8 introduce pérdida de calidad: en el split de test de C-MTEB/STSB el Spearman baja de 0,76728 a 0,73750, y el autor señala una pérdida de 0,02978 frente a un límite de 0,03 en la exportación nativa.
- Las exportaciones están validadas para QCS8550 HTP v73 y QAIRT 2.47.0.260601; el contexto QNN nativo es específico de ese objetivo y puede no funcionar en otros chips o versiones de SDK.
- El autor advierte de un desajuste histórico entre cabeceras y runtime en TFLite y recomienda revisar las comprobaciones de colocación antes de usar otro build de SDK.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones erróneas por similitud en dominios fuera de distribución.
- Licencia MIT: permite uso comercial, pero se recomienda conservar los avisos de licencia del modelo base y de los ejemplos.
- El repositorio tiene pocas descargas (77) y ningún like en el momento de la consulta; la validación externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/bge-small-zh-v1.5-int8
- Repositorio de exportaciones (referenciado en la model card): https://huggingface.co/anan19990108/bge-small-zh-v1.5-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Checkpoint base (revisión 7999e1d3359715c523056ef9478215996d62a620): https://huggingface.co/BAAI/bge-small-zh-v1.5/blob/7999e1d3359715c523056ef9478215996d62a620/model.safetensors
- Registro de validación: `evaluation/results.json` (en el repositorio de exportaciones)
- Configuración de formas de entrada: `config.json` (en el repositorio de exportaciones)
- Hashes de ficheros: `SHA256SUMS` (en el repositorio de exportaciones)
