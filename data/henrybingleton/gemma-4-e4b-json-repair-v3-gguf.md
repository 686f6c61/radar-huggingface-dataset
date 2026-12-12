# HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF

## Resumen

Signal Refinery Gemma 4 E4B (V3) es un ajuste fino mediante LoRA del modelo google/gemma-4-e4b-it, desarrollado por HenryBingleton y publicado en formato GGUF. Su proposito es concreto y acotado: recibir JSON roto o contaminado (corchetes sin cerrar, comas ausentes, claves sin comillas, literales de Python/JavaScript como `True`, `None` o `undefined`, comentarios, lineas de log mezcladas con el payload y texto conversacional de un LLM alrededor) y devolver JSON valido y limpio.

El modelo se entrena sobre el dataset Signal Refinery V3, compuesto por 10.000 filas de payloads JSON de estilo realista (configuraciones de infraestructura, webhooks, llamadas de herramientas de agentes, manifiestos de Kubernetes, entre otros) que fueron rotos deliberadamente y emparejados con su original exacto como respuesta. La tarea es, por tanto, de reparacion determinista de estructura, no de generacion libre.

Es relevante para pipelines de agentes y tool calling, donde los LLM producen con frecuencia JSON invalido que rompe el parseo. Un modelo pequeno de clase 4B especializado en esta tarea permite insertar un paso de saneamiento barato y rapido antes de consumir la salida estructurada. La version V3 mejora sobre la V1 publicada anteriormente por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E4B); ajuste fino LoRA |
| Parametros totales | clase 4B (no se detalla cifra exacta en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q8_0 (8 bits) publicado y evaluado; otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4 en su variante E4B (clase 4B). Sobre esa base se aplica un ajuste fino LoRA orientado exclusivamente a la reparacion de JSON. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el entrenamiento se describe como supervisado sobre pares entrada rota / salida original.

El dataset Signal Refinery V3 (pista de reparacion directa) contiene 9.000 filas de entrenamiento y 800 de test reservado. Cubre 18 dominios y 12 recetas de dano, y aproximadamente el 68% de las filas no son reparables por una herramienta basada en reglas. Cada respuesta es el JSON original exacto, de modo que es correcta por construccion y pasa una comprobacion de perdida: nada en la respuesta debe inventarse. No se documentan innovaciones arquitectonicas adicionales (decodificacion especulativa, attention lineal, etc.).

## Capacidades

- Reparacion de JSON roto: corchetes y llaves sin cerrar, comas ausentes, claves sin comillas, anidamiento inconsistente.
- Normalizacion de literales: conversion de `True`, `False`, `None`, `undefined` a `true`, `false`, `null`.
- Eliminacion de ruido: comentarios, lineas de log y texto conversacional de LLM alrededor del payload.
- Extraccion de payload: aislar el objeto JSON valido a partir de texto mezclado.
- Conversion de expresiones no JSON a numeros planos (por ejemplo `0xFF` a `255` o `1000 / 60` a `16.67`), segun la model card.
- Soporte de casos de tool calling y function calling como dominio de los payloads de entrenamiento.
- Capacidad multilingue: limitada al ingles.
- No se documentan modos de razonamiento extendido, vision ni audio para este ajuste.

## Casos de uso

- Saneamiento en pipelines de agentes: insertar el modelo como paso previo al parseo de la salida de un LLM que emite tool calls, de modo que el JSON invalido se repare antes de ejecutar la herramienta. Es adecuado por su tamano reducido y su entrenamiento especifico en payloads de agentes.
- Recuperacion de configuraciones de infraestructura: reparar manifiestos de Kubernetes, ficheros de configuracion y webhooks que han llegado corruptos desde logs o sistemas de terceros, aprovechando los 18 dominios cubiertos en el dataset.
- Limpieza de datos de entrenamiento: normalizar miles de registros JSON generados por LLM que contienen errores de escape o de anidamiento antes de almacenarlos en una base de datos o dataset.
- Preprocesado de logs: extraer el payload JSON valido de lineas de log con texto mezclado, usando el prompt de sistema entrenado para aislar el objeto.
- Validacion en CI/CD: ejecutar el modelo como comprobador de que los fixtures y respuestas de API de un repositorio son JSON parseable antes de fusionar cambios.
- Capa de compatibilidad en integraciones: normalizar respuestas de APIs o servicios que devuelven JSON no estandar (literales de Python, expresiones no JSON) hacia JSON estricto consumible por clientes tipados.
- Reparacion de salidas de function calling en produccion: interceptar respuestas de un LLM principal que fallan el parseo y reintentar con este modelo especializado en lugar de repetir la llamada completa.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en LM Studio a temperatura 0 contra el modelo base sin modificar.

Conjunto de test reservado (800 filas, coincidencia exacta de claves, valores y anidamiento):

| Metrica | Gemma 4 E4B base | Este modelo |
|---|---|---|
| Coincidencia exacta global | 78,1% | 99,9% (799/800) |
| Filas dificiles (no reparables por reglas) | 47,0% | 99,6% (229/230) |
| Tipo de dano mas dificil (`v3_full_stack_torture`) | 13,4% (9/67) | 100% |

Wild Test (271 payloads rotos por un LLM de forma espontanea, sin clave de respuesta; pasa solo si es JSON valido, conserva todas las claves y valores y no anade nada):

| Metrica | Gemma 4 E4B base | Este modelo |
|---|---|---|
| Aprobado estricto (sin cambios) | 55,4% | 62,0% |
| Aprobado permisivo (admite conversiones sensatas) | 63,5% | 72,0% |
| JSON valido | 84,5% | 87,5% |

## Requisitos de hardware

- VRAM estimada: con la cuantizacion q8_0 publicada, un modelo de clase 4B ocupa en torno a 4-5 GB de pesos; se recomienda reservar 6-8 GB de VRAM para contexto y overhead. Otras cuantizaciones no estan disponibles en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). En GPU de datacenter (A100, H100) cabe con holgura y permite mayor paralelismo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: LM Studio, llama.cpp y Ollama (segun la model card); vLLM y TGI requeririan conversion del GGUF a otro formato, no documentada.
- Latencia y throughput: no se publican cifras concretas; el autor describe el modelo como pequeno y rapido, y todas las pruebas se ejecutaron en LM Studio local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reparacion JSON | Licencia | Formato |
|---|---|---|---|---|---|
| Signal Refinery Gemma 4 E4B V3 (este) | clase 4B | no disponible | 99,9% exacto en test reservado | gemma | GGUF |
| Gemma 4 E4B base (google) | clase 4B | no disponible | 78,1% exacto en test reservado | gemma | safetensors, GGUF |
| Gemma-4-E4B-json-repair-GGUF (V1, mismo autor) | clase 4B | no disponible | no disponible | gemma | GGUF |

