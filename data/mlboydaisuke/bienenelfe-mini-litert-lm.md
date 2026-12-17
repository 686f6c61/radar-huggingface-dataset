# mlboydaisuke/Bienenelfe-Mini-LiteRT-LM

## Resumen

Bienenelfe-Mini LiteRT-LM es una conversión del modelo Aleph-Alpha/Bienenelfe-Mini a formato LiteRT-LM, empaquetada por el usuario mlboydaisuke como dos ficheros `.litertlm` (int8 e int4) para ejecución en dispositivo ("on-device") mediante la librería `litert-lm` de Google AI Edge. El modelo original es un MoE de Aleph-Alpha con contexto nativo de 262.144 tokens y soporte de alemán e inglés; esta versión lo recorta a una ventana efectiva de 2.048 tokens compartida entre conversación y respuesta.

La relevancia práctica es que permite ejecutar un MoE grande en CPU o GPU de un ordenador personal (validado en CPU Linux x86-64 y GPU de Apple M4 Max vía WebGPU) sin depender de PyTorch, con ficheros de 12,52 GB (int8) y 8,17 GB (int4). El autor lo declara explícitamente como material para investigación sobre modelos de lenguaje, no para productos ni despliegues en producción. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el modelo base es Aleph-Alpha/Bienenelfe-Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se indica el número de parámetros activos) |
| Longitud de contexto | 2.048 tokens en esta conversión (contexto nativo del original: 262.144 tokens) |
| Tipos de cuantizacion | int8 (12,52 GB) e int4 (8,17 GB); expertos enrutados en int8 por canal o int4 en bloques de 32; proyecciones de atención, expertos compartidos y cabeza de salida en int8; routers, normalizaciones y embeddings sin cuantizar |
| Idiomas soportados | alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el original estaba almacenado mayoritariamente en FP8 |

## Arquitectura y entrenamiento

El modelo subyacente, Aleph-Alpha/Bienenelfe-Mini, es un transformer con mezcla de expertos. Los expertos enrutados se ejecutan en esta conversión mediante la operación `moe` de LiteRT: en el fichero int8 con pesos int8 por canal y en el int4 con pesos int4 agrupados en bloques de 32. Las proyecciones de atención, los expertos compartidos y la cabeza de salida se mantienen en int8, mientras que routers, normalizaciones y embeddings quedan sin cuantizar. El grafo se construyó para LiteRT a partir de la revisión `ac68e8c826de5646c44fd1f5e1ecb5e02bb6781f` del autor original, cuyos pesos estaban almacenados principalmente en FP8.

El tokenizador es el del autor original. La plantilla de chat también es la del autor, con tres modificaciones: acepta el formato de mensajes de LiteRT-LM, desactiva el modo "thinking" por defecto (en el original está activado) y activa por defecto la opción `preserve_thinking` de la plantilla, sin la cual el segundo mensaje de una conversación fallaba en LiteRT-LM. El modo thinking se puede reactivar pasando `extra_context={"reasoning_effort": "high"}` a `create_conversation`; en ese caso la respuesta comienza con etiquetas think y luego el texto final. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en alemán e inglés, con respuestas correctas verificadas en conversaciones de tres turnos en ambos idiomas (CPU y GPU).
- Razonamiento y aritmética básica: en una prueba de 60 preguntas cortas (30 en inglés, 30 en alemán) sobre aritmética, hechos y razonamiento, el fichero int8 acertó 31/60 y el int4 32/60, frente a 30/60 del original en PyTorch.
- Modo thinking opcional: desactivado por defecto; al activarlo con `reasoning_effort: "high"`, la respuesta incluye etiquetas think antes del texto final.
- Conversación multi-turno dentro de la ventana de 2.048 tokens compartida entre historial y respuesta.
- Ejecución en CPU (Linux x86-64) y en GPU vía WebGPU (validado en Apple M4 Max).
- No se ha probado el soporte de tool calling / function calling con estos ficheros.
- No se ha probado en teléfonos móviles (los ficheros son de 8,17 y 12,52 GB).
- No se dispone de información sobre capacidades de visión, audio o agentes multi-paso.

## Casos de uso

- Investigación sobre modelos de lenguaje en local: el autor declara explícitamente este uso como el previsto. Permite estudiar el comportamiento de un MoE cuantizado en int8/int4 frente al original en PyTorch (bf16) en CPU, con métricas de coincidencia de tokens y acierto en preguntas cortas.
- Evaluación de cuantización: comparar int8 frente a int4 en el mismo entorno LiteRT-LM. Los datos publicados muestran que int8 se mantiene más cerca del original en respuestas largas (119/128 tokens iguales en el siguiente token frente a 109/128 en int4), mientras que int4 reduce el tamaño de 12,52 GB a 8,17 GB.
- Chat bilingüe alemán-inglés en estación de trabajo: con `litert-lm` 0.20.1 y backend CPU o GPU, se puede mantener una conversación de tres turnos en ambos idiomas con respuestas correctas, usando picos de memoria de 12,4 GB (RSS, int8) u 8,1 GB (int4) en CPU.
- Pruebas de integración de LiteRT-LM: el paquete sirve como caso de prueba de la operación `moe` de LiteRT, de la plantilla de chat adaptada y del flujo de descarga con `hf download` y `litert-lm`.
- Experimentos con modo thinking: activando `reasoning_effort: "high"` se puede analizar el efecto del razonamiento explícito (etiquetas think) en tareas de aritmética y razonamiento con preguntas de respuesta numérica o de opción múltiple.
- Prototipado de asistentes de texto corto: para consultas de menos de 2.048 tokens en alemán o inglés, el modelo responde en CPU sin GPU dedicada, lo que facilita pruebas en portátiles Linux o Mac.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan los ficheros int8 e int4 con el original en PyTorch (bf16, CPU), con thinking desactivado y decodificación greedy. No se ejecutó ningún benchmark completo.

