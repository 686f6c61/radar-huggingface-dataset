# alexc09/PhoneAgent-1.7B-LiteRT

## Resumen

PhoneAgent-1.7B-LiteRT es la version cuantizada y empaquetada para LiteRT-LM de PhoneAgent-1.7B, un modelo de lenguaje de 1.700 millones de parametros desarrollado por el usuario alexc09 como fine-tune LoRA de LiquidAI/LFM3-1.7B. Su proposito es actuar como asistente en el propio telefono: recibe peticiones en lenguaje natural como "Catch me up" o "Reply to Sam that I'm running late" y las resuelve invocando herramientas sobre los datos locales del dispositivo (correo, mensajes, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios y notas).

El modelo ha sido entrenado con 18 herramientas de telefono (`search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions`, `update_reminder`) y funciona mejor con esas definiciones exactas. Su relevancia actual radica en que demuestra un flujo completo de agente on-device con un modelo de 1.7B cuantizado a int4/int8, ejecutable en un smartphone comercial (Samsung Galaxy S23 Ultra) mediante el runtime LiteRT-LM de Google, con un consumo energetico medido de unos 64 mWh por peticion.

La distribucion se realiza en formato `.litertlm`, que empaqueta los grafos del modelo, el tokenizador, los tokens de parada y la plantilla de chat. El archivo recomendado es `PhoneAgent-1.7B-int4-int8.litertlm` (1.355 MiB), que obtiene 111/138 en el test propio del autor frente a 116/138 de la version a precision completa en GPU con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de LiquidAI/LFM3-1.7B, fusionado en los pesos) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en el archivo; 8.192 recomendado; KV cache construida para 32.771 tokens (no probado por encima de 16.384) |
| Tipos de cuantizacion | int4 (bloques de 32) en las proyecciones gate/up del MLP, int8 por canal en el resto de pesos, activaciones float32 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM); GGUF y precision completa en el repo base alexc09/PhoneAgent-1.7B |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.7B parametros, y se adapta mediante un fine-tune LoRA que posteriormente se fusiona en los pesos y se convierte al formato `.litertlm`. El entrenamiento se realizo sobre 4.000 conversaciones recogidas en el dataset `alexc09/PhoneAgent-data`, orientadas a tareas de asistente telefonico con llamadas a herramientas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el diseno del flujo de agente y en el empaquetado para ejecucion on-device. El modelo sigue un contrato de seguridad estricto: nunca envia nada por si mismo. Las respuestas, mensajes nuevos y reenvios se generan como borradores que esperan a que el usuario pulse Enviar; las llamadas abren el marcador y las indicaciones abren la app de mapas listas para confirmacion; los eventos de calendario nuevos o movidos y el borrado de notas guardadas requieren confirmacion del usuario; los recordatorios, temporizadores y notas guardadas se crean o modifican directamente. LiteRT-LM retiene una llamada a herramienta hasta que esta completa, lo que afecta a la latencia percibida del primer token.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de asistente personal.
- Tool calling y function calling con 18 herramientas predefinidas de telefono: busqueda, lectura de items, gestion de calendario, contactos, borradores de respuesta y mensaje, recordatorios, temporizadores, reenvios, llamadas, indicaciones y memoria persistente (`remember`/`forget`).
- Razonamiento multi-paso para encadenar varias herramientas en una misma peticion (por ejemplo, buscar en correo, leer el hilo y preparar un borrador de respuesta).
- Ejecucion on-device en telefono mediante LiteRT-LM, sin dependencia de la nube.
- Gestion de contexto de hasta 8.192 tokens recomendados, suficiente para la tarea de test mas larga (unos 5.300 tokens) mas una respuesta de 2.048 tokens.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) segun la informacion disponible.

## Casos de uso

- Resumen de bandeja de entrada ("Catch me up"): el modelo encadena `search` sobre correo, mensajes, WhatsApp, llamadas y buzon de voz, y `get_item` para leer los hilos relevantes, y devuelve un resumen. La ventana de 8.192 tokens permite cubrir varios hilos en una sola pasada.
- Redaccion de respuestas asistida: ante "Reply to Sam that I'm running late", el modelo usa `lookup_contact` y `draft_reply` para preparar un borrador que el usuario revisa y envia manualmente, evitando envios automaticos no deseados.
- Gestion de agenda por voz o texto: `list_cal_events`, `create_cal_event` y `move_cal_event` permiten consultar disponibilidad y proponer cambios; las modificaciones esperan confirmacion del usuario, lo que encaja con flujos de asistente personal en produccion.
- Recordatorios y temporizadores: `create_reminder`, `list_reminders`, `complete_reminder`, `update_reminder` y `set_timer` se ejecutan directamente, utiles para un asistente de productividad que no requiere confirmacion en acciones reversibles.
- Navegacion y llamadas: `open_directions` y `call` abren las apps nativas listas para que el usuario confirme, lo que reduce la friccion en escenarios de conduccion o manos libres.
- Memoria persistente del usuario: `remember` y `forget` permiten guardar preferencias o datos recurrentes (por ejemplo, "mi madre es Ana") que el modelo recupera en peticiones posteriores.
- Integracion en asistentes de terceros: al estar empaquetado para LiteRT-LM y exponer un chat template en `chat_template.jinja`, puede integrarse en apps Android que necesiten un agente local con tool calling sin enviar datos del usuario a servidores externos.

