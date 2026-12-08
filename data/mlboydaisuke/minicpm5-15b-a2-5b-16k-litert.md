# mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-16k-LiteRT es una redistribución del modelo MiniCPM5-15B-A2.5B de OpenBMB, empaquetada en formato `.litertlm` para el runtime LiteRT-LM de Google sobre GPU de Apple Silicon. La modificación principal respecto al archivo original de OpenBMB es la ampliación de la ventana de contexto de 4.096 a 16.384 tokens, manteniendo los pesos byte a byte. El modelo base es un transformer con mezcla de expertos (MoE) de 15.000 millones de parámetros totales y 2.500 millones activos por token.

El propósito del autor, mlboydaisuke, es habilitar bucles de agente locales que requieran más de 4.096 tokens de contexto en un Mac con chip de la serie M. El archivo está pensado para ejecutarse exclusivamente con LiteRT-LM en GPU, no en CPU ni en teléfonos, y solo se ha validado con una versión nightly concreta del runtime (0.21.0.dev20261203) en un Mac Studio M4 Max de 128 GB.

La relevancia de esta ficha radica en que documenta una adaptación de bajo nivel de un modelo MoE para inferencia local en hardware de consumo profesional, con decisiones técnicas explícitas (activaciones en fp32, caché KV ampliada, operadores compuestos de GPU) y con comprobaciones empíricas publicadas por el autor. No se trata de un modelo nuevo, sino de un artefacto de despliegue derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) dispersa, según el modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.000 millones (según nomenclatura del modelo base) |
| Parametros activos | 2.500 millones (según nomenclatura del modelo base) |
| Longitud de contexto | 16.384 tokens (prompt y respuesta juntos), declarada en el archivo |
| Tipos de cuantizacion | Expertos enrutados en int4; resto de matrices (capas totalmente conectadas y tabla de tokens) en int8; activaciones en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (un único archivo de 8.288.837.552 bytes, sha256 7f32ca272770e667507d30a600c4791b64199c34680baa443fcfffa0a35c7ccc) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos dispersa: de los 15.000 millones de parámetros totales, solo 2.500 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Esta ficha no redistribuye ni reentrena los pesos: el autor declara que los bytes de los pesos son idénticos a los del archivo `sparse_mixed/minicpm5-sparse_mixed.litertlm` de OpenBMB en la revisión `45c328c9`, con expertos enrutados en int4 y el resto de matrices en int8.

La intervención técnica se limita al grafo de ejecución dentro de la sección `tf_lite_prefill_decode`: se elevó la caché KV de 4.096 a 16.384 entradas, se reescribieron la actualización de caché y las matmuls de atención como operadores compuestos de GPU de LiteRT-LM, se añadió una firma `prefill_1024` junto a la existente `prefill_128` y se reempaquetó la sección declarando `prefer_activation_type = "fp32"` y `max_num_tokens: 16384`. El tokenizador y los datos del embedder no se modificaron. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

La decisión de usar activaciones en fp32 responde a un problema concreto: el grafo calcula la posición rotatoria a partir del índice del token en coma flotante, y fp16 no puede representar todos los enteros por encima de 2.048. El autor cita el issue #3913 de LiteRT-LM, que documenta salidas incorrectas a partir de unos 3.700 tokens con Gemma 4 E4B en GPU de iOS en fp16 y salidas correctas en float32.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base MiniCPM5-15B-A2.5B.
- Razonamiento matemático: el autor reporta 97/100 en las preguntas 0–99 de GSM8K con decodificación greedy y modo thinking desactivado.
- Generación y edición de código: el caso de uso validado es un agente de programación que corrige tests de un proyecto Python.
- Modo thinking activable y desactivable (etiquetas think), con comportamiento distinto en precisión y en consumo de contexto.
- Capacidad de copia literal de fragmentos largos: el autor mide la habilidad de reproducir la línea siguiente a una cita en archivos de la biblioteca estándar de Python.
- Soporte de conversaciones multi-turno mediante el objeto `create_conversation` de LiteRT-LM.
- Capacidades de agente en bucle local: el modelo emite comandos y recibe resultados dentro de una aplicación de escritorio.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling nativo: no disponible en la información proporcionada.

## Casos de uso

- Agente de corrección de tests en local: el escenario validado por el autor es una página local donde el modelo recibe un proyecto Python con tests fallando, emite comandos para inspeccionar y editar archivos, y repite hasta que los tests pasan. El contexto de 16.384 tokens permite mantener el historial de comandos y las salidas de error sin reiniciar la conversación.
- Asistencia de programación en un Mac sin conexión: al ejecutarse sobre la GPU de un Apple Silicon con LiteRT-LM, el modelo permite autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Procesamiento de documentos de longitud media: con 16.384 tokens de ventana se pueden resumir o extraer datos de informes, contratos o transcripciones de varias páginas en una sola pasada, algo imposible con la versión de 4.096 tokens de OpenBMB.
- Automatización de tareas de shell y DevOps: el modelo puede encadenar comandos y leer sus salidas dentro de un bucle de agente, útil para scripts de mantenimiento guiados por lenguaje natural en una estación de trabajo.
- Análisis de trazas y registros: la ventana ampliada permite pegar bloques de logs de varios miles de tokens y pedir diagnóstico o resumen, aprovechando la capacidad de copia literal medida por el autor.
- Prototipado e investigación de MoE en hardware de consumo: investigadores pueden estudiar el comportamiento de un MoE de 15B/2,5B activos con cuantización mixta int4/int8 en una GPU de Apple, sin necesidad de clústeres con A100 o H100.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir el efecto de fp32 frente a fp16 en tareas de contexto largo, dado que el autor publica resultados de ambos regímenes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la GPU de un Mac Studio M4 Max (128 GB, macOS 27.0) con litert-lm-nightly 0.21.0.dev20261203. GSM8K con decodificación greedy (top-k 1) y thinking desactivado; prueba de copia con el sampler por defecto y thinking desactivado; agente con los ajustes de la aplicación y thinking activado.

