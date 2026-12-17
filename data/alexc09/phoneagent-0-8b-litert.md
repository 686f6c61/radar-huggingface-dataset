# alexc09/PhoneAgent-0.8B-LiteRT

## Resumen
PhoneAgent-0.8B-LiteRT es la version empaquetada para LiteRT-LM de PhoneAgent-0.8B, un modelo de lenguaje de 0,8B parametros desarrollado por alexc09 como fine-tune LoRA de Qwen/Qwen3.5-0.8B. Su proposito es actuar como asistente en el propio telefono, resolviendo peticiones como "ponme al dia" o "responde a Sam que voy tarde" mediante llamadas a herramientas sobre los datos locales del dispositivo: correo, mensajes, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios y notas guardadas.

El modelo esta especializado en tool calling y function calling con 18 herramientas predefinidas, y se distribuye como archivos `.litertlm` para el runtime on-device de Google. El archivo recomendado, `PhoneAgent-0.8B-int8.litertlm` (753 MiB), cuantiza los pesos a int8 con una escala por canal de salida y activaciones en float32, y obtiene 93/138 en el conjunto de test propio del autor, sin perdida frente a la precision completa en GPU.

Su relevancia radica en que demuestra que un modelo sub-1B puede gestionar flujos de agente con herramientas sobre datos personales en un movil de gama alta, con latencias de 10,2 s por peticion en GPU (Adreno 740) y 41,0 s en CPU, y con un diseno de seguridad que exige confirmacion del usuario antes de enviar mensajes o modificar eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-0.8B, fusionado en los pesos) |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en el archivo; 8.192 recomendado; KV cache construida para 32.771 tokens; probado hasta 16.384 |
| Tipos de cuantizacion | int8 con una escala por canal de salida y activaciones float32 (archivo `.litertlm`); pesos completos y GGUF en el repo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); GGUF y pesos completos en `alexc09/PhoneAgent-0.8B` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros, y se adapta mediante un fine-tune LoRA que posteriormente se fusiona en los pesos y se convierte al formato `.litertlm` para el runtime LiteRT-LM de Google. El entrenamiento se realizo sobre 4.000 conversaciones recogidas en el dataset `alexc09/PhoneAgent-data`, orientadas a tareas de asistente telefonico con llamadas a herramientas.

El conjunto de herramientas cubre 18 funciones: `search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions` y `update_reminder`. El modelo rinde mejor con esas definiciones exactas. El diseno de seguridad es parte integral del comportamiento aprendido: las respuestas, mensajes nuevos y reenvios se generan como borradores que esperan al usuario; las llamadas y direcciones abren la app correspondiente sin ejecutar la accion; los eventos de calendario nuevos o movidos y el borrado de notas requieren confirmacion; los recordatorios, temporizadores y notas guardadas se aplican directamente. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles para peticiones de asistente personal.
- Tool calling y function calling con 18 herramientas de datos del telefono (correo, SMS, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios, notas).
- Razonamiento multi-paso para encadenar busquedas, recuperacion de elementos y generacion de borradores.
- Redaccion de borradores de respuesta y mensajes nuevos, y reenvio de elementos.
- Creacion y modificacion de eventos de calendario, recordatorios y temporizadores.
- Busqueda y recuperacion en datos locales del dispositivo.
- Ejecucion on-device mediante LiteRT-LM, con backend CPU y GPU.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Asistente de "ponme al dia" en el movil: el modelo busca en correo, mensajes, llamadas y calendario y resume lo pendiente en una respuesta de texto, aprovechando la ventana de 8.192 tokens recomendada para incluir el historial reciente.
- Redaccion de respuestas a mensajes: ante "responde a Sam que voy tarde", el modelo localiza el hilo con `search`, recupera el mensaje con `get_item` y genera un borrador con `draft_reply` que el usuario envia manualmente.
- Gestion de agenda por voz o texto: creacion y movimiento de eventos con `create_cal_event` y `move_cal_event`, con confirmacion obligatoria del usuario antes de aplicar cambios.
- Recordatorios y temporizadores: alta, listado y completado de recordatorios (`create_reminder`, `list_reminders`, `complete_reminder`, `update_reminder`) y temporizadores (`set_timer`), aplicados directamente sin confirmacion.
- Navegacion y llamadas: `call` abre el marcador con el numero listo y `open_directions` abre la app de mapas, evitando que el modelo ejecute la accion sin intervencion del usuario.
- Memoria personal ligera: `remember` y `forget` permiten guardar y eliminar notas o preferencias del usuario que el modelo consulta en turnos posteriores.
- Integracion en apps Android con LiteRT-LM: el archivo `.litertlm` incluye grafos, tokenizer, stop tokens y plantilla de chat, y se carga con las firmas `prefill_128` y `decode` para reducir el pico de RAM a la mitad.

