# EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch2-GGUF

## Resumen

SmartiLM-Mobile-Nano-176M-Preview-Epoch2-GGUF es un modelo de lenguaje de 176,4 millones de parámetros publicado por el usuario EMD123 en Hugging Face, derivado del modelo base google/gemma-3-270m mediante ajuste fino supervisado (SFT) y preentrenamiento continuado. Se trata de un asistente diminuto en hebreo diseñado para ejecutarse de forma totalmente offline en teléfonos Android de gama baja con 2-3 GB de RAM, integrado en la aplicación SmartiAI como asistente conversacional ("Smarti"). El modelo no pretende tener conocimiento del mundo: su función es mantener una conversación breve y educada y traducir peticiones del usuario en comandos de dispositivo (127 acciones: linterna, volumen, alarmas, temporizadores, recordatorios, llamadas, SMS, apps, multimedia, etc.).

La arquitectura es Gemma 3 adaptada por el autor: 26 capas (las 18 originales del Gemma 3 270M más 8 capas insertadas), vocabulario de 49.152 tokens (vocabulario Gemma recortado más unos 9.500 fragmentos en hebreo y 275 tokens de comando y rol) y 176,4 millones de parámetros totales. El modelo se distribuye en formato GGUF con dos cuantizaciones (Q8_0 y Q4_K_M) y está pensado para LM Studio y llama.cpp.

