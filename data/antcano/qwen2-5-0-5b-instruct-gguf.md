# antcano/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

`antcano/Qwen2.5-0.5B-Instruct-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, generadas con llama.cpp a partir de los pesos originales en safetensors. Lo publica el usuario antcano como trabajo de clase (2º DAM, Fundamentos de la IA Generativa, práctica RA3) con el objetivo de disponer de un asistente pequeño que funcione en local, sin enviar datos a terceros, tanto en portátiles sin conexión (LM Studio) como en un servidor propio detrás de un bot de Telegram.

El modelo subyacente es un transformer causal de 494.032.768 parámetros (0,5 B) con arquitectura Qwen2, licencia Apache 2.0 y soporte declarado de español e inglés. Al estar en formato GGUF, se ejecuta con llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF, incluyendo servidores con API compatible con OpenAI.

Es relevante porque demuestra el flujo completo de conversión y cuantización de un modelo instruct pequeño, con ficheros de 531 MB (Q8_0) y 398 MB (Q4_K_M) que caben en cualquier equipo con CPU o GPU modesta. La model card documenta de forma inusual el proceso exacto (versiones, comandos, validación) y advierte de un artefacto técnico concreto: la cuantización Q4_K_M de este modelo no es una Q4_K_M estándar por culpa de la dimensión oculta de 896, que no es múltiplo de 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (base: Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (494 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; validado con contexto de 8.192 tokens en LM Studio |
| Tipos de cuantizacion | Q8_0 (8,50 bits/peso efectivos), Q4_K_M (6,35 bits/peso efectivos) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros publicados:

| Fichero | Cuantizacion | Tamano | Bits por peso | Uso recomendado segun el autor |
|---|---|---|---|---|
| `qwen05-Q8_0.gguf` | Q8_0 | 531,1 MB (506,5 MiB) | 8,50 | Equipos con GPU o RAM de sobra; prácticamente igual que el original |
| `qwen05-Q4_K_M.gguf` | Q4_K_M | 397,8 MB (379,4 MiB) | 6,35 | Equipos solo con CPU; un 22 % más rápida que la Q8_0 en pruebas del autor |
| `LICENSE` | — | — | — | Licencia Apache 2.0 del modelo original |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer causal (decoder-only) de la familia Qwen2, con 494 M parámetros y embeddings compartidos con la capa de salida (`tie_word_embeddings`). Esta característica es la responsable de que los GGUF publicados sean aproximadamente un 20 % más pequeños que los GGUF oficiales de Qwen con la misma cuantización (531,1 MB frente a 675,7 MB en Q8_0), porque no duplican la matriz de salida. La dimensión oculta es 896.

El proceso de generación de estos ficheros está documentado paso a paso en la model card: descarga del modelo original con `hf download`, conversión a GGUF F16 con `convert_hf_to_gguf.py` de llama.cpp b13132 (commit `756aea7`) y cuantización con `llama-quantize` siempre desde el F16. El entorno Python empleado fue Python 3.14.8, torch 2.11.0+cpu, transformers 4.57.6, gguf 0.19.0 y huggingface_hub 0.36.2. No se usó matriz de importancia (imatrix) ni ajuste fino: los pesos son los del modelo original, solo convertidos y cuantizados.

Detalle técnico relevante de la Q4_K_M: las K-quants requieren que las filas de cada matriz tengan un número de columnas múltiplo de 256, y el tamaño oculto de Qwen2.5-0.5B es 896 (= 3,5 × 256). Por eso `llama-quantize` avisa de que 144 de los 290 tensores usan un tipo de respaldo (132 en Q5_0 y 12 en Q8_0) y solo 12 matrices (la mitad de las `ffn_down`) quedan realmente en Q4_K. El fichero es válido, pero ocupa más que una Q4_K_M convencional (6,35 bits por peso en lugar de ~4,9). No se publica información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en español e inglés, con plantilla de chat de Qwen incluida en el GGUF (no requiere configuración manual).
- Respuestas cortas, redacción sencilla y código básico; el autor la valida con preguntas generales y de uso empresarial (SQL, HTTP, convenciones de Java y git).
- Razonamiento y matemáticas muy limitados: falla cálculos como 17 + 23 y 17 + 25 en la batería de validación.
- Conocimiento factual limitado: responde que el código HTTP de «recurso no encontrado» es 100 en lugar de 404.
- Servible mediante API compatible con OpenAI (`llama-server`), lo que permite integrarlo en aplicaciones existentes.
- Uso como backend de bots (probado por el autor detrás de un bot de Telegram) y con clave de API en red.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente local sin conexión en portátiles: el modelo cabe en 398-531 MB y se ejecuta en LM Studio con Vulkan o en CPU, permitiendo responder consultas sin enviar datos a terceros, algo que el autor destaca como objetivo principal del proyecto.
- Bot de Telegram o chat interno de bajo coste: el autor lo ha probado servido en red con `llama-server` y clave de API detrás de un bot de Telegram, un escenario realista para un asistente de respuestas cortas en una pyme.
- Redacción sencilla y resúmenes breves en español: con Q8_0 y contexto de 8.192 tokens, sirve para generar textos cortos y reformulaciones donde no se exija precisión factual alta.
- Ayuda básica de programación en entornos de desarrollo: la batería de validación incluye preguntas de SQL, HTTP, convenciones de Java y git; el modelo acierta 7 de 9, suficiente para sugerencias triviales pero no para código crítico.
- Prototipado y docencia de pipelines de cuantización: el repositorio documenta comandos, versiones y resultados de rendimiento, por lo que es un ejemplo reproducible para aprender el flujo `convert_hf_to_gguf.py` + `llama-quantize`.
- Evaluación comparativa de cuantizaciones en hardware modesto: los datos de tokens/s en GPU (128-133 tokens/s medios) y CPU (42,7-52,2 tokens/s) permiten decidir entre Q8_0 y Q4_K_M según el equipo.
- Servidor de inferencia privado con API OpenAI-compatible: `llama-server -m qwen05-Q4_K_M.gguf -c 8192 --host 0.0.0.0 --port 8080 --api-key <clave>` permite exponer el modelo a aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una validación propia de 9 preguntas (5 generales y 4 de uso empresarial: SQL, HTTP, convenciones de Java y git) con comprobación por palabras clave, una ejecución por versión, en LM Studio 0.4.30 (motor llama.cpp 2.86.1, Vulkan) sobre AMD Ryzen 5 5600X, 32 GB de RAM y AMD Radeon RX 6700 XT 12 GB, con contexto de 8.192 tokens y temperatura 0:

| Version | Tamano en disco | Memoria ocupada (GPU) | Tokens/s medios | Aciertos |
|---|---|---|---|---|
| F16 (no publicado) | 994 MB | 1,11 GB | 111 (125) | 7/9 |
| Q8_0 | 531 MB | 647 MB | 128 (144) | 7/9 |
| Q4_K_M | 398 MB | 521 MB | 133 (149) | 7/9 |

En respuestas largas (40-150 tokens) la velocidad fue de 256-295 tokens/s en Q8_0 y Q4_K_M, y de 209-220 tokens/s en F16. En CPU (media de 9 generaciones): Q4_K_M 52,2 tokens/s y 722 MB de RAM, frente a 42,7 tokens/s y 880 MB de la Q8_0. Las tres versiones fallan las mismas dos preguntas (17 + 25, que responden «32», y el código HTTP de «recurso no encontrado», que responden «100»), lo que indica limitaciones del modelo base y no efecto de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 647 MB en Q8_0 y 521 MB en Q4_K_M según las mediciones del autor en GPU (RX 6700 XT 12 GB).
- RAM estimada en CPU: 880 MB en Q8_0 y 722 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor lo validó en AMD Radeon RX 6700 XT con backend Vulkan. No hay datos específicos para A100, H100 o RTX 4090, aunque por tamaño cualquier GPU consumer reciente es suficiente.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, RX 6700 XT, etc.) y también en CPU sin GPU dedicada.
- Opciones de despliegue: LM Studio (importación directa del GGUF), llama.cpp (`llama-server` con API compatible con OpenAI), Ollama y cualquier runtime compatible con GGUF. El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: 128-133 tokens/s medios en GPU (RX 6700 XT) y 42,7-52,2 tokens/s en CPU (Ryzen 5 5600X), según las mediciones del autor; en respuestas largas, 256-295 tokens/s en GPU.
- Contexto validado: 8.192 tokens en LM Studio; el contexto máximo del modelo base no está indicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antcano/Qwen2.5-0.5B-Instruct-GGUF (este) | 494 M | no disponible (validado a 8.192) | 7/9 en batería propia del autor; 128-133 tokens/s en GPU | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 494 M | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, safetensors |
| GGUF oficiales de Qwen2.5-0.5B-Instruct | 494 M | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, GGUF (675,7 MB en Q8_0 según el autor) |

La diferencia principal frente a los GGUF oficiales es el tamaño: los ficheros de este repositorio son aproximadamente un 20 % más pequeños en la misma cuantización porque no duplican la matriz de salida (embeddings compartidos). No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5 B parámetros): sirve para respuestas cortas, redacción sencilla y código básico, pero comete errores de cálculo (falla 17 × 23 y 17 + 25), de conocimiento (dice que el código HTTP de «no encontrado» es 100) y puede inventarse datos o explicaciones (en las pruebas del autor justificó la función `es_primo` con un inexistente «algoritmo de Euclides»). No debe usarse en escenarios donde un error tenga consecuencias sin revisión humana.
- Riesgo de alucinación: documentado explícitamente por el autor; el modelo inventa justificaciones y datos.
- Q4_K_M y seguimiento de instrucciones: en las pruebas del autor, la Q4_K_M ignoró instrucciones de formato que la Q8_0 sí siguió (por ejemplo, «responde en una frase»). Si el formato importa, se recomienda Q8_0.
- La Q4_K_M no es una Q4_K_M estándar: por la dimensión oculta de 896 (no múltiplo de 256), 144 de 290 tensores usan tipos de respaldo (132 en Q5_0 y 12 en Q8_0) y solo 12 matrices quedan en Q4_K. Ocupa 6,35 bits por peso en lugar de ~4,9.
- Temperatura 0 no garantiza respuestas idénticas: la misma pregunta dio 451 o 401 según el procesamiento (primera generación, regeneración, CPU o GPU).
- Validación limitada: batería de solo 9 preguntas con comprobación por palabras clave, una ejecución por versión y un único equipo con Windows.
- Idiomas: solo español e inglés declarados; no se documenta rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cuantizaciones heredan las limitaciones del modelo original de 0,5 B.
- No se ha usado imatrix ni ajuste fino: los pesos son los del modelo original, sin mejora adicional por calibración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antcano/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- llama.cpp (repositorio del conversor y cuantizador): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
