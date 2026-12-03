# alexc09/PhoneAgent-350M

## Resumen

PhoneAgent-350M es un modelo de lenguaje de 354 millones de parámetros especializado en la ejecución de tareas sobre datos del propio teléfono mediante llamadas a herramientas. Lo desarrolla el usuario alexc09 como un fine-tune LoRA del modelo base LiquidAI/LFM2.5-350M, fusionado posteriormente en los pesos finales. Resuelve un problema concreto: permitir que un asistente embebido en el dispositivo interprete peticiones en lenguaje natural como "Catch me up" o "Reply to Sam that I'm running late" y las traduzca en búsquedas y acciones sobre correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas.

El modelo se entrenó con 18 herramientas telefónicas definidas (search, get_item, list_cal_events, create_cal_event, move_cal_event, lookup_contact, draft_reply, draft_message, create_reminder, list_reminders, complete_reminder, forward_item, call, remember, forget, set_timer, open_directions, update_reminder) y funciona mejor cuando se le proporcionan esas definiciones. Su diseño prioriza la seguridad de ejecución: nunca envía nada por sí solo, sino que prepara borradores que esperan la confirmación del usuario, y las llamadas y direcciones abren la aplicación correspondiente a la espera de un toque.

Su relevancia actual radica en que demuestra que un modelo de menos de 400 millones de parámetros, cuantizado a 248 MiB en Q5_K_M, puede gestionar tool calling multi-paso en un teléfono con un pico de 574 MiB de RAM y velocidades de 389 tokens/s de prompt y 46,1 tokens/s de generación en CPU. Está disponible en safetensors y GGUF para llama.cpp, con una variante adicional en formato LiteRT-LM para el runtime de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, según el modelo base LiquidAI/LFM2.5-350M); detalles internos no disponibles |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 16.384 tokens (usado en las mediciones del autor) |
| Tipos de cuantización | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors a precisión completa; LiteRT-LM en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors, GGUF, .litertlm |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de 354 millones de parámetros. Sobre él se aplicó un fine-tune LoRA de rango 16 con tasa de aprendizaje 2e-4 durante 2 épocas, fusionado en los pesos tras el entrenamiento. No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención) en la documentación proporcionada.

Los datos de entrenamiento consisten en 4.000 conversaciones sintéticas sobre teléfonos ficticios (bandejas de entrada, personas y calendarios inventados), generadas por GLM-5.3-Flash bajo licencia MIT. No se emplearon datos reales de usuarios. El conjunto está publicado en alexc09/PhoneAgent-data. La innovación principal no es arquitectónica sino de diseño de tarea: el modelo aprende a mapear intenciones conversacionales a un conjunto fijo de 18 herramientas con semántica de confirmación explícita, de modo que las acciones sensibles (envíos, llamadas, creación o movimiento de eventos, borrado de notas) quedan como borradores o pendientes de confirmación, mientras que recordatorios, temporizadores y notas guardadas se aplican directamente.

## Capacidades

- Tool calling y function calling sobre 18 herramientas telefónicas predefinidas.
- Razonamiento multi-paso para encadenar varias llamadas (búsqueda, obtención de ítem, resumen, borrador).
- Generación de resúmenes tipo "catch me up" combinando correo, mensajes, llamadas y calendario.
- Redacción de borradores de respuesta y de mensajes nuevos (draft_reply, draft_message).
- Gestión de calendario: listar, crear y mover eventos (con confirmación).
- Gestión de contactos y direcciones (lookup_contact, open_directions).
- Gestión de recordatorios: crear, listar, completar y actualizar.
- Temporizadores (set_timer) y memoria persistente de preferencias (remember, forget).
- Llamadas: abre el marcador con el número preparado, sin marcar automáticamente.
- Reenvío de ítems (forward_item) como borrador pendiente de envío.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de bandeja de entrada en el dispositivo: el usuario pide "catch me up" y el modelo encadena búsquedas en correo, mensajes y llamadas recientes, resume lo relevante y lo presenta sin salir del teléfono. Es adecuado porque el modelo está entrenado específicamente para elegir qué ítems importan y resumirlos.
- Respuesta rápida a mensajes: ante "Reply to Sam that I'm running late", el modelo localiza el contacto, redacta el borrador con draft_reply y lo deja listo para que el usuario pulse Enviar. La ventaja es que no hay envío automático, lo que elimina el riesgo de respuestas no supervisadas.
- Gestión de agenda por voz: crear o mover eventos de calendario a partir de una frase natural, con confirmación del usuario antes de aplicar el cambio. Encaja en asistentes de conducción o uso con manos ocupadas.
- Recordatorios y temporizadores: crear recordatorios vinculados a contactos o eventos, listarlos y completarlos. Estas acciones se aplican directamente, sin confirmación, lo que reduce la fricción en tareas de bajo riesgo.
- Preparación de llamadas: ante "Call Sam", el modelo busca el contacto y abre el marcador con el número listo, sin iniciar la llamada. Útil en entornos donde marcar automáticamente sería inaceptable.
- Navegación: "Directions to the meeting" resuelve el evento de calendario, obtiene la dirección y abre la app de mapas con la ruta preparada.
- Memoria de preferencias del usuario: remember y forget permiten guardar y eliminar notas persistentes (por ejemplo, "mi vuelo sale a las 7"), consultables en peticiones posteriores.
- Integración en asistentes de terceros: al ser un modelo pequeño con tool calling estructurado, puede integrarse como planificador local en aplicaciones de productividad que ya expongan sus propias herramientas con el mismo esquema.

