# 1lock/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado publicado por el usuario 1lock en Hugging Face, derivado de ibm-granite/granite-4.0-h-micro (Apache 2.0). Su proposito concreto es la compactacion de sesiones de agente (agent session compaction) dentro de la arena ctx_compress-3b-120k de la plataforma Microtensor, un entorno de evaluacion orientado a comprimir el historial de conversaciones de agentes manteniendo la informacion esencial.

El modelo se obtuvo mediante poda estructurada (structured pruning) de un granite-4.0-h-micro afinado previamente y, a continuacion, un ajuste supervisado completo (full supervised fine tuning) en bf16. El resultado es un checkpoint de 1.977.952.512 parametros reales (cerca de 2.000 millones) empaquetado en safetensors, con un repositorio de 10,3 GB, lo que sugiere pesos en bf16 junto con posibles artefactos de entrenamiento.

Es relevante ahora porque aborda un problema operativo muy concreto en sistemas de agentes: la ventana de contexto se llena con historiales largos y el coste de atencion crece de forma cuadratica. Un modelo pequeno y especializado que resuma o comprima sesiones permite reducir tokens sin perder estado util, y puede desplegarse en hardware modesto. La licencia es no estandar (microtensor-submission) y condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida MoE segun la familia base Granite 4.0; detalles exactos de la poda no disponibles) |
| Parametros totales | 1.977.952.512 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la arena se denomina 120k, pero no se confirma que sea la ventana del modelo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | microtensor-submission (license: other; enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en la revision d5f01a3ea75f (Apache 2.0), un modelo de la familia Granite 4.0 con arquitectura hibrida etiquetada como granitemoehybrid. Sobre ese checkpoint ya afinado se aplico una poda estructurada, que elimina componentes completos (cabezas, neuronas o expertos) en lugar de pesos aislados, y despues un ajuste supervisado completo en bf16. La receta exacta esta documentada por el autor en training/recipe.json dentro del repositorio.

Los datos de entrenamiento corresponden al split de entrenamiento del conjunto publico de la arena, microtensor-io/ctx-compress-3b-120k. No se especifican el numero de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card solo menciona SFT. Tampoco se detalla que innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) incorpora mas alla de las heredadas del modelo base.

## Capacidades

- Compactacion de sesiones de agente: resume y comprime historiales multi-turno para reducir el consumo de contexto.
- Generacion de texto y reescritura condicionada: produce resumenes estructurados a partir de trazas de conversacion.
- Razonamiento sobre estado de tarea: al estar afinado en datos de compaction, esta orientado a preservar decisiones, acciones y resultados relevantes.
- Capacidades heredadas del modelo base Granite 4.0-h-micro: no verificadas de forma independiente en este checkpoint.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes multi-paso: orientado al mantenimiento de estado entre pasos, no como planificador autonomo confirmado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Compactacion de historiales en agentes de codigo: integrar el modelo como paso previo a cada llamada al LLM principal para resumir la traza de herramientas y diffs acumulados, reduciendo el numero de tokens enviados y el coste por sesion.
- Gestion de memoria en asistentes de atencion al cliente: comprimir conversaciones largas en un estado resumido que se reinyecta en el prompt, permitiendo sesiones de decenas de turnos sin desbordar la ventana.
- Pipelines de agentes con contexto acotado: usar el modelo para destilar el estado relevante antes de pasar el control a un modelo mayor, actuando como capa de preprocesado barata.
- Resumen de trazas de ejecucion en observabilidad: condensar logs de agentes y llamadas a APIs en un informe breve para revision humana o almacenamiento a largo plazo.
- Entornos con GPU de gama media: al rondar los 2.000 millones de parametros, puede ejecutarse en una unica GPU consumer para tareas de compaction de alto volumen.
- Experimentacion en la arena Microtensor: servir como referencia o baseline para comparar estrategias de compaction dentro de ctx_compress-3b-120k.
- Prototipado de memoria a largo plazo en asistentes personales: mantener un resumen incremental del historial de usuario sin almacenar la conversacion completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4 GB solo para pesos (1.977.952.512 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 con contexto moderado; A100, H100 o L40S para despliegues de alto throughput.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en tarjetas de 8 GB puede requerir cuantizacion o contextos cortos.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo publica safetensors, por lo que la conversion seria manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 1.977.952.512 | no disponible | Compactacion de sesiones de agente (poda + SFT) | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Modelo base generalista hibrido MoE | Apache 2.0 | Hugging Face |
| Modelos dedicados a resumen de contexto de ~2-3B | no disponible | no disponible | Compresion de contexto generica | variable | no disponible |

La comparacion cuantitativa con alternativas no es posible con la informacion proporcionada; el unico contraste fiable es con su modelo base, del que hereda arquitectura y del que se diferencia por la poda y el ajuste especifico en datos de compaction.

## Limitaciones y advertencias

- Licencia no estandar: microtensor-submission remite a los terminos de Microtensor; es imprescindible revisarlos antes de cualquier uso comercial.
- Especializacion estrecha: el ajuste se limita a datos de compaction de la arena ctx_compress-3b-120k, por lo que su rendimiento fuera de esa tarea no esta garantizado.
- Riesgo de alucinacion y perdida de informacion: al comprimir historiales puede omitir detalles criticos o inventar estados no presentes en la sesion original.
- Idiomas soportados no declarados: no hay confirmacion de cobertura multilingue.
- Ventana de contexto no documentada: el sufijo 120k de la arena no debe interpretarse como longitud de contexto verificada del modelo.
- Sin benchmarks publicados: no existen metricas independientes de calidad, latencia o robustez.
- Poca adopcion: 63 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.
- Sin pesos cuantizados oficiales: el despliegue en hardware limitado exige conversion manual y validacion propia.
- Trazabilidad limitada: la model card remite a training/recipe.json, pero no se detallan hiperparametros, volumen de datos ni proceso de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1lock/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia: https://www.microtensor.cloud/terms
