# mt-2/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo base ibm-granite/granite-4.0-h-micro de IBM, publicado por el usuario mt-2 en Hugging Face. El modelo está especializado en una tarea concreta: la compactación de sesiones de agente (agent session compaction), es decir, resumir el estado y el histórico de una sesión de agente para reducir el consumo de contexto en sistemas multi-turno. Forma parte de la arena ctx_compress-3b-120k de la plataforma Microtensor.

El modelo conserva la arquitectura híbrida del Granite 4.0 H Micro (combinación de atención y capas Mamba), con aproximadamente 3.190 millones de parámetros en formato bf16 y un repositorio de 6,4 GB. El ajuste se realizó con LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de atención, la entrada de Mamba y las proyecciones MLP, y posteriormente se fusionó en bf16.

Su relevancia es acotada pero específica: se trata de un modelo de competición orientado a un benchmark de compactación de contexto, no de un modelo generalista. La licencia es "microtensor-submission", vinculada a los términos de Microtensor, lo que condiciona su uso comercial y de producción. No se dispone de información pública sobre idiomas soportados, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Mamba), derivado de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (≈3,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la etiqueta "120k" referencia la arena, no un contexto verificado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (license: other; enlace a términos de Microtensor) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde), un modelo de arquitectura híbrida que combina capas de atención con capas Mamba. Sobre esa base se aplicó un ajuste LoRA con rango 64 y alpha 128 sobre las proyecciones de atención, la entrada de Mamba y las proyecciones MLP, y el resultado se fusionó en bf16, de modo que la inferencia no requiere adaptadores separados.

El entrenamiento utilizó el split público de train del dataset microtensor-io/ctx-compress-3b-120k. Según la model card, los resúmenes se construyeron en código a partir de cada sesión, sin entradas de época (epoch inputs) ni elementos ocultos. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la especialización en compactación de sesiones de agente, no una modificación arquitectónica del modelo base.

## Capacidades

- Generación de resúmenes de sesiones de agente: la tarea principal para la que fue entrenado, condensando el histórico de una sesión en un resumen compacto.
- Compactación de contexto: reducción del estado de una sesión multi-turno para liberar ventana de contexto en sistemas de agentes.
- Hereda las capacidades del modelo base Granite 4.0 H Micro, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a una subtarea de agentes (compactación), no a la ejecución completa de tareas.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Compactación de sesiones de agente en producción: el modelo resume el histórico de una sesión para reducir el número de tokens enviados al modelo principal, lo que disminuye coste y latencia en sistemas de agentes de larga duración.
- Gestión de memoria de agentes: integrado en un pipeline que, al superar un umbral de tokens, invoca este modelo para generar un resumen del estado y continuar la sesión con contexto reducido.
- Evaluación en la arena ctx_compress-3b-120k: uso previsto como participante de competición para medir la calidad de compactación frente a otros modelos.
- Investigación sobre compresión de contexto: base para experimentos académicos sobre resumen jerárquico y pérdida de información en la compactación de sesiones.
- Preprocesado en pipelines RAG conversacionales: condensar el histórico de conversación antes de la recuperación de documentos, reduciendo ruido en la consulta.
- Prototipado de asistentes multi-turno con presupuesto de contexto limitado: el modelo permite mantener conversaciones largas sin reenviar todo el histórico, aunque su licencia restringe el uso comercial sin revisar los términos de Microtensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de la arena ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para los pesos, más memoria para el estado de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para los pesos; en 4 bits, alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con throughput alto; RTX 4090 o RTX 3090 para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere una cuantización GGUF a partir de los pesos safetensors (no se publican GGUF oficiales).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ≈3,19 mil millones | no disponible | microtensor-submission | Hugging Face (8 descargas) |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Modelos de compactación de contexto comparables | no disponible | no disponible | no disponible | no disponible |

La alternativa directa es el modelo base Granite 4.0 H Micro, con licencia Apache 2.0 y capacidades generales, frente a este fine-tune especializado y con licencia más restrictiva. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para compactación de sesiones de agente; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación en los resúmenes: al condensar sesiones, puede omitir detalles críticos o introducir información no presente en el histórico original.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas del dataset de entrenamiento.
- Licencia restrictiva: "microtensor-submission" con términos en microtensor.cloud/terms; es necesario revisar las condiciones antes de cualquier uso comercial o en producción.
- Contexto no verificado: la etiqueta "120k" hace referencia a la arena, no a una ventana de contexto confirmada del modelo.
- Sin datos de benchmarks: no hay evidencia pública de calidad frente a alternativas.
- Repositorio con muy poca tracción (8 descargas, 0 likes): soporte comunitario y mantenimiento limitados.
- Sin cuantizaciones oficiales publicadas: el despliegue eficiente requiere generar GGUF o AWQ por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt-2/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
