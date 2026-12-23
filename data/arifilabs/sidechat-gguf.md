# ArifiLabs/Sidechat-GGUF

## Resumen

Sidechat-GGUF es la conversion a formato GGUF del clasificador `pipecat-ai/sidechat` (variante `side-r9tt-ettin-32m-s1`), un modelo de texto de 32,8 millones de parametros basado en el backbone encoder Ettin. Su tarea es discriminar si un enunciado transcrito va dirigido al asistente de voz (comando) o si forma parte de una conversacion lateral, un dialogo de television o ruido de fondo, actuando como puerta de activacion ("chatter gate") en pipelines de asistencia por voz.

El modelo resuelve el problema de los falsos positivos en asistentes manos libres en entornos con television, YouTube u otras personas hablando, donde la activacion por palabra clave no basta. La version publicada por ArifiLabs se distribuye como un unico `sidechat.gguf` de 37,3 MiB, ejecutable en CPU en 12-15 ms sin consumo de VRAM, e incluye soporte para historial de conversacion multi-turno y coordinacion de activacion en Stage-2. Es relevante ahora porque permite integrar el gating de voz en runtime nativo C++20 (`llama-voice.cpp v0.7.3`) con una latencia muy inferior a la de modelos de clasificacion de mayor tamano.

La licencia es BSD-2-Clause para los pesos y MITNC-1.0 para el runtime y los scripts de conversion de ArifiLabs. El modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone Ettin), clasificador de secuencias |
| Parametros totales | 32.789.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | BSD-2-Clause (pesos); MITNC-1.0 (runtime y scripts de ArifiLabs) |
| Formato de pesos | GGUF (`sidechat.gguf`, 37,3 MiB) |

## Arquitectura y entrenamiento

El modelo original es `side-r9tt-ettin-32m-s1`, un clasificador compacto entrenado sobre el backbone Ettin-32M. La tarea es de clasificacion de texto (`pipeline_tag: text-classification`): determina si un fragmento de transcripcion corresponde a una instruccion dirigida al asistente de voz o a una conversacion ajena. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta distribucion es la conversion a GGUF para ejecucion nativa en `llama-voice.cpp v0.7.3`, que segun la model card verifica latencias de 12,6 a 15,5 ms en CPU frente a un rango anterior de 17 a 58 ms. El modelo admite historial de conversacion multi-turno para seguimientos sin palabra de activacion y coordinacion de activacion limpia de propietario en una segunda etapa (Stage-2).

## Capacidades

- Clasificacion binaria o de estado de comandos en transcripciones de audio-voz: comando dirigido al asistente frente a conversacion lateral.
- Gating de "chatter" en entornos con television, YouTube u otras voces de fondo.
- Soporte de historial multi-turno para seguimientos sin wake word.
- Coordinacion de activacion Stage-2 (identificacion de propietario limpia).
- No es un modelo generativo: no produce texto libre ni codigo; emite una clasificacion.
- Solo ingles.
- Integracion con STT (por ejemplo, `cohere-transcribe-2.0-nano-q5_0.gguf`) en pipelines de servidor de voz unificado.

## Casos de uso

- Asistentes de voz manos libres en salon con television encendida: el modelo filtra el audio transcrito y solo activa el asistente cuando la frase es un comando, reduciendo falsas activaciones.
- Eliminacion de falsos positivos en seguimientos sin wake word: usando el historial de conversacion multi-turno del modelo, se aceptan repreguntas del propietario sin necesidad de pronunciar la palabra de activacion.
- Moderacion de dialogos de fondo en reuniones o espacios compartidos: se clasifica cada turno transcrito para ignorar conversaciones entre terceros.
- Integracion en servidores de voz locales (edge): con 37,3 MiB y 12-15 ms en CPU, cabe en un dispositivo doméstico y no requiere GPU.
- Pipeline de asistente para television/entretenimiento: el modelo discrimina si el usuario habla al asistente o si el audio proviene del televisor y evita respuestas no deseadas.
- Coordinacion de activacion con verificacion de propietario: se combina con un bloqueo de hablante (WeSpeaker) en ventanas de seguimiento para impedir que voces no propietarias activen el asistente mediante puntuacion solo de texto.
- Preprocesado de audio para asistentes en entornos ruidosos: clasifica transcripciones antes de enviarlas a un LLM de mayor tamano, ahorrando coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta datos de latencia de inferencia del runtime: 12,6 a 15,5 ms en CPU con `llama-voice.cpp v0.7.3`, frente a un rango comparado de 17 a 58 ms, con 0 MiB de VRAM. Se menciona una comparativa en vivo frente a 25 modelos en la web del autor, pero no se incluyen valores de precision o F1.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecucion en CPU con GGUF Q8_0).
- Tamano en disco: 37,3 MiB (`sidechat.gguf`).
- GPU recomendadas: no aplica; la inferencia es CPU-nativa.
- Cabe en CPU de escritorio, portatiles y dispositivos edge; no precisa GPU de consumo.
- Opciones de despliegue: runtime nativo `llama-voice.cpp` (CLI `llama-voice-cli` y servidor `llama-voice-server`), con descarga integrada (`llama-voice-cli --download sidechat --models-dir models`). No se indica soporte para vLLM, Ollama o TGI.
- Latencia estimada: 12,6 a 15,5 ms por inferencia en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores comparables (parametros, contexto, rendimiento) en la informacion proporcionada. La model card cita una comparativa en vivo frente a 25 modelos de la coleccion de ArifiLabs, pero sin valores numericos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sidechat-GGUF (este) | 32,8 M | no disponible | BSD-2-Clause | Hugging Face, GGUF |
| Otros clasificadores de la coleccion ArifiLabs | no disponible | no disponible | no disponible | comparativa en arifilabs.com |

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue; el uso en castellano no esta validado.
- Es un clasificador, no un modelo generativo; no debe usarse para razonamiento, generacion de texto ni codigo.
- Riesgo de alucinacion no aplica como en modelos generativos, pero si existe riesgo de clasificacion erronea en condicion de audio degradado o transcripciones imprecisas.
- La puntuacion depende del texto transcrito; la model card recomienda combinarlo con un bloqueo de hablante (WeSpeaker) porque el texto por si solo puede ser enganiado por voces de fondo.
- Sin datos publicados de precision, recall, F1 ni tamano de contexto: no se puede dimensionar el comportamiento en frases largas o en contexto extenso.
- Licencia BSD-2-Clause para pesos (permite uso comercial); el runtime y scripts de ArifiLabs usan MITNC-1.0, con condiciones propias.
- La fecha de creacion del repo (diciembre de 2026) y el bajo numero de descargas (321) indican una distribucion reciente, sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Modelo original: https://huggingface.co/pipecat-ai/sidechat
- Runtime `llama-voice.cpp v0.7.3`: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