## Benchmarks y rendimiento

Resultados publicados por el autor. Base y fine-tune a precisión completa en vLLM, decodificación greedy.

| Test | Modelo base (LFM2.5-350M) | PhoneAgent-350M | Mejor |
|---|---|---|---|
| Test propio (138 tareas) | 22/138 | 80/138 | PhoneAgent-350M |
| Mobile Actions (filas exactas) | 77,2% (742/961) | 76,8% (738/961) | dentro del ruido |
| Orvena (todas) | 9/48 | 12/48 | dentro del ruido |
| Orvena restraint | 1/2 | 0/2 | dentro del ruido |
| Orvena ask | 0/1 | 0/1 | igual |

Rendimiento de las cuantizaciones GGUF en llama.cpp (4 núcleos de CPU de servidor, greedy, contexto de 16.384 tokens, sin memory mapping):

| Fichero | Tamaño | Test propio (/138) | Orvena (/48) | RAM pico | Vel. prompt (tok/s) | Vel. generación (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 219 MiB | 75 | 9 | 544 MiB | 348 | 47,8 |
| Q5_K_M (recomendado) | 248 MiB | 78 | 9 | 574 MiB | 389 | 46,1 |
| Q6_K | 280 MiB | 74 | 11 | 608 MiB | 422 | 54,4 |
| Q8_0 | 362 MiB | 78 | 12 | 686 MiB | 274 | 43,6 |

A precisión completa en vLLM el modelo obtiene 80/138 en el test propio. El autor advierte que, con ese tamaño de muestra, una diferencia inferior a unas 16 tareas está dentro del ruido (dos errores estándar de la diferencia, con error estándar sqrt(p(1-p)/n) por puntuación).

## Requisitos de hardware

- VRAM/RAM para inferencia: desde 544 MiB de pico en RAM con Q4_K_M hasta 686 MiB con Q8_0, medidos en CPU. A precisión completa en GPU, el peso de 354M parámetros en fp16 ronda los 0,7 GB, más overhead de contexto y runtime.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) puede alojar el modelo a precisión completa; el autor valida vLLM en GPU para la evaluación a precisión completa.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales con al menos 2 GB de VRAM efectiva para fp16 con contexto moderado.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM y transformers para safetensors; LiteRT-LM para el formato .litertlm en Android.
- Latencia y throughput: 389 tok/s de prompt y 46,1 tok/s de generación con Q5_K_M en 4 núcleos de CPU de servidor; Q6_K alcanza 422 tok/s de prompt y 54,4 tok/s de generación. En un teléfono los valores serán inferiores; no se publican mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formatos |
|---|---|---|---|---|---|
| PhoneAgent-350M | 354M | 16.384 | Tool calling telefónico (18 herramientas) | lfm1.0 | safetensors, GGUF, litertlm |
| LiquidAI/LFM2.5-350M (base) | 354M | no disponible | Modelo general pequeño | lfm1.0 | safetensors, GGUF |
| Modelos de function calling de 1-3B (p. ej. familias Qwen o Llama) | 1.000M-3.000M | variable | Tool calling general | variable | safetensors, GGUF |

La comparación directa con el modelo base es la más informativa: el fine-tune mejora de 22/138 a 80/138 en el test propio del autor, mientras que en Mobile Actions y Orvena las diferencias quedan dentro del ruido estadístico. No se dispone de comparaciones publicadas con otros modelos especializados en agentes telefónicos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano no está evaluado y previsiblemente será deficiente.
- Herramientas: funciona mejor con las 18 definiciones exactas con las que fue entrenado; otros esquemas pueden degradar el rendimiento.
- Datos sintéticos: entrenado exclusivamente con conversaciones generadas por GLM-5.3-Flash sobre teléfonos ficticios, sin datos reales; puede no generalizar a patrones de uso reales (jerga, nombres, estructuras de buzón atípicas).
- Alucinación: como todo modelo generativo, puede inventar contenido en resúmenes o borradores; el diseño de confirmación mitiga el riesgo de acciones no deseadas, pero no el de información incorrecta presentada al usuario.
- Semántica de confirmación: las acciones sensibles quedan como borradores o pendientes, lo que exige que la aplicación anfitriona implemente correctamente la interfaz de confirmación; un fallo de integración podría convertir un borrador en un envío.
- Licencia lfm1.0: es una licencia "other" con términos específicos; debe revisarse el fichero LICENSE antes de uso comercial. No se detallan en la información disponible las restricciones concretas.
- Tamaño de muestra: los benchmarks propios (138 tareas) y Orvena (48 tareas) son pequeños; el propio autor señala que diferencias de hasta 16 tareas están dentro del ruido.
- Contexto: 16.384 tokens es suficiente para resúmenes de bandeja de entrada, pero puede quedarse corto en hilos de correo muy largos o calendarios densos.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo ni de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Variante LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-350M-LiteRT
- Dataset Mobile Actions: https://huggingface.co/datasets/google/mobile-actions
- Benchmark Orvena: https://huggingface.co/datasets/Orvena/orvena-bench
- Licencia: fichero LICENSE en el repositorio del modelo
