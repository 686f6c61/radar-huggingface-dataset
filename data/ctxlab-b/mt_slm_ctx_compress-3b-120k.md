# ctxlab-b/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario ctxlab-b para el arena "ctx_compress-3b-120k" de la plataforma Microtensor. Su tarea especializada es la compactacion de sesiones de agente (agent session compaction): resumir y comprimir el historial de una sesion de agente para que quepa en la ventana de contexto de un modelo posterior sin perder informacion operativa relevante. El modelo tiene 3.191.396.096 parametros en formato safetensors y un tamano de repositorio de 6,4 GB.

La arquitectura subyacente es granitemoehybrid, la familia hibrida de IBM Granite 4.0, que combina capas de atencion con capas de estado recurrente (SSM-like) para reducir el coste computacional en contextos largos. El ajuste se realizo con LoRA de rango 64 fusionado en bf16 sobre el checkpoint d5f01a3ea75f del modelo base, que se distribuye bajo licencia Apache 2.0. El modelo resultante se publica bajo una licencia propia denominada "microtensor-submission", vinculada a los terminos de Microtensor.

El interes de esta ficha es doble: por un lado, documenta un caso concreto de especializacion de un modelo hibrido de 3B para una tarea de infraestructura de agentes; por otro, ilustra el ecosistema de arenas de evaluacion que empieza a aparecer alrededor de los modelos open source. La informacion publica disponible es muy limitada (11 descargas, sin pipeline declarado, sin idiomas especificados y sin benchmarks), por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida de atencion y estado recurrente, familia IBM Granite 4.0) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador del arena sugiere 120k, sin confirmacion en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en microtensor.cloud/terms); modelo base Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (checkpoint d5f01a3ea75f) |
| Metodo de ajuste | SFT con LoRA rango 64 fusionado, precision bf16 |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura granitemoehybrid del base ibm-granite/granite-4.0-h-micro. La familia Granite 4.0 H introduce un diseno hibrido que intercala bloques de atencion con bloques de estado recurrente, lo que reduce el coste de atencion en secuencias largas y mejora el rendimiento por token en contextos extensos. Sobre esa base, el autor aplico un ajuste fino supervisado (SFT) con LoRA de rango 64, fusionando despues los adaptadores en los pesos en bf16. La receta completa se referencia en el fichero `training/recipe.json` del repositorio, aunque su contenido no se detalla en la informacion disponible.

Los datos de entrenamiento provienen del split de entrenamiento del conjunto publico `microtensor-io/ctx-compress-3b-120k`, asociado al arena homonimo. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido. La innovacion principal del modelo es, por tanto, la especializacion de la tarea: convertir un modelo generalista de 3B en un compresor de sesiones de agente para el arena de Microtensor.

## Capacidades

- Compactacion de sesiones de agente: resume y condensa historiales multi-turno para reducir el numero de tokens conservando decisiones, herramientas invocadas y estado relevante.
- Generacion de texto y resumen abstractivo sobre contextos largos, apoyandose en la arquitectura hibrida del base.
- Razonamiento multi-paso orientado a la tarea de compresion: seleccionar que informacion del historial es critica y cual es descartable.
- Capacidades heredadas del base Granite 4.0 H Micro (generacion, codigo y matematicas basicas), aunque no se documenta su preservacion tras el ajuste.
- Soporte de tool calling: no confirmado en la model card para este ajuste.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Modo thinking o vision: no disponible.

## Casos de uso

- Compactacion de memoria de agentes en produccion: el modelo recibe el historial completo de una sesion de agente y devuelve un resumen estructurado que se inyecta como contexto en el siguiente turno, reduciendo coste de tokens y latencia en pipelines de agentes de larga duracion.
- Orquestacion de agentes con ventanas limitadas: en sistemas donde el modelo planificador tiene un contexto acotado, este modelo actua como capa intermedia que comprime el estado antes de pasarlo al planificador.
- Evaluacion en el arena ctx_compress-3b-120k: sirve como referencia para comparar estrategias de compresion de sesiones dentro del ecosistema Microtensor.
- Investigacion sobre compresion de contexto: util como punto de partida para estudiar como el ajuste supervisado sobre un modelo hibrido de 3B afecta a la fidelidad de los resumenes de sesion.
- Reduccion de costes en atencion al cliente automatizada: comprimir conversaciones multi-turno antes de enviarlas a un modelo mayor, manteniendo los datos del cliente y las acciones realizadas.
- Base para ajustes derivados: al estar construido sobre Granite 4.0 H Micro con LoRA fusionado, puede servir de inicializacion para experimentos de compresion en otros dominios (soporte tecnico, agentes de codigo, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas del arena ctx_compress-3b-120k, ni resultados de MMLU, HumanEval, GSM8K u otras evaluaciones estandar, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para secuencias cortas y bastante mas para contextos largos.
- Cuantizacion a 8 bits: en torno a 3,5-4 GB de pesos; a 4 bits, en torno a 2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion, en GPUs de 8 GB como la RTX 3070.
- GPU de datacenter: A100, H100 y L40S son adecuadas; para el contexto nominal de 120k del arena se recomienda al menos 40-80 GB de VRAM o atencion con paginacion.
- Despliegue: compatible con vLLM y TGI si la arquitectura granitemoehybrid esta soportada por la version correspondiente; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible (arena sugiere 120k) | microtensor-submission | Hugging Face, 11 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparacion con Qwen2.5-3B y Llama-3.2-3B es solo orientativa por tamano: ninguno de los dos esta especializado en compresion de sesiones de agente, y no se dispone de benchmarks comparativos para este ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de que el ajuste mejore al modelo base en la tarea de compresion.
- Licencia restrictiva: "microtensor-submission" remite a los terminos de Microtensor, que pueden imponer condiciones adicionales al uso comercial distintas de la licencia Apache 2.0 del base.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del base o si esta sesgado hacia el idioma del dataset de entrenamiento.
- Riesgo de alucinacion en resumenes: al comprimir sesiones, el modelo puede omitir acciones criticas o inventar detalles del historial, lo que es especialmente peligroso en agentes que ejecutan acciones reales.
- Contexto no verificado: el sufijo "120k" del arena no confirma que el modelo soporte realmente 120.000 tokens en inferencia.
- Sin variantes cuantizadas oficiales: el despliegue en hardware limitado requiere cuantizar por cuenta propia y validar la calidad resultante.
- Repositorio con muy poca traccion (11 descargas, 0 likes) y creado en 2026-11-30: no hay senales de mantenimiento ni de comunidad.
- Sin pipeline declarado: no se especifica la tarea en los metadatos de Hugging Face, lo que complica el uso directo con `transformers` sin configuracion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctxlab-b/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
- Dataset del arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
