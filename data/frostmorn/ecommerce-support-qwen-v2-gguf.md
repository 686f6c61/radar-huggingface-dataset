# frostMorn/ecommerce-support-qwen-v2-gguf

## Resumen

`frostMorn/ecommerce-support-qwen-v2-gguf` es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen2.5-1.5B-Instruct` publicado por el usuario frostMorn, orientado a la clasificacion y extraccion de informacion estructurada a partir de conversaciones de atencion al cliente en comercio electronico en ruso. La tarea concreta que resuelve es la generacion de salidas JSON con campos como categoria, prioridad, sentimiento, accion recomendada, necesidad de escalado a un agente humano y entidades extraidas del mensaje del cliente.

El modelo se distribuye en formato GGUF (cuerpo del repo de 1,0 GB) con la cuantizacion Q4_K_M, lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada mediante Ollama. El ajuste emplea tres datasets en ruso: `frostMorn/ecommerce-support-synthetic-ru`, `frostMorn/ecommerce-support-wb-real-ru` y `frostMorn/ecommerce-support-extra-ru`, combinando datos sinteticos con conversaciones reales de una plataforma de comercio electronico (la nomenclatura "wb" apunta a Wildberries, aunque no se confirma en la informacion disponible).

Es relevante porque demuestra un caso de uso muy habitual en produccion: sustituir una llamada a un LLM grande por un modelo de 1,5 B parametros ajustado a una tarea de extraccion estructurada, con metricas publicadas que muestran una mejora muy marcada frente al modelo base, especialmente en el cumplimiento del esquema JSON y en la reduccion de numeros inventados (alucinaciones numericas). El autor advierte explicitamente que las metricas se midieron antes de la cuantizacion a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-1.5B-Instruct (detalle interno de atencion y capas no disponible) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ru (ruso) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo con Modelfile para Ollama) |

Datos adicionales del Hub: ID `frostMorn/ecommerce-support-qwen-v2-gguf`, autor frostMorn, 0 descargas, 0 likes, creado el 2026-12-24 y actualizado el 2026-12-24, pipeline no disponible, region us, etiqueta `conversational` y `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parametros en precision completa. Sobre esa base se realizo un ajuste fino supervisado orientado a tareas de extraccion estructurada para atencion al cliente en comercio electronico. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datos, la presencia de RLHF o DPO, ni hiperparametros del ajuste.

Los datos de entrenamiento provienen de tres conjuntos del mismo autor: un dataset sintetico en ruso (`ecommerce-support-synthetic-ru`), un dataset con conversaciones reales (`ecommerce-support-wb-real-ru`) y un dataset adicional (`ecommerce-support-extra-ru`). La evaluacion se realiza sobre tres particiones: `final_test`, `synthetic_test` y `real_test`, con metricas por campo del esquema JSON de salida. La innovacion principal no es arquitectonica sino de tarea: el modelo aprende a emitir un JSON valido y completo con campos discretos (categoria, prioridad, sentimiento, accion recomendada, escalado a humano, entidades) y a penalizar la invencion de cifras, algo critico en soporte al cliente donde los numeros de pedido o importes deben respetarse literalmente.

## Capacidades

- Generacion de texto conversacional en ruso, orientada a mensajes de clientes de comercio electronico.
- Clasificacion de la consulta en una categoria predefinida (campo `category`).
- Asignacion de prioridad de la incidencia (campo `priority`).
- Analisis de sentimiento del mensaje (campo `sentiment`).
- Recomendacion de accion a seguir por el agente o el sistema (campo `recommended_action`).
- Deteccion de si la conversacion requiere intervencion humana (campo `needs_human`).
- Extraccion de entidades: numeros de pedido, articulos, importes, fechas u otros identificadores presentes en el texto (campo `entities`).
- Emision de salida JSON valida y completa conforme al esquema esperado.
- Control de cifras inventadas: la metrica `invented_number` mide cuantas respuestas incluyen numeros no presentes en la entrada.
- Soporte de conversacion multi-turno (etiqueta `conversational`), aunque el caso de uso principal es la clasificacion de mensajes individuales.
- Compatible con endpoints del Hub (`endpoints_compatible`) y desplegable con Ollama mediante el `Modelfile` incluido.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Enrutado automatico de tickets de soporte: el modelo clasifica cada mensaje entrante por categoria y prioridad y permite dirigirlo a la cola de atencion, al departamento de devoluciones o al equipo de pagos sin intervencion manual.
- Escalado inteligente a agentes humanos: el campo `needs_human` identifica mensajes con sentimiento negativo o casos complejos y los marca para revision humana, reduciendo el tiempo de respuesta en incidencias criticas.
- Extraccion de numeros de pedido y entidades para rellenar formularios: el campo `entities` permite preasignar identificadores que el sistema de gestion de pedidos necesita sin que el cliente los introduzca de nuevo.
- Analisis de sentimiento a escala sobre el buzon de incidencias: con un modelo de 1,5 B en GGUF y cuantizacion Q4_K_M caben en CPU y permiten procesar miles de mensajes diarios para detectar picos de insatisfaccion.
- Asistente de primera linea para agentes: como sugeridor de `recommended_action`, el modelo propone la siguiente accion (reembolso, consulta de estado, escalado) que el agente revisa y confirma.
- Deteccion de respuestas con cifras sospechosas en pipelines de calidad: la metrica `invented_number` documentada (0,0-0,026 en el ajustado frente a 0,048-0,112 con few-shot) permite usar el modelo como filtro para marcar respuestas que podrian contener importes o plazos no verificados.
- Prototipado sin GPU: el despliegue con Ollama a partir del `Modelfile` del repositorio permite disponer de un servicio local de clasificacion en portatiles para demos o entornos de desarrollo.

## Benchmarks y rendimiento

El autor publica metricas por campo del esquema en tres conjuntos de prueba. Las metricas se midieron antes de la cuantizacion a GGUF. No se reportan benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

### final_test

| Metrica | Base | Base few-shot | Fine-tuned |
|---|---|---|---|
| valid_json | 0,0 | 0,98 | 1,0 |
| category_ok | 0,0 | 0,429 | 0,857 |
| priority_ok | 0,0 | 0,561 | 0,867 |
| sentiment_ok | 0,0 | 0,633 | 0,939 |
| recommended_action_ok | 0,0 | 0,184 | 0,816 |
| needs_human_ok | 0,0 | 0,51 | 0,888 |
| entities_ok | 0,888 | 0,235 | 0,959 |
| invented_number | 0,0 | 0,112 | 0,01 |

### synthetic_test

| Metrica | Base | Base few-shot | Fine-tuned |
|---|---|---|---|
| valid_json | 0,013 | 0,987 | 1,0 |
| category_ok | 0,0 | 0,546 | 0,934 |
| priority_ok | 0,007 | 0,559 | 0,908 |
| sentiment_ok | 0,013 | 0,559 | 0,954 |
| recommended_action_ok | 0,007 | 0,197 | 0,822 |
| needs_human_ok | 0,007 | 0,447 | 0,961 |
| entities_ok | 0,836 | 0,388 | 1,0 |
| invented_number | 0,0 | 0,092 | 0,026 |

### real_test

| Metrica | Base | Base few-shot | Fine-tuned |
|---|---|---|---|
| valid_json | 0,0 | 1,0 | 1,0 |
| category_ok | 0,0 | 0,46 | 0,794 |
| priority_ok | 0,0 | 0,603 | 0,762 |
| sentiment_ok | 0,0 | 0,667 | 0,984 |
| recommended_action_ok | 0,0 | 0,317 | 0,841 |
| needs_human_ok | 0,0 | 0,46 | 0,952 |
| entities_ok | 1,0 | 0,111 | 1,0 |
| invented_number | 0,0 | 0,048 | 0,0 |

Nota: el valor 0,0 de `invented_number` en base podria indicar que el modelo base no emite JSON valido y por tanto no se evaluan cifras, segun la convencion del autor; no se explicita la definicion exacta de esta metrica en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,0-1,1 GB de pesos, mas overhead de contexto; en la practica el fichero GGUF ocupa alrededor de 1,0 GB y el proceso completo cabe holgadamente en 2-3 GB de RAM o VRAM.
- GPU recomendadas: no se requiere GPU dedicada. Con GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 puede ejecutarlo pero el cuello de botella no es el computo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo GTX 1660, RTX 2060 o superiores). Tambien funciona en CPU.
- Opciones de despliegue: Ollama con el `Modelfile` incluido (`ollama create ecommerce-support -f Modelfile` y `ollama run ecommerce-support`); llama.cpp por tratarse de GGUF; endpoints compatibles del Hub. No se documenta soporte especifico para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible. Con 1,54 B parametros en Q4_K_M sobre CPU moderna se puede esperar generacion de decenas de tokens por segundo, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados por el mismo autor ni metricas cruzadas frente a otros ajustes. La comparativa se limita al modelo base del que deriva.

| Modelo | Parametros | Contexto | Valid JSON (real_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frostMorn/ecommerce-support-qwen-v2-gguf | 1,54 B | no disponible | 1,0 | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | no disponible | 0,0 (sin few-shot) | Apache-2.0 | Hugging Face |
| Alternativas de 1-2 B en ruso para soporte | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas publicadas se midieron antes de la cuantizacion a GGUF; el rendimiento real con Q4_K_M puede diferir y no se publica evaluacion post-cuantizacion.
- El modelo esta entrenado y evaluado exclusivamente en ruso; no hay evidencia de calidad en castellano ni en otros idiomas, por lo que no debe usarse fuera de ese ambito sin evaluacion adicional.
- La extraccion de entidades en `final_test` cae con few-shot (0,235) frente al base sin few-shot (0,888), lo que indica sensibilidad al formato de prompt; conviene fijar plantillas de entrada estables.
- La deteccion de accion recomendada es el campo con precision mas baja (0,816-0,841 en las particiones final y real), frente al 0,794-0,934 en categoria; en produccion conviene combinarla con reglas deterministas.
- Riesgo de alucinacion: el modelo aun inventa numeros en una proporcion pequeña pero no nula (0,01 en `final_test`, 0,026 en `synthetic_test`), lo que puede ser critico si se usan esos importes o identificadores para acciones automaticas.
- Licencia Apache-2.0: permite uso comercial, pero procede conservar avisos de atribucion y licencia; no se indica restriccion adicional en la model card.
- El ajuste usa conversaciones reales de una plataforma de comercio electronico; no se detallan los criterios de anonimizacion ni la composicion de los datos, por lo que pueden persistir sesgos del dominio concreto.
- Tamaño pequeño (1,54 B): no esta pensado para razonamiento complejo ni para tareas generativas abiertas fuera del esquema de clasificacion y extraccion.
- Repositorio con 0 descargas y publicado el 2026-12-24; no hay evidencia de mantenimiento ni de soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frostMorn/ecommerce-support-qwen-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset sintetico: https://huggingface.co/datasets/frostMorn/ecommerce-support-synthetic-ru
- Dataset con datos reales: https://huggingface.co/datasets/frostMorn/ecommerce-support-wb-real-ru
- Dataset adicional: https://huggingface.co/datasets/frostMorn/ecommerce-support-extra-ru
