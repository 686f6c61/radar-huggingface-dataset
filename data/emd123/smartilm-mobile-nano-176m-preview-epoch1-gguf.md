# EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch1-GGUF

## Resumen

SmartiLM-Mobile-Nano-176M es un modelo de lenguaje de 176,4 millones de parámetros desarrollado por el usuario EMD123, especializado en actuar como asistente de voz y comandos para la aplicación Android SmartiAI. Se trata de un ajuste fino supervisado (SFT) sobre Google Gemma 3 270M, con una arquitectura Gemma 3 modificada de 26 capas (18 originales más 8 insertadas) y un vocabulario de 49.152 tokens que combina el vocabulario recortado de Gemma con aproximadamente 9.500 piezas en hebreo y 275 tokens de comando y rol. El modelo está diseñado para ejecutarse completamente offline en teléfonos Android de gama baja con 2-3 GB de RAM.

El modelo resuelve un problema muy concreto: convertir peticiones en hebreo (y algunas en inglés) en comandos de dispositivo estructurados mediante tokens especiales, cubriendo 127 acciones como linterna, volumen, alarmas, temporizadores, recordatorios, llamadas, SMS y control de aplicaciones. Por diseño carece de conocimiento del mundo: las preguntas de conocimiento general reciben una declinación educada. Esta versión es una vista previa (epoch 1) de un experimento de SFT temprano, publicado para que pueda probarse mientras el preentrenamiento continúa en ejecución.

