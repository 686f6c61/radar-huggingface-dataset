# MstJeon410/mtx-compress-120k-loop

## Resumen

mtx-compress-120k-loop es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario MstJeon410 y publicado en Hugging Face. Se trata de un modelo especializado en una tarea muy concreta: la compactación de sesiones de agentes de programación (agent session compaction). El modelo lee una sesión de un agente de código de hasta 122.880 tokens y produce un resumen estructurado con nueve encabezados, respetando el presupuesto de longitud que indique la instrucción.

El modelo parte de la arquitectura híbrida GraniteMoEHybrid de IBM, que combina capas de atención con capas de estado (Mamba) y mezcla de expertos, con aproximadamente 3.191 millones de parámetros totales. El ajuste se realizó mediante LoRA aplicado a todas las proyecciones lineales (Mamba de entrada y salida, atención y MLP compartido), fusionado en fp32 y convertido a bf16. La arquitectura, la configuración y el tokenizador permanecen sin cambios respecto al modelo base.

Su relevancia es acotada pero específica: cubre una necesidad real en pipelines de agentes autónomos, donde las sesiones largas de programación deben resumirse de forma fiable para no desbordar la ventana de contexto de los modelos que las consumen después. El modelo se distribuye bajo una licencia propia denominada microtensor-submission, vinculada a los términos de Microtensor, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (híbrida atención + Mamba + MoE), sin cambios respecto al base |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 122.880 tokens (según la tarea de compactación descrita) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a los términos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoEHybrid del modelo base ibm-granite/granite-4.0-h-micro, que combina capas de atención con capas de estado Mamba y capas de mezcla de expertos. El ajuste fino se aplicó mediante LoRA sobre todas las proyecciones lineales: las de entrada y salida de Mamba, las de atención y las del MLP compartido. Los adaptadores se fusionaron en fp32 y el resultado se convirtió a bf16. No se modificaron ni la arquitectura, ni la configuración, ni el tokenizador del modelo base.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor indica que el registro de entrenamiento está disponible en el directorio `training/` del repositorio, pero no se incluyen sus contenidos en la información proporcionada. La tarea de entrenamiento es la compactación de sesiones de agentes de código: dado un historial de hasta 122.880 tokens, generar un resumen con nueve encabezados dentro de un presupuesto de longitud especificado en la instrucción.

## Capacidades

- Compactación de sesiones de agentes de programación: resume sesiones de hasta 122.880 tokens en una estructura de nueve encabezados.
- Generación de texto estructurado con control de presupuesto de longitud según la instrucción.
- Resumen de conversaciones multi-turno de agentes de código.
- Herencia de las capacidades del modelo base Granite 4.0 h-micro, aunque el ajuste está orientado a la tarea de compactación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Compactación de sesiones en agentes de código autónomos: el modelo consume el historial completo de una sesión de programación (hasta 122.880 tokens) y genera un resumen con nueve encabezados que puede reinyectarse en el contexto del agente en la siguiente iteración, evitando desbordar la ventana del modelo principal.
- Gestión de memoria a largo plazo en pipelines de agentes: en sistemas que ejecutan tareas de programación de varias horas, el modelo actúa como capa de compresión periódica del estado de la sesión, preservando la información relevante y descartando el ruido.
- Reducción de costes de inferencia en producción: al comprimir sesiones largas en resúmenes acotados, se reduce el número de tokens enviados a modelos más grandes y caros en cada turno.
- Integración en orquestadores de agentes (por ejemplo, frameworks de agentes basados en LLM): el modelo se invoca como subcomponente especializado cuando el historial supera un umbral de tokens.
- Generación de resúmenes de auditoría de sesiones de desarrollo: el resumen estructurado con encabezados facilita la revisión posterior de qué hizo el agente, qué decisiones tomó y qué quedó pendiente.
- Experimentación en investigación sobre compresión de contexto: sirve como referencia para estudiar cómo modelos pequeños especializados pueden sustituir a modelos grandes en tareas de compactación de contexto.
- Prototipado de sistemas de memoria jerárquica: el modelo puede combinarse con un almacén de resúmenes previos para construir una memoria multinivel de sesiones de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB de VRAM para sesiones de contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para los pesos; en 4 bits, en torno a 2 GB, aunque la cuantización no está documentada oficialmente para este modelo.
- GPU recomendadas: A100 (40/80 GB) o H100 para procesar sesiones completas de 122.880 tokens con margen; RTX 4090 (24 GB) para contextos medios o con cuantización.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización agresiva, en GPUs de 8-12 GB, aunque el contexto largo puede limitar la viabilidad.
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se generan pesos GGUF, no disponibles en el repo); Ollama requeriría conversión previa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtx-compress-120k-loop | 3.191 M | 122.880 tokens (tarea) | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones completas de modelos comparables de la misma categoría, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de compactación de sesiones de agentes de código; su rendimiento en tareas generales de generación, razonamiento o código no está documentado y probablemente sea inferior al del modelo base.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su calidad en la tarea objetivo.
- La licencia microtensor-submission es una licencia propia con términos específicos enlazados a Microtensor; es imprescindible revisar dichos términos antes de cualquier uso comercial.
- El modelo base es Apache 2.0, pero el ajuste se distribuye bajo una licencia distinta, lo que puede generar obligaciones adicionales.
- Riesgo de alucinación en los resúmenes generados: al tratarse de un modelo pequeño, puede omitir detalles relevantes o inventar contenido no presente en la sesión original.
- Idiomas soportados no documentados; el comportamiento en castellano o en idiomas distintos del inglés no está verificado.
- El contexto de 122.880 tokens es el descrito para la tarea de entrenamiento, pero no se especifica si el modelo mantiene calidad en todo ese rango.
- El repositorio tiene muy pocas descargas (16) y ningún like, lo que sugiere escasa validación por parte de la comunidad.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos web, es probable que herede sesgos de dicho corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MstJeon410/mtx-compress-120k-loop
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