## Benchmarks y rendimiento

El autor publica resultados en su propio conjunto de 138 tareas de test retenidas, no en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Test propio (138 tareas), precision completa en GPU (vLLM) | 116/138 |
| Test propio (138 tareas), `PhoneAgent-1.7B-int4-int8.litertlm` | 111/138 (-5 frente a precision completa) |
| Margen de ruido indicado por el autor | diferencias menores de ~12 tareas estan dentro del ruido (dos errores estandar) |

Rendimiento en Samsung Galaxy S23 Ultra con contexto de 8.192 tokens y decodificacion greedy, sobre 10 peticiones de test:

| Dispositivo | Primer token | Total por peticion | Velocidad de prompt (tok/s) | Velocidad de generacion (tok/s) | Energia por peticion | Aviso termico |
|---|---|---|---|---|---|---|
| CPU (4 nucleos) | 23,7 s (6 respuestas de texto) | 39,5 s | 56 | 11,3 | 64,9 mWh | moderado |
| GPU (Adreno 740) | 20,1 s (6 respuestas de texto) | 34,7 s | 71 | 12,5 | 63,6 mWh | severo |

El primer token se mide solo sobre las respuestas de texto porque LiteRT-LM retiene la llamada a herramienta hasta completarla. La energia corresponde al telefono completo (pantalla encendida, carga del modelo incluida). El consumo de RAM medido en Linux x86-64 con LiteRT-LM 0.20.0, 4 hilos, contexto de 16.384 y todas las firmas cargadas es de 3.277 MiB a 4k de contexto y 3.543 MiB a 8k, con solo las firmas `prefill_128` y `decode` cargadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3.277 MiB de RAM pico del proceso del motor con contexto de 4.096 tokens y 3.543 MiB con 8.192 tokens, cargando solo `prefill_128` y `decode`; la memoria de la app va aparte. En telefono no se puede medir la memoria propia de la GPU.
- GPU recomendadas: en servidor, cualquier GPU capaz de ejecutar LiteRT-LM o vLLM; en telefono, GPU Adreno 740 (Samsung Galaxy S23 Ultra) probada por el autor. No se han publicado pruebas en A100, H100 ni RTX 4090 para este archivo `.litertlm`.
- Cabe en GPU de consumo: si, el archivo pesa 1.355 MiB y el pico de RAM del motor ronda 3,5 GiB, por lo que cabe en tarjetas consumer con 4 GB o mas, aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (runtime recomendado, backend CPU; backend GPU con activaciones FLOAT32); para el repo base existen GGUF para llama.cpp y pesos de precision completa para vLLM.
- Latencia y throughput: en Galaxy S23 Ultra, 34,7 s por peticion en GPU y 39,5 s en CPU, con 11,3-12,5 tokens/s de generacion y 56-71 tokens/s de prefill. En Linux x86-64 con 4 hilos no se publican cifras de latencia, solo RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B-LiteRT | 1.7B | 16.384 (8.192 recomendado) | 111/138 en test propio (int4/int8) | lfm1.0 | Hugging Face, formato `.litertlm` |
| LiquidAI/LFM3-1.7B (modelo base) | 1.7B | no disponible | no disponible | licencia LFM | Hugging Face |
| PhoneAgent-1.7B (precision completa / GGUF) | 1.7B | no disponible | 116/138 en test propio (vLLM) | lfm1.0 | Hugging Face |

No se dispone de datos publicados de benchmarks estandar ni de comparativas frente a otros modelos de tool calling on-device (por ejemplo, familias de 1-3B orientadas a agentes), por lo que la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue publicada.
- El modelo esta especializado en 18 herramientas concretas de telefono y "funciona mejor con esas definiciones"; fuera de ese contrato de herramientas su rendimiento no esta caracterizado.
- Riesgo de alucinacion en la seleccion de herramientas y en la redaccion de borradores: el diseno mitiga el envio automatico, pero no garantiza que el contenido del borrador o la busqueda sean correctos.
- La licencia lfm1.0 (license: other) impone restricciones que deben revisarse antes de uso comercial; el archivo `LICENSE` del repo corresponde a la licencia del modelo base.
- El aviso termico en GPU es "severo" durante las pruebas en Galaxy S23 Ultra, lo que puede provocar throttling en uso sostenido.
- La latencia por peticion es alta (34,7-39,5 s en el telefono probado), adecuada para tareas asincronas pero no para interaccion conversacional fluida.
- El contexto maximo probado es de 16.384 tokens; el KV cache esta construido para 32.771 pero nada por encima de 16.384 ha sido validado, y la decodificacion es varias veces mas lenta a 16k que a 8k.
- Las mediciones del telefono se hicieron con una sola ejecucion por archivo y dispositivo, con runs que a menudo empezaron antes de que el telefono se enfriara, por lo que las diferencias pequenas deben tratarse como ruido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexc09/PhoneAgent-1.7B-LiteRT
- Repo base (precision completa y GGUF): https://huggingface.co/alexc09/PhoneAgent-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
