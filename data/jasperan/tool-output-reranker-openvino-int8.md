# jasperan/tool-output-reranker-OpenVINO-int8

## Resumen

`tool-output-reranker-OpenVINO-int8` es una conversión cuantizada a OpenVINO de 8 bits del modelo `jasperan/tool-output-reranker` (v2), un cross-encoder de 23 millones de parámetros desarrollado por el usuario jasperan. Su tarea es puntuar cada línea de la salida de una herramienta (logs, tests, código, shell) frente a la pregunta que intenta resolver un agente de programación, de modo que el agente pueda conservar solo las líneas relevantes y descartar el resto. Esto reduce drásticamente el consumo de contexto en bucles agénticos donde las herramientas devuelven cientos de líneas irrelevantes.

El modelo base está entrenado sobre el dataset `jasperan/tool-output-reranker-data` y se publica como un único fichero OpenVINO de 23 MB, pensado para ejecutarse en CPU o en entornos sin GPU. La versión int8 conserva el 99,0% de las líneas top seleccionadas por el modelo original, con tiempos de 2,7 s para rankear 100 líneas en dos hilos de CPU. Es relevante ahora porque el «context pruning» de salidas de herramientas es una técnica emergente para abaratar y estabilizar agentes de código, y esta variante facilita su despliegue en entornos locales, bases de datos o navegadores.

