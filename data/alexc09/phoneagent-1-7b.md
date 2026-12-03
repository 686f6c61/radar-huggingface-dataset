# alexc09/PhoneAgent-1.7B

## Resumen

PhoneAgent-1.7B es un modelo de lenguaje de 1.728 millones de parámetros afinado por el desarrollador independiente alexc09 sobre LiquidAI/LFM3-1.7B, un transformer denso de la familia LFM3. Su propósito es actuar como asistente en el propio teléfono: interpreta peticiones en lenguaje natural ("Catch me up", "Reply to Sam that I'm running late") y las traduce en llamadas a 18 herramientas que operan sobre los datos locales del dispositivo (correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas).

El modelo se entrenó mediante un LoRA de rango 16 fusionado posteriormente en los pesos, sobre 4.000 conversaciones sintéticas generadas por GLM-5.3-Flash en teléfonos ficticios, sin datos reales de usuarios. Se distribuye en safetensors a precisión completa (para transformers y vLLM) y en cuatro cuantizaciones GGUF para llama.cpp, con un tamaño que va de 1.049 MiB a 1.761 MiB, pensadas para ejecución en dispositivo.

Su relevancia radica en el enfoque de seguridad por diseño: el modelo nunca envía nada por sí mismo; las respuestas, mensajes y reenvíos quedan como borradores a la espera de que el usuario pulse Enviar, y las llamadas y direcciones abren las aplicaciones correspondientes. Es un caso concreto de agente de tool calling de pequeño tamaño orientado a privacidad y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia LFM3 de LiquidAI), fine-tune LoRA fusionado |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (contexto usado en las mediciones) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors a precision completa; LiteRT-LM en repositorio aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, GGUF, .litertlm (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer denso de 1.700 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 16 y tasa de aprendizaje 1e-4 durante 2 épocas, tras lo cual el adaptador se fusionó en los pesos, de modo que la distribución final es un modelo único sin adaptadores separados. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

Los datos de entrenamiento consisten en 4.000 conversaciones sintéticas sobre teléfonos ficticios (bandejas de entrada, contactos y calendarios inventados), generadas por GLM-5.3-Flash bajo licencia MIT y publicadas en el dataset alexc09/PhoneAgent-data. No se emplearon datos reales de usuarios. El modelo está diseñado para funcionar con las definiciones de las 18 herramientas de teléfono: search, get_item, list_cal_events, create_cal_event, move_cal_event, lookup_contact, draft_reply, draft_message, create_reminder, list_reminders, complete_reminder, forward_item, call, remember, forget, set_timer, open_directions y update_reminder.

## Capacidades

- Generación de texto conversacional en inglés orientada a tareas de asistente personal.
- Tool calling y function calling con 18 herramientas específicas de telefonía; funciona mejor con esas definiciones exactas.
- Razonamiento multi-paso: resolución de tareas que requieren varias llamadas encadenadas (búsqueda, lectura, borrador de respuesta).
- Búsqueda y resumen sobre datos locales: correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas.
- Borradores de respuesta y mensajes que esperan confirmación del usuario antes de enviarse.
- Gestión de recordatorios y temporizadores, incluidos creación, listado, finalización y actualización.
- Creación y movimiento de eventos de calendario con confirmación del usuario.
- Llamadas telefónicas y apertura de direcciones en la aplicación de mapas, siempre con intervención del usuario.
- Memoria ligera mediante las herramientas remember y forget para notas guardadas.
- Capacidad de contención ("restraint"): decidir no actuar o preguntar al usuario antes de ejecutar una acción.
- No dispone de visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Resumen diario del dispositivo ("Catch me up"): el modelo recorre correo, mensajes, llamadas y calendario con las herramientas search y get_item, y sintetiza un resumen de lo relevante del día. Es adecuado porque está entrenado específicamente sobre esas fuentes y con contexto de 16.384 tokens.
- Redacción de respuestas asistida: ante "Reply to Sam that I'm running late", localiza el hilo con search, identifica al contacto con lookup_contact y genera un borrador con draft_reply que el usuario revisa y envía manualmente.
- Gestión de agenda: creación y reprogramación de eventos con create_cal_event y move_cal_event, con confirmación explícita del usuario antes de aplicar cambios.
- Recordatorios y temporizadores: creación directa con create_reminder y set_timer, y seguimiento con list_reminders, complete_reminder y update_reminder; es el flujo donde el modelo actúa sin confirmación adicional.
- Reenvío de información entre canales: localizar un elemento con search y reenviarlo con forward_item como borrador pendiente de aprobación.
- Navegación y llamadas rápidas: apertura del marcador con call y de la aplicación de mapas con open_directions, dejando la acción final al usuario.
- Asistente embebido en aplicaciones móviles: al pesar entre 1.049 y 1.761 MiB en GGUF y requerir entre 1.476 y 2.181 MiB de RAM pico, puede integrarse en un runtime llama.cpp dentro de una app sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor. Precisión completa sobre vLLM con decodificación greedy; cuantizaciones GGUF medidas con llama.cpp sobre 4 núcleos de CPU de servidor, contexto de 16.384 tokens y sin memory mapping.

| Test | Modelo base (LFM3-1.7B) | PhoneAgent-1.7B | Mejor |
|---|---|---|---|
| Test propio (/138) | 86 | 116 | PhoneAgent |
| Mobile Actions, filas exactas | 89,1 % | 85,4 % | Modelo base |
| Orvena, total (/48) | 29 | 33 | Dentro del ruido |
| Orvena restraint (/2) | 0 | 1 | Dentro del ruido |
| Orvena ask (/1) | 0 | 0 | Igual |

Rendimiento por cuantización (llama.cpp, 4 núcleos de CPU):

| Fichero | Tamano | Test propio (/138) | Orvena (/48) | RAM pico | Vel. prompt (tok/s) | Vel. generacion (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 1.049 MiB | 113 | 28 | 1.476 MiB | 100 | 23,1 |
| Q5_K_M (recomendado) | 1.200 MiB | 120 | 31 | 1.628 MiB | 107 | 20,6 |
| Q6_K | 1.362 MiB | 113 | 29 | 1.786 MiB | 105 | 20,2 |
| Q8_0 | 1.761 MiB | 117 | 30 | 2.181 MiB | 77 | 16,2 |

El autor advierte que, con estos tamaños de muestra, una diferencia inferior a unas 12 tareas en el test propio está dentro del ruido (dos errores estándar de la diferencia). La precisión completa sobre vLLM obtiene 116/138 en el test propio.

## Requisitos de hardware

- Inferencia en dispositivo: Q5_K_M requiere unos 1.628 MiB de RAM pico; Q4_K_M baja a 1.476 MiB; Q8_0 sube a 2.181 MiB.
- GPU de consumo: el modelo a precisión completa (unos 3,5 GB en FP16) cabe holgadamente en tarjetas de 8 GB o más, como RTX 3060, RTX 4060 o RTX 4090.
- GPU de centro de datos: A100 y H100 son sobredimensionadas para este tamaño; su uso solo se justifica por agregación de muchas peticiones concurrentes.
- Despliegue en servidor: transformers o vLLM con los pesos safetensors; llama.cpp para GGUF en CPU o en dispositivo.
- Despliegue en movil: llama.cpp con los ficheros GGUF; existe una variante LiteRT-LM para el runtime de Google en el repositorio alexc09/PhoneAgent-1.7B-LiteRT.
- Throughput medido en CPU (4 núcleos): entre 16,2 y 23,1 tokens/s de generación y entre 77 y 107 tokens/s de procesamiento de prompt según cuantización. No se publican cifras de latencia en GPU ni en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B | 1,7 B | 16.384 | Tool calling sobre datos del telefono, 18 herramientas | lfm1.0 | Hugging Face (safetensors, GGUF, LiteRT) |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible en la informacion | Modelo generalista | lfm1.0 | Hugging Face |
| GLM-5.3-Flash (profesor) | No disponible en la informacion | No disponible en la informacion | Generacion de datos sinteticos | MIT | No disponible en la informacion |

El modelo base supera a PhoneAgent en Mobile Actions (89,1 % frente a 85,4 % en filas exactas), lo que indica que el ajuste fino especializa el modelo en su conjunto de herramientas a costa de generalidad en comandos de aplicaciones ajenos a ese esquema. No se dispone de datos de otros asistentes de telefonía comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- Está especializado en sus 18 herramientas; su rendimiento cae fuera de ese esquema, como muestra el resultado inferior en Mobile Actions frente al modelo base.
- Entrenado exclusivamente con datos sintéticos de teléfonos ficticios; puede generalizar mal a estructuras de datos reales muy distintas.
- Riesgo de alucinación en la síntesis de resúmenes y borradores, mitigado en parte por el diseño de confirmación antes de enviar.
- Las diferencias de puntuación por debajo de unas 12 tareas en su test propio están dentro del ruido estadístico; no deben interpretarse como mejoras reales.
- La licencia lfm1.0 ("other") impone condiciones específicas; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- El modelo no envía mensajes ni realiza llamadas por sí mismo, pero las herramientas que ejecuta (recordatorios, temporizadores, notas) actúan directamente, lo que exige validar la integración en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de los conjuntos restraint y ask de Orvena, con muy pocos casos (2 y 1 respectivamente).
- El repositorio ocupa 14,7 GB por acumular todas las cuantizaciones y los pesos completos; conviene descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-1.7B-LiteRT
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Benchmark Mobile Actions: https://huggingface.co/datasets/google/mobile-actions
- Benchmark Orvena: https://huggingface.co/datasets/Orvena/orvena-bench