Coincidencia de los primeros 32 tokens de respuesta en cuatro prompts (dos en inglés, dos en alemán):

| Comprobación | int8 | int4 |
|---|---:|---:|
| Siguiente token igual, dado el texto del original | 119 / 128 | 109 / 128 |
| Respuesta libre, tokens iguales en la misma posición | 68 / 128 | 36 / 128 |

60 preguntas cortas (30 en inglés, 30 en alemán: aritmética, hechos, razonamiento), pidiendo solo un número o una letra de opción:

| Comprobación | Original | int8 | int4 |
|---|---:|---:|---:|
| Aciertos contando respuestas que copian toda la opción (número exacto obligatorio) | 30 / 60 | 31 / 60 | 32 / 60 |
| Aciertos solo en el formato solicitado | 12 / 60 | 20 / 60 | 15 / 60 |

El fichero int8 dio la misma respuesta que el original en 34 de las 60 preguntas y el int4 en 41, incluidas respuestas incorrectas compartidas. El autor advierte que ambas muestras son pequeñas.

## Requisitos de hardware

- VRAM/memoria para inferencia: en CPU, pico de memoria del proceso (RSS) de 12,4 GB con int8 y 8,1 GB con int4; en GPU (Apple M4 Max), hasta 16,9 GB con int8 y 12,6 GB con int4.
- Tamaño en disco: 12,52 GB (int8) y 8,17 GB (int4); el repositorio completo ocupa 33,2 GB. En CPU, la primera ejecución escribe una caché de 0,53 GB junto al fichero.
- GPU recomendadas: solo se ha validado la GPU de un Apple M4 Max con macOS 27.0 y respuestas cortas, usando WebGPU a través del paquete `litert-lm` de pip. No hay datos para A100, H100 ni RTX 4090; el autor indica que si la GPU falla, se use la CPU.
- GPU de consumo: no hay validación publicada en GPU de consumo. En CPU Linux x86-64 funciona con los dos ficheros.
- Despliegue: `litert-lm` 0.20.1 con Python 3.10 o superior (probado con 3.12), descarga con `huggingface_hub` (`hf download`). Backends `lm.Backend.CPU(thread_count=4)` y `lm.Backend.GPU()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad "se sigue ajustando".
- Móviles: no probado; los ficheros de 8,17 y 12,52 GB lo hacen inviable en la mayoría de teléfonos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo original Aleph-Alpha/Bienenelfe-Mini en PyTorch (bf16, CPU), frente al cual se midieron las cifras de la sección de benchmarks:

| Aspecto | Bienenelfe-Mini (original, PyTorch) | Bienenelfe-Mini LiteRT-LM int8 | Bienenelfe-Mini LiteRT-LM int4 |
|---|---|---|---|
| Contexto | 262.144 tokens | 2.048 tokens | 2.048 tokens |
| Tamaño del fichero | no disponible | 12,52 GB | 8,17 GB |
| Aciertos en 60 preguntas cortas | 30 / 60 | 31 / 60 | 32 / 60 |
| Aciertos en formato solicitado | 12 / 60 | 20 / 60 | 15 / 60 |
| Coincidencia de siguiente token (128) | referencia | 119 / 128 | 109 / 128 |
| Licencia | Apache 2.0 (según el modelo base) | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Contexto recortado: la ventana efectiva es de 2.048 tokens compartida entre conversación y respuesta, frente a los 262.144 nativos. Un mensaje más largo se rechaza con "Input token ids are too long", y tras ese fallo el siguiente mensaje de la misma conversación también falla; hay que iniciar una conversación nueva.
- Tool calling no probado con estos ficheros.
- GPU no validada fuera de Apple M4 Max con macOS 27.0 y respuestas cortas; el backend GPU usa WebGPU.
- El primer fichero int8 publicado no arrancaba en GPU; el actual tiene un SHA-256 que empieza por `95fc753b`. Si el hash difiere, hay que descargar el fichero actual en una carpeta nueva.
- Modo thinking desactivado por defecto, a diferencia del original; hay que activarlo explícitamente con `extra_context={"reasoning_effort": "high"}`.
- Riesgo de alucinación: no hay evaluación publicada de sesgos ni de tasa de alucinación; las pruebas del autor se limitan a 60 preguntas cortas y cuatro prompts.
- Idioma: solo alemán e inglés; no hay datos sobre otros idiomas.
- Licencia Apache 2.0, igual que el modelo base; el autor restringe el uso previsto a investigación sobre modelos de lenguaje, no a productos ni despliegues, aunque la licencia no imponga esa restricción.
- Rendimiento: la velocidad de inferencia aún se está ajustando y no se publican cifras de latencia o throughput.
- No probado en teléfonos móviles pese a la etiqueta "on-device".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Bienenelfe-Mini-LiteRT-LM
- Fichero int8: https://huggingface.co/mlboydaisuke/Bienenelfe-Mini-LiteRT-LM/blob/main/Bienenelfe-Mini_int8.litertlm
- Fichero int4: https://huggingface.co/mlboydaisuke/Bienenelfe-Mini-LiteRT-LM/blob/main/Bienenelfe-Mini_int4.litertlm
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
