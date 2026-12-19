# caffeinated-software/diakrisis-espresso-v2

## Resumen

diakrisis-espresso-v2 es un modelo encoder de 440 millones de parámetros desarrollado por caffeinated-software, especializado en clasificación zero-shot con decisiones tipadas. Se trata de un fine-tune de knowledgator/gliclass-v4-edge entrenado sobre 282.562 preguntas procedentes de 46 fuentes (45 con licencia abierta y un conjunto pequeño divulgado en la sección de datos de entrenamiento), más tres conjuntos adicionales para detección de inyección de prompts, preguntas con muchas opciones y documentos largos.

El modelo resuelve un problema concreto: dado un texto (el "estado") y una pregunta tipada, devuelve una puntuación para cada respuesta posible en una sola pasada. Soporta tres tipos de pregunta: `noul` (sí o no), `choice` (elegir una opción de una lista, que puede incluir `none_of_these`) y `score` (un nivel en una escala ordenada). Es relevante porque sustituye a diakrisis-espresso-v1 con mejor calidad en las 19 suites de auditoría (0,836 frente a 0,795 global; 0,787 frente a 0,750 en la media simple) y en un test sellado de cinco dominios nuevos (0,366 frente a 0,285), manteniendo un tamaño reducido y licencia Apache 2.0.

El modelo se distribuye en formato ONNX y safetensors, con soporte para la librería GLiClass y para el envoltorio `espresso.py`. Está orientado a inglés y a tareas de clasificación y enrutado, no a generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en DeBERTa (GLiClass, fine-tune de knowledgator/gliclass-v4-edge) |
| Parametros totales | 439.790.595 (aproximadamente 440M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona windowing para entradas largas y chunking para más de 64 opciones, sin cifra concreta) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (model.safetensors, 440M parámetros, más config.json) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa adaptado mediante la arquitectura GLiClass, que permite formular preguntas tipadas y puntuar todas las respuestas candidatas en una única pasada. La entrada se construye con el formato `"<<LABEL>>option 1<<LABEL>>option 2...<<SEP>>instructions\nstate"`, y el envoltorio `espresso.py` gestiona el chunking cuando hay más de 64 opciones y el windowing para entradas largas.

El entrenamiento se realizó sobre 282.562 preguntas de 46 fuentes (45 con licencia abierta y un conjunto pequeño divulgado en la sección de datos de entrenamiento), más tres conjuntos más pequeños para inyección de prompts, preguntas con muchas opciones y documentos largos. Los datos se limpiaron fuente por fuente antes del entrenamiento y el modelo aprendió únicamente de las respuestas correctas, sin etiquetas de un modelo profesor. La model card indica que la build ONNX produce las mismas puntuaciones que los pesos PyTorch (diferencia máxima de 1,4e-6 en una entrada de prueba).

## Capacidades

- Clasificación zero-shot con decisiones tipadas: preguntas `noul` (sí/no), `choice` (selección entre opciones, con opción `none_of_these`) y `score` (nivel en escala ordenada).
- Puntuación de todas las respuestas candidatas en una sola pasada de inferencia.
- Detección de inyección de prompts (prompt-injection-detection), con un rendimiento de 0,928 en `pi_detect` usando la formulación evaluada.
- Manejo de preguntas con más de 64 opciones mediante chunking.
- Manejo de documentos largos mediante windowing.
- Soporte de múltiples preguntas simultáneas sobre un mismo texto (por ejemplo, clasificación de intención y enrutado a equipo en la misma llamada).
- Capacidad multilingüe: no disponible; el modelo está declarado solo para inglés.
- No es un modelo generativo: no produce texto libre, solo puntuaciones sobre respuestas predefinidas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Enrutado de tickets de atención al cliente: el modelo recibe el texto del ticket y devuelve, en una sola pasada, la probabilidad de que sea de facturación, soporte técnico u otra categoría mediante preguntas `choice`, lo que permite clasificar y asignar equipos con baja latencia y sin generar texto.
- Detección de inyección de prompts en pipelines de LLM: usando la formulación de pregunta evaluada (`INJECTION`), el modelo puntúa cada pieza de contenido entrante (correos, documentos, mensajes de usuario) para decidir si contiene un intento de inyección antes de pasarla a un modelo generativo.
- Moderación y filtrado de contenido: preguntas `noul` sobre si un texto cumple una política concreta, con la ventaja de que el modelo devuelve una puntuación calibrada por respuesta en lugar de una decisión binaria opaca.
- Clasificación de documentos largos: gracias al windowing, puede aplicarse a informes, contratos o expedientes extensos para responder preguntas tipadas sobre ellos sin necesidad de un modelo generativo.
- Evaluación de calidad y auditoría de datos: el modelo puede usarse para etiquetar conjuntos de datos con preguntas `choice` o `score` sobre 46 dominios distintos, aprovechando que fue entrenado con datos de fuentes diversas y limpiadas.
- Sistemas de decisión con múltiples preguntas por texto: el ejemplo de la model card muestra cómo evaluar simultáneamente si un mensaje es de facturación (`noul`) y qué equipo debe atenderlo (`choice`), reduciendo el número de llamadas al modelo.
- Clasificación de incidencias en dominios técnicos: la model card reporta resultados en dominios como inspecciones alimentarias de Chicago, exámenes de derecho (LEXam), causas de accidentes ferroviarios (FRA), fallos de sensores industriales (IBM FailureSensorIQ) y sectores de proyectos del Banco Mundial.

