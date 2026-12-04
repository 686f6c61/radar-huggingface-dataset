# diane613/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario diane613 para la tarea concreta de compactación de sesiones de agente (agent session compaction) dentro de la arena Microtensor `ctx_compress-3b-120k`. El modelo lee una sesión completa de un agente de programación de hasta 120.000 tokens y genera un resumen de compactación estructurado en nueve encabezados, lo que permite reducir el contexto acumulado sin perder información operativa relevante.

Se trata de un ajuste fino mediante LoRA sobre todas las capas lineales del modelo base ibm-granite/granite-4.0-h-micro de IBM, con los adaptadores fusionados en bf16. El modelo resultante tiene 3.191.396.096 parámetros totales y hereda la arquitectura híbrida MoE de la familia Granite 4.0, aunque el ajuste está orientado exclusivamente a la tarea de resumen de sesiones.

Su relevancia radica en que aborda un problema práctico y creciente en sistemas de agentes: la gestión del contexto en sesiones largas de programación. En lugar de truncar o descartar historial, el modelo produce un resumen estructurado que preserva el estado de la tarea, las decisiones tomadas y los pasos pendientes, lo que facilita la continuidad de agentes multi-turno con ventanas de contexto limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (granitemoehybrid), derivado de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (según la tarea de la arena) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a los términos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f, Apache 2.0), un modelo de la familia Granite 4.0 de IBM con arquitectura híbrida MoE. Sobre esta base se aplicó un ajuste fino con LoRA en todas las capas lineales, cuyos adaptadores se fusionaron posteriormente en bf16 para producir un checkpoint único cargable con `AutoModelForCausalLM`.

Los datos de entrenamiento provienen del split de entrenamiento del dataset público de la arena `microtensor-io/ctx-compress-3b-120k`. Cada ejemplo empareja una petición (sesión de agente) con un resumen objetivo generado por scripts propios del autor a partir de la petición y su etiqueta publicada. La receta exacta de entrenamiento se documenta en `training/recipe.json` y la tarjeta de datos en `training/data/data_card.md`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. Los resultados sobre el conjunto de validación se encuentran en `training/runs/`.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agente de hasta 120.000 tokens de entrada.
- Producción de resúmenes estructurados con nueve encabezados predefinidos (formato fijo de la arena).
- Procesamiento de contexto largo, heredado de la ventana extendida del modelo base.
- Comprensión de sesiones de programación: trazas de herramientas, decisiones técnicas y estado de la tarea.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Compactación de contexto en agentes de programación: el modelo lee una sesión completa de hasta 120.000 tokens y genera un resumen de nueve encabezados que sustituye al historial completo, permitiendo continuar la sesión dentro de una ventana de contexto menor sin perder el estado de la tarea.
- Continuidad de sesiones largas en IDE asistidos: cuando un agente acumula decenas de miles de tokens de trazas de herramientas y ediciones, el modelo produce un resumen que se inyecta como contexto inicial en la siguiente ronda.
- Reducción de costes de inferencia en pipelines de agentes: al reemplazar historiales largos por resúmenes compactos, se reduce el número de tokens enviados al modelo principal en cada turno.
- Traspaso de sesiones entre agentes o entre modelos: el resumen estructurado sirve como artefacto de handoff entre un agente que finaliza y otro que retoma la tarea.
- Archivado y auditoría de sesiones: los resúmenes de nueve encabezados permiten almacenar un registro legible y consistente de lo ocurrido en cada sesión de agente.
- Evaluación y benchmarking de compactadores: el modelo puede usarse como referencia en la arena `ctx_compress-3b-120k` para comparar estrategias de compactación de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `training/runs/` para los resultados sobre el conjunto de validación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV, que puede ser elevado con contextos de hasta 120.000 tokens.
- El contexto largo es el factor dominante: la caché KV para 120.000 tokens puede requerir decenas de GB adicionales según la configuración de atención del modelo base.
- GPU recomendadas: A100 40/80 GB o H100 para contextos cercanos a 120.000 tokens; RTX 4090 (24 GB) puede ser suficiente para contextos moderados con cuantización.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) si se limita la longitud de contexto o se cuantiza; no se garantiza para la ventana completa.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers (formato nativo), vLLM o TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mil millones | hasta 120.000 tokens de entrada | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Otros compactadores de la arena ctx_compress-3b-120k | no disponible | no disponible | Compactación de sesiones | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: está entrenado únicamente para la tarea de compactación de sesiones con formato de nueve encabezados; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación en los resúmenes: al condensar sesiones largas, puede omitir detalles o introducir información no presente en la sesión original.
- Licencia `microtensor-submission` (other): el uso comercial está sujeto a los términos de Microtensor (https://www.microtensor.cloud/terms), que deben revisarse antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme fuera del idioma o idiomas de entrenamiento.
- Ventana de contexto: aunque la tarea declara entradas de hasta 120.000 tokens, no se documenta el comportamiento en el límite ni la degradación con contextos muy largos.
- Sin datos publicados de benchmarks ni de evaluación de sesgos en la información disponible.
- El repositorio incluye directorios de entrenamiento (`training/`) que no forman parte del modelo puntuable y no deben cargarse para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diane613/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