Esta ficha corresponde a un checkpoint de vista previa (epoch 2) de un experimento en curso: el preentrenamiento continuado sigue ejecutándose y el SFT final se entrenará más adelante. Por tanto, debe considerarse un artefacto de evaluación temprana y no una versión de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3 (26 capas: 18 originales + 8 insertadas), tipo `gemma3` en llama.cpp |
| Parametros totales | 176.372.352 (176,4 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (180 MiB) y Q4_K_M (127 MiB) |
| Idiomas soportados | Hebreo (he) e inglés (en) |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en el GGUF |
| Vocabulario | 49.152 tokens (Gemma recortado + ~9,5K piezas hebreas + 275 tokens de comando y rol) |
| Modelo base | google/gemma-3-270m (relación: finetune) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 270M y aplica dos transformaciones principales. Primero, una modificación estructural: se insertan 8 capas adicionales sobre las 18 originales, resultando en 26 capas, y se recorta el vocabulario original de Gemma a 49.152 tokens, añadiendo aproximadamente 9.500 piezas específicas de hebreo y 275 tokens especiales de comando y rol (`<ACT_*>`, `<S_*>`, `<USR>`, `<ANS>`, `<RES>`, `<ST_*>`, `<R_*>`, entre otros). Segundo, un preentrenamiento continuado (todavía en ejecución en el momento de la publicación) sobre datos en hebreo (FineWeb-2 `heb_Hebr` y Wikipedia en hebreo) y algo de inglés (FineWeb-Edu), seguido de un ajuste fino supervisado (SFT) sobre diálogos generados sintéticamente con un generador de datos propio del proyecto.

El entrenamiento no emplea RLHF ni DPO según la información disponible. La innovación técnica más destacable no es arquitectónica sino de formato: el modelo emite comandos estructurados mediante tokens especiales que la aplicación anfitriona ejecuta y devuelve como turnos `<RES>` con códigos de resultado (`<R_OK>`, `<R_FAIL>`, `<R_DENIED>`, `<R_NOT_FOUND>`, `<R_AMBIGUOUS>`, `<R_UNAVAILABLE>`, `<R_CANCELLED>`), tras lo cual el modelo responde en texto. La plantilla de chat está embebida en el GGUF, `<end_of_turn>` actúa como EOS y EOT, y el modelo no tiene rol de sistema (un mensaje de sistema se antepone al primer mensaje de usuario).

## Capacidades

- Conversación breve y educada en hebreo (saludos, cortesías, respuestas de una o dos frases).
- Traducción de peticiones en lenguaje natural a comandos de dispositivo estructurados: 127 acciones que cubren linterna, Bluetooth, volumen, alarmas, temporizadores, recordatorios, llamadas, SMS, apertura de apps y control multimedia.
- Extracción de parámetros (slots) a partir de la conversación: horas, minutos, segundos, niveles, nombres de contacto, texto de mensajes, etc.
- Manejo de estado del dispositivo mediante tokens de estado (`<ST_WIFI_1>`, etc.) insertados al inicio del turno de usuario.
- Procesamiento de resultados de ejecución devueltos por la app (éxito, fallo, denegación, no encontrado, ambiguo, no disponible, cancelado) y respuesta textual consecuente.
- Rechazo educado ante preguntas de conocimiento general (por diseño, sin conocimiento del mundo).
- Capacidad multilingüe limitada: hebreo como idioma principal e inglés para instrucciones de sistema y algunos ejemplos.
- No dispone de modo de razonamiento extendido, visión, audio ni etiquetas think.

## Casos de uso

- Asistente de voz offline en Android de gama baja: el modelo cabe en 127-180 MiB y puede ejecutarse en dispositivos con 2-3 GB de RAM sin conexión, gestionando la conversación y la conversión a comandos de forma local.
- Control de dispositivo por lenguaje natural: el usuario dice "enciende la linterna" o "pon un temporizador de diez minutos" y el modelo emite `<ACT_TORCH_ON>` o `<ACT_TIMER_SET><S_SECONDS>600</S>`, que la app ejecuta directamente.
- Gestión de recordatorios y alarmas: peticiones como "recuérdame mañana a las ocho llamar a mamá" se traducen a `<ACT_REMINDER_SET>` con día, hora, minuto y texto extraídos de la frase.
- Envío de SMS y llamadas por dictado: el modelo extrae el nombre del contacto y el cuerpo del mensaje y emite `<ACT_SMS_SEND><S_NAME>...</S><S_TEXT>...</S>`, adecuado para interfaces manos libres.
- Automatización de rutinas de dispositivo: combinación de varias acciones en un solo turno (por ejemplo, activar Bluetooth y bajar el volumen a 30) con confirmación textual tras los resultados `<RES>`.
- Asistente conversacional de acompañamiento: conversación breve y cortés en hebreo para interacciones cotidianas, con rechazo controlado de preguntas fuera de dominio para evitar alucinaciones.
- Integración en pipelines de aplicaciones móviles mediante llama.cpp o LM Studio: la plantilla embebida y los parámetros de muestreo almacenados en el GGUF simplifican el despliegue en apps basadas en llama.cpp.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de desarrollo retenido de 2.982 turnos de asistente procedentes de 1.373 diálogos no vistos en entrenamiento (mismo generador de datos, separados por grupo temático), decodificación greedy y modelo en precisión completa:

| Modelo | Exact match | Action accuracy | Slot F1 | False activation ↓ | Missed command ↓ | Valid commands |
|---|---|---|---|---|---|---|
| Base (preentrenado, sin SFT), subconjunto de 600 turnos | 0,0% | 0,0% | 0,0% | – | 100,0% | – |
| Este modelo (epoch 2) | 89,5% | 94,7% | 91,2% | 7,5% | 2,0% | 98,5% |

Resultados de los ficheros GGUF ejecutados mediante la API de chat de `llama-server` con la plantilla embebida, sobre un subconjunto fijo de 600 turnos del mismo conjunto:

| Fichero | Muestreo | Exact match | Slot F1 | False activation ↓ | Valid commands |
|---|---|---|---|---|---|
| Q4_K_M | greedy (temp 0) | 88,9% | 87,8% | 8,3% | 97,0% |
| Q4_K_M | valores por defecto de LM Studio | 83,6% | 84,0% | 6,6% | 93,0% |
| Q8_0 | greedy (temp 0) | 88,9% | 89,0% | 8,3% | 97,8% |
| Q8_0 | valores por defecto de LM Studio | 86,2% | 85,6% | 7,4% | 93,9% |

Comparación epoch 1 frente a epoch 2: el checkpoint actual es más preciso en conjunto (exact match 89,5% frente a 87,2%, con menos comandos omitidos) pero activa comandos cuando no se piden con más frecuencia (false activation 7,5% frente a 5,5%); la pérdida de validación subió en la epoch 2, indicando inicio de memorización. En todos los ficheros la plantilla embebida convirtió las 600 conversaciones de prueba exactamente en los mismos token ids usados en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 180 MiB para Q8_0 y 127 MiB para Q4_K_M, más el overhead del runtime de llama.cpp (típicamente unas pocas decenas de MiB adicionales).
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti, RTX 3050 o superior; también en iGPU y en CPU.
- Objetivo principal: ejecución en CPU en teléfonos Android de gama baja con 2-3 GB de RAM, sin conexión.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio y otras aplicaciones basadas en llama.cpp. Se recomienda `llama-server -m <fichero>.gguf --jinja --temp 0`.
- Muestreo recomendado: temperatura 0-0,2 y repeat penalty 1,0 (desactivado); estos valores están almacenados en el GGUF (`general.sampling.*`). Con los valores por defecto de LM Studio (temperatura 0,8, repeat penalty 1,1) el exact match cae entre 3 y 6 puntos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en CPU móvil, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartiLM-Mobile-Nano-176M (este) | 176,4 M | no disponible | Asistente hebreo offline + comandos de dispositivo | Gemma | GGUF en Hugging Face |
| google/gemma-3-270m (base) | 270 M | no disponible | Modelo generalista multilingüe | Gemma | Pesos en Hugging Face |
| SmartiLM-Mobile-Nano-176M-Preview-Epoch1 | 176,4 M | no disponible | Checkpoint anterior de la misma vista previa | Gemma | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (asistentes móviles especializados en hebreo) en la información proporcionada. La comparación con el modelo base solo está documentada en la tabla de evaluación del propio autor (0,0% de exact match antes del SFT frente a 89,5% después).

## Limitaciones y advertencias

- Es un checkpoint de vista previa (epoch 2) de un experimento en curso: el preentrenamiento continuado seguía ejecutándose y el SFT final se entrenará más adelante. No debe usarse en producción.
- El modelo no tiene conocimiento del mundo por diseño; las preguntas de conocimiento general reciben un rechazo educado.
- Tasa de falsa activación del 7,5% en precisión completa (8,3% en los GGUF con greedy): puede emitir un comando cuando solo se esperaba texto.
- Tasa de comandos omitidos del 2,0%: puede responder con texto cuando se esperaba un comando.
- La pérdida de validación subió en la epoch 2, señal de memorización incipiente; el comportamiento en datos fuera de distribución puede degradarse.
- El modelo está especializado en hebreo; el soporte de inglés es limitado y no hay soporte documentado de otros idiomas.
- Los tokens de comando no hacen nada fuera de la aplicación SmartiAI; su utilidad está ligada al host que los interpreta.
- La licencia Gemma impone restricciones de uso comercial según los términos de Google; debe revisarse antes de cualquier despliegue comercial.
- El rendimiento cae entre 3 y 6 puntos de exact match si se usan los valores de muestreo por defecto de LM Studio en lugar de temperatura 0-0,2 y repeat penalty desactivado.
- No se ha publicado información sobre sesgos, robustez ante entradas adversarias ni comportamiento con contexto largo.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch2-GGUF
- Checkpoint anterior (epoch 1): https://huggingface.co/EMD123/SmartiLM-Mobile-Nano-176M-Preview-Epoch1-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m
