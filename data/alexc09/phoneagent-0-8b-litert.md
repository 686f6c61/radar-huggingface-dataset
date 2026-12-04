# alexc09/PhoneAgent-0.8B-LiteRT

## Resumen

PhoneAgent-0.8B-LiteRT es la distribución en formato `.litertlm` del modelo PhoneAgent-0.8B, un asistente conversacional de pequeno tamano disenado para ejecutarse integramente en el telefono. Lo desarrolla alexc09 como un fine-tune LoRA de Qwen/Qwen3.5-0.8B, fusionado en los pesos base y posteriormente convertido para el runtime LiteRT-LM de Google. Su proposito es resolver tareas cotidianas de asistencia personal sobre los datos propios del dispositivo: buscar en correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas, y preparar la respuesta o accion correspondiente.

El modelo esta entrenado especificamente para invocar 18 herramientas telefonicas (`search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions`, `update_reminder`), y rinde mejor cuando se le proporcionan exactamente esas definiciones. Un rasgo de diseno central es que nunca envia nada por si mismo: las respuestas, mensajes nuevos y reenvios quedan como borradores a la espera de que el usuario pulse Enviar; las llamadas abren el marcador y las direcciones abren la app de mapas, listas para el toque del usuario; los eventos de calendario nuevos o movidos y el borrado de notas guardadas requieren confirmacion. Recordatorios, temporizadores y notas se crean o modifican directamente.

