# alpha-ai/LetsVoice-Privacy-1.7B-GGUF

## Resumen

LetsVoice-Privacy-1.7B es un modelo de lenguaje de pequeno tamano (1.720.574.976 parametros) desarrollado por Alpha AI para la plataforma LetsVoice. Su proposito especifico es operar sobre texto en el que las entidades sensibles (nombres de personas, organizaciones, importes, fechas, identificadores) ya han sido sustituidas por marcadores de posicion del tipo `[PERSON_7F2A]` o `[AMOUNT_C9]`. El modelo resume, redacta, extrae y responde preguntas trabajando exclusivamente con esos marcadores, y es la aplicacion del cliente la que restaura los valores reales. Se trata, por tanto, de un modelo de divulgacion selectiva, no de un sistema de cifrado ni de anonimizacion.

El modelo parte de Qwen3-1.7B (la model card lo etiqueta como `qwen3`) y ha sido ajustado para manejar texto enmascarado en ingles, hindi, hinglish, espanol, frances y aleman. La relevancia actual reside en que permite ejecutar tareas conversacionales y de extraccion sobre conversaciones reales (llamadas, notas, correos) sin que el contenido sensible llegue al modelo, lo que reduce la superficie de exposicion de datos en despliegues en dispositivo.

Esta ficha corresponde al repositorio GGUF cuantizado (4,2 GB de tamano total de repo, 583 descargas), que ofrece versiones Q4_K_M y Q5_K_M para inferencia en hardware de consumo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (ficheros publicados) |
| Idiomas soportados | en, hi, es, fr, de (incluye hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-1.7B, reajustado mediante un proceso de entrenamiento especifico sobre texto enmascarado. La model card indica que se realizo una segunda ronda de entrenamiento disenada a partir de los fallos observados en la primera, y que los casos de prueba "fresh" se redactaron antes de los datos de esa segunda ronda. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica central no esta en la arquitectura sino en el dominio de entrenamiento: el modelo aprende a razonar sobre marcadores de posicion en lugar de valores reales, incluyendo la emision de peticiones de calculo estructuradas en JSON cuando los operandos numericos estan ocultos. La model card senala que los datos de entrenamiento y prueba son sinteticos o escritos por el propio equipo; no se usaron conversaciones reales de clientes.

## Capacidades

- Generacion de texto y resumenes a partir de llamadas y notas con entidades enmascaradas.
- Extraccion de elementos de accion (tarea, responsable, plazo) en formato estructurado.
- Redaccion de mensajes y correos dirigidos a marcadores de posicion.
- Respuesta a preguntas sobre quien hizo que, usando los identificadores enmascarados.
- Salida en JSON y en formato de tool calling.
- Emision de peticiones de calculo estructuradas cuando los numeros estan ocultos (operaciones como `min` sobre operandos enmascarados); la aplicacion debe resolver el valor y asociarlo al nombre correcto.
- Cobertura multilingue: ingles, hindi, hinglish, espanol, frances y aleman.
- Capacidad general (sin enmascaramiento) reportada en el 95,0% de exito sobre 20 tareas.

## Casos de uso

- Resumen de llamadas de atencion al cliente: el software enmascara nombres, importes e identificadores antes de enviar la transcripcion; el modelo devuelve un resumen y elementos de accion con marcadores que la aplicacion restaura.
- Generacion de correos de cobro o recordatorio: el modelo redacta el mensaje dirigido a `[PERSON_5D1B]` con el importe `[AMOUNT_E077]` y la fecha `[DATE_81AA]`, y el sistema reinserta los valores reales antes del envio.
- Extraccion de tareas en herramientas de gestion de proyectos: a partir de notas de reunion enmascaradas, el modelo produce JSON con asignaciones y plazos listos para volcar en el gestor.
- Comparacion de importes en procesos de compras: ante dos cantidades ocultas, el modelo emite una peticion de calculo `min` que la aplicacion resuelve; util para flujos donde el modelo no debe ver cifras reales.
- Asistencia conversacional multilingue en soporte: el modelo atiende consultas en hindi, hinglish, espanol, frances o aleman sobre texto enmascarado, adecuado para equipos distribuidos.
- Despliegue en dispositivo para aplicaciones de voz: por su tamano (1,7B) y sus ficheros GGUF de 1,11-1,26 GB, puede ejecutarse localmente en moviles o portatiles, manteniendo el enmascaramiento en el propio dispositivo.
- Procesamiento de transcripciones de voz: la model card reporta un 83,1% de exito en tareas presentadas como transcripciones de habla, lo que lo hace apto para pipelines de ASR mas enmascaramiento mas resumen.

## Benchmarks y rendimiento

Datos de la model card (decodificacion greedy; "task success" = todas las comprobaciones automaticas superadas):

| Conjunto de prueba | Tareas | Qwen3-1.7B texto original | Qwen3-1.7B texto enmascarado | LetsVoice-Privacy-1.7B texto enmascarado |
|---|---|---|---|---|
| Tareas estandar reservadas | 480 | 68,4% | 50,4% | 83,5% |
| Mismas tareas como transcripciones de voz | 473 | 65,2% | 42,5% | 83,1% |
| Hindi, hinglish, espanol, frances, aleman | 250 | 54,0% | 52,4% | 89,6% |
| Casos escritos a mano | 24 | – | 66,7% | 79,2% |
| Casos escritos a mano nuevos | 27 | – | 51,9% | 92,6% |
| Capacidad general (sin enmascaramiento) | 20 | – | 90,0% | 95,0% |

| Metrica sobre el conjunto estandar | Qwen3-1.7B | LetsVoice-Privacy-1.7B |
|---|---|---|
| Identificadores esperados reproducidos exactamente | 77,2% | 97,0% |
| Identificadores inventados | 2,8% | 0,1% |
| Tipos de tarea nunca vistos en entrenamiento | 49,0% | 65,7% |

Con enmascaramiento real en el bucle (detector propio, sin tareas de calculo):

| Entrada | Tareas comparadas | Enmascaramiento perfecto | Detector real |
|---|---|---|---|
| Tareas estandar reservadas | 393 | 92,9% | 80,7% |
| Como transcripciones de voz | 393 | 92,6% | 85,2% |
| Hindi, hinglish, espanol, frances, aleman | 200 | 99,5% | 90,5% |

Rendimiento por fichero GGUF:

| Fichero | Tamano | Tareas estandar | Transcripciones | Casos nuevos |
|---|---|---|---|---|
| `letsvoice-privacy-1.7b-Q4_K_M.gguf` | 1,11 GB | 83,8% | 82,2% | 88,9% |
| `letsvoice-privacy-1.7b-Q5_K_M.gguf` | 1,26 GB | 83,5% | 83,1% | 92,6% |

La model card advierte que los datos de prueba son sinteticos o escritos por el mismo equipo que construyo el entrenamiento, que el conjunto estandar comparte estilo con los datos de entrenamiento y que la puntuacion en otros idiomas esta inflada por seguir de cerca las plantillas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con Q4_K_M (1,11 GB de pesos mas overhead de contexto); en torno a 2-3 GB con Q5_K_M (1,26 GB de pesos).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en portatiles con GPU integrada de gama reciente.
- Ejecutable en CPU y en dispositivos moviles por el tamano reducido de los ficheros GGUF.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/vLLM (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LetsVoice-Privacy-1.7B | 1,72B | no disponible | Texto enmascarado (PII) | Apache 2.0 | GGUF en HF |
| Qwen3-1.7B | 1,7B | no disponible | Proposito general | Apache 2.0 | HF |
| Modelos de anonimizacion PII (p. ej. detectores NER) | variable | no disponible | Deteccion/etiquetado, no generacion | variable | variable |

La comparativa directa mas relevante es con Qwen3-1.7B, del que deriva: sobre texto enmascarado, LetsVoice-Privacy-1.7B obtiene 83,5% frente al 50,4% del original en tareas estandar, y reproduce identificadores exactamente en el 97,0% frente al 77,2%. Frente a detectores de PII clasicos, la diferencia es funcional: estos solo etiquetan entidades, mientras que LetsVoice genera resumenes, borradores y tool calls sobre el texto ya enmascarado. No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no protege nada por si mismo: el enmascaramiento ocurre en el software del cliente antes de que el texto llegue al modelo. Es divulgacion selectiva, no cifrado, y no garantiza privacidad.
- Los datos de entrenamiento y prueba son sinteticos o escritos por el propio equipo; no se usaron conversaciones reales de clientes, por lo que el rendimiento en produccion puede diferir.
- La puntuacion multilingue (89,6%) esta inflada porque las pruebas siguen de cerca las plantillas de entrenamiento; se espera un rendimiento menor en habla libre en esos idiomas.
- Los conjuntos de casos escritos a mano son pequenos (24 y 27 tareas), lo que limita la fiabilidad estadistica de esas cifras.
- En tareas de calculo con numeros ocultos, el modelo devuelve el valor pero no el nombre del proveedor asociado; la aplicacion debe resolver ese ultimo paso.
- La model card corrige cifras anteriores (94,0%, 93,7%, 99,6%) que contaban como exito una peticion de calculo correcta aunque el usuario aun no tuviera la respuesta; deben usarse las cifras corregidas del 28 de noviembre de 2026.
- Riesgo de alucinacion de identificadores: aunque bajo (0,1% de identificadores inventados), existe; conviene validar la salida contra los marcadores de entrada.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta planificar despliegues con entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad del cumplimiento normativo en materia de proteccion de datos (RGPD y equivalentes), dado que el enmascaramiento es responsabilidad del cliente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B-GGUF
- Modelo base: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B
- LetsVoice: https://www.letsvoice.biz
- Alpha AI: https://www.alphaai.biz
- Imagen de portada: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B-GGUF/resolve/main/cover.png