La relevancia actual reside en su enfoque de eficiencia extrema: un modelo de 176M parámetros cuantizado a Q4_K_M ocupa solo 127 MiB, lo que permite inferencia en dispositivos móviles de gama baja sin conexión. El modelo emplea un formato de salida propietario basado en tokens especiales para comandos y resultados, con una plantilla de chat embebida en los archivos GGUF y un token de parada `<end_of_turn>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 modificada (transformer decoder-only), 26 capas (18 de Gemma 3 270M + 8 insertadas) |
| Parametros totales | 176.372.352 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M |
| Idiomas soportados | Hebreo (he), ingles (en) |
| Licencia | Gemma (licencia de Google Gemma) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 49.152 tokens (Gemma recortado + ~9.5K piezas hebreas + 275 tokens de comando/rol) |
| Tamano del repo | 0.3 GB |
| Modelo base | google/gemma-3-270m |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 270M y modifica su arquitectura insertando 8 capas adicionales hasta alcanzar 26, con un vocabulario adaptado al hebreo y a los comandos de la aplicación. El preentrenamiento continuado (aún en ejecución en el momento de la publicación) utiliza datos en hebreo provenientes de FineWeb-2 (`heb_Hebr`) y Wikipedia en hebreo, junto con algo de inglés de FineWeb-Edu. Esta vista previa parte del checkpoint 002056, correspondiente a 1.080 millones de tokens procesados.

El ajuste fino supervisado (SFT) se realizó sobre 54.951 diálogos sintéticos en hebreo distribuidos en 16 categorías: comandos, conversación, tareas multiturno, rechazos y diálogos en inglés. El formato de entrenamiento emplea tokens especiales de rol (`<USR>`, `<ANS>`, `<RES>`) y tokens de comando (`<ACT_*>`) con slots (`<S_*>`), además de tokens de estado del dispositivo (`<ST_*>`) y de resultado (`<R_*>`). La plantilla de chat está embebida en los archivos GGUF y el token `<end_of_turn>` actúa como EOS y EOT. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional breve y educado en hebreo e inglés.
- Conversión de peticiones en lenguaje natural a comandos de dispositivo estructurados mediante tokens especiales (127 acciones: linterna, volumen, alarmas, temporizadores, recordatorios, llamadas, SMS, aplicaciones, multimedia y más).
- Soporte de function calling mediante un formato propietario de tokens de comando y slots, con validación de acciones y valores.
- Manejo de resultados de ejecución de comandos a través de turnos `<RES>` con códigos de estado (`<R_OK>`, `<R_FAIL>`, `<R_DENIED>`, `<R_NOT_FOUND>`, `<R_AMBIGUOUS>`, `<R_UNAVAILABLE>`, `<R_CANCELLED>`).
- Conversaciones multiturno con contexto de estado del dispositivo (tokens `<ST_*>` como `<ST_WIFI_1>`).
- Capacidad de rechazo educado ante preguntas de conocimiento general (sin conocimiento del mundo por diseño).
- Soporte de prompt de sistema en inglés que condiciona el comportamiento (el modelo no tiene rol de sistema nativo; el mensaje de sistema se antepone al primer mensaje de usuario).
- Ejecución offline en dispositivos móviles de gama baja (2-3 GB de RAM).

## Casos de uso

- Asistente de voz offline en Android de gama baja: el modelo se integra en la aplicación SmartiAI para gestionar conversaciones breves y ejecutar comandos de dispositivo sin conexión a internet, gracias a su tamaño de 127 MiB en Q4_K_M que cabe en 2-3 GB de RAM.
- Control de dispositivos por comandos de voz: conversión de peticiones como "enciende la linterna" o "pon un temporizador de diez minutos" en tokens de comando ejecutables (`<ACT_TORCH_ON>`, `<ACT_TIMER_SET>`), con validación de slots para horas, minutos y texto.
- Gestión de recordatorios y alarmas: el modelo genera comandos `<ACT_REMINDER_SET>` y `<ACT_ALARM_SET>` con slots de día, hora, minuto y descripción, adecuado para asistentes personales que necesitan precisión en valores temporales.
- Envío de SMS y llamadas por voz: traducción de "envía un mensaje a Danny diciendo que llego tarde" a `<ACT_SMS_SEND>` con slots de nombre y texto, con soporte de prompt de sistema en inglés para contextos multilingües.
- Automatización de tareas multiturno en el dispositivo: el modelo mantiene el hilo de la conversación y procesa resultados de ejecución (`<R_OK>`, `<R_FAIL>`) para confirmar acciones al usuario, lo que permite flujos de varios pasos como activar Bluetooth y ajustar volumen en una sola petición.
- Asistente de accesibilidad para usuarios con movilidad reducida: la capacidad de ejecutar 127 acciones mediante voz, sin dependencia de red, lo hace adecuado para entornos donde la latencia o la privacidad son críticas.
- Pruebas de concepto de modelos ultracompactos en investigación: su tamaño de 176M parámetros y su formato GGUF permiten experimentar con ajuste fino de comandos y evaluación de SFT en hardware muy limitado.

## Benchmarks y rendimiento

Los datos de evaluación provienen de un conjunto de desarrollo retenido de 2.982 turnos de asistente de 1.373 diálogos no vistos en entrenamiento, con decodificación greedy y modelo a precisión completa:

| Modelo | Exact match | Action accuracy | Slot F1 | False activation ↓ | Missed command ↓ | Valid commands |
|---|---|---|---|---|---|---|
| Base (preentrenado, sin SFT), subconjunto de 600 turnos | 0,0% | 0,0% | 0,0% | – | 100,0% | – |
| SmartiLM-Mobile-Nano-176M (epoch 1) | 87,2% | 93,9% | 89,8% | 5,5% | 3,1% | 97,5% |

Resultados de los archivos GGUF ejecutados mediante la API de chat de `llama-server` con la plantilla embebida, sobre un subconjunto fijo de 600 turnos del mismo conjunto de desarrollo:

| Archivo | Muestreo | Exact match | Slot F1 | False activation ↓ | Valid commands |
|---|---|---|---|---|---|
| Q4_K_M | greedy (temp 0) | 87,1% | 87,7% | 5,8% | 95,5% |
| Q4_K_M | valores por defecto de LM Studio | 80,9% | 80,9% | 5,8% | 91,1% |
| Q8_0 | greedy (temp 0) | 86,2% | 87,0% | 6,6% | 94,7% |
| Q8_0 | valores por defecto de LM Studio | 82,2% | 82,6% | 5,0% | 92,8% |

Comparación epoch 1 frente a epoch 2: el checkpoint de epoch 1 activa comandos cuando no se piden con menor frecuencia (false activation 5,5% frente a 7,5%), mientras que epoch 2 es más preciso en general (exact match 89,5% frente a 87,2%).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones disponibles (Q4_K_M: 127 MiB; Q8_0: 180 MiB).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) puede alojarlo sin problema, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU pura.
- Dispositivos objetivo: teléfonos Android de gama baja con 2-3 GB de RAM, según la model card.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio y otras aplicaciones basadas en llama.cpp. La plantilla de chat está embebida en el GGUF.
- Muestreo recomendado: temperatura 0-0,2, repeat penalty 1.0 (desactivado). Los valores por defecto están almacenados en el GGUF (`general.sampling.*`). Con los valores por defecto de LM Studio (temperatura 0,8, repeat penalty 1,1) el exact match cae entre 3 y 6 puntos.
- Comando de ejemplo: `llama-server -m SmartiLM-Mobile-Nano-176M-Preview-Epoch1-Q8_0.gguf --jinja --temp 0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SmartiLM-Mobile-Nano-176M (este) | 176,4M | No disponible | he, en | Gemma | GGUF | Asistente de comandos offline para Android; 127 acciones; sin conocimiento del mundo |
| google/gemma-3-270m (modelo base) | 270M | No disponible | Multilingüe | Gemma | Safetensors, GGUF | Modelo base generalista de Google; no especializado en comandos ni hebreo |
| Modelos de comandos para asistentes móviles de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una vista previa (epoch 1) de un experimento de SFT temprano; el preentrenamiento seguía en ejecución en el momento de la publicación y el SFT final se entrenará más adelante. No debe considerarse un modelo final.
- Carece de conocimiento del mundo por diseño: las preguntas de conocimiento general reciben una declinación educada o respuestas limitadas (el ejemplo de la model card muestra "¿Cuál es la capital de Francia?" respondido con "París", lo que contradice parcialmente el diseño declarado).
- Tasa de falsa activación del 5,5%: el modelo puede emitir comandos cuando solo se esperaba texto.
- Tasa de comandos omitidos del 3,1%: puede responder con texto cuando se esperaba un comando.
- El formato de salida es propietario y depende de tokens especiales (`<ACT_*>`, `<S_*>`, `<RES>`, `<ST_*>`); fuera de la aplicación SmartiAI los tokens de comando no hacen nada por sí mismos.
- El modelo no tiene rol de sistema nativo; el mensaje de sistema se antepone al primer mensaje de usuario.
- Sensible a los parámetros de muestreo: con los valores por defecto de LM Studio el exact match cae entre 3 y 6 puntos, especialmente en los valores de los slots.
- Idiomas limitados a hebreo e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Gemma: sujeta a los términos de uso de Google Gemma, que imponen restricciones de uso comercial y de redistribución. Es necesario revisar la licencia antes de un uso en producción.
- Riesgo de alucinación en valores de slots (nombres, horas, textos de SMS) aunque la validación del proyecto filtra comandos inválidos (97,5% de comandos válidos en precisión completa).
- Longitud de contexto no documentada; no se recomienda para conversaciones de contexto largo.
- Sin datos publicados de latencia o throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch1-GGUF
- Checkpoint epoch 2: https://huggingface.co/EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch2-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Licencia Gemma: https://ai.google.dev/gemma/terms
