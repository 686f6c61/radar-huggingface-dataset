# Decrescent398/qwen3.5-9b-system-one-v3

## Resumen

qwen3.5-9b-system-one-v3 es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por Decrescent398, especializado en extraccion estructurada de informacion. El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un unico objeto JSON compacto sin razonamiento intermedio: el modo "thinking" esta desactivado por defecto en la plantilla de chat. Resuelve el problema de convertir documentos heterogeneos (correos, facturas, extractos bancarios, transcripciones de llamadas y reuniones) en datos estructurados listos para consumo programatico.

El modelo se construyo mediante LoRA de rango 64 aplicado sobre las proyecciones de atencion, Gated-DeltaNet y MLP, y posteriormente fusionado en los pesos originales, por lo que conserva la misma arquitectura, nombres de tensores y ficheros que el modelo base. El checkpoint en disco contiene 9.653 millones de parametros, distribuidos en 8.954 millones para el modelo de lenguaje, 0.456 millones para vision y 0.243 millones para MTP (multi-token prediction). La licencia es Apache 2.0.

Su relevancia actual radica en que esta orientado a un caso de uso de produccion muy concreto: la extraccion de campos con esquema fijo y baja latencia (1,936 s de media por peticion en una RTX PRO 6000 con vLLM por defecto), un escenario donde los modelos de razonamiento generalistas resultan mas lentos y verbosos de lo necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Gated-DeltaNet y modulo MTP (multi-token prediction); incluye torre de vision |
| Parametros totales | 9.653.104.368 (9.653B): 8.954B LM, 0.456B vision, 0.243B MTP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | No disponible (los datos de entrenamiento incluyen documentos indios e internacionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y mantiene su arquitectura intacta tras la fusion del adaptador. El ajuste se realizo con LoRA de rango 64 sobre las proyecciones de atencion, las capas Gated-DeltaNet y las proyecciones MLP, y se fusiono en los pesos originales, de modo que el resultado es un checkpoint estandar compatible con el modelo base. La presencia de un modulo MTP (0.243B) y de una torre de vision (0.456B) indica que el modelo base soporta generacion multimodal y decodificacion especulativa mediante prediccion multi-token.

El entrenamiento se ejecuto con el build sobc-8 del 12 de diciembre de 2026. Los datos combinan documentos de negocio sinteticos (hilos de correo, facturas, extractos bancarios y de tarjeta, llamadas y reuniones), con cada respuesta calculada por codigo y verificada contra el texto, junto con conjuntos publicos: typed_extraction (CC-BY-SA-4.0, descartando filas no comerciales y de HotpotQA), tatqa (CC-BY-4.0), finqa (MIT), drop (CC-BY-SA-4.0), cord (CC-BY-4.0), taskmaster2 (CC-BY-4.0), sgd (CC-BY-SA-4.0), hermes_json (Apache-2.0), tres conjuntos de Kaggle (facturas OCR, multi-documento y call center), transcripciones AMI/ICSI via QMSum (CC BY 4.0) como fondos para inyectar hechos, y la mitad del conjunto de practica del reto (fold A). No se utilizaron datos del conjunto de evaluacion SOB.

## Capacidades

- Extraccion estructurada: dado un contexto, una pregunta y un JSON Schema, devuelve un unico objeto JSON compacto y termina.
- Salida compatible con `response_format` en modo `json_object` y `json_schema`.
- Procesamiento multimodal: texto, imagen (documentos escaneados, facturas) y audio (transcripciones de llamadas y reuniones), a partir de las capacidades del modelo base.
- Modo sin razonamiento por defecto: el "thinking" esta desactivado en la plantilla de chat, lo que reduce la latencia y el numero de tokens generados.
- Extraccion sobre documentos de negocio: correos, facturas, extractos bancarios y de tarjeta, actas de reuniones y transcripciones de call center.
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas: el modelo recibe la imagen o el texto de una factura y un esquema con campos como numero, fecha, emisor, base imponible e IVA, y devuelve el JSON listo para insertar en un ERP. Es adecuado por su entrenamiento especifico en facturas y su salida JSON garantizada por esquema.
- Procesamiento de extractos bancarios y de tarjeta: conversion de lineas de movimiento en registros estructurados (fecha, concepto, importe, saldo) para conciliacion contable, aprovechando el entrenamiento sobre documentos financieros sinteticos y conjuntos como finqa y tatqa.
- Analisis de transcripciones de call center: extraccion de datos del cliente, motivo de la llamada y resultado a partir de transcripciones de audio, con soporte de audio documentado en los benchmarks (61,3 de precision en el fold de practica).
- Enriquecimiento de hilos de correo: extraccion de entidades, fechas y compromisos de cadenas de correo para alimentar CRM o sistemas de seguimiento de tareas.
- Digitalizacion de formularios y documentos escaneados: uso de la torre de vision para extraer campos de documentos con plantillas variables, con la advertencia de que los disenos reales poco habituales pueden degradar la precision.
- Pipelines de ingestion de datos con esquema fijo: integracion en procesos ETL donde se requiere latencia baja (1,936 s de media por peticion) y salida determinista con temperatura 0, desplegable con `vllm serve`.
- Extraccion de actas de reuniones: obtencion de asistentes, decisiones y acciones a partir de transcripciones, apoyandose en el entrenamiento con QMSum/AMI/ICSI.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos, puntuados con el `evaluate.py` de SOB:

| Conjunto | Precision de valor | IC 95% | Texto | Imagen | Audio |
|---|---|---|---|---|---|
| practice fold B (nunca entrenado) | 73,7 | 68,3-78,9 | 90,6 | 72,8 | 61,3 |
| sintetico en distribucion | 92,1 | 91,4-92,7 | 92,9 | 89,0 | 98,3 |
| sintetico con tipos y plantillas no vistos | 93,4 | 92,7-94,0 | 94,2 | 91,4 | 97,2 |
| general: documentos reales nunca entrenados | 80,1 | 77,9-82,5 | 74,0 | 82,4 | 80,3 |

Latencia medida en una RTX PRO 6000 con `vllm serve` y ajustes por defecto: media de 1,936 s por peticion (p95 de 3,254 s, 127,3 tokens de salida); con 8 peticiones concurrentes, media de 1,971 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 9,653B parametros, en BF16 se necesitan aproximadamente 19,3 GB solo para los pesos, mas overhead de KV cache; en cuantizacion de 8 bits rondaria los 10 GB y en 4 bits unos 6 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: el autor reporta mediciones en RTX PRO 6000; por tamano, cabe en A100 40 GB, H100 y L40S en BF16. En consumer, una RTX 4090 (24 GB) es justa en BF16 y holgada con cuantizacion.
- Despliegue: `vllm serve Decrescent398/qwen3.5-9b-system-one-v3` es el metodo documentado. No se mencionan llama.cpp, Ollama ni TGI; al no haber GGUF en el repo, llama.cpp requeriria conversion propia.
- Ajustes de inferencia usados en las mediciones: temperatura 0, max_tokens 2048, prompt de sistema y plantilla de usuario de SOB. Si el servidor usa `--reasoning-parser qwen3`, hay que enviar `chat_template_kwargs: {"enable_thinking": false}`.
- Latencia y throughput: 1,936 s de media por peticion y 1,971 s con 8 concurrentes en RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente, el modelo se posiciona frente a alternativas de extraccion estructurada del mismo orden de tamano (modelos de 7-9B con salida JSON forzada) por su especializacion en documentos de negocio y su modo sin razonamiento, pero no se aportan cifras de esos modelos para contrastar.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3.5-9b-system-one-v3 | 9,653B | no disponible | Apache 2.0 | Extraccion JSON especializada |
| Qwen/Qwen3.5-9B (base) | 9,653B | no disponible | no disponible | Modelo generalista multimodal |
| Alternativas de extraccion 7-9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los campos que requieren aritmetica de varios pasos son los menos precisos, segun el propio autor.
- El entrenamiento se basa en plantillas sinteticas; documentos reales con disenos poco habituales pueden degradar la precision (80,1 de precision en documentos reales frente a 92,1 en distribucion sintetica).
- El rendimiento en audio es el mas bajo en el conjunto de practica retenido (61,3), por lo que la extraccion desde audio requiere validacion adicional.
- No se documentan sesgos conocidos, pero al entrenar con documentos indios e internacionales puede heredar sesgos de esos corpus.
- Riesgo de alucinacion en campos no presentes en el contexto; el uso de temperatura 0 y esquema JSON reduce, pero no elimina, este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero algunos conjuntos de entrenamiento tienen licencias CC-BY-SA-4.0, lo que conviene revisar si se redistribuye el modelo o se exige trazabilidad de datos.
- El modelo esta disenado para extraccion de un solo paso; no es adecuado para razonamiento multi-paso ni para tareas generativas abiertas.
- No se publican datos de contexto maximo ni de idiomas soportados, lo que limita la planificacion de despliegues multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decrescent398/qwen3.5-9b-system-one-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
