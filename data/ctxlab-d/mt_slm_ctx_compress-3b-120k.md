# ctxlab-d/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un modelo de lenguaje especializado publicado por el usuario ctxlab-d en Hugging Face, entrenado para la tarea concreta de compactación de sesiones de agente (agent session compaction) dentro de la arena `ctx_compress-3b-120k` de la plataforma Microtensor. Parte del modelo base `ibm-granite/granite-4.0-h-micro` (Apache 2.0) y se obtiene mediante poda estructurada seguida de un ajuste supervisado completo en bf16.

A pesar de la denominación "3b" en el nombre, los pesos reales en safetensors suman 1.972.468.480 parámetros (aproximadamente 1,97 mil millones), por lo que se trata de un modelo compacto orientado a despliegue con recursos limitados. La arquitectura declarada es `granitemoehybrid`, correspondiente a la familia Granite 4.0 Hybrid Mamba-Transformer de IBM, aunque la model card no detalla la configuración final tras la poda.

El modelo es relevante por su enfoque vertical: en lugar de competir en capacidades generales, se especializa en resumir y comprimir el historial de conversaciones de agentes para reducir el consumo de contexto. Su licencia es restrictiva (`microtensor-submission`, con enlace a los términos de Microtensor), lo que limita su uso comercial fuera de las condiciones de dicha plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (familia Granite 4.0 Hybrid, Mamba-Transformer) |
| Parametros totales | 1.972.468.480 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador menciona 120k, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), términos en microtensor.cloud/terms |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (revisión d5f01a3ea75f, Apache 2.0) |
| Metodo de entrenamiento | poda estructurada + SFT completo en bf16 |
| Tamano del repositorio | 7,9 GB |

## Arquitectura y entrenamiento

El modelo deriva de `ibm-granite/granite-4.0-h-micro`, un modelo de la familia Granite 4.0 de IBM que combina capas Transformer con bloques de estado (Mamba) en una arquitectura híbrida. Sobre esa base, el autor aplica una poda estructurada a un modelo previamente ajustado y después realiza un ajuste supervisado completo (full supervised fine tuning) en precisión bf16. La receta exacta se referencia en el fichero `training/recipe.json` del repositorio, que no se ha incluido en la información disponible.

Los datos de entrenamiento provienen del conjunto público de estudio de la arena, `microtensor-io/ctx-compress-3b-120k`, en su partición de entrenamiento. No se especifican el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla qué porcentaje de parámetros se eliminó durante la poda ni la configuración final de capas.

## Capacidades

- Compactación de sesiones de agente: resume y comprime historiales de conversación multi-turno para liberar ventana de contexto.
- Generación de texto y resumen extractivo/abstractivo sobre diálogos largos.
- Especialización en la tarea de la arena `ctx_compress-3b-120k`, con evaluación orientada a ese caso de uso.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Compactación de historial en agentes conversacionales: el modelo recibe una sesión larga y genera una versión condensada que se reinyecta en el contexto del agente principal, reduciendo el coste por token y evitando desbordar la ventana.
- Memoria a largo plazo en asistentes: se usa como sumarizador periódico de la conversación, almacenando resúmenes incrementales en lugar del historial completo.
- Reducción de costes en pipelines RAG con agentes: al comprimir el estado de la sesión antes de pasarlo a un modelo mayor, se disminuye el número de tokens de entrada facturados.
- Preprocesado de trazas de agente para análisis: convierte logs extensos de sesiones en resúmenes estructurados aptos para revisión humana o para alimentar paneles de observabilidad.
- Entrenamiento y evaluación en arenas de investigación: sirve como baseline especializado en la tarea de compresión de contexto dentro de Microtensor, útil para comparar estrategias de compactación.
- Despliegue en entornos con VRAM limitada: con menos de 2.000 millones de parámetros, cabe en GPUs de consumo para tareas de resumen en lote o en tiempo casi real.
- Filtrado y destilación de datos de diálogo: genera resúmenes de conversaciones para construir datasets de instrucciones o para anonimizar contenido antes de su almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10G para inferencia en bf16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más en bf16; en 4 u 8 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles en principio con safetensors de arquitectura híbrida, aunque la disponibilidad de kernels para `granitemoehybrid` debe verificarse; Ollama requeriría conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 1,97 B | no disponible | microtensor-submission | Especializado en compactación de sesiones |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Apache 2.0 | Modelo base, uso general |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32k | Apache 2.0 | Uso general, ampliamente desplegado |
| Llama-3.2-1B-Instruct | 1,2 B | 128k | Llama 3.2 Community | Uso general, contexto largo |

La comparación directa con alternativas de propósito general es limitada porque este modelo está entrenado para una tarea concreta dentro de una arena específica; no se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias

- Licencia `microtensor-submission`: el uso comercial está sujeto a los términos de Microtensor (microtensor.cloud/terms); no es una licencia de código abierto estándar.
- Especialización estrecha: el ajuste se limita a la tarea de compactación de sesiones de la arena, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- La poda estructurada puede eliminar capacidades del modelo original; no se documenta qué se perdió.
- Riesgo de alucinación en resúmenes: al comprimir conversaciones largas puede omitir o distorsionar información relevante.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés.
- Longitud de contexto real no confirmada: el sufijo "120k" del nombre no se detalla en la model card.
- Sin benchmarks publicados ni evaluaciones independientes; solo 15 descargas y 0 likes en el momento de la consulta.
- Fecha de creación registrada en 2026-12-01, lo que conviene verificar antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctxlab-d/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Conjunto de datos de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
