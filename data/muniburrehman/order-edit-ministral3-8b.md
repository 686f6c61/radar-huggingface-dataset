# MunibUrRehman/order-edit-ministral3-8b

## Resumen

Order Edit es un adaptador LoRA de rango 16 entrenado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla MunibUrRehman en el contexto de la competición White Circle, y su propósito es interpretar instrucciones de edición sobre un borrador de pedido de comida expresadas en roman urdu, inglés o una mezcla de ambos idiomas. El adaptador devuelve una edición estructurada, una petición de aclaración o ninguna modificación, y un ejecutor determinista de recibos valida los identificadores de artículo y las cantidades antes de aplicar los cambios aceptados.

El modelo no es un modelo fundacional nuevo, sino un ajuste fino ligero (0,1 GB de repositorio) que se carga con PEFT sobre el base fijado en una revisión concreta. Resuelve un problema acotado de interacción multi-turno en dominio de restauración: convertir lenguaje natural coloquial, a menudo con mezcla de idiomas, en operaciones estructuradas verificables sobre un pedido en borrador.

Su relevancia es fundamentalmente metodológica: demuestra cómo un adaptador pequeño y un pipeline de evaluación con ejecutor determinista pueden mejorar de forma sustancial la fiabilidad de un modelo de 8B en una tarea concreta, pasando de un 47,8 % de coincidencia de recibos finales con el base a un 87,8 % con el adaptador. Es un prototipo de investigación, no un sistema listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only (Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador sobre base de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | roman urdu, inglés y mezcla de ambos (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado únicamente sobre las proyecciones de atención y MLP del modelo base Ministral-3-8B-Instruct-2512-BF16, en la revisión fb3313d27dd71163eb24636a1845883489b542f2. El entrenamiento se realizó con White Circle Halo 1.3.0 sobre una NVIDIA H100 en Modal, con 240 pasos de optimizador y semilla 111, a partir de 1.200 turnos generados por reglas: 800 ejemplos ordinarios y 400 de seguimiento. El bucle de entrenamiento duró unos tres minutos, sin contar el arranque en frío ni la descarga del modelo.

La innovación principal no está en el entrenamiento sino en el pipeline de inferencia: un ejecutor determinista de recibos comprueba identificadores de artículo y cantidades y aplica solo las decisiones aceptadas al borrador. El adaptador tiene SHA-256 39c177d9479c0663d1b34db819f9f713ebd5644b9af8c2d666567f5788654f28. No se documentan datos de RLHF ni DPO.

## Capacidades

- Interpretación de instrucciones de edición sobre un borrador de pedido de comida en roman urdu, inglés o mezcla de idiomas.
- Producción de salidas estructuradas: edición aplicable, petición de aclaración o ausencia de cambio.
- Gestión de conversaciones multi-turno con ejemplos de seguimiento.
- Reducción de ediciones prematuras en turnos de aclaración (de 68/216 con el base a 14/216 con el adaptador seleccionado).
- Integración con un ejecutor determinista que valida identificadores y cantidades.
- No se documentan capacidades de tool calling genérico, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Edición de pedidos en restauración por chat: el adaptador traduce frases como cambios de cantidad o sustituciones de artículo a operaciones estructuradas sobre el borrador, apoyándose en el ejecutor para validar cada cambio antes de aplicarlo.
- Asistentes de pedido multilingües para mercados del sur de Asia: permite a usuarios que escriben en roman urdu o mezclan inglés gestionar su pedido sin cambiar de idioma.
- Gestión de aclaraciones en conversaciones ambiguas: el adaptador pide confirmación en lugar de aplicar una edición cuando la instrucción es ambigua, lo que reduce errores en pedidos con modificaciones encadenadas.
- Prototipado de pipelines con validación determinista: sirve como referencia para diseñar flujos donde un LLM propone y un ejecutor verifica, aplicable a dominios con reglas estrictas.
- Investigación sobre adaptadores ligeros: caso de estudio reproducible (código, dataset y replay públicos) para medir el impacto de un LoRA de rango 16 en una tarea acotada.
- Evaluación de robustez multi-turno: útil para probar cómo se comporta un modelo de 8B ante instrucciones de seguimiento y correcciones sucesivas.

## Benchmarks y rendimiento

Evaluación sobre 60 conversaciones de desafío elaboradas por el proyecto, en 12 grupos de menú, congeladas antes de puntuar, usando el mismo servicio vLLM 0.32.0, prompt, ejecutor y ajustes de decodificación para todos los modelos.

| Modelo | Recibos finales coincidentes (sobre 180) | Ediciones prematuras en turnos de aclaración (sobre 216) |
|---|---|---|
| Adaptador seleccionado | 158 (87,8 %) | 14 |
| Adaptador original | 113 | no disponible |
| Base con prompting | 86 (47,8 %) | 68 |

Los resultados se obtuvieron promediando las semillas de inferencia 17, 42 y 111. No se han medido conversaciones con hablantes independientes ni resultados reales de comercios.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el requisito real lo marca el modelo base de 8B.
- VRAM estimada para el base en BF16: en torno a 16 GB de pesos, más overhead de contexto y caché KV; con cuantización de 8 bits bajaría a unos 8-9 GB y con 4 bits a unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: H100 (usada en entrenamiento), A100 o GPUs consumer de 24 GB como la RTX 4090 para el base en BF16.
- Despliegue: PEFT contra el base fijado o servicio como adaptador LoRA con vLLM 0.32.0, que es la configuración usada en la evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Order Edit (este) | LoRA sobre 8B | no disponible | Edición de pedidos multi-turno en roman urdu/inglés | apache-2.0 | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | Instrucción general | según modelo base | Hugging Face |
| Adaptadores LoRA de dominio específico | variable | heredado del base | Tareas acotadas | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: el autor recomienda confirmación humana antes de enviar un pedido.
- Evaluación sesgada: las 60 conversaciones fueron creadas por el propio proyecto y los ejemplos de entrenamiento se generaron por reglas; no se han medido hablantes independientes ni resultados reales de comercios.
- Dominio muy restringido: diseñado para edición de pedidos de comida, no para uso general.
- Idiomas limitados a roman urdu, inglés y su mezcla; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en instrucciones ambiguas, mitigado parcialmente por el ejecutor determinista y las peticiones de aclaración.
- Dependencia de una revisión concreta del modelo base; cambios en el base pueden invalidar el adaptador.
- Sin datos publicados sobre sesgos demográficos o culturales.
- Uso comercial permitido por la licencia apache-2.0, pero sin garantías de fiabilidad en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MunibUrRehman/order-edit-ministral3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (fork del autor): https://github.com/MunibUrRehmanMemon/halo/tree/work/OrderEdit
- Halo original: https://github.com/whitecircle/halo
- Demo interactiva (replay): https://huggingface.co/spaces/MunibUrRehman/order-edit
- Dataset publicado: https://huggingface.co/datasets/MunibUrRehman/order-edit-data