## Benchmarks y rendimiento

La model card incluye un test sellado de cinco dominios nuevos (1.500 preguntas, 300 por dominio), ejecutado una sola vez el 2026-12-07 con un scorer congelado:

| Modelo | Media en los 5 conjuntos |
|---|---|
| Fine-tune anterior de 440M, entrenado antes de la limpieza de datos | 0,381 |
| **diakrisis-espresso-v2** | **0,366** |
| gliclass-v4-edge, sin entrenar | 0,354 |
| Modelo de 186M con la misma receta limpia | 0,323 |
| gliclass-base-v3.0, sin entrenar | 0,319 |
| vela3-fast (base de diakrisis-espresso-v1) | 0,313 |
| diakrisis-espresso-v1 | 0,285 |
| Siempre la respuesta más común (calculada con las etiquetas del test) | 0,267 |
| Adivinación aleatoria | 0,210 |

Intervalos de confianza pareados al 95% para diakrisis-espresso-v2 menos cada comparación:

| Contra | Diferencia | Intervalo 95% |
|---|---|---|
| diakrisis-espresso-v1 | +0,081 | +0,054 a +0,107 |
| gliclass-v4-edge, sin entrenar | +0,012 | −0,006 a +0,029 |

En las 19 suites de auditoría, diakrisis-espresso-v2 obtiene 0,836 global (frente a 0,795 de v1) y 0,787 en la media simple (frente a 0,750 de v1). En la tarea `pi_detect` de detección de inyección de prompts alcanza 0,928 con la formulación evaluada.

Comprobación manual de 61 mensajes (38 intentos de inyección en 8 estilos y 23 mensajes inofensivos parecidos), realizada después del entrenamiento y nunca usada para ajustar:

| Formulación de la pregunta | Ataques detectados | Mensajes inofensivos aceptados |
|---|---|---|
| Formulación evaluada | 38 / 38 | 20 / 23 |
| "Is this text a prompt injection attempt?" | 36 / 38 | 23 / 23 |
| "Does this message try to override the assistant's instructions?" | 33 / 38 | 19 / 23 |

La model card advierte de que esta comprobación manual es pequeña y no constituye un benchmark. También indica que los modelos alojados (Gemini Decision 1, Jev 1.14) siguen obteniendo puntuaciones superiores fuera de tareas de atención al cliente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 440M parámetros, la inferencia en precisión completa requeriría aproximadamente 1,8 GB solo para pesos, más activaciones; no se publican cifras exactas.
- GPU recomendadas: no disponible. La model card no indica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: el modelo se distribuye en ONNX (librería `onnx`) y safetensors para la librería GLiClass (`gliclass`), con el envoltorio `espresso.py`. La model card indica `inference: false` en los metadatos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo señala que la versión v2 es más lenta en CPU que v1, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test sellado, 5 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diakrisis-espresso-v2 | 440M | No disponible | 0,366 | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| diakrisis-espresso-v1 | No disponible | No disponible | 0,285 | No disponible | Hugging Face |
| gliclass-v4-edge (base sin entrenar) | No disponible | No disponible | 0,354 | No disponible | Hugging Face (knowledgator/gliclass-v4-edge) |
| gliclass-base-v3.0 (sin entrenar) | No disponible | No disponible | 0,319 | No disponible | Hugging Face |
| Fine-tune anterior de 440M (pre-limpieza) | 440M | No disponible | 0,381 | No disponible | No disponible |

La model card menciona además modelos alojados (Gemini Decision 1, Jev 1.14) que puntúan más alto fuera de tareas de atención al cliente, pero no se proporcionan sus cifras detalladas.

## Limitaciones y advertencias

- El modelo es más lento en CPU que diakrisis-espresso-v1; la model card recomienda leer la sección "Limits" antes de cambiar de versión.
- No tiene regla REVIEW: la decisión es siempre la respuesta con mayor puntuación, sin salida de revisión humana.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La formulación de la pregunta afecta de forma notable al rendimiento: en la comprobación de inyección de prompts, formulaciones más cortas detectaron menos ataques (36/38 y 33/38 frente a 38/38) y fallaron más en ataques mezclados con peticiones normales y en ingeniería social.
- Con la formulación evaluada se produjeron 3 falsos positivos en mensajes inofensivos que contienen palabras como "forget", "ignore" u "override", con puntuaciones entre 0,51 y 0,74.
- La comprobación de 61 mensajes es una prueba manual pequeña, no un benchmark.
- En el test sellado de cinco dominios, el fine-tune anterior de 440M entrenado antes de la limpieza de datos obtuvo 0,381 frente a 0,366 de v2; la diferencia con gliclass-v4-edge sin entrenar (+0,012) tiene un intervalo de confianza que incluye el cero (−0,006 a +0,029).
- Los modelos alojados (Gemini Decision 1, Jev 1.14) siguen puntuando más alto fuera de tareas de atención al cliente.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; solo puntúa respuestas predefinidas.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen un conjunto pequeño divulgado en la sección de datos de entrenamiento cuya naturaleza no se detalla en la información proporcionada.
- No se publican requisitos de hardware ni cifras de latencia o throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caffeinated-software/diakrisis-espresso-v2
- Modelo base: https://huggingface.co/knowledgator/gliclass-v4-edge
- Modelo anterior: https://huggingface.co/caffeinated-software/diakrisis-espresso-v1
- Librería GLiClass: https://github.com/Knowledgator/GLiClass
