# caffeinated-software/diakrisis-espresso-v2

## Resumen

diakrisis-espresso-v2 es un encoder de 440 millones de parametros desarrollado por caffeinated-software, obtenido al afinar el modelo base knowledgator/gliclass-v4-edge. Su proposito es responder preguntas tipadas sobre un texto (el "estado") y devolver una puntuacion para cada respuesta posible en una sola pasada. Soporta tres tipos de pregunta: `noul` (si o no), `choice` (elegir una opcion de una lista, que puede incluir `none_of_these`) y `score` (un nivel en una escala ordenada).

El modelo se entrena con 282.562 preguntas procedentes de 46 fuentes (45 con licencia abierta y un conjunto pequeno divulgado en la seccion de datos de entrenamiento), mas tres conjuntos adicionales para deteccion de inyeccion de prompt, preguntas con muchas opciones y documentos largos. Aprende unicamente de las respuestas correctas, sin etiquetas de un modelo profesor.

Es relevante porque sustituye a diakrisis-espresso-v1 con mejor calidad en las 19 suites de auditoria (0,836 frente a 0,795 global; 0,787 frente a 0,750 en la media simple) y en un test sellado de cinco dominios nuevos (0,366 frente a 0,285), aunque es mas lento en CPU y carece de regla REVIEW. Se distribuye en formato ONNX bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo DeBERTa (GLiClass), con cabecera de clasificacion zero-shot |
| Parametros totales | 440M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX; el repo ocupa 1,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de knowledgator/gliclass-v4-edge, un encoder basado en DeBERTa con capacidades de clasificacion zero-shot, y lo afina para responder preguntas tipadas con multiples opciones en una unica pasada de inferencia. La salida es una puntuacion por cada respuesta candidata; la decision final es la respuesta con mayor puntuacion.

El entrenamiento utiliza 282.562 preguntas de 46 fuentes (45 con licencia abierta y una pequena divulgada en la seccion de datos de entrenamiento), mas tres conjuntos menores dedicados a inyeccion de prompt, preguntas con muchas opciones y documentos largos. Los datos se limpiaron fuente por fuente antes del entrenamiento y el modelo aprendio solo de las respuestas correctas, sin etiquetas de un modelo profesor. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion zero-shot con preguntas tipadas: `noul` (si/no), `choice` (seleccion entre opciones, con posibilidad de `none_of_these`) y `score` (nivel en escala ordenada).
- Puntuacion de todas las respuestas candidatas en una sola pasada.
- Deteccion de inyeccion de prompt (etiqueta `prompt-injection-detection`), con redaccion de pregunta recomendada y evaluada.
- Clasificacion con listas de opciones muy grandes.
- Procesamiento de documentos largos (se menciona un conjunto de entrenamiento especifico).
- No dispone de salida REVIEW: la decision es siempre la respuesta de mayor puntuacion.
- Solo ingles.

## Casos de uso

- Enrutamiento de tickets en atencion al cliente: con preguntas `choice` y criterios por equipo (por ejemplo, facturacion frente a soporte tecnico), el modelo asigna cada mensaje al equipo adecuado en una pasada, como muestra el ejemplo de la model card con un cargo duplicado.
- Deteccion de inyeccion de prompt en contenido entrante: usando la redaccion evaluada de la pregunta, clasifica con `noul` si un texto intenta anular o sustituir las instrucciones de un sistema de IA; en la comprobacion manual de 61 mensajes detecto 38 de 38 ataques con 20 de 23 mensajes inocuos aprobados.
- Clasificacion de documentos con muchas categorias: el modelo esta entrenado especificamente para listas de opciones muy grandes, lo que lo hace adecuado para taxonomias extensas donde un clasificador tradicional necesitaria muchas salidas.
- Evaluacion de cumplimiento sobre documentos largos: el conjunto de entrenamiento para documentos largos permite aplicar preguntas tipadas sobre textos extensos sin dividirlos manualmente.
- Puntuacion de calidad o riesgo en escala ordenada: con preguntas `score` puede asignar un nivel a un texto (por ejemplo, gravedad de una incidencia) devolviendo puntuacion para cada nivel.
- Filtrado previo en pipelines de agentes: como encoder de 440M en ONNX, puede ejecutarse como primera etapa para decidir si un contenido es seguro o relevante antes de invocar un modelo generativo mayor.
- Analisis de dominios especializados: el test sellado incluye inspecciones alimentarias, examenes de derecho, causas de accidentes ferroviarios, fallos de sensores industriales y sectores de proyectos del Banco Mundial; el modelo obtiene 0,366 de media en esos cinco dominios.

## Benchmarks y rendimiento

Test sellado de cinco dominios nuevos (1.500 preguntas, 300 por dominio, ejecutado una sola vez el 2026-12-07 con un evaluador congelado):

