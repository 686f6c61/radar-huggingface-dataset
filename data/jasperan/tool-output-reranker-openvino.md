# jasperan/tool-output-reranker-OpenVINO

## Resumen

`tool-output-reranker-OpenVINO` es la versión en formato OpenVINO, a precisión completa, del cross-encoder `tool-output-reranker` (v2) desarrollado por jasperan. Su función es puntuar cada línea de la salida de una herramienta (logs, tests, comandos de shell, código) frente a la pregunta que un agente de programación intenta responder, de modo que las líneas relevantes se conserven y el resto pueda descartarse. Resuelve el problema de la poda de contexto en agentes: las salidas de herramientas son largas y ruidosas, y este modelo permite reducir su tamaño antes de pasarlas al LLM.

El modelo tiene 23 millones de parámetros y se distribuye como un único fichero de 91 MB en formato OpenVINO. Se integra mediante `sentence-transformers` con backend OpenVINO y está pensado para ejecutarse en CPU (el autor lo orienta a dos hilos de CPU, el máximo que usa Oracle AI Database Free) o en navegador. La licencia es Apache 2.0 y solo soporta inglés.

Es relevante ahora porque la gestión de contexto en agentes de código es un cuello de botella práctico: un reranker pequeño y determinista que filtra salidas de herramientas permite mantener conversaciones más largas sin degradar la ventana del modelo principal, y esta variante reproduce exactamente (100 % de coincidencia en las mejores líneas) los resultados del modelo original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (según tags: bert, cross-encoder) |
| Parametros totales | 23 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como ventana formal; el autor indica que se entrenó con preguntas de hasta 62 tokens (unas 45 palabras) y pide recortar las más largas |
| Tipos de cuantizacion | Esta versión es precisión completa (91 MB); existen variantes int8 (23 MB) y ONNX fp16 (46 MB) publicadas por el mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (un único fichero `openvino/openvino_model.xml`, 91 MB) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder (reranker) basado en BERT con 23 millones de parámetros, que puntúa pares (pregunta, línea de salida de herramienta) y devuelve un logit de ordenación. El formato de entrada con el que se entrenó combina la línea objetivo con su contexto estructural: `line | heading o inicio de su bloque | 4 líneas anteriores | 4 líneas posteriores`. El espacio de demostración y el README incluyen una función `view()` que construye exactamente esa representación a partir del texto de la salida.

El modelo base es `jasperan/tool-output-reranker` (v2) y esta variante es su conversión a OpenVINO a precisión completa, sin recuantización; el autor verificó que reproduce el mismo orden y el mismo top 10 % que el original. El conjunto de datos de entrenamiento es `jasperan/tool-output-reranker-data`. El autor advierte que la mayoría de las etiquetas fueron generadas por modelos de lenguaje: son consistentes, pero no siempre correctas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Ranking de líneas de salida de herramientas frente a una pregunta o intención del agente de programación.
- Puntuación de pares (consulta, línea con contexto) mediante cross-encoder, devolviendo logits que ordenan las líneas de un mismo resultado (no son probabilidades).
- Poda de contexto para agentes de código: conserva las líneas relevantes y descarta las irrelevantes antes de pasar la salida al LLM.
- Procesamiento de salidas de código, tests, logs y comandos de shell en inglés.
- Ejecución en CPU con dos hilos (orientado al entorno de Oracle AI Database Free) y en navegador mediante OpenVINO.
- Integración con `sentence-transformers` mediante `CrossEncoder(..., backend="openvino")`.
- No soporta tool calling, agentes multi-paso, visión ni audio: es exclusivamente un modelo de ranking de texto.

## Casos de uso

- Poda de logs en un agente de depuración: antes de enviar un log de 100-120 líneas al LLM, el agente construye la vista `line | heading | 4 antes | 4 después` de cada línea, las puntúa con el modelo y conserva solo el top 10 %; el ejemplo del README identifica la línea `ERROR token refresh failed: 401 unauthorized` entre ruido de peticiones informativas.
- Reducción de salidas de tests en pipelines de CI: el agente pregunta "¿por qué falla el test X?" y el reranker prioriza las líneas de error y traza frente a las líneas de ejecución correcta, reduciendo el contexto enviado al modelo principal.
- Limpieza de salidas de comandos de shell dentro de un agente de programación: tras ejecutar un comando largo, se puntúan las líneas y se descartan las irrelevantes antes de continuar el razonamiento.
- Implementación en base de datos: el autor lo orienta a Oracle AI Database Free con dos hilos de CPU, donde el modelo puntúa líneas una a una dentro de la base de datos (la variante OpenVINO está pensada para CPU y navegador; el fichero ONNX `oracle/tool-output-reranker.onnx` se carga desde `install.py`).
- Ejecución en navegador o entorno sin GPU: al ser un único fichero OpenVINO de 91 MB, se puede desplegar en clientes ligeros o entornos con CPU compartida (Intel Xeon Platinum 8358 en las pruebas del autor).
- Selección de líneas relevantes en flujos de análisis de código: dado un fragmento de código con encabezados y estructura, el modelo puntúa cada línea frente a la pregunta del agente y permite quedarse con la sección relevante.