| Prueba | Este archivo (fp32) | Este grafo en fp16 | Archivo de OpenBMB (fp32) |
|---|---:|---:|---:|
| GSM8K, preguntas 0–99, máximo 2.048 tokens nuevos | 97/100 | — | 96/100 |
| Copiar la línea siguiente a una cita, prompts de ~2.400 y ~3.600 tokens (80) | 46/80 | — | 45/80 |
| La misma prueba, prompts de ~8.000 y ~12.000 tokens (20) | 12/20 | 0/20 | no aplica (ventana de 4.096) |
| Agente de programación, ejemplo incluido (5 tests fallando) | 5 de 5 tests pasan en 5 de 5 ejecuciones | — | 4 ejecuciones sin cambios en el proyecto; tests siguen fallando |

En la prueba de copia con prompts largos, el archivo en fp32 obtiene 12/20 frente a 0/20 del mismo grafo en fp16, lo que confirma el problema de precisión de la posición rotatoria descrito en la sección de arquitectura. El autor no publica datos de latencia ni de throughput (tokens por segundo).

## Requisitos de hardware

- VRAM o memoria unificada: el archivo pesa 8,3 GB; LiteRT-LM genera además unos 8 GB de caché de GPU en el primer arranque, por lo que se recomienda disponer de unos 17 GB de disco libre junto al modelo.
- Hardware validado: Mac Studio M4 Max con 128 GB de memoria unificada y macOS 27.0, ejecutando en GPU.
- Hardware no validado por el autor: otros Mac, CPU, teléfonos y otras versiones de LiteRT-LM.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el artefacto está empaquetado para LiteRT-LM y no se distribuye en formatos para estos entornos.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en la GPU integrada de un Apple Silicon con memoria unificada suficiente; no hay datos sobre GPUs discretas de consumo.
- Opciones de despliegue: exclusivamente LiteRT-LM (paquete `litert-lm-nightly==0.21.0.dev20261203`), con backend GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito de Python: 3.10 o superior (el `/usr/bin/python3` de macOS 27.0 es 3.9.6 y no sirve).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-16k-LiteRT (este) | 15B totales / 2,5B activos | 16.384 | `.litertlm` | Apache 2.0 | Hugging Face, repo de 8,3 GB |
| MiniCPM5-15B-A2.5B-LiteRT (OpenBMB) | 15B totales / 2,5B activos | 4.096 | `.litertlm` | Apache 2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B (OpenBMB) | 15B totales / 2,5B activos | no disponible | safetensors (previsiblemente) | Apache 2.0 | Hugging Face |

La comparación relevante es con el artefacto del que deriva: este archivo cuadruplica la ventana de contexto y mejora la fiabilidad en el agente de programación (5 de 5 ejecuciones correctas frente a 4 ejecuciones fallidas), a cambio de requerir más memoria para la caché KV y de fijar activaciones en fp32. Frente al modelo base sin empaquetar, la diferencia es de formato y runtime, no de pesos.

## Limitaciones y advertencias

- Solo se ha probado con litert-lm-nightly 0.21.0.dev20261203 en la GPU de un Mac Studio M4 Max; el autor declara explícitamente que no ha probado otras versiones de LiteRT-LM, otros Mac, la CPU ni teléfonos.
- El backend GPU genera unos 8 GB de caché en el primer arranque y los lee en arranques posteriores; sin ese espacio en disco el modelo no arrancará correctamente.
- Si un mensaje no cabe en el contexto restante, LiteRT-LM devuelve `RESOURCE_EXHAUSTED`; en la comprobación del autor, los dos mensajes siguientes en la misma conversación también fallaron con `Task failed with state: 7`, y solo una conversación nueva respondió. No hay recuperación automática dentro de la conversación.
- La ventana de 16.384 tokens incluye prompt y respuesta, por lo que el espacio efectivo para la respuesta se reduce a medida que crece el historial.
- Las activaciones en fp32 son necesarias para la precisión en contextos largos; ejecutar el mismo grafo en fp16 degrada la copia de fragmentos largos a 0/20 en la prueba del autor.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a condiciones adicionales no detalladas aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- El autor no publica métricas de latencia ni de throughput, imprescindibles para dimensionar un despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Artefacto LiteRT de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue #3913 de LiteRT-LM sobre fp16 y contexto largo: https://github.com/google-ai-edge/LiteRT-LM/issues/3913
- Agente de programación para Mac del autor: https://github.com/john-rocky/LiteRT-Models/tree/main/minicpm5-agent-mac