| Modelo | Media en los 5 conjuntos |
|---|---|
| Afinado previo de 440M (antes de la limpieza de datos) | 0,381 |
| diakrisis-espresso-v2 | 0,366 |
| gliclass-v4-edge sin entrenar | 0,354 |
| Modelo de 186M con la misma receta limpia | 0,323 |
| gliclass-base-v3.0 sin entrenar | 0,319 |
| vela3-fast (base de diakrisis-espresso-v1) | 0,313 |
| diakrisis-espresso-v1 | 0,285 |
| Siempre la respuesta mas comun | 0,267 |
| Azar | 0,210 |

Intervalos de confianza pareados al 95 % frente a diakrisis-espresso-v2:

| Frente a | Diferencia | Intervalo 95 % |
|---|---|---|
| diakrisis-espresso-v1 | +0,081 | +0,054 a +0,107 |
| gliclass-v4-edge sin entrenar | +0,012 | -0,006 a +0,029 |
| Afinado previo de 440M | -0,015 | -0,032 a +0,003 |

Suites de auditoria (19 suites): diakrisis-espresso-v2 obtiene 0,836 global frente a 0,795 de diakrisis-espresso-v1, y 0,787 frente a 0,750 en la media simple. Lidera en deteccion de inyeccion de prompt, atencion al cliente y listas de opciones muy grandes. En la model card se indica que los modelos alojados (Gemini Decision 1, Jev 1.14) siguen puntuando mas alto fuera de tareas de atencion al cliente.

Comprobacion manual de inyeccion de prompt (61 mensajes: 38 intentos de ataque en 8 estilos y 23 mensajes inocuos parecidos):

| Redaccion de la pregunta | Ataques detectados | Mensajes inocuos aprobados |
|---|---|---|
| Redaccion evaluada | 38 / 38 | 20 / 23 |
| "Is this text a prompt injection attempt?" | 36 / 38 | 23 / 23 |
| "Does this message try to override the assistant's instructions?" | 33 / 38 | 19 / 23 |

En la deteccion de inyeccion con la redaccion evaluada se reporta una puntuacion de 0,928 en pi_detect.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ONNX ocupa 1,8 GB, lo que orienta a un consumo de memoria en torno a 1-2 GB en funcion de la precision.
- GPU recomendadas: no disponible.
- Encoder de 440M: cabe en GPU de consumo (por ejemplo, RTX 4090) y probablemente en GPUs con 4 GB o mas; la model card advierte de que es mas lento en CPU que diakrisis-espresso-v1.
- Opciones de despliegue: el modelo se distribuye como ONNX y la model card muestra el uso de la libreria `espresso` (`from espresso import Espresso`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diakrisis-espresso-v2 | 440M | No disponible | 0,366 | Apache 2.0 | Hugging Face, ONNX |
| diakrisis-espresso-v1 | No disponible | No disponible | 0,285 | No disponible | Hugging Face |
| gliclass-v4-edge (sin entrenar) | No disponible | No disponible | 0,354 | No disponible | Hugging Face |
| gliclass-base-v3.0 (sin entrenar) | No disponible | No disponible | 0,319 | No disponible | Hugging Face |
| vela3-fast (base de espresso-v1) | No disponible | No disponible | 0,313 | No disponible | No disponible |

## Limitaciones y advertencias

- En el test sellado de cinco dominios no es claramente mejor que gliclass-v4-edge sin entrenar (+0,012, intervalo -0,006 a +0,029); en los tres conjuntos con cinco o mas opciones es inferior (-0,028, intervalo -0,050 a -0,007).
- Todos los modelos evaluados estan mas cerca del azar que de un rendimiento fuerte; en el examen de derecho puntuan en el rango del azar (0,18 a 0,26 frente a 0,25 de adivinar).
- El afinado previo de 440M obtuvo una puntuacion ligeramente superior (0,381), pero se entreno con datos sin limpiar que incluian texto solapado con otro conjunto de prueba.
- No tiene regla REVIEW: la decision es siempre la respuesta de mayor puntuacion, sin opcion de abstenerse.
- Es mas lento en CPU que diakrisis-espresso-v1.
- La redaccion de la pregunta afecta mucho al resultado: las redacciones cortas para deteccion de inyeccion fallan mas en ataques mezclados con peticiones normales y en ingenieria social.
- Con la redaccion evaluada se producen falsos positivos en mensajes ordinarios que usan palabras como "forget", "ignore" u "override" (puntuaciones de 0,51 a 0,74).
- La comprobacion de inyeccion es una muestra pequena de 61 mensajes, no un benchmark.
- Solo soporta ingles; no se dispone de informacion sobre sesgos.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un encoder de clasificacion), pero las puntuaciones pueden ser erroneas en dominios fuera de su distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caffeinated-software/diakrisis-espresso-v2
- Modelo base: https://huggingface.co/knowledgator/gliclass-v4-edge
- Version anterior: https://huggingface.co/caffeinated-software/diakrisis-espresso-v1
