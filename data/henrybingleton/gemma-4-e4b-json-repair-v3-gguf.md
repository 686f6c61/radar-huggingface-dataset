# HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF

## Resumen

Signal Refinery Gemma 4 E4B (V3) es un ajuste fino mediante LoRA de `google/gemma-4-e4b-it` especializado en una tarea muy concreta: recibir JSON roto, ruidoso o contaminado y devolver JSON limpio y valido. El modelo lo publica HenryBingleton bajo el nombre `Gemma-4-E4B-json-repair-V3-GGUF` y se distribuye en formato GGUF, lo que permite ejecutarlo en LM Studio, llama.cpp u Ollama sin necesidad de infraestructura GPU dedicada.

El problema que aborda es habitual en pipelines de agentes y tool calling: los LLM generan payloads con corchetes sin cerrar, comas ausentes, claves sin comillas, literales de Python o JavaScript (`True`, `None`, `undefined`), comentarios o lineas de log mezcladas con el JSON. En lugar de pedir al modelo principal que "lo arregle" con un prompt generico, este modelo ha sido entrenado especificamente para esa tarea, con una tasa de acierto exacto del 99,9% sobre un conjunto de test sintetico de 800 filas.

Es relevante ahora porque el soporte fiable de function calling y salidas estructuradas es un cuello de botella en produccion: un unico JSON invalido puede romper una cadena de agentes. Un modelo pequeno y barato dedicado a la reparacion actua como capa de saneamiento entre el generador y el consumidor del payload. El modelo base es de clase 4B y el autor no publica el numero exacto de parametros; el repositorio ocupa 8,0 GB, lo que corresponde a los distintos ficheros GGUF de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-e4b-it`); ajuste fino con LoRA |
| Parametros totales | No disponible (modelo de clase 4B; el autor no publica cifra exacta) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (version evaluada por el autor); el repositorio contiene varios ficheros GGUF, no se detallan todas las variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer decoder-only de la familia Gemma 4 en su variante E4B, y se ajusta con LoRA para la tarea de reparacion de JSON. No se documentan cambios en la arquitectura base ni innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.); el autor solo describe el proceso de ajuste y los resultados.

El entrenamiento usa el dataset Signal Refinery V3, con 10.000 filas totales (9.000 de entrenamiento en la pista directa de reparacion). Cada fila contiene un payload JSON realista de 18 dominios distintos (configuraciones de infraestructura, webhooks, tool calls de agentes, manifiestos de Kubernetes, etc.) que ha sido roto deliberadamente con 12 recetas de dano, emparejado con su original exacto como respuesta. El autor indica que aproximadamente el 68% de las filas no pueden repararse con una herramienta basada en reglas, y que todas las respuestas pasan una comprobacion de perdida de informacion (nada en la respuesta debe inventarse). No se menciona RLHF ni DPO.

## Capacidades

- Reparacion de JSON roto: corchetes sin cerrar, comas ausentes, claves sin comillas, comillas mal escapadas y desajustes a mitad de documento.
- Conversion de literales no JSON a JSON valido: `True`/`False`/`None` de Python, `undefined` de JavaScript, y expresiones como `0xFF` o `1000 / 60` convertidas a numeros planos.
- Eliminacion de ruido: comentarios (`//`, `/* */`), lineas de log mezcladas con el payload y texto conversacional de un LLM alrededor del JSON ("Sure! Here's the config: ...").
- Extraccion del payload util cuando viene envuelto en texto o en bloques de codigo Markdown.
- Salida orientada a structured output: el modelo devuelve unicamente JSON parseable cuando se usa el prompt de sistema recomendado.
- Uso como capa intermedia en pipelines de function calling y tool calling, saneando los argumentos antes de ejecutar la herramienta.
- Generacion de texto conversacional basica en ingles (etiqueta `conversational`), aunque la especializacion es la reparacion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Saneamiento de argumentos en tool calling: antes de ejecutar una herramienta en un agente, el payload generado por el LLM principal pasa por este modelo para corregir comas, comillas y literales; el modelo es adecuado porque fue entrenado con 10.000 ejemplos de tool calls rotos y devuelve el JSON original sin inventar claves.
- Reparacion de configuraciones de infraestructura: payloads de Kubernetes, Terraform o ficheros de servicio que llegan corruptos desde un pipeline de generacion o desde logs; el modelo recupera el JSON exacto con una tasa del 99,9% en el conjunto de test.
- Extraccion de webhooks y eventos: cuando un webhook llega mezclado con lineas de log o texto de un LLM, el modelo elimina el ruido y devuelve solo el objeto JSON, manteniendo todas las claves y valores.
- Recuperacion de salidas de LLM en produccion: como paso previo a un `json.loads()` en una cadena de agentes, el modelo reduce los fallos de parseo; en el Wild Test con 271 payloads rotos de forma natural mejora la tasa de JSON valido del 84,5% (base) al 87,5%.
- Migracion de literales Python/JS a JSON estandar: conversion de `True`, `None`, `undefined` y expresiones aritmeticas a valores JSON validos, util en pipelines que consumen configuraciones escritas en lenguajes dinamicos.
- Limpieza de datasets y logs antes de indexarlos: normalizar registros JSON corruptos procedentes de sistemas heterogeneos antes de almacenarlos en una base de datos o un almacen de documentos.
- Modulo de validacion en CI/CD: ejecutar el modelo sobre fixtures de configuracion antes de desplegar, para detectar y reparar payloads mal formados generados por plantillas o scripts.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en LM Studio con temperatura 0 contra el modelo base sin modificar:

| Prueba | Base Gemma 4 E4B | Este modelo |
|---|---|---|
| Test set retenido (800 filas), exact match global | 78,1% | 99,9% (799/800) |
| Filas dificiles (no reparables por reglas) | 47,0% | 99,6% (229/230) |
| Tipo de dano mas dificil (`v3_full_stack_torture`) | 13,4% (9/67) | 100% |
| Wild Test, estricto (nada cambiado) | 55,4% | 62,0% |
| Wild Test, permisivo (conversiones sensatas) | 63,5% | 72,0% |
| Wild Test, JSON valido | 84,5% | 87,5% |

El Wild Test consta de 271 payloads JSON que un LLM rompio por su cuenta al generar datos, sin que el dano estuviera disenado por la fabrica del dataset. No hay clave de respuesta: una reparacion se considera valida si es JSON parseable, conserva todas las claves y valores del original y no anade nada nuevo. El autor no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo es de clase 4B y la version evaluada es GGUF Q8_0, que por tamano de pesos deberia caber en GPUs consumer de 8-12 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas. Dado el tamano de clase 4B en GGUF, es ejecutable en GPUs consumer tipo RTX 3060, 4060, 4070 o 4090; no requiere A100 ni H100.
- Cabe en GPU consumer: si, segun la clase de tamano del modelo base y el formato GGUF Q8_0, aunque no hay datos de consumo medido.
- Opciones de despliegue: LM Studio, llama.cpp y Ollama, segun indica el autor. Compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles. El autor solo indica que las pruebas se ejecutaron en LM Studio con temperatura 0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El autor menciona dos versiones del mismo modelo como referencia (la V1 y la V4 posterior), pero no incluye tablas comparativas con otros modelos de reparacion de JSON ni con el modelo base en benchmarks estandar.

| Modelo | Parametros | Contexto | Exact match (test retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-V3-GGUF (este) | Clase 4B, no disponible | No disponible | 99,9% | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | Clase 4B, no disponible | No disponible | 78,1% | No disponible en la informacion | Hugging Face |
| Gemma-4-E4B-json-repair-GGUF (V1) | Clase 4B, no disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Gemma-4-E4B-json-repair-V4-GGUF | Clase 4B, no disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El dano real es mas dificil que el sintetico: en el Wild Test el modelo solo alcanza el 62,0% de reparaciones estrictas y el 87,5% de JSON valido, muy por debajo del 99,9% del test retenido.
- A veces envuelve la respuesta en texto extra o en un bloque de codigo Markdown; si se parsea con codigo, hay que eliminar las vallas y todo lo que quede fuera de las llaves exteriores.
- Elimina texto que parece un campo "comentado" o senuelo, por diseno; esto puede ocasionalmente descartar un valor real adyacente a un comentario.
- Convierte expresiones no JSON (`0xFF`, `1000 / 60`) a numeros planos, lo que puede alterar la semantica original si el consumidor esperaba la expresion literal.
- Al ser un modelo de clase 4B, los payloads muy largos o muy anidados son mas propensos a errores.
- Idioma: solo ingles; no hay soporte documentado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones de la licencia del modelo base `google/gemma-4-e4b-it`, que no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: el autor afirma que el entrenamiento garantiza que nada en la respuesta se inventa, pero no hay evaluacion independiente que lo verifique.
- En produccion conviene validar la salida con un parser JSON y un esquema antes de consumirla; el modelo no sustituye la validacion estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Version V1: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Version V4 (mas reciente): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Muestra gratuita del dataset (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v3-sample
- Dataset completo (10.000 filas, pistas direct y reasoning): https://powerstream.gumroad.com
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa)
