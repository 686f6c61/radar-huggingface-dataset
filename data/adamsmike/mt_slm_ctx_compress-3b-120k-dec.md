# adamsmike/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo de lenguaje especializado desarrollado por el usuario adamsmike para la tarea de compactación de sesiones de agente (agent session compaction) dentro de la arena `ctx_compress-3b-120k-dec` de Microtensor. Se construye mediante un ajuste fino con LoRA sobre el modelo base ibm-granite/granite-4.0-h-micro de IBM, una arquitectura híbrida que combina atención con capas Mamba. El resultado es un modelo de aproximadamente 3.190 millones de parámetros empaquetado en safetensors con un tamaño de repositorio de 6,4 GB.

El problema que aborda es la compresión de contexto: resumir sesiones de agente largas en representaciones más cortas que preserven la información relevante para continuar la interacción. El ajuste LoRA se aplica sobre las proyecciones de atención, la entrada Mamba y las proyecciones MLP, y posteriormente se fusiona en bf16, lo que produce un checkpoint denso listo para inferencia sin adaptadores separados.

La relevancia del modelo es acotada: se trata de un artefacto de competición (arena) con licencia específica de Microtensor y sin métricas públicas de rendimiento en la información disponible. No obstante, ilustra una estrategia práctica de especialización de un modelo híbrido pequeño para una tarea concreta de gestión de contexto en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (granitemoehybrid) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 120k, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a términos de Microtensor |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde), un modelo de IBM con arquitectura híbrida que intercala bloques de atención con capas Mamba, lo que le permite manejar secuencias largas con un coste computacional más contenido que un transformer puro. Sobre esta base se aplica un ajuste LoRA con rango 64 y alpha 128 sobre las proyecciones de atención, la entrada Mamba y las proyecciones MLP; los adaptadores se fusionan posteriormente en bf16, dando lugar a un checkpoint denso de 3.191 millones de parámetros.

Los datos de entrenamiento provienen del split público de train de `microtensor-io/ctx-compress-3b-120k`, con resúmenes construidos en código a partir de cada sesión. La model card indica explícitamente que no se usaron entradas de época (epoch inputs) ni elementos ocultos, lo que sugiere un cuidado por evitar filtración de datos de evaluación de la arena. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Compresión de contexto: generación de resúmenes de sesiones de agente orientados a preservar información útil para continuar la conversación.
- Generación de texto y resumen extractivo/abstractivo sobre transcripciones largas.
- Razonamiento multi-turno heredado del modelo base Granite 4.0.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este ajuste específico.
- Capacidades de agente multi-paso: no confirmadas para este checkpoint.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de sesiones de agente: el modelo resume el historial de una sesión larga en un estado condensado que se reinyecta en el prompt, reduciendo el consumo de contexto en agentes conversacionales de múltiples pasos.
- Gestión de memoria a largo plazo en asistentes: se usaría para generar resúmenes periódicos de la conversación que sustituyan a los turnos antiguos, manteniendo coherencia sin agotar la ventana de contexto.
- Pipelines de agentes autónomos: integrado como paso de "checkpointing semántico" entre subtareas, permitiendo que un agente retome trabajo tras muchas iteraciones con un contexto comprimido.
- Evaluación comparativa en arenas: sirve como referencia en la arena ctx_compress-3b-120k-dec para medir la calidad de resúmenes frente a otros participantes.
- Investigación sobre compresión de contexto: útil para estudiar cómo el ajuste LoRA sobre un modelo híbrido afecta a la fidelidad de los resúmenes en tareas de compactación.
- Prototipado de sistemas de memoria para chatbots: al ser un modelo de 3B parámetros, puede desplegarse en entornos con recursos moderados para experimentar con estrategias de resumen antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB para secuencias moderadas.
- Cuantización: no se documentan formatos GGUF ni cuantizaciones oficiales; sería necesario generarlas a partir del checkpoint safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en tarjetas con 12 GB o más si se cuantiza a 8 bits o 4 bits (previa conversión manual); en bf16 completo requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM o TGI para safetensors; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19B | no disponible | microtensor-submission | Hugging Face (0 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (micro) | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |
| Modelos de resumen de propósito general de ~3B | variable | variable | variable | variable |

La comparación con alternativas de la misma categoría (modelos especializados en compactación de contexto) no está disponible en la información proporcionada. El único comparable directo identificable es su modelo base, del que hereda arquitectura y capacidades generales, pero con licencia más restrictiva y sin métricas públicas de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia "microtensor-submission" remite a los términos de Microtensor, que pueden limitar el uso comercial; es imprescindible revisar el enlace antes de cualquier despliegue en producción.
- Sin métricas públicas: no hay benchmarks ni evaluaciones independientes que permitan estimar su calidad frente a alternativas.
- Especialización estrecha: el ajuste está orientado exclusivamente a la tarea de compactación de sesiones de la arena; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo de ~3B parámetros, puede inventar detalles al resumir sesiones largas, especialmente con contextos muy extensos.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingüismo del modelo base o si está sesgado hacia el inglés de los datos de entrenamiento.
- Longitud de contexto no confirmada: aunque el nombre sugiere 120k, no hay confirmación oficial en la información disponible.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por parte de la comunidad.
- Sin cuantizaciones oficiales: el despliegue eficiente requiere trabajo adicional de conversión y validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamsmike/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k (referenciado en la model card; disponibilidad no verificada)
