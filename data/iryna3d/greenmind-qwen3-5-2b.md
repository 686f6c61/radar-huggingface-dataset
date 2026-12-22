# Iryna3d/greenmind-qwen3.5-2b

## Resumen

GreenMind Qwen3.5-2B es un ajuste fino (LoRA fusionado) de Qwen/Qwen3.5-2B desarrollado por el usuario Iryna3d para la extension de navegador GreenMind. Su proposito es muy concreto: corregir errores tipograficos en peticiones dirigidas a una IA y redactar preguntas breves de aclaracion sobre esas peticiones, en ucraniano e ingles. No es un modelo de proposito general ni un chatbot.

El modelo se distribuye en formato WebLLM (q4f16_1), pensado para ejecutarse en el navegador del usuario sin servidor, lo que explica el tamano del repositorio (1,1 GB) y la eleccion de un modelo base de 2.000 millones de parametros. La relevancia actual reside en su enfoque de despliegue local en cliente: inferencia privada, sin coste de API y con latencia baja para una tarea acotada de edicion de texto.

La ficha se basa en la informacion disponible en Hugging Face; muchos datos de arquitectura y entrenamiento del modelo base no estan detallados en la model card y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (WebLLM); no se documentan otras |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | WebLLM (q4f16_1); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros, y se ha ajustado mediante LoRA fusionado. La model card no detalla la arquitectura interna del modelo base (atencion, capas, contexto) ni el proceso de preentrenamiento de Qwen3.5-2B.

El ajuste fino se realizo con 3.981 ejemplos: 2.890 pares de peticion con errores tipograficos y peticion corregida, y 1.091 ejemplos de preguntas (385 de ellos con errores en la peticion). Las peticiones proceden en parte de WildChat-1M (Allen Institute for AI, licencia ODC-BY) y en parte de plantillas. Los errores tipograficos fueron generados por programa. Las etiquetas de las preguntas las escribio Qwen3.5-4B junto con las reglas propias de la extension; no hubo anotacion ni revision humana. No se menciona uso de RLHF ni DPO.

## Capacidades

- Correccion de errores tipograficos en peticiones a una IA, en ucraniano e ingles.
- Redaccion de preguntas breves de aclaracion sobre la peticion del usuario.
- Procesamiento de peticiones con errores tipograficos en el contexto de la pregunta (385 de los 1.091 ejemplos de pregunta).
- Ejecucion en navegador mediante WebLLM.
- No es un modelo de chat general: no se documentan capacidades de razonamiento abierto, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Extension de navegador GreenMind: el modelo se integra via WebLLM para corregir en local las peticiones que el usuario escribe antes de enviarlas a una IA, sin enviar el texto a un servidor.
- Correccion de peticiones en ucraniano: con un diccionario de guarda en la extension, corrige errores tipograficos en peticiones en ucraniano (66% de peticiones corregidas completamente en la prueba automatica de 145 casos).
- Correccion de peticiones en ingles: mismo flujo para usuarios en ingles (79% de peticiones corregidas completamente en la prueba automatica de 73 casos).
- Generacion de preguntas de aclaracion: cuando la peticion es ambigua, el modelo redacta una pregunta breve para que el usuario precise su solicitud (98% de campos de pregunta validos en ucraniano y 96% en ingles en la prueba automatica).
- Despliegue privado en cliente: al ejecutarse en el navegador con cuantizacion q4f16_1, evita el envio de texto del usuario a servicios externos, adecuado para aplicaciones con requisitos de privacidad.
- Prototipado de asistentes de escritura acotados: puede servir como base para tareas de edicion de texto en dos idiomas con un modelo de 2B ejecutable en portatiles.

## Benchmarks y rendimiento

La model card publica una comprobacion con reglas automaticas (no juicio humano) sobre conjuntos reservados:

| Prueba | Ucraniano | Ingles |
|---|---|---|
| Peticiones con errores corregidas con todas las palabras correctas (errores generados por programa) | 66% (96/145) | 79% (58/73) |
| Peticiones con errores empeoradas | 0/145 | 0/73 |
| Peticiones correctas sin cambios | 13/13 | 5/5 |
| Peticiones correctas sin mayusculas ni comas, con una palabra cambiada | 0/174 | 1/86 |
| Campos de pregunta que pasan | 98% (193/197) | 96% (75/78) |

Ademas, en 24 peticiones cortas escritas a mano por el asistente de IA del desarrollador: todas las palabras correctas en 7 de 15 casos en ucraniano y 5 de 7 en ingles con errores tipograficos; ninguno empeorado. Estas cifras se obtuvieron con la guarda de la extension, que solo acepta palabras de la respuesta en las que confia y nunca modifica una palabra ucraniana que el diccionario ya acepta.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,1 GB en cuantizacion q4f16_1, por lo que la inferencia requiere del orden de 1-2 GB de memoria.
- GPU recomendadas: no se especifican; el despliegue objetivo es WebLLM en el navegador, que requiere un navegador con soporte de WebGPU.
- GPU de consumo: no hay datos especificos; por tamano (2B, q4f16_1) es compatible con GPU de consumo con WebGPU, pero no se documenta una lista.
- Opciones de despliegue: WebLLM (libreria declarada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-2B (2B, Apache 2.0, multilingue), pero no hay cifras publicadas que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de chat general: su uso fuera de la correccion de peticiones y la generacion de preguntas de aclaracion no esta validado.
- Las palabras muy mal escritas a menudo se dejan tal cual o se corrigen a una palabra equivocada.
- Las opciones de respuesta en ucraniano contienen a menudo errores gramaticales o formulaciones extranas; hay que revisar el resultado antes de usarlo.
- Las etiquetas de entrenamiento no fueron anotadas ni revisadas por personas (las genero Qwen3.5-4B y las reglas de la extension), lo que puede introducir sesgos y errores sistematicos.
- Los errores tipograficos de entrenamiento fueron generados por programa, por lo que pueden no reflejar la distribucion real de errores humanos.
- Solo soporta ucraniano e ingles.
- Licencia Apache 2.0: permite uso comercial, pero los archivos estan modificados respecto al original (ver LICENSE y NOTICE del repositorio).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Iryna3d/greenmind-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- WildChat-1M (Allen Institute for AI, ODC-BY): no se proporciona URL en la informacion disponible.