## Benchmarks y rendimiento
El autor publica resultados en su propio conjunto de 138 tareas de test retenidas:

| Metrica | Valor |
|---|---|
| Test propio (int8, LiteRT-LM) | 93/138 (+0 frente a precision completa en vLLM) |
| Diferencia dentro del ruido | menos de ~16 tareas (dos errores estandar) |
| RAM pico del motor a 4k de contexto | 2.004 MiB |
| RAM pico del motor a 8k de contexto | 2.198 MiB |

Rendimiento en Samsung Galaxy S23 Ultra con contexto de 8.192 tokens y decodificacion greedy, media de 10 peticiones:

| Dispositivo | Primera palabra | Total por peticion | Velocidad de prompt | Velocidad de generacion | Energia por peticion | Aviso termico |
|---|---|---|---|---|---|---|
| CPU (4 nucleos) | 24,7 s (6 respuestas de texto) | 41,0 s | 61 tok/s | 16,3 tok/s | 67,0 mWh | moderado |
| GPU (Adreno 740) | 5,2 s (6 respuestas de texto) | 10,2 s | 311 tok/s | 27,9 tok/s | 24,1 mWh | moderado |

Las medidas de score se tomaron en LiteRT-LM 0.20.0 sobre CPU x86-64 Linux con 4 hilos, decodificacion greedy, contexto de 16.384 tokens y todas las firmas cargadas. La primera palabra es la media solo de las respuestas de texto, porque LiteRT-LM retiene una llamada a herramienta hasta completarla. La energia incluye toda la pantalla encendida y la carga del modelo. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 2.004 MiB de pico del motor a 4k de contexto y 2.198 MiB a 8k, con el archivo int8 y solo las firmas `prefill_128` y `decode` cargadas; la memoria de la app va aparte.
- GPU recomendadas: Adreno 740 (Samsung Galaxy S23 Ultra) es la unica GPU documentada; el backend GPU de LiteRT-LM usa activaciones FLOAT32.
- CPU: 4 nucleos documentados en el telefono de pruebas; el autor recomienda el backend CPU de LiteRT-LM 0.20.0 o superior.
- Cabe en moviles de gama alta con 2-3 GB de RAM libre; no se documenta compatibilidad con GPU de escritorio ni consumer.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (runtime on-device de Google); pesos completos y GGUF para llama.cpp en el repo base `alexc09/PhoneAgent-0.8B`.
- Latencia y throughput: 10,2 s por peticion en GPU y 41,0 s en CPU; 311 tok/s de prompt y 27,9 tok/s de generacion en GPU; 61 tok/s de prompt y 16,3 tok/s de generacion en CPU.
- Consumo: 24,1 mWh por peticion en GPU y 67,0 mWh en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-0.8B-LiteRT | 0,8B | 16.384 (8.192 recomendado) | Asistente telefonico con 18 herramientas, on-device | Apache 2.0 | Hugging Face, formato `.litertlm` |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| PhoneAgent-0.8B (repo base) | 0,8B | no disponible | Mismo modelo en pesos completos y GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros asistentes on-device en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo rinde mejor con las 18 definiciones de herramientas exactas del autor; otros esquemas de herramientas pueden degradar el comportamiento.
- Riesgo de alucinacion en la recuperacion de datos personales: el modelo puede inventar contenido de correos, mensajes o contactos si la busqueda no devuelve resultados, por lo que conviene validar las salidas antes de mostrarlas.
- El diseno de seguridad depende de que la app respete los borradores y confirmaciones; si se integra sin esa capa, el modelo podria generar acciones no confirmadas.
- La ventana de contexto probada llega a 16.384 tokens, aunque la KV cache esta construida para 32.771; no se ha validado nada por encima de 16.384 y la tarea mas larga del test ronda los 5.300 tokens.
- El decodificado es varias veces mas lento a 16k de contexto y consume mas RAM; se recomienda abrir el motor con 8.192 tokens.
- Las medidas de rendimiento son de una sola ejecucion por archivo y dispositivo, con posible efecto de temperatura acumulada; las diferencias pequenas deben tratarse como ruido.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones y avisos de la licencia del modelo base Qwen/Qwen3.5-0.8B.
- No se documentan sesgos especificos, pero al ser un fine-tune de un modelo generalista de 0,8B es esperable que herede sesgos del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-0.8B-LiteRT
- Repo base con pesos completos y GGUF: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
