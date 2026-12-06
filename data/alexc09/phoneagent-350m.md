# alexc09/PhoneAgent-350M

## Resumen

PhoneAgent-350M es un ajuste fino del modelo LiquidAI/LFM2.5-350M orientado a actuar como asistente personal ejecutado íntegramente en el teléfono. Lo desarrolla el usuario independiente alexc09 y resuelve un problema muy concreto: interpretar peticiones en lenguaje natural del tipo "ponme al día" o "responde a Sam que llego tarde" y traducirlas en llamadas a herramientas sobre los datos locales del dispositivo (correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas).

El modelo tiene 354.483.968 parámetros reales (unos 350M) y se distribuye tanto en safetensors de precisión completa como en cuantizaciones GGUF para llama.cpp, además de una variante LiteRT-LM en un repositorio aparte. Su relevancia actual está en que demuestra que un modelo de menos de 400M puede cubrir tool calling multi-paso con 18 herramientas definidas y ejecutarse en un móvil de gama alta con latencias de pocos segundos por petición.

Es un LoRA de rango 16 fusionado en los pesos, entrenado exclusivamente con 4.000 conversaciones sintéticas sobre teléfonos ficticios, sin datos reales de usuarios. La licencia heredada es lfm1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM2.5-350M, familia LFM2) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en las pruebas de llama.cpp; 8.192 tokens en las pruebas en dispositivo |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); precision completa en safetensors; LiteRT-LM en repo aparte |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (modelo fusionado), GGUF (llama.cpp), .litertlm (repo alexc09/PhoneAgent-350M-LiteRT) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI, y se ha ajustado mediante LoRA de rango 16 con tasa de aprendizaje 2e-4 durante 2 épocas, fusionando después los adaptadores en los pesos base. No se documenta en la información disponible ninguna innovación arquitectónica propia del ajuste; el interés técnico está en el pipeline de datos y en la integración con herramientas.

El entrenamiento se hizo con 4.000 conversaciones sintéticas generadas por GLM-5.3-Flash (licencia MIT) sobre teléfonos ficticios con bandejas de entrada, personas y calendarios inventados. No se usó ningún dato real de usuarios. El conjunto está publicado en alexc09/PhoneAgent-data. El modelo fue entrenado con 18 herramientas de teléfono concretas (search, get_item, list_cal_events, create_cal_event, move_cal_event, lookup_contact, draft_reply, draft_message, create_reminder, list_reminders, complete_reminder, forward_item, call, remember, forget, set_timer, open_directions, update_reminder) y rinde mejor con esas definiciones exactas.

## Capacidades

- Generación de texto conversacional y resumen de información dispersa entre correo, mensajes, llamadas y notas ("ponme al día").
- Tool calling y function calling con 18 herramientas de teléfono predefinidas, incluyendo búsqueda, lectura de elementos, listado y creación de eventos de calendario, recordatorios y temporizadores.
- Razonamiento multi-paso: encadena varias llamadas a herramientas para resolver una petición compuesta (buscar, leer, redactar).
- Redacción de borradores de respuesta y de mensajes nuevos, y reenvío de elementos, siempre como borrador pendiente de confirmación del usuario.
- Acciones con confirmación explícita: crear o mover eventos de calendario y borrar notas guardadas esperan el visto bueno del usuario; recordatorios, temporizadores y notas se aplican directamente.
- Apertura de apps del sistema: el marcador para llamadas y la app de mapas para indicaciones, listos para que el usuario pulse.
- Memoria ligera mediante las herramientas remember y forget.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Asistente de bandeja de entrada en el propio móvil: el usuario pide "ponme al día" y el modelo llama a search sobre correo, SMS y WhatsApp, resume lo relevante y lo presenta sin enviar nada fuera del dispositivo.
- Respuesta rápida a mensajes: ante "responde a Sam que llego tarde", el modelo localiza el contacto con lookup_contact, redacta el borrador con draft_reply y lo deja listo para que el usuario pulse Enviar.
- Gestión de agenda por voz o texto: crear, mover o listar eventos con create_cal_event, move_cal_event y list_cal_events, con confirmación obligatoria antes de modificar el calendario.
- Recordatorios y temporizadores: "recuérdame llamar al dentista el jueves" se traduce en create_reminder, y "pon un temporizador de 10 minutos" en set_timer, aplicados directamente.
- Navegación y llamadas con un toque: open_directions abre la app de mapas con el destino y call abre el marcador con el número, minimizando la fricción sin automatizar la acción final.
- Integración en apps de terceros con privacidad estricta: al ejecutarse on-device con llama.cpp o LiteRT-LM, encaja en aplicaciones que no pueden enviar datos personales a la nube, con un consumo medido de 8,3 a 17,6 mWh por petición en un Galaxy S23 Ultra.
- Prototipado de agentes de teléfono: sirve como referencia para evaluar esquemas de tool calling con modelos pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las puntuaciones de "nuestro test" son sobre 138 tareas retenidas en teléfonos ficticios; Orvena es un benchmark externo de agentes (parte en inglés) sobre 48 tareas.

| Test | Modelo base (LFM2.5-350M) | PhoneAgent-350M | Mejor |
|---|---|---|---|
| Test propio (/138) | 22 | 80 | este modelo |
| Mobile Actions (filas exactas) | 77,2% | 76,8% | dentro del ruido |
| Orvena (todas, /48) | 9 | 12 | dentro del ruido |
| Orvena restraint (/2) | 1 | 0 | dentro del ruido |
| Orvena ask (/1) | 0 | 0 | igual |

Rendimiento por cuantización (llama.cpp, 4 núcleos de CPU de servidor, decodificación greedy, contexto de 16.384 tokens, sin memory mapping):

| Fichero | Tamano | Test propio (/138) | Orvena (/48) | RAM pico | Velocidad de prompt (tok/s) | Velocidad de generación (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 219 MiB | 75 | 9 | 544 MiB | 348 | 47,8 |
| Q5_K_M (recomendado) | 248 MiB | 78 | 9 | 574 MiB | 389 | 46,1 |
| Q6_K | 280 MiB | 74 | 11 | 608 MiB | 422 | 54,4 |
| Q8_0 | 362 MiB | 78 | 12 | 686 MiB | 274 | 43,6 |

En un Samsung Galaxy S23 Ultra con contexto de 8.192 tokens y decodificación greedy, sobre 10 peticiones: Q5_K_M en CPU (4 núcleos) tarda 9,8 s por petición de media (primera palabra a 8,9 s), 60,2 tok/s de generación y 17,6 mWh; Q5_K_M en GPU (Adreno 740, OpenCL con flash attention) baja a 5,3 s por petición, 27,8 tok/s y 8,8 mWh; Q8_0 en CPU es el más rápido con 4,6 s por petición, 75,8 tok/s y 10,5 mWh; Q8_0 en GPU, 4,9 s, 25,1 tok/s y 8,3 mWh.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 544 MiB (Q4_K_M) y 686 MiB (Q8_0) de pico en llama.cpp con contexto de 16K; el modelo en precisión completa ocupa del orden de 1,4 GB en pesos (354M parámetros en bf16/fp16).
- GPU de escritorio: cualquier GPU consumer moderna sirve; una RTX 4090 o RTX 3060 ejecutan el modelo holgadamente. Para vLLM se recomienda A100, H100 o L40S si se necesita throughput agregado.
- Cabe en GPU consumer y en móviles de gama alta: probado en Samsung Galaxy S23 Ultra con CPU de 4 núcleos y GPU Adreno 740.
- Opciones de despliegue: llama.cpp (GGUF), Ollama, vLLM con safetensors, transformers, y LiteRT-LM de Google para Android (repo alexc09/PhoneAgent-350M-LiteRT).
- Latencia y throughput: en servidor, 348-422 tok/s de prompt y 43,6-54,4 tok/s de generación según cuantización; en móvil, 4,6-9,8 s por petición completa según fichero y dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-350M | 354M | 16K (probado) | Tool calling de teléfono on-device | lfm1.0 | Hugging Face (safetensors, GGUF, LiteRT) |
| LiquidAI/LFM2.5-350M | ~350M | no disponible en la informacion | Modelo base generalista | lfm1.0 | Hugging Face |
| Orvena | no disponible en la informacion | no disponible | Benchmark de agentes usado como referencia externa | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos pequeños de tool calling comparables (por ejemplo, variantes de Qwen o Gemma en el rango 300M-500M) con los que establecer una comparación numérica fiable.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Entrenado únicamente con datos sintéticos sobre teléfonos ficticios; el rendimiento en datos reales de usuarios no está medido y puede degradarse.
- Depende de las 18 definiciones de herramientas exactas; con esquemas distintos o herramientas adicionales el rendimiento puede caer.
- Riesgo de alucinación en la selección de herramientas y en la redacción de borradores; el diseño mitiga parte del riesgo exigiendo confirmación del usuario para envíos, eventos de calendario y borrado de notas.
- El margen de mejora frente al modelo base en Orvena (12/48 frente a 9/48) está dentro del ruido estadístico; las cifras del test propio tienen un error estándar que hace que diferencias de hasta unas 16 tareas no sean significativas.
- Licencia lfm1.0 (license: other): es necesario revisar los términos antes de uso comercial; no se garantiza uso libre en producción.
- Las mediciones en móvil se hicieron con una sola ejecución por fichero y dispositivo, con el teléfono a menudo sin enfriar del todo, por lo que las diferencias pequeñas deben tratarse como ruido.
- El contexto probado en dispositivo es de 8.192 tokens, la mitad del usado en servidor; con conversaciones largas puede agotarse antes.
- No se documentan sesgos específicos más allá de los inherentes al modelo base y a los datos sintéticos generados por GLM-5.3-Flash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Variante LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-350M-LiteRT
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Licencia lfm1.0: https://huggingface.co/alexc09/PhoneAgent-350M/blob/main/LICENSE
