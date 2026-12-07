# alexc09/PhoneAgent-1.7B

## Resumen

PhoneAgent-1.7B es un ajuste fino del modelo LiquidAI/LFM3-1.7B desarrollado por el usuario alexc09, orientado a ejecutarse en el propio telefono movil como asistente personal. El modelo resuelve peticiones del tipo "ponme al dia" o "responde a Sam que voy tarde" invocando herramientas sobre los datos locales del dispositivo: correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas. Ha sido entrenado con 18 herramientas telefonicas concretas y funciona mejor cuando se le proporcionan esas definiciones de herramientas.

Tecnicamente es un LoRA de rango 16 fusionado en los pesos de un transformer de 1.728.801.536 parametros (aproximadamente 1,7 mil millones), con licencia lfm1.0 y soporte exclusivo de ingles. Su propuesta de valor es el despliegue on-device: se distribuye en cuantizaciones GGUF para llama.cpp y en formato LiteRT-LM para el runtime de Google, con un archivo recomendado (Q5_K_M) de 1.200 MiB que alcanza 120/138 en el test propio del autor.

El interes actual radica en que demuestra que un modelo de menos de 2.000 millones de parametros puede gestionar flujos de agente multi-paso sobre datos personales con un diseno de seguridad por defecto: nunca envia nada por si mismo, sino que prepara borradores y deja la accion final al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de LiquidAI), ajuste fino LoRA fusionado |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en las pruebas del autor; 8.192 en el test en telefono |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); precision completa en safetensors; LiteRT-LM en repo aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors, GGUF, LiteRT-LM (.litertlm) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Dataset de entrenamiento | alexc09/PhoneAgent-data |
| Tamano del repositorio | 14,7 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parametros. Sobre el se aplico un ajuste fino LoRA de rango 16 con tasa de aprendizaje 1e-4 durante 2 epocas, tras lo cual el adaptador se fusiono en los pesos, dando lugar a un unico conjunto de pesos de precision completa. El entrenamiento se realizo con 4.000 conversaciones sinteticas sobre telefonos ficticios (bandejas de entrada, personas y calendarios inventados), generadas por GLM-5.3-Flash bajo licencia MIT. No se utilizaron datos reales de usuarios.

La innovacion principal no es arquitectonica sino de diseno de interaccion: el modelo esta especializado en invocar 18 herramientas telefonicas (`search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions`, `update_reminder`) y en distinguir entre acciones que requieren confirmacion del usuario (envios, llamadas, eventos de calendario, borrado de notas) y acciones directas (recordatorios, temporizadores, notas guardadas). El autor no documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de asistencia personal.
- Tool calling y function calling sobre las 18 herramientas telefonicas definidas; el modelo rinde mejor con esas definiciones exactas.
- Razonamiento multi-paso para tareas compuestas como resúmenes del dia, busquedas combinadas o preparacion de respuestas.
- Busqueda y recuperacion sobre correo, SMS, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios y notas.
- Redaccion de borradores de respuesta y de mensajes nuevos, sin envio automatico.
- Creacion y movimiento de eventos de calendario sujetos a confirmacion del usuario.
- Gestion de recordatorios, temporizadores y notas guardadas de forma directa.
- Apertura del marcador telefonico y de la aplicacion de mapas para la accion final del usuario.
- Capacidad de "ponerme al dia": sintesis de informacion relevante dispersa entre fuentes.
- Capacidad de recordar y olvidar datos explicitamente (`remember`, `forget`).
- No dispone de vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Asistente de bandeja de entrada en el telefono: el modelo busca en correo, SMS y WhatsApp, resume lo importante y prepara borradores de respuesta que el usuario revisa y envia. Es adecuado porque opera sobre las herramientas locales y nunca envia de forma autonoma.
- Resumen diario personalizado ("catch me up"): combina calendario, recordatorios y mensajes no leidos para producir un resumen accionable. El contexto de 16.384 tokens permite incluir varios resultados de busqueda en una sola pasada.
- Programacion de reuniones asistida: localiza contactos, consulta disponibilidad en el calendario y crea el evento, que queda pendiente de confirmacion del usuario.
- Gestion de recordatorios y temporizadores: crea, actualiza y completa recordatorios directamente, util para tareas rapidas de baja friccion.
- Preparacion de llamadas y navegacion: abre el marcador o la aplicacion de mapas con los datos ya rellenados, reduciendo pasos manuales.
- Atencion de mensajes en movilidad: redacta respuestas contextuales a partir del historial de conversacion sin requerir conexion a servicios en la nube, ya que el modelo corre en el dispositivo.
- Privacidad por diseno para datos sensibles: al ejecutarse localmente en cuantizaciones de 1-2 GB, evita enviar correos, mensajes y contactos a servidores externos, lo que encaja en escenarios con requisitos de residencia de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Test propio sobre 138 tareas retenidas en telefonos ficticios; Orvena es un benchmark externo de agentes (parte en ingles, 48 tareas). Precision completa evaluada en vLLM con decodificacion greedy.