## Benchmarks y rendimiento

Resultados sobre 266 salidas retenidas, comparados con el modelo original en las mismas salidas (según la model card):

| Métrica | Este fichero | Original |
|---|---:|---:|
| Squeez: order | 0.921 | 0.921 |
| Squeez: top 10 % | 76.5 % | 76.5 % |
| SWE-Pruner Pro: order | 0.833 | 0.833 |
| SWE-Pruner Pro: top 10 % | 64.8 % | 64.8 % |

*Order* es la frecuencia con la que una línea necesaria puntúa por encima de otra línea de la misma salida (0.5 es azar). *Top 10 %* es la proporción de líneas necesarias entre las diez mejores.

Tiempos para ordenar 100 líneas con dos hilos de CPU (mediana sobre 12 salidas retenidas de 80 a 120 líneas, cada una ordenada tres veces, en un servidor compartido con Intel Xeon Platinum 8358; en Python las líneas pasan de 32 en 32 y en la base de datos de una en una):

| Versión | En Python | En Oracle AI Database |
|---|---:|---:|
| tool-output-reranker | 2,2 s | - |
| tool-output-reranker-ONNX-int8 | 1,5 s | 2,2 s |
| tool-output-reranker-ONNX-fp16 | 3,0 s | 6,3 s |
| tool-output-reranker-ONNX | 2,5 s | 4,8 s |
| tool-output-reranker-OpenVINO-int8 | 2,7 s | - |
| **esta versión** | 3,5 s | - |
| `oracle/tool-output-reranker.onnx` | - | 2,7 s |

Otros benchmarks (MMLU, HumanEval, GSM8K) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero ocupa 91 MB en disco. No se dispone de cifras de VRAM para OpenVINO.
- GPU recomendadas: no disponible para esta variante (el autor indica PyTorch/GPU para el modelo original; OpenVINO está orientado a CPU o navegador).
- Cabe en cualquier CPU con suficiente memoria para 91 MB de pesos; el autor lo probó con dos hilos en Intel Xeon Platinum 8358.
- Opciones de despliegue: `sentence-transformers` con backend `openvino` (`CrossEncoder("jasperan/tool-output-reranker-OpenVINO", backend="openvino", model_kwargs={"file_name": "openvino/openvino_model.xml"})`); también existen variantes ONNX y el fichero `oracle/tool-output-reranker.onnx` para Oracle AI Database. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,5 s para ordenar 100 líneas en Python con dos hilos de CPU (mediana de 12 salidas, tres repeticiones).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | Coincidencia con el original (top 10 %) | Licencia | Ejecución |
|---|---|---|---:|---:|---|---|
| **tool-output-reranker-OpenVINO (esta versión)** | 23 M | OpenVINO fp | 91 MB | 100,0 % | Apache 2.0 | CPU / navegador |
| tool-output-reranker (original) | 23 M | PyTorch | 91 MB | 100,0 % | Apache 2.0 | GPU / CPU |
| tool-output-reranker-ONNX-int8 | 23 M | ONNX int8 | 23 MB | 96,0 % | Apache 2.0 | CPU |
| tool-output-reranker-ONNX-fp16 | 23 M | ONNX fp16 | 46 MB | 99,9 % | Apache 2.0 | GPU |
| tool-output-reranker-OpenVINO-int8 | 23 M | OpenVINO int8 | 23 MB | 99,0 % | Apache 2.0 | CPU / navegador |

La comparación con otros rerankers en los conjuntos de test completos está, según el autor, en la model card del modelo original; no se dispone de esos datos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés, y entrenado principalmente con código, tests, logs y salidas de shell; el rendimiento en otros dominios se documenta en la card del original.
- La mayoría de las etiquetas de entrenamiento fueron generadas por modelos de lenguaje: son consistentes, pero no siempre correctas.
- El modelo omite líneas necesarias: el autor recomienda mantener la salida original accesible para el agente.
- No está diseñado para búsqueda web ni recuperación de documentos.
- Las preguntas de entrenamiento tienen hasta 62 tokens (unas 45 palabras); las preguntas más largas deben recortarse.
- Los scores son logits para ordenar líneas de un mismo resultado, no probabilidades calibradas.
- El orden de las líneas solo es comparable dentro de una misma salida.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado y sin adopción verificada.

## Enlaces

- Hugging Face: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO
- Modelo original: https://huggingface.co/jasperan/tool-output-reranker
- Demo (Space): https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Dataset: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Código: https://github.com/jasperan/oracle-vector-agent
- Colección: https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Perfil del autor: https://huggingface.co/jasperan