La relevancia de esta version concreta reside en el empaquetado: ofrece pesos cuantizados int8 e int4-int8 en ficheros que incluyen los grafos del modelo, el tokenizer, los tokens de parada y una plantilla de chat, listos para LiteRT-LM. La variante recomendada, `PhoneAgent-0.8B-int8.litertlm`, ocupa 754 MiB y alcanza 92/138 en el test interno del autor, frente a 93/138 del modelo a precision completa sobre GPU con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B), fine-tune LoRA fusionado |
| Parametros totales | 0,8B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en el fichero; recomendado 8.192; KV cache construida para 32.771 tokens (no probado por encima de 16.384) |
| Tipos de cuantizacion | int8 (pesos int8 con una escala por canal de salida, activaciones float32); int4-int8 (pesos int4 en bloques de 32 tras rotacion Hadamard de 1024, proyecciones de salida int8, activaciones float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos a precision completa y GGUF disponibles en el repo base alexc09/PhoneAgent-0.8B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros, sobre el que se aplico un fine-tune LoRA posteriormente fusionado en los pesos. El entrenamiento se centro en el uso de herramientas telefonicas: el autor publica 4.000 conversaciones de entrenamiento en el dataset alexc09/PhoneAgent-data. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es el empaquetado para LiteRT-LM, el runtime on-device de Google: cada fichero `.litertlm` contiene los grafos del modelo, el tokenizer, los tokens de parada y la plantilla de chat. La cuantizacion int4 emplea bloques de 32 con una rotacion Hadamard de 1024 dimensiones antes de cuantizar, y mantiene las proyecciones de salida en int8. El modelo fue entrenado y probado sin modo de razonamiento (la plantilla se renderiza con `enable_thinking=False`). En inferencia se recomienda decodificacion greedy (`top_k=1`), cargar solo las firmas `prefill_128` y `decode`, y abrir el motor con `max_num_tokens=8192`.

## Capacidades

- Generacion de texto conversacional orientada a tareas de asistencia personal.
- Tool calling / function calling sobre 18 herramientas telefonicas predefinidas (busqueda, calendario, contactos, recordatorios, mensajes, llamadas, temporizadores, notas, direcciones).
- Razonamiento multi-paso dentro de un turno de agente: buscar, recuperar elementos, redactar borradores y preparar acciones encadenadas.
- Redaccion de borradores de respuesta y de mensajes nuevos, y reenvio de elementos, siempre sujetos a confirmacion del usuario.
- Creacion y modificacion directa de recordatorios, temporizadores y notas guardadas.
- Apertura del marcador para llamadas y de la app de mapas para indicaciones, sin ejecucion automatica.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de razonamiento activable en esta version.

## Casos de uso

- Asistente de bandeja de entrada en el movil: ante peticiones como "Catch me up", el modelo invoca `search` sobre correo, mensajes y WhatsApp para resumir lo pendiente, apoyandose en una ventana de hasta 8.192 tokens recomendados para cubrir varios hilos en un solo turno.
- Respuesta rapida a mensajes: con `draft_reply` y `draft_message` genera un borrador listo para que el usuario pulse Enviar, lo que elimina el riesgo de envios accidentales en produccion.
- Gestion de agenda: `list_cal_events`, `create_cal_event` y `move_cal_event` permiten consultar disponibilidad y proponer cambios de eventos, que quedan a la espera de confirmacion del usuario.
- Recordatorios y temporizadores por voz o texto: `create_reminder`, `list_reminders`, `complete_reminder`, `update_reminder` y `set_timer` se ejecutan directamente, adecuados para automatizacion sin friccion en el dispositivo.
- Navegacion y llamadas: `open_directions` abre la app de mapas y `call` el marcador con el contacto localizado via `lookup_contact`, integrable en asistentes de conduccion o manos libres.
- Memoria personal ligera: `remember` y `forget` permiten guardar y eliminar notas o preferencias del usuario, utiles para asistentes que conservan contexto entre sesiones.
- Despliegue on-device con requisitos ajustados: la variante int4-int8 (464 MiB, 1.454 MiB de RAM a 4k de contexto) cabe en telefonos con poca memoria libre, lo que habilita asistentes locales sin conexion ni envio de datos a la nube.

## Benchmarks y rendimiento

| Modelo / variante | Test interno (/138) | Delta vs. precision completa | RAM pico a 4k / 8k contexto | Tamano |
|---|---|---|---|---|
| PhoneAgent-0.8B (precision completa, vLLM, GPU) | 93 | referencia | no disponible | no disponible |
| PhoneAgent-0.8B-int8.litertlm | 92 | -1 | 2.033 MiB / 2.254 MiB | 754 MiB |
| PhoneAgent-0.8B-int4-int8.litertlm | 85 | -8 | 1.454 MiB / 1.675 MiB | 464 MiB |

El test interno consta de 138 tareas reservadas. Segun el autor, una diferencia inferior a unas 16 tareas queda dentro del ruido (dos errores estandar de la diferencia). Las puntuaciones se midieron con LiteRT-LM 0.20.0 sobre CPU Linux x86-64 con 4 hilos, decodificacion greedy, contexto de 16.384 tokens y todas las firmas cargadas. La RAM indicada corresponde al pico del proceso completo del motor durante un turno real de agente de entre 3.100 y 3.600 tokens, con el motor abierto a 4.096 u 8.192 tokens y solo las firmas `prefill_128` y `decode` cargadas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM de inferencia: 2.033 MiB (int8, contexto 4k) a 2.254 MiB (int8, 8k); 1.454 MiB (int4-int8, 4k) a 1.675 MiB (int4-int8, 8k), medidos como pico del proceso del motor en CPU. La memoria de la app anfitriona se suma aparte.
- GPU: no se requiere GPU; el runtime probado es el backend CPU de LiteRT-LM con 4 hilos. No hay datos de aceleracion por GPU o NPU en la informacion disponible.
- Cabe en telefonos de gama media y alta: la variante int4-int8 esta pensada explicitamente para dispositivos con poca RAM libre.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (backend CPU). Para otras plataformas, el repo base alexc09/PhoneAgent-0.8B ofrece pesos a precision completa y ficheros GGUF para llama.cpp.
- Latencia y throughput: no se publican cifras concretas. El autor indica que la decodificacion es varias veces mas lenta con contexto de 16k que con 8k, y que cargar solo `prefill_128` y `decode` reduce el pico de RAM a menos de la mitad.
- Configuracion recomendada: `max_num_tokens=8192`, `selected_signatures=["prefill_128", "decode"]`, sampler greedy (`top_k=1`, `top_p=1.0`, `temperature=1.0`, `seed=0`), `max_output_tokens=2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato on-device |
|---|---|---|---|---|---|
| PhoneAgent-0.8B-LiteRT | 0,8B | 16.384 (recomendado 8.192) | Tool calling telefonico, 18 herramientas | Apache 2.0 | `.litertlm` (int8, int4-int8) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo generalista | no disponible | Pesos originales |
| PhoneAgent-0.8B (repo base) | 0,8B | no disponible | Mismo fine-tune, precision completa | Apache 2.0 | Safetensors, GGUF |

La comparacion con otros asistentes on-device especializados en tool calling telefonico no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen3.5-0.8B, la diferencia clave es el fine-tune sobre 4.000 conversaciones con 18 herramientas y el empaquetado para LiteRT-LM; frente a la version de precision completa del mismo autor, la diferencia es la cuantizacion y el runtime, con una perdida de 1 tarea (int8) u 8 tareas (int4-int8) sobre 138.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Entrenado y evaluado exclusivamente con 18 definiciones de herramientas concretas; su rendimiento con otras herramientas o esquemas distintos no esta garantizado.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`); el modelo no fue entrenado ni probado con el.
- La ventana de contexto probada se limita a 16.384 tokens, aunque la KV cache este construida para 32.771; la tarea mas larga del test ronda los 5.300 tokens. Contextos mayores no estan validados.
- El test interno de 138 tareas es propio del autor y no equivale a benchmarks publicos; diferencias de hasta 16 tareas se consideran ruido.
- No se publican datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad independientes.
- El modelo nunca envia mensajes ni realiza llamadas por si mismo por diseno, pero la logica de confirmacion debe implementarla la aplicacion anfitriona; un fallo de integracion podria saltarse esas garantias.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-0.8B, cuya licencia no se detalla en la informacion disponible.
- El runtime LiteRT-LM esta probado en su version 0.20.0 sobre CPU Linux x86-64; el comportamiento en telefonos reales (Android/iOS) con distintas versiones del runtime no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-0.8B-LiteRT
- Modelo base (precision completa y GGUF): https://huggingface.co/alexc09/PhoneAgent-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