| Prueba | Modelo base | PhoneAgent-1.7B | Mejor |
|---|---|---|---|
| Test propio (/138) | 86 | 116 | este modelo |
| Mobile Actions (filas exactas) | 89,1% | 85,4% | modelo base |
| Orvena (total, /48) | 29 | 33 | dentro del ruido |
| Orvena restraint (/2) | 0 | 1 | dentro del ruido |
| Orvena ask (/1) | 0 | 0 | igual |

Rendimiento por cuantizacion (llama.cpp, 4 nucleos de CPU de servidor, contexto 16.384, sin memory mapping):

| Archivo | Tamano | Test propio (/138) | Orvena (/48) | RAM pico | Velocidad prompt (tok/s) | Velocidad generacion (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 1.049 MiB | 113 | 28 | 1.476 MiB | 100 | 23,1 |
| Q5_K_M | 1.200 MiB | 120 | 31 | 1.628 MiB | 107 | 20,6 |
| Q6_K | 1.362 MiB | 113 | 29 | 1.786 MiB | 105 | 20,2 |
| Q8_0 | 1.761 MiB | 117 | 30 | 2.181 MiB | 77 | 16,2 |

En un Samsung Galaxy S23 Ultra (contexto 8.192, greedy, 10 peticiones), el Q8_0 en CPU fue el mas rapido: 18,7 s de media por peticion (15,7 s hasta la primera palabra), 131 tok/s de prompt y 16,8 tok/s de generacion, con 34,2 mWh por peticion. El Q5_K_M en GPU (Adreno 740, OpenCL, flash attention) tardo 33,7 s por peticion con 6,0 tok/s de generacion y 32,6 mWh.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 1.476 MiB (Q4_K_M) y 2.181 MiB (Q8_0) de RAM pico en llama.cpp; el modelo completo en safetensors requiere aproximadamente 3,5 GB en FP16.
- GPU de servidor: A100, H100 o similares para despliegue en vLLM a precision completa; el modelo es lo bastante pequeno para compartir GPU con otros servicios.
- GPU de consumo: cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.); en telefonos, el Adreno 740 del Galaxy S23 Ultra ejecuta todas las capas en GPU via OpenCL.
- Despliegue: vLLM y transformers para safetensors; llama.cpp para GGUF; LiteRT-LM para el runtime de Google en Android; Ollama y TGI no estan documentados por el autor pero son compatibles con el formato GGUF/safetensors en general.
- Latencia: en servidor con 4 nucleos de CPU, 100-107 tok/s de prompt y 16-23 tok/s de generacion; en telefono, 6-17 tok/s de generacion y 18,7-48,0 s por peticion completa segun archivo y dispositivo.
- Consumo energetico: 32,6-80,9 mWh por peticion en el Galaxy S23 Ultra, con avisos termicos de ninguno a moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B | 1,7 B | 16.384 (probado) | Agente telefonico on-device | lfm1.0 | Hugging Face, GGUF, LiteRT-LM |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Modelo generalista | lfm1.0 | Hugging Face |
| Modelos de agente movil de 3-7 B | 3-7 B | variable | Agente general | variable | variable |

La comparacion directa mas relevante es con su modelo base: PhoneAgent mejora el test propio de 86 a 116 sobre 138, pero empeora en Mobile Actions (85,4% frente a 89,1%), lo que indica una especializacion clara en el dominio telefonico a costa de generalidad. No se dispone de datos de otros modelos comparables en la informacion proporcionada; para alternativas de la misma categoria (asistentes on-device de menos de 2 B) los datos son "no disponible".

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Entrenado exclusivamente con datos sinteticos sobre telefonos ficticios; puede generalizar peor a la variedad real de bandejas de entrada, nombres y formatos de fecha.
- Riesgo de alucinacion en resumenes y borradores, especialmente cuando la busqueda devuelve resultados ambiguos o vacios.
- Peor rendimiento que el modelo base en Mobile Actions (85,4% frente a 89,1%), lo que sugiere cierta perdida de capacidad generalista tras el ajuste fino.
- Las diferencias de menos de unas 12 tareas en el test propio estan dentro del ruido estadistico; no deben interpretarse como mejoras reales.
- Depende de las definiciones exactas de las 18 herramientas; con otras herramientas o esquemas distintos el rendimiento puede degradarse.
- Licencia lfm1.0: es necesario revisar los terminos del archivo LICENSE del repositorio antes de un uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El diseno de seguridad depende de la aplicacion anfitriona: el modelo prepara borradores y solicita confirmacion, pero la app debe implementar correctamente esos flujos para evitar envios no deseados.
- Los tiempos medidos en telefono corresponden a una sola ejecucion por archivo y dispositivo, con posible contaminacion termica; deben tratarse como orientativos.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos generados por un LLM puede heredar sesgos de ese generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-1.7B
- Repositorio LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-1.7B-LiteRT
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: LICENSE (incluida en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponible
