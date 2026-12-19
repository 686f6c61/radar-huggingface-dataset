# anushkanayak1512/adaption_train

## Resumen

`anushkanayak1512/adaption_train` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-2B` que convierte quejas informales de clientes en *hinglish* (mezcla de hindi e ingles) en tickets de soporte estructurados en JSON. Lo desarrolla el usuario `anushkanayak1512` como parte de la Adaptive Intelligence Challenge, utilizando la plataforma AutoScientist de Adaption para el ajuste por instrucciones.

El adaptador resuelve un problema concreto de extraccion de informacion: transformar texto libre, ruidoso y multilingue en campos tipados (`category`, `issue`, `priority`, `product`, `order_id`, `amount_inr`, `requested_action`, `summary_en`). Su relevancia radica en que demuestra como un modelo de 2B de parametros puede especializarse en una tarea de extraccion estructurada con un adaptador LoRA de bajo rango (rank 16), manteniendo los pesos del modelo base intactos.

El adaptador ocupa aproximadamente 0,1 GB en el repositorio (solo los pesos del adaptador, no el modelo base completo) y esta licenciado bajo Apache 2.0. El entrenamiento se realizo sobre un conjunto de datos sintetico de 3.000 ejemplos de entrenamiento y 200 de test, con 2.598 filas efectivamente utilizadas en el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 2B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) e ingles (en); el dominio de uso es hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA (Low-Rank Adaptation) con rango 16, alpha 32 y dropout 0,05, aplicado sobre el modelo base `Qwen/Qwen3.5-2B`. El ajuste se realizo en la plataforma Adaption AutoScientist mediante instruccion tuning sobre las filas originales del dataset, sin filas adicionales generadas. La receta final incluye 3 epocas, tasa de aprendizaje de 1,5e-4, schedule coseno, 5% de warmup y weight decay de 0,01.

El conjunto de datos de entrenamiento (`anushkanayak1512/hinglish-support-tickets`) contiene 3.000 ejemplos de entrenamiento y 200 de test, todos sinteticos, generados a partir de plantillas con semilla 42 mediante el script `build_dataset.py`. Cubre 10 tipos de incidencia en 7 categorias, con variacion ortografica, nombres de producto en hindi e ingles y campos faltantes. Las formulaciones de queja del conjunto de test no aparecen en el de entrenamiento, aunque comparten productos, reglas ortograficas y formatos de identificador de pedido. El generador y la documentacion se escribieron con ayuda de un asistente de IA (Claude).

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en *hinglish* en un objeto JSON con campos tipados.
- Clasificacion de incidencias en 10 tipos y 7 categorias (pagos, envios, producto, etc.).
- Deteccion de entidades: identificador de pedido (`order_id`), importe en rupias (`amount_inr`), producto (`product`).
- Asignacion de prioridad segun reglas fijas.
- Generacion de un resumen en ingles (`summary_en`) a partir de la queja original.
- Manejo de variacion ortografica y mezcla de idiomas hindi-ingles.
- Procesamiento de un unico mensaje por consulta (una queja por peticion).
- No dispone de tool calling, modo thinking, vision ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Clasificacion automatica de tickets de soporte: el adaptador recibe el mensaje del cliente en hinglish y devuelve un JSON con categoria, tipo de incidencia y prioridad, listo para enrutar en un sistema de ticketing sin revision manual previa.
- Extraccion de importes y pedidos para conciliacion: en reclamaciones de pagos, el modelo identifica `order_id` y `amount_inr` para cruzar con el sistema de facturacion y detectar dobles cargos.
- Triage de prioridad en colas de atencion: la asignacion de `priority` permite ordenar la cola de soporte y escalar incidencias urgentes (por ejemplo, pagos duplicados) antes que consultas informativas.
- Generacion de resumen en ingles para agentes: el campo `summary_en` permite que agentes que no leen hindi comprendan la queja y respondan en ingles sin traduccion manual.
- Deteccion de solicitudes de reembolso: el campo `requested_action` identifica peticiones de devolucion o reembolso, util para disparar flujos automatizados de atencion al cliente.
- Prototipado de pipelines de extraccion en comercio electronico: como el adaptador es ligero (0,1 GB) y se fusiona sobre un modelo de 2B, permite desplegar un extractor especializado en entornos con recursos limitados para validar flujos antes de escalar a modelos mayores.
- Etiquetado asistido de datos: el adaptador puede preetiquetar quejas reales para revision humana y acelerar la construccion de un conjunto de datos etiquetado en produccion.

## Benchmarks y rendimiento

| Comparativa (segun Adaption) | Adaptado | Base |
|---|---|---|
| Este dataset | 84 | 16 |

- En el conjunto de test corporativo mas amplio de Adaption, el adaptador reporta una tasa de victoria del 38% frente al modelo base. Al ser inferior al 50%, el adaptador esta especializado: para tareas generales de negocio debe usarse el modelo base.
- La precision sobre el conjunto de test propio de 200 ejemplos (`test.csv`) no se ha medido todavia.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al fusionar el adaptador sobre un modelo base de 2B parametros, la inferencia requiere el modelo base completo (aproximadamente 4-5 GB en fp16, menos con cuantizacion).
- GPU recomendadas: no especificadas. Un modelo de 2B puede ejecutarse en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en A100 o H100 para despliegue en produccion.
- Cabe en GPU consumer: si, siempre que se disponga de suficiente VRAM para el modelo base de 2B (el adaptador en si ocupa unos 0,1 GB).
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` + `accelerate` con `merge_and_unload()`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de arquitectura transformer estandar podrian ser compatibles tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparativa documentada es frente al modelo base `Qwen/Qwen3.5-2B` (84 frente a 16 en el dataset propio, y 38% de tasa de victoria en el test corporativo de Adaption). No se dispone de comparaciones con otros adaptadores de extraccion de informacion ni con modelos de tamano similar.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y mas simples que quejas reales; se espera menor precision sobre mensajes reales de clientes.
- Cubre una unica queja por mensaje, 10 tipos de producto y solo incidencias de comercio electronico.
- La prioridad sigue reglas fijas; los tickets deben revisarse antes de actuar sobre pagos o reembolsos.
- La precision sobre el conjunto de test propio de 200 ejemplos no se ha medido.
- La tasa de victoria del 38% en el test corporativo de Adaption indica especializacion estrecha: no es adecuado para tareas generales de negocio.
- El codigo de uso de la model card esta adaptado del export de Adaption y no ha sido probado por los autores.
- El prompt debe seguir exactamente el formato de la columna `instruction` del dataset; desviarse de ese formato puede degradar el rendimiento.
- El adaptador no ha sido validado en produccion ni con datos reales de clientes.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de conversaciones multi-turno o mensajes muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anushkanayak1512/adaption_train
- Dataset de entrenamiento: https://huggingface.co/datasets/anushkanayak1512/hinglish-support-tickets
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption AutoScientist: no disponible (no se proporciona URL en la informacion)