No se dispone de datos publicados para comparar con otros modelos especializados en reparacion de JSON en la informacion proporcionada.

## Limitaciones y advertencias

- El dano real (Wild Test) es mas dificil que el sintetico: la tasa de aprobado estricto cae al 62,0% frente al 99,9% del test reservado.
- El modelo a veces envuelve la respuesta en texto adicional o en un bloque de codigo Markdown; si se parsea con codigo, hay que eliminar las vallas y todo lo que quede fuera de las llaves externas.
- Elimina texto que parece un campo "senuelo" comentado; esto es intencionado, pero puede descartar ocasionalmente un valor real situado junto a un comentario.
- Puede convertir expresiones no JSON (`0xFF`, `1000 / 60`) a numeros planos, lo que altera la representacion original.
- Al ser un modelo de clase 4B, los payloads muy largos o muy anidados son mas propensos a errores.
- Solo soporta ingles en la documentacion; el rendimiento en otros idiomas no esta evaluado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion: aunque el entrenamiento garantiza respuestas correctas por construccion en el dataset, en entradas fuera de distribucion el modelo podria inventar claves o valores; conviene validar la salida contra un esquema.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Version anterior (V1): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Muestra gratuita del dataset (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v3-sample
- Dataset completo (10.000 filas, de pago): https://powerstream.gumroad.com
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card)
