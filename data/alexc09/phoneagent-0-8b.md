# alexc09/PhoneAgent-0.8B

## Resumen

PhoneAgent-0.8B es un modelo de lenguaje de 853 millones de parametros especializado en asistencia telefonica on-device, desarrollado por el usuario alexc09. Se trata de un fine-tune con LoRA (rango 16, fusionado en los pesos finales) sobre Qwen/Qwen3.5-0.8B, orientado a resolver peticiones del usuario mediante llamadas a herramientas sobre los datos locales del telefono: correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas guardadas. El modelo ha sido entrenado especificamente con 18 herramientas telefonicas y funciona mejor cuando se le proporcionan esas definiciones.

La propuesta de valor es la ejecucion local en el propio dispositivo: el modelo no envia nada por si mismo, sino que genera borradores de respuestas, mensajes y reenvios que esperan la confirmacion del usuario, y abre el marcador o la aplicacion de mapas sin ejecutar la accion. Esta disenado para despliegue en moviles mediante llama.cpp (archivos GGUF de 510 a 774 MiB) y LiteRT-LM de Google, con un consumo de RAM de entre 1.184 y 1.427 MiB segun cuantizacion.

Es relevante por su enfoque en tool calling y function calling en un modelo de menos de mil millones de parametros, con una mejora sustancial frente a su modelo base en tareas de agente multi-paso (de 37/138 a 93/138 en el test propio del autor) manteniendo un rendimiento practicamente identico en el benchmark Mobile Actions de Google. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), fine-tune LoRA fusionado |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors a precision completa; LiteRT-LM |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, .litertlm (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 853 millones de parametros, y se ha adaptado mediante un fine-tune LoRA de rango 16 con tasa de aprendizaje 2e-4 durante 2 epocas, tras lo cual la adaptacion se fusiono en los pesos finales. El entrenamiento se realizo sobre 4.000 conversaciones sinteticas ambientadas en telefonos ficticios (bandejas de entrada, contactos y calendarios inventados), generadas por GLM-5.3-Flash bajo licencia MIT. No se utilizaron datos reales de usuarios en ninguna fase del entrenamiento.

La innovacion principal no reside en la arquitectura sino en el diseno del conjunto de herramientas y en la politica de seguridad: el modelo esta entrenado para invocar 18 herramientas concretas (search, get_item, list_cal_events, create_cal_event, move_cal_event, lookup_contact, draft_reply, draft_message, create_reminder, list_reminders, complete_reminder, forward_item, call, remember, forget, set_timer, open_directions, update_reminder) y para distinguir entre acciones que requieren confirmacion del usuario (envio de mensajes, creacion o movimiento de eventos, borrado de notas) y acciones que se ejecutan directamente (recordatorios, temporizadores, notas guardadas). El dataset de entrenamiento esta publicado en alexc09/PhoneAgent-data.

## Capacidades

- Generacion de texto conversacional y resumen de informacion personal ("catch me up", resumen de correo, mensajes y llamadas recientes).
- Tool calling y function calling sobre 18 herramientas telefonicas, con soporte para llamadas multiples y encadenadas en una misma peticion.
- Razonamiento multi-paso orientado a agentes: busqueda, lectura de elementos, sintesis y preparacion de borradores.
- Redaccion de borradores de respuesta y de mensajes nuevos (draft_reply, draft_message) sin envio automatico.
- Gestion de calendario: listado, creacion y movimiento de eventos con confirmacion del usuario.
- Gestion de recordatorios: creacion, listado, actualizacion y marcado como completado.
- Busqueda y recuperacion en correo, SMS, WhatsApp, llamadas, buzon de voz, contactos y notas.
- Apertura de marcador telefonico y de la aplicacion de mapas (call, open_directions) sin ejecutar la accion final.
- Gestion de memoria persistente sencilla mediante las herramientas remember y forget.
- Capacidad multilingue limitada al ingles; no se declara soporte de otros idiomas.

## Casos de uso

- Asistente de bandeja de entrada en el movil: el modelo busca en correo, SMS y WhatsApp con search y get_item, resume lo relevante y prepara un borrador de respuesta que el usuario revisa y envia manualmente. Adecuado por su ventana de 16.384 tokens y su entrenamiento especifico en estas herramientas.
- Recordatorios y temporizadores por voz o texto: el usuario pide "recuerdame llamar a Sam a las 5" y el modelo invoca create_reminder o set_timer directamente, sin confirmacion adicional, lo que reduce la friccion en tareas de baja criticidad.
- Gestion de agenda: listar eventos con list_cal_events, crear o mover eventos con create_cal_event y move_cal_event, con confirmacion previa del usuario para evitar cambios no deseados.
- Resumen matutino personalizado: el modelo combina busquedas en correo, mensajes y calendario para generar un briefing diario con lo que requiere atencion, aprovechando su capacidad de encadenar varias llamadas a herramientas.
- Navegacion y llamadas rapidas: ante peticiones como "llama a mama" o "como llego a la oficina", el modelo resuelve el contacto con lookup_contact y abre el marcador o la app de mapas con call u open_directions, dejando la accion final al usuario.
- Integracion en asistentes de terceros en el propio dispositivo: al ser un modelo de 853 millones de parametros con pesos GGUF de 554 MiB y licencia Apache 2.0, puede embeberse en aplicaciones Android o iOS mediante llama.cpp o LiteRT-LM sin depender de la nube.
- Prototipado de agentes de herramientas en entornos con recursos limitados: sirve como modelo de referencia para validar pipelines de function calling antes de escalar a modelos mayores, dado su bajo coste de inferencia (32 tokens/s de generacion en 4 nucleos de CPU).

## Benchmarks y rendimiento

Resultados publicados por el autor. La comparacion base frente a fine-tune se realizo a precision completa en vLLM con decodificacion greedy; los resultados de cuantizaciones se midieron con llama.cpp en 4 nucleos de CPU de servidor, contexto de 16.384 tokens y sin memory mapping.

| Test | Modelo base (Qwen3.5-0.8B) | PhoneAgent-0.8B | Mejor |
|---|---|---|---|
| Test propio (/138) | 37 | 93 | PhoneAgent |
| Mobile Actions, filas exactas | 76,5 % | 76,0 % | dentro del ruido |
| Orvena, total (/48) | 12 | 22 | PhoneAgent |
| Orvena, restraint (/2) | 0 | 0 | igual |
| Orvena, ask (/1) | 0 | 0 | igual |

Rendimiento por cuantizacion (llama.cpp, 4 nucleos de CPU):

| Archivo | Tamano | Test propio (/138) | Orvena (/48) | RAM pico | Velocidad de prompt (tok/s) | Velocidad de generacion (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 510 MiB | 91 | 12 | 1.184 MiB | 200 | 32,4 |
| Q5_K_M (recomendado) | 554 MiB | 94 | 19 | 1.209 MiB | 185 | 32,0 |
| Q6_K | 601 MiB | 89 | 17 | 1.253 MiB | 192 | 31,2 |
| Q8_0 | 774 MiB | 92 | 22 | 1.427 MiB | 162 | 29,5 |

Segun el autor, una diferencia inferior a unos 16 tareas en el test propio queda dentro del ruido estadistico (dos errores estandar de la diferencia). El modelo base no supera al fine-tune mas alla del ruido en ninguna prueba; en Mobile Actions la diferencia de 0,5 puntos es atribuible a la variabilidad.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 1.184 MiB (Q4_K_M) y 1.427 MiB (Q8_0) de RAM pico en llama.cpp; a precision completa en vLLM, aproximadamente 1,7 GB en FP16 mas overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan para despliegues por lotes.
- Cabe holgadamente en GPU consumer e incluso en moviles de gama media-alta: los archivos GGUF de 510 a 774 MiB estan pensados para ejecucion on-device.
- Opciones de despliegue: llama.cpp (recomendado para movil), vLLM (precision completa), Ollama, TGI y LiteRT-LM de Google para Android.
- Latencia y throughput medidos en 4 nucleos de CPU de servidor: 162-200 tokens/s de procesamiento de prompt y 29,5-32,4 tokens/s de generacion. En GPU la latencia sera sustancialmente menor, aunque el autor no publica cifras especificas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-0.8B | 853 M | 16.384 | Tool calling telefonico on-device, 18 herramientas | Apache 2.0 | Hugging Face (safetensors, GGUF, LiteRT) |
| Qwen/Qwen3.5-0.8B (base) | 853 M | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Modelos de function calling de ~1B (genericos) | ~1 B | variable | Tool calling generico | variable | variable |

La comparacion directa mas relevante es con su modelo base: PhoneAgent-0.8B mejora de 37 a 93 sobre 138 en el test propio y de 12 a 22 sobre 48 en Orvena, manteniendo Mobile Actions dentro del ruido. No se dispone en la informacion proporcionada de comparaciones con otros modelos especializados en agentes telefonicos de tamano similar; ese dato figura como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se declara ni evalua soporte de castellano u otros idiomas.
- Dataset de entrenamiento totalmente sintetico sobre telefonos ficticios: puede no generalizar a esquemas de datos, nombres de aplicaciones o convenciones reales de los usuarios.
- Riesgo de alucinacion en la seleccion de herramientas y argumentos: una llamada con parametros incorrectos puede producir busquedas vacias o borradores erroneos, aunque el diseno de confirmacion mitiga las acciones irreversibles.
- En Orvena, el modelo obtiene 0/2 en escenarios de restraint y 0/1 en escenarios de ask, es decir, no demuestra capacidad de abstenerse de actuar ni de pedir aclaracion al usuario en los casos evaluados.
- Rendimiento en Mobile Actions practicamente identico al modelo base: la especializacion no aporta mejoras en ese benchmark generico de comandos de aplicaciones.
- La calidad depende de que se proporcionen las 18 definiciones de herramientas; con otras herramientas o esquemas distintos el rendimiento puede degradarse.
- Requiere integracion con el sistema operativo para acceder a correo, mensajes, calendario y contactos; el modelo por si solo no tiene acceso a esos datos.
- Aunque la licencia es Apache 2.0, el uso en produccion debe verificar el cumplimiento de las politicas de las plataformas moviles y de proteccion de datos al procesar informacion personal del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Version LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-0.8B-LiteRT
- Benchmark Mobile Actions: https://huggingface.co/datasets/google/mobile-actions
- Benchmark Orvena: https://huggingface.co/datasets/Orvena/orvena-bench