La licencia es Apache 2.0, el pipeline es `text-ranking` y la librería de referencia es `sentence-transformers` con backend OpenVINO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (según etiquetas del repo) |
| Parámetros totales | 23 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo se entrenó con preguntas de hasta 62 tokens) |
| Tipos de cuantización | int8 (formato OpenVINO `openvino_model_qint8.xml`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (XML + bin) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 23 millones de parámetros, etiquetado en el repositorio como BERT. Se utiliza como reranker: recibe un par (pregunta, línea contextualizada) y devuelve un logit de relevancia. La entrada se construye con el formato `linea | encabezado o inicio de su bloque | 4 líneas antes | 4 líneas después`, según se documenta en el «Quick start» del autor. Esto implica que el modelo no puntúa líneas aisladas, sino líneas inmersas en un pequeño contexto estructural suficiente para entender su pertenencia a un bloque de log, test o salida de shell.

El entrenamiento se realizó sobre el dataset `jasperan/tool-output-reranker-data`, con preguntas de hasta 62 tokens (unas 45 palabras). Según la model card, las etiquetas fueron generadas mayoritariamente por modelos de lenguaje, con lo que se reconoce que son consistentes pero no necesariamente correctas. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset, ni si hubo RLHF o DPO. La versión publicada aquí es una cuantización a 8 bits del modelo base para el runtime OpenVINO.

## Capacidades

- Ranking de líneas de salida de herramientas (logs, tests, código, shell) frente a una pregunta del agente.
- Construcción de entradas con contexto local: línea actual, encabezado del bloque y 4 líneas antes y después.
- Reducción de contexto en agentes de código (context pruning) conservando las líneas relevantes.
- Puntuación por logits: ordena líneas dentro de una misma salida, no genera probabilidades calibradas.
- Ejecución en CPU mediante OpenVINO, sin necesidad de GPU.
- Integración con `sentence-transformers` (backend `openvino`) y con TEI (`text-embeddings-inference`, según tags).
- Compatible con endpoints (tag `endpoints_compatible`).
- No orientado a búsqueda web ni a recuperación documental general.

## Casos de uso

- Poda de contexto en agentes de programación: antes de inyectar la salida de una herramienta en el prompt, el agente ejecuta este reranker sobre las líneas y conserva solo las top-k. Es adecuado porque reduce tokens sin perder la línea que el agente necesita para su siguiente paso.
- Depuración de logs en CI/CD: dado un fallo, se formula una pregunta concreta («por qué falla el refresco de token») y el modelo selecciona las líneas relevantes de miles de líneas de log, acelerando el diagnóstico.
- Análisis de salidas de tests largos: localizar las líneas de aserción que explican un fallo dentro de la salida de pytest, Gradle o Maven, ordenando por relevancia frente a la pregunta del desarrollador.
- Despliegue en entornos sin GPU: gracias a que es un único fichero OpenVINO de 23 MB y 2,7 s por 100 líneas en dos hilos, encaja en servidores modestos o en portátiles de desarrollo.
- Integración en herramientas de terminal: utilidades tipo `grep` semántico que, en lugar de coincidencia literal, ordenan las líneas de una salida por relevancia a la pregunta del usuario.
- Reducción de coste en pipelines con LLM: al podar la salida de herramientas antes de enviarla al modelo principal, se reduce el número de tokens facturados, con un modelo de 23 M en CPU como filtro previo.
- Ejecución en navegador o entornos embebidos: al ser OpenVINO int8 de 23 MB, es viable integrarlo en entornos ligeros junto al agente local.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 266 salidas retenidas, comparando esta versión con el modelo original en el mismo conjunto:

| Métrica | Esta versión (OpenVINO int8) | Original |
|---|---:|---:|
| Squeez: order | 0.921 | 0.921 |
| Squeez: top 10% | 76,5% | 76,5% |
| SWE-Pruner Pro: order | 0.833 | 0.833 |
| SWE-Pruner Pro: top 10% | 64,9% | 64,8% |

Tiempos de ranking de 100 líneas en dos hilos de CPU (Intel Xeon Platinum 8358, mediana de 12 salidas retenidas de 80 a 120 líneas, cada una rankeada tres veces):

| Versión | En Python | En Oracle AI Database |
|---|---:|---:|
| tool-output-reranker (original PyTorch) | 2,2 s | - |
| tool-output-reranker-ONNX-int8 | 1,5 s | 2,2 s |
| tool-output-reranker-ONNX-fp16 | 3,0 s | 6,3 s |
| tool-output-reranker-ONNX | 2,5 s | 4,8 s |
| **esta versión (OpenVINO int8)** | 2,7 s | - |
| tool-output-reranker-OpenVINO | 3,5 s | - |
| `oracle/tool-output-reranker.onnx` | - | 2,7 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; los datos anteriores son evaluaciones de la tarea específica de ranking de líneas de salidas de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el objetivo de esta versión es ejecutar en CPU. Tamaño del fichero: 23 MB.
- GPU recomendadas: no necesaria; OpenVINO puede ejecutar también sobre GPU integradas o discretas Intel, pero el caso de uso declarado es CPU.
- ¿Cabe en GPU de consumo? Sí; con 23 MB de pesos int8, cualquier GPU moderna, integrada o discreta, es sobrada.
- Opciones de despliegue: `sentence-transformers` con `backend="openvino"`, runtime OpenVINO, TEI (`text-embeddings-inference`, según tags del repositorio) y entornos de bases de datos compatibles con modelos ONNX/OpenVINO externos.
- Latencia y throughput estimados: 2,7 s para 100 líneas en dos hilos de CPU de un Xeon Platinum 8358, con batch de 32 en Python (según la model card). En propio hardware los valores variarán.
- Nota: el modelo se entrenó con preguntas de hasta 62 tokens; conviene truncar preguntas más largas antes de llamar al reranker.

## Comparativa con modelos similares

| Versión | Tamaño | Top 10% conservado (vs. original) | Notas |
|---|---:|---:|---|
| tool-output-reranker (PyTorch) | 91 MB | 100,0% | Requiere GPU o CPU con PyTorch |
| tool-output-reranker-ONNX | 91 MB | 100,0% | ONNX en CPU/GPU |
| tool-output-reranker-ONNX-fp16 | 46 MB | 99,9% | ONNX fp16 |
| tool-output-reranker-ONNX-int8 | 23 MB | 96,0% | ONNX int8, CPU o navegador |
| tool-output-reranker-OpenVINO | 91 MB | 100,0% | OpenVINO sin cuantizar |
| **tool-output-reranker-OpenVINO-int8** | 23 MB | 99,0% | OpenVINO int8, foco en CPU |
| `oracle/tool-output-reranker.onnx` | No disponible | No disponible | Cargado por `install.py` en Oracle |

Todas las variantes comparten la misma tarea y dataset de entrenamiento. La comparación con otros rerankers generalistas (por ejemplo, modelos de reranking de búsqueda) no figura en la información disponible; el autor remite a la página del modelo original para esa comparativa.

## Limitaciones y advertencias

- Solo inglés. La información del autor indica que está entrenado principalmente sobre código, tests, logs y salida de shell; su comportamiento en otros dominios es deficiente.
- Sesgos y ruido de etiquetas: las etiquetas fueron generadas mayoritariamente por modelos de lenguaje, por lo que son consistentes pero no siempre correctas.
- Puede omitir líneas relevantes. El autor recomienda mantener la salida original accesible para el agente como red de seguridad.
- No está diseñado para búsqueda web ni recuperación documental general.
- Los scores son logits: sirven para ordenar líneas dentro de una misma salida, no como probabilidades calibradas.
- Se entrenó con preguntas de hasta 62 tokens; preguntas más largas deben truncarse o el rendimiento puede degradarse.
- La ventana de contexto del cross-encoder no se documenta explícitamente; la entrada efectiva incluye la línea, el encabezado y 4 líneas a cada lado, y debe respetarse ese formato para obtener el comportamiento esperado.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin restricciones copyleft, pero el autor no publica garantías sobre el modelo.
- La cuantización int8 introduce una pérdida mínima (99,0% frente al 100% del original en top 10%), pero puede afectar a casos límite; para máxima fidelidad usar la versión OpenVINO sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO-int8
- Modelo original: https://huggingface.co/jasperan/tool-output-reranker
- Variante ONNX int8: https://huggingface.co/jasperan/tool-output-reranker-ONNX-int8
- Variante ONNX fp16: https://huggingface.co/jasperan/tool-output-reranker-ONNX-fp16
- Variante ONNX: https://huggingface.co/jasperan/tool-output-reranker-ONNX
- Variante OpenVINO: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO
- Dataset: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Demo: https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Código: https://github.com/jasperan/oracle-vector-agent
- Colección: https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Perfil del autor: https://huggingface.co/jasperan
