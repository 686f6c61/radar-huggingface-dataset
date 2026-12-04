# huggingface12341/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado en una unica tarea: la compactacion de sesiones de agentes de programacion (agent session compaction). Desarrollado por el usuario huggingface12341 para el entorno competitivo Microtensor, toma como base el modelo hibrido ibm-granite/granite-4.0-h-micro de IBM y lo ajusta mediante LoRA para leer una sesion de agente de hasta 122.880 tokens y producir un resumen estructurado con nueve epigrafes predefinidos.

El modelo no pretende ser un asistente generalista, sino una pieza de infraestructura dentro de un pipeline de agentes: cuando el historial de una sesion de codificacion supera la ventana de contexto del modelo principal, este modelo lo condensa en un resumen compacto que preserva la informacion operativa. Con 3.191.396.096 parametros y un repositorio de 12,8 GB en formato safetensors, se distribuye bajo una licencia propia (microtensor-submission) que remite a los terminos de Microtensor.

Su relevancia es acotada pero concreta: cubre el nicho de la gestion de memoria en agentes de codigo de larga duracion, un problema recurrente en despliegues de agentes autonomos con sesiones multi-turno extensas. La ausencia de datos publicos de benchmarks y de idiomas soportados limita su evaluacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + Mamba (granitemoehybrid), segun tags del repositorio |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (entrada de la tarea de compactacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f, Apache 2.0), un modelo hibrido que combina capas de atencion con capas Mamba. Sobre esa base se aplica un ajuste LoRA con rango 64 y alpha 128 que cubre las proyecciones de atencion q/k/v/o, la proyeccion de entrada de Mamba (in_proj) y la MLP compartida. Los adaptadores se fusionan en float32 y el resultado se guarda en bf16.

El entrenamiento utiliza el split de entrenamiento del dataset microtensor-io/ctx-compress-3b-120k, con objetivos construidos a partir de etiquetas (label-built targets) y sin modelo profesor (no distillation). La tarea es de lectura de una sesion de agente de codificacion de hasta 122.880 tokens y generacion de un resumen de compactacion con nueve epigrafes. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Compactacion de sesiones de agentes de programacion: lee un historial de hasta 122.880 tokens y emite un resumen con nueve epigrafes predefinidos.
- Generacion de texto condicionada a una estructura de salida fija (resumen por secciones).
- Carga mediante AutoModelForCausalLM en la raiz del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso como modelo autonomo: no disponible; su rol es auxiliar dentro de un agente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Compactacion de memoria en agentes de codigo: cuando el historial de una sesion supera la ventana del modelo principal, este modelo lo resume en los nueve epigrafes para inyectarlo como contexto comprimido en la siguiente iteracion.
- Reduccion de coste por token en pipelines de agentes: al sustituir historiales largos por resumenes estructurados, se reduce el numero de tokens enviados al modelo principal en cada turno.
- Continuidad de sesiones de larga duracion: permite retomar una sesion de programacion tras una interrupcion conservando decisiones, cambios y estado del codigo en un resumen compacto.
- Integracion en orquestadores de agentes: el modelo puede exponerse como servicio interno que recibe el log de la sesion y devuelve el resumen listo para persistir en una base de datos de memoria.
- Archivado y trazabilidad de sesiones: los resumenes de nueve epigrafes sirven como registro estructurado de lo ocurrido en cada sesion para auditoria o revision posterior.
- Preprocesado para busqueda sobre historiales: los resumenes generados pueden indexarse para recuperar sesiones pasadas por tema, fichero afectado o decision tomada.
- Evaluacion de agentes: al normalizar el estado de una sesion en un formato fijo, facilita comparar el comportamiento de distintos agentes sobre tareas equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parametros a 2 bytes), mas memoria para el contexto; con una ventana de 122.880 tokens la cache KV y el estado de Mamba elevan el consumo de forma significativa, por lo que se recomienda al menos 24 GB en bf16 para entradas cercanas al maximo.
- Cuantizacion: no se documentan tipos de cuantizacion ni artefactos GGUF en el repositorio; el unico formato disponible es safetensors en bf16.
- GPU recomendadas: A100 (40/80 GB) o H100 para entradas largas en bf16; RTX 4090 (24 GB) puede servir para entradas moderadas en bf16.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB para pesos en bf16; en GPUs de 16 GB o menos no hay artefactos cuantizados publicados que lo permitan.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama requeririan una conversion a GGUF que no esta disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 122.880 tokens | Compactacion de sesiones de agente | microtensor-submission | Hugging Face (6 descargas) |
| ibm-granite/granite-4.0-h-micro | no disponible en la informacion | no disponible en la informacion | Modelo generalista hibrido | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de compactacion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion es el modelo base, del que este deriva y del que hereda la arquitectura pero no la especializacion. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de tarea unica: esta entrenado exclusivamente para compactar sesiones de agente en el formato de nueve epigrafes; su uso como asistente generalista no esta validado.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval ni metricas de calidad de resumen que permitan estimar su fiabilidad.
- Idiomas no documentados: se desconoce si el modelo conserva el multilingusimo del base o si el ajuste lo ha restringido al ingles.
- Riesgo de alucinacion: al ser un modelo generativo aplicado a resumenes, puede introducir contenido no presente en la sesion original; conviene validar los resumenes en produccion.
- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor; es necesario revisarlos antes de cualquier uso comercial.
- Sin cuantizaciones publicadas: la ausencia de artefactos GGUF o AWQ limita el despliegue en hardware de consumo y en entornos con requisitos de memoria estrictos.
- Procedencia: el autor es un usuario individual y el modelo tiene 6 descargas y 0 likes, sin validacion externa de la comunidad.
- Fecha de creacion futura (2026-12-01) en los metadatos del repositorio, lo que conviene tener en cuenta al evaluar su trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia: https://www.microtensor.cloud/terms
