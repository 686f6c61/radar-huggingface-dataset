# mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM

## Resumen

Nanbeige4.3-3B-LiteRT-LM es una conversión del modelo Nanbeige/Nanbeige4.3-3B al formato LiteRT-LM (`.litertlm`), pensada para inferencia en dispositivo (on-device). La conversión la publica el usuario mlboydaisuke y mantiene la licencia Apache 2.0 del modelo original. El objetivo es ejecutar un modelo de 3B parámetros en hardware móvil, concretamente en la GPU de un Samsung Galaxy S26, sin depender de la nube.

El modelo base es un transformer con arquitectura "looped": cada token atraviesa sus 22 capas dos veces, lo que duplica el cómputo efectivo por token respecto a un transformer convencional de 22 capas. Los pesos se han cuantizado a int4 simétrico en bloques de 32 (formato OCTAV) con ai-edge-quantizer 0.9.0, mientras que la tabla de embeddings se mantiene en int8 por canal. El fichero resultante ocupa 2.577.995.008 bytes (unos 2,6 GB).

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo de razonamiento de 3B puede mantener calidad en tareas matemáticas tras cuantización agresiva a int4 (46/50 en GSM8K, idéntico al float32 original); por otro, expone las limitaciones prácticas actuales del stack LiteRT-LM en móvil (contexto recortado a 4.096 tokens, decodificación lenta, operaciones de atención y KV cache genéricas en lugar de kernels dedicados). Es un artefacto de investigación y validación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas, cada token pasa dos veces por las capas) |
| Parametros totales | 3B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 4.096 tokens en el fichero LiteRT-LM (el modelo original admite contextos mayores, sin cifra concreta) |
| Tipos de cuantizacion | int4 simétrico, bloques de 32 (OCTAV); embeddings int8 por canal |
| Idiomas soportados | no disponible (la model card no lista idiomas; se han probado respuestas en inglés y francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en safetensors |
| Tamano del fichero | 2.577.995.008 bytes (~2,6 GB) |
| Hash SHA-256 | 3ef5006df06268575ef2c7145967f990ceae50b420e6aee47db4597b9e1046f6 |
| Runtime | LiteRT-LM (v0.20.2 en Android; litert-lm-api 0.20.1 en Python) |
| Revisión del modelo base | 963be8dceaa1c122bf76d50bbc56c5eaff3c0e23 |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer "looped", en la que cada token recorre las 22 capas dos veces antes de producir la siguiente predicción. Este diseño aumenta la profundidad efectiva sin incrementar el número de parámetros, a costa de duplicar el cómputo por token. La model card de la conversión no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo original, no incluida en la información disponible.

La conversión a LiteRT-LM se realizó con ai-edge-quantizer 0.9.0, aplicando cuantización int4 simétrica en bloques de 32 con formato OCTAV a los pesos lineales y manteniendo la tabla de embeddings en int8 por canal. El fichero contiene dos grafos: uno de prefill de 128 tokens y otro de decodificación. Un detalle técnico relevante es que esta primera versión actualiza la KV cache y calcula la atención con operaciones generales, no con los kernels dedicados de cache y atención que LiteRT-LM ofrece para GPU; de ahí la lentitud de decodificación observada en el Galaxy S26 y el margen de mejora que el autor anota. El modelo soporta modo "thinking" (traza de razonamiento previa a la respuesta), que LiteRT-LM devuelve por separado en el campo `reasoning_content`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable o desactivable mediante `ThinkingConfig`.
- Resolución de problemas matemáticos de varios pasos (verificado en GSM8K).
- Conversión de unidades y cálculo aritmético básico en lenguaje natural.
- Respuestas multilingües limitadas: se han verificado respuestas en inglés y francés, aunque la lista oficial de idiomas no está disponible.
- Inferencia on-device en GPU móvil (Galaxy S26) y en CPU de Linux.
- API conversacional con `send_message` (bloqueante) y `send_message_async` (streaming).
- Soporte de muestreo configurable (`top_k`, `temperature`); en las pruebas se usó decodificación greedy (`top_k=1`, `temperature=0`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente matemático offline en móvil: el modelo resuelve problemas de aritmética y conversión de unidades en el propio dispositivo, sin conexión, útil en apps educativas o de campo donde no hay red. La verificación de 46/50 en GSM8K respalda esta aplicación.
- Tutor de razonamiento paso a paso: activando el modo thinking, el modelo genera una traza de razonamiento que el runtime devuelve por separado, lo que permite mostrar al usuario el proceso y no solo la respuesta final.
- Prototipado de inferencia on-device: sirve como banco de pruebas para evaluar el stack LiteRT-LM (cuantización int4, delegación a GPU, gestión de KV cache) antes de portar modelos mayores o de otra familia.
- Pruebas de regresión de cuantización: al comparar contra el float32 original con el mismo prompt y decodificación greedy, permite medir la degradación introducida por int4 en tareas concretas (el propio autor documenta discrepancias en 4 de 50 preguntas de GSM8K).
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen del teléfono, lo que encaja en escenarios sanitarios, financieros o de menores donde el envío a la nube no es viable.
- Validación de pipelines de conversión: el flujo documentado (descarga del modelo base, cuantización con ai-edge-quantizer, empaquetado `.litertlm`, ejecución con `litert-lm-api`) sirve de plantilla reproducible para convertir otros modelos de 3B a LiteRT-LM.
- Demos interactivas en ferias o entornos sin conectividad: un terminal Linux con CPU basta para ejecutar el ejemplo de la model card (`python run.py`), lo que simplifica el despliegue en quioscos o portátiles modestos.

## Benchmarks y rendimiento

| Prueba | Entorno | Resultado |
|---|---|---|
| GSM8K, preguntas 0–49, thinking off, greedy, hasta 2.048 tokens de respuesta | Galaxy S26 GPU, LiteRT-LM v0.20.2 (build CLI Android) | 46/50 (el original en float32 con Transformers: 46/50); las respuestas finales difieren en 4 preguntas: 2 solo acierta esta conversión, 2 solo el original |
| Preguntas cortas (capital de Japón, "gracias" en francés) | Galaxy S26 GPU, LiteRT-LM v0.20.2 | "Tokyo." y "**Merci** — or **Merci beaucoup** for 'thank you very much.'"; el delegado GPU cubrió todos los nodos de ambos grafos |
| 8 preguntas cortas con respuesta esperada de una palabra o número | Linux CPU, herramienta CLI de LiteRT-LM (versión no registrada) | Las 8 contienen la respuesta esperada; la de francés añade además "Veuillez" (ver limitaciones) |
| Ejemplo `python run.py` (velocidad media) | Linux CPU, `litert-lm-api` 0.20.1 | Respuesta correcta ("80 km/h") en dos ejecuciones |

No se han publicado cifras de latencia ni throughput (tokens/s) en la información disponible; el autor solo indica cualitativamente que la decodificación en la GPU del Galaxy S26 es lenta por el diseño looped y por el uso de operaciones genéricas de atención y KV cache.

## Requisitos de hardware

- VRAM/RAM: el fichero pesa ~2,6 GB; en CPU de Linux se ejecuta con `litert-lm-api` y `max_num_tokens=4096`. No se especifica el mínimo de RAM del sistema.
- GPU recomendadas: la única GPU verificada es la del Samsung Galaxy S26 (delegado GPU de LiteRT-LM v0.20.2). No se han probado A100, H100 ni RTX 4090.
- Consumer GPU: no hay datos de ejecución en GPU de escritorio; el stack LiteRT-LM está orientado a móvil y CPU, no a CUDA.
- Despliegue: LiteRT-LM (CLI en Android, API Python `litert-lm-api==0.20.1` en Linux). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles numéricamente; el autor califica la decodificación en GPU móvil como lenta y anuncia optimizaciones futuras.
- No probado: CPU del Galaxy S26, NPU, iPhone, otros teléfonos distintos del Galaxy S26, chat multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-LiteRT-LM (esta ficha) | 3B | 4.096 (en el fichero) | `.litertlm`, LiteRT-LM | Apache 2.0 | Cuantización int4; verificado en Galaxy S26 GPU y CPU Linux; 46/50 en GSM8K |
| Nanbeige/Nanbeige4.3-3B (original) | 3B | Mayor que 4.096 (sin cifra) | safetensors, Transformers | Apache 2.0 | Float32; misma puntuación GSM8K (46/50); requiere más memoria |
| Otros modelos on-device de ~3B en LiteRT-LM | no disponible | no disponible | `.litertlm` | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (por ejemplo, Gemma 3 4B o Qwen2.5 3B en formato LiteRT-LM) en la información disponible.

## Limitaciones y advertencias

- Contexto recortado a 4.096 tokens en el fichero, que incluye plantilla de chat, turnos previos, mensaje nuevo y traza de razonamiento generada. El modelo original admite entradas mucho más largas.
- Gestión de errores de contexto poco robusta en versiones antiguas de LiteRT-LM: 0.19.1 devolvía `RESOURCE_EXHAUSTED`, 0.19.2 devolvía `INVALID_ARGUMENT` para mensajes de 4.096 tokens o más, y en ambas los mensajes posteriores de la misma conversación seguían fallando.
- Límite de 10 minutos en llamadas bloqueantes `send_message`: en LiteRT-LM 0.18.1, 0.19.0 y 0.20.0 (medido con otros modelos) se produce `DEADLINE_EXCEEDED`; la fuente de 0.20.1 mantiene el mismo límite. `send_message_async` no se detuvo a los 10 minutos en 0.20.0.
- Alucinación de detalles: preguntado por cómo dar las gracias en francés, respondió "Merci" pero añadió un detalle incorrecto en dos ejecuciones en CPU Linux ("Veuillez" como forma más formal en una, "masculino/neutro" en otra); la respuesta float32 del original no lo hizo.
- Decodificación lenta en GPU móvil por la arquitectura looped y por el uso de operaciones genéricas de atención y KV cache; el autor anuncia optimizaciones pendientes.
- No se ha probado en CPU del Galaxy S26, NPU, iPhone ni otros teléfonos; tampoco chat multi-turno.
- No se proporciona versión int8: durante la primera ejecución del fichero int8 en la GPU del Galaxy S26, el servidor de sistema Android se reinició (el teléfono no se reinició).
- Idiomas soportados no documentados; solo se han verificado respuestas en inglés y francés.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto (0 descargas, 0 likes, sin benchmarks de latencia) desaconseja usarlo en producción sin validación propia.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/963be8dceaa1c122bf76d50bbc56c5eaff3c0e23
- Licencia en el repo: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM/blob/main/LICENSE
- LiteRT-LM (runtime): no se proporciona URL en la información disponible
- ai-edge-quantizer 0.9.0: no se proporciona URL en la información disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
