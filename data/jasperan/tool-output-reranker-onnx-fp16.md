# jasperan/tool-output-reranker-ONNX-fp16

## Resumen
`tool-output-reranker-ONNX-fp16` es una versión cuantizada a media precisión (fp16) y en formato ONNX del modelo `tool-output-reranker` v2, un cross-encoder de 23 millones de parámetros desarrollado por el usuario jasperan. Su propósito es puntuar cada línea de la salida de una herramienta (logs, resultados de búsqueda, salida de comandos) frente a la consulta o intención de un agente de programación, de modo que las líneas relevantes se conserven y el resto se descarte, reduciendo el contexto que se envía al LLM.

El modelo resuelve un problema concreto de los agentes de código: las salidas de herramientas son extensas y ruidosas, y consumen ventana de contexto sin aportar señal. Al ser un cross-encoder BERT, puntúa pares (pregunta, línea con contexto) y devuelve logits que ordenan las líneas de un mismo resultado, no probabilidades. Esta variante ONNX fp16 ocupa un único archivo de 46 MB y está pensada para inferencia en GPU con ONNX Runtime, manteniendo el 99,9 % de las líneas top-10 del modelo original.

Es relevante por su tamaño reducido (23 M de parámetros), su licencia Apache 2.0 y su integración tanto en Python (sentence-transformers con backend ONNX) como en Oracle AI Database mediante la herramienta `onnx2oracle`. Solo trabaja en inglés y está entrenado con preguntas cortas (hasta 62 tokens, unas 45 palabras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (sentence-transformers), exportado a ONNX |
| Parametros totales | 23 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Entrenado con preguntas de hasta 62 tokens (unas 45 palabras); la entrada combina pregunta y vista de línea con 4 líneas antes y 4 después |
| Tipos de cuantizacion | fp16 (esta variante); el autor publica tambien int8 y versiones sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un unico archivo de 46 MB) |

## Arquitectura y entrenamiento
El modelo es un cross-encoder de tipo BERT de 23 millones de parámetros que sigue el formato de sentence-transformers y se ha exportado a ONNX con precisión fp16. Recibe pares (pregunta, vista de línea) y produce un logit por par. La vista de línea que espera el modelo tiene la forma `linea | encabezado o inicio de su bloque | 4 lineas antes | 4 lineas despues`, de modo que el modelo puntúa la línea junto con su posición estructural en el resultado.

El entrenamiento se realizó sobre el dataset `jasperan/tool-output-reranker-data`, con preguntas de hasta 62 tokens (unas 45 palabras) y el objetivo de predecir qué líneas son necesarias para responder a la pregunta del agente. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Se desconoce también si hubo fases de decodificación especulativa o atención lineal; no aplican en un cross-encoder de este tamaño.

## Capacidades
- Puntuación de relevancia línea a línea de la salida de una herramienta frente a una pregunta o intención, devolviendo logits ordenables.
- Ordenación (ranking) de las líneas de un mismo resultado para seleccionar las más relevantes.
- Integración con agentes de programación para podar contexto (context pruning) antes de enviar la salida al LLM.
- Uso con sentence-transformers y backend ONNX (`CrossEncoder(..., backend="onnx")`).
- Carga e inferencia en Oracle AI Database mediante `onnx2oracle` (probado con onnx2oracle 0.3.0 y Oracle AI Database Free 23.26.4).
- Ejecución en GPU con ONNX Runtime y en CPU; el modelo es un cross-encoder de ranking de texto.
- Sin capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso; no es un modelo conversacional.

## Casos de uso
- Poda de contexto en agentes de código: antes de reenviar la salida de una herramienta (grep, logs, build) al LLM, el agente construye una vista por línea y usa el modelo para quedarse solo con las líneas con mayor logit, reduciendo el consumo de tokens.
- Diagnóstico de logs en CI/CD: dado un fallo de pipeline, el modelo ordena las líneas de la salida del job y destaca las que explican el error (por ejemplo, un `401 unauthorized` en un refresco de token), permitiendo mostrar al desarrollador solo las relevantes.
- Búsqueda de causa raíz en trazas largas: el agente formula la pregunta que intenta resolver y el modelo puntúa cada línea del volcado de la traza, seleccionando las que responden a esa pregunta.
- Preprocesado para RAG sobre salidas de herramientas: las líneas seleccionadas se almacenan o se incluyen en el prompt de un modelo mayor, mejorando la señal frente a un simple troceado.
- Ejecución en base de datos Oracle con `onnx2oracle`: el modelo se carga en Oracle AI Database y se puntúan filas de una tabla de salidas de herramientas mediante una consulta SQL con la función `PREDICTION`, sin salir del motor de base de datos.
- Despliegue en entornos sin GPU: al ser ONNX fp16 de 46 MB, puede ejecutarse en CPU (el autor mide 3,0 s para 100 líneas en dos hilos de CPU en Python) o en navegador.
- Deduplicación o priorización de líneas de salida de comandos: en tareas de exploración, el modelo ordena las líneas para que el agente conserve solo las que aportan información nueva.

## Benchmarks y rendimiento
El autor publica resultados sobre 266 salidas retenidas comparando esta variante con el modelo original:

