# mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-GPU-LiteRT es una conversión del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario mlboydaisuke, empaquetada como un único archivo `.litertlm` para el backend GPU de LiteRT-LM de Google sobre macOS con Apple Silicon. El modelo original tiene 15.000 millones de parámetros totales con 2.500 millones activos por token (arquitectura MoE), y esta variante mantiene los pesos sin cambios respecto al archivo LiteRT-LM oficial de OpenBMB, pero reescribe los grafos de prefill y decode para aprovechar la GPU del runtime.

La relevancia de esta ficha radica en que es una optimización de inferencia verificada empíricamente: el autor reporta un prefill 2,48 veces más rápido y un decode 1,40 veces más rápido que el archivo oficial de OpenBMB en un Mac Studio M4 Max, con una ventana de contexto declarada de 2.048 tokens (prompt y respuesta juntos). El objetivo es ejecutar un modelo MoE de 15B en GPU de Apple Silicon con latencia reducida, algo poco común en el ecosistema LiteRT-LM.

El modelo está bajo licencia Apache 2.0 y se distribuye en un archivo de 8,29 GB con pesos cuantizados (expertos en int4, resto de matrices en int8). No es un modelo nuevo: es una adaptación de despliegue de un modelo base existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 15B (según nombre del modelo base) |
| Parámetros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta, declarado en el archivo) |
| Tipos de cuantización | Expertos enrutados en int4; resto de matrices (capas fully connected y tabla de tokens) en int8; activaciones fp16 (por defecto del backend GPU de LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 8.288.837.552 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 15B parámetros totales y 2,5B activos, según la nomenclatura del modelo base `openbmb/MiniCPM5-15B-A2.5B`. Esta variante no modifica los pesos: los expertos enrutados se almacenan en int4 y el resto de matrices en int8, con activaciones fp16 en el decodificador de texto. El autor indica que el backend GPU de LiteRT-LM usa fp16 por defecto porque fp16 representa exactamente todos los índices de posición de la ventana de 2.048 tokens.

La innovación técnica de esta ficha no está en el entrenamiento (no se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO), sino en la reescritura de los grafos de prefill y decode para el backend GPU de LiteRT-LM. El autor reporta que la versión 0.19.2 de LiteRT-LM no arrancaba en GPU por una restricción del operador MoE (`moe only supports activation='gelu_tanh'`), lo que sugiere que la adaptación del grafo fue necesaria para satisfacer las restricciones del runtime.

## Capacidades

- Generación de texto en inglés (el autor muestra ejemplos en inglés; no se declaran idiomas soportados).
- Razonamiento matemático básico: el autor verifica respuestas correctas en las preguntas 0–2 del conjunto de test de GSM8K con modo thinking desactivado y decodificación greedy.
- Generación de código: el ejemplo de la model card pide una función Python para determinar si un año es bisiesto.
- Modo thinking: la model card menciona que las pruebas se hicieron con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento extendido (no verificado en esta variante).
- No se declara soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el archivo está diseñado para el backend GPU de LiteRT-LM en macOS; un desarrollador puede ejecutar un MoE de 15B en un Mac Studio M4 Max con 128 GB de RAM y obtener 124 tokens/s en decode, adecuado para asistentes locales sin conexión.
- Prototipado de aplicaciones de texto en Python: la API `litert_lm.Engine` con `backend=litert_lm.Backend.GPU()` permite integrar el modelo en scripts de Python 3.10+ con unas pocas líneas, útil para pruebas de concepto de generación de texto y código.
- Resolución de problemas matemáticos de primaria: el autor valida respuestas correctas en preguntas de GSM8K, por lo que el modelo es adecuado para tareas de aritmética de varios pasos en modo greedy.
- Generación de código en entornos con recursos limitados: con 2,5B parámetros activos y cuantización int4/int8, el modelo puede generar funciones cortas (como el ejemplo del año bisiesto) en máquinas sin GPU dedicada NVIDIA.
- Evaluación comparativa de runtimes: el archivo sirve como referencia para medir el impacto de la reescritura de grafos en LiteRT-LM frente al archivo oficial de OpenBMB (prefill 2,48x y decode 1,40x más rápidos en el hardware del autor).
- Conversaciones cortas de un solo turno: con 2.048 tokens de contexto compartido entre prompt y respuesta, es adecuado para consultas puntuales, no para diálogos multi-turno largos (el autor recomienda el archivo de 16k para conversaciones más largas).

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en un Mac Studio M4 Max (128 GB, macOS 27.0) con litert-lm-nightly 0.21.0.dev20261203, mediana de 8 procesos frescos por archivo, con `max_num_tokens=2048` y `cache_dir=":nocache"`:

| Métrica | Este archivo | Archivo de OpenBMB |
|---|---:|---:|
| Prefill de 1.024 tokens (tokens/s) | 2.505,1 (2.467,0–2.512,1) | 1.010,7 (1.004,0–1.012,1) |
| Decode de 256 tokens (tokens/s) | 124,2 (116,9–127,8) | 88,5 (83,1–89,0) |
| Tiempo hasta el primer token (s) | 0,417 (0,415–0,423) | 1,025 (1,023–1,031) |

El autor también reporta que las preguntas 0–2 de GSM8K se respondieron correctamente en litert-lm 0.20.0, 0.20.1 y en las nightlies 0.21.0.dev20261203 y 0.21.0.dev20261213. En las versiones 0.20.0 y 0.20.1 se registró el aviso `Invalid decode and sample result` y aparecieron marcas `<s>` sueltas en la respuesta; en la nightly 0.21.0.dev20261203, ninguna de las 300 respuestas del build verificado contenía `<s>`. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, etc.) más allá de las preguntas 0–2 de GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 8,29 GB; el autor indica que hay que reservar unos 17 GB de disco libre para el archivo más sus cachés GPU (dos archivos de 7.966.861.472 y 25.318.104 bytes, unos 8 GB juntos).
- GPU recomendadas: Apple Silicon con GPU compatible con LiteRT-LM; el autor solo probó un Mac Studio M4 Max (128 GB, macOS 27.0). No se probaron otras Mac, CPU ni teléfonos.
- ¿Cabe en GPU consumer? No hay datos para GPUs NVIDIA consumer; el diseño es específico para el backend GPU de LiteRT-LM en Apple Silicon.
- Opciones de despliegue: LiteRT-LM (nightly 0.21.0.dev20261203 o 0.21.0.dev20261213; las versiones 0.20.0 y 0.20.1 funcionan con avisos; la 0.19.2 no arranca en GPU). Requiere Python 3.10 o superior.
- Latencia y throughput: prefill 2.505,1 tokens/s, decode 124,2 tokens/s y 0,417 s hasta el primer token en Mac Studio M4 Max con la nightly 0.21.0.dev20261203 (medianas de 8 procesos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPU-LiteRT (este) | 15B totales / 2,5B activos | 2.048 tokens | Apache 2.0 | LiteRT-LM en Apple Silicon | Prefill 2.505,1 tok/s; decode 124,2 tok/s (M4 Max) |
| MiniCPM5-15B-A2.5B-LiteRT (OpenBMB) | 15B totales / 2,5B activos | 4.096 tokens | Apache 2.0 | LiteRT-LM | Prefill 1.010,7 tok/s; decode 88,5 tok/s (M4 Max) |
| MiniCPM5-15B-A2.5B-16k-LiteRT (mlboydaisuke) | 15B totales / 2,5B activos | 16.384 tokens | Apache 2.0 | LiteRT-LM | no disponible |
| MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | Apache 2.0 | MLX (referencia) | no disponible |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de calidad frente a otros MoE de tamaño similar.

## Limitaciones y advertencias

- Contexto muy corto: 2.048 tokens compartidos entre prompt y respuesta. Si un mensaje no cabe, LiteRT-LM devuelve `RESOURCE_EXHAUSTED` y, según el autor, los mensajes posteriores en la misma conversación fallan con `Task failed with state: 7`; hay que iniciar una conversación nueva. Para conversaciones largas se recomienda el archivo de 16k del mismo autor.
- Compatibilidad de runtime limitada: solo verificado en macOS 27.0 con Mac Studio M4 Max y LiteRT-LM nightly 0.21.0.dev20261203 / 0.21.0.dev20261213. No se probaron otras versiones, otras Mac, CPU ni teléfonos.
- Avisos en versiones 0.20.0 y 0.20.1: se registra `Invalid decode and sample result` y aparecen marcas `<s>` sueltas en las respuestas.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad más allá de las preguntas 0–2 de GSM8K; no hay datos sobre sesgos ni sobre comportamiento en dominios fuera de matemáticas básicas y generación de código corto.
- Idiomas: no se declaran idiomas soportados; los ejemplos de la model card están en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el archivo original de OpenBMB tienen sus propios términos que conviene revisar.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-09) sin validación comunitaria.
- No se declaran capacidades de tool calling, agentes ni multimodalidad en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Archivo LiteRT-LM oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Variante de 16k del mismo autor: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- Repositorio LiteRT-LM de Google: https://github.com/google-ai-edge/LiteRT-LM