| Metrica | Esta version (ONNX-fp16) | Modelo original |
|---|---:|---:|
| Squeez: order | 0.921 | 0.921 |
| Squeez: top 10% | 76.5% | 76.5% |
| SWE-Pruner Pro: order | 0.833 | 0.833 |
| SWE-Pruner Pro: top 10% | 64.6% | 64.8% |

*Order* indica la frecuencia con la que una línea necesaria puntúa por encima de otra línea de la misma salida (0,5 es azar); *top 10%* es la proporción de líneas necesarias entre las diez mejores.

Tiempos de ordenación de 100 líneas en dos hilos de CPU (Intel Xeon Platinum 8358, mediana de 12 salidas retenidas de 80 a 120 líneas):

| Version | En Python | En Oracle AI Database |
|---|---:|---:|
| tool-output-reranker | 2.2 s | - |
| tool-output-reranker-ONNX-int8 | 1.5 s | 2.2 s |
| esta version (ONNX-fp16) | 3.0 s | 6.3 s |
| tool-output-reranker-ONNX | 2.5 s | 4.8 s |
| tool-output-reranker-OpenVINO-int8 | 2.7 s | - |
| tool-output-reranker-OpenVINO | 3.5 s | - |
| oracle/tool-output-reranker.onnx | - | 2.7 s |

El autor indica que estos tiempos sirven para comparar versiones entre sí y que en producción variarán.

## Requisitos de hardware
- Inferencia con 23 millones de parámetros y un archivo ONNX de 46 MB: cabe sin problemas en GPU de consumo y en CPU.
- GPU recomendadas: no hay una recomendación explícita; el autor destaca la ejecución con ONNX Runtime en GPU y también en CPU.
- Cabe en GPU de consumo tipo RTX 4090, así como en GPU de centro de datos (A100, H100) y en CPU multihilo.
- Opciones de despliegue: sentence-transformers con backend ONNX (`pip install "sentence-transformers[onnx]"`), ONNX Runtime, y Oracle AI Database con `onnx2oracle` (probado con Oracle AI Database Free 23.26.4).
- Latencia y throughput: 3,0 s para 100 líneas en Python con dos hilos de CPU (procesando 32 líneas por lote); 6,3 s en Oracle AI Database (una línea a la vez) en el mismo hardware de referencia. No se informa de latencia en GPU.
- La documentación indica que el modelo fue entrenado con preguntas de hasta 62 tokens y que se recortan las más largas.

## Comparativa con modelos similares
No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (cross-encoders específicos para salidas de herramientas). La comparativa disponible es entre las variantes del propio modelo:

| Variante | Formato | Tamano | Coincidencia top-10 con el original |
|---|---|---:|---:|
| tool-output-reranker | PyTorch | 91 MB | 100,0% |
| tool-output-reranker-ONNX-int8 | ONNX int8 | 23 MB | 96,0% |
| tool-output-reranker-ONNX-fp16 | ONNX fp16 | 46 MB | 99,9% |
| tool-output-reranker-ONNX | ONNX | 91 MB | 100,0% |
| tool-output-reranker-OpenVINO-int8 | OpenVINO int8 | 23 MB | 99,0% |
| tool-output-reranker-OpenVINO | OpenVINO | 91 MB | 100,0% |

La "coincidencia top-10" indica cuántas de las 10 mejores líneas del original también selecciona cada variante.

## Limitaciones y advertencias
- Solo inglés: la model card indica "English" como único idioma soportado.
- Las puntuaciones son logits: ordenan líneas dentro de un mismo resultado y no deben interpretarse como probabilidades ni compararse entre resultados distintos.
- Entrenado con preguntas de hasta 62 tokens (unas 45 palabras); las preguntas más largas deben recortarse.
- Depende del formato de entrada esperado: `linea | encabezado o inicio del bloque | 4 lineas antes | 4 lineas despues`. Usar otro formato degrada la puntuación.
- Riesgo de alucinación o de seleccionar líneas irrelevantes: no se publican medidas de precisión absoluta más allá de las métricas de ordenación frente al original; el rendimiento en dominios distintos de los datos de entrenamiento es desconocido.
- El modelo no genera texto ni razona por sí mismo; es un componente de ranking dentro de un pipeline mayor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y distribución.
- No se detalla la composición del dataset de entrenamiento ni sesgos conocidos; al ser un modelo entrenado en inglés y orientado a salidas de herramientas, los sesgos lingüísticos y de dominio no están caracterizados.
- El repositorio figura con tamaño de 0,0 GB en la metadata de Hugging Face, aunque el archivo ONNX descrito pesa 46 MB; conviene verificarlo al descargar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jasperan/tool-output-reranker-ONNX-fp16
- Modelo original: https://huggingface.co/jasperan/tool-output-reranker
- Dataset: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Demo (Space): https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Código (GitHub): https://github.com/jasperan/oracle-vector-agent
- Herramienta onnx2oracle: https://github.com/jasperan/onnx2oracle
- Colección "Tools for coding agents": https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Perfil del autor: https://huggingface.co/jasperan
