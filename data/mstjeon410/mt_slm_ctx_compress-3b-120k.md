# MstJeon410/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (LoRA fusionado) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario MstJeon410 en Hugging Face. El modelo está especializado en una tarea muy concreta: la compactación de sesiones de agentes de codificación. Lee una sesión de agente de hasta 122.880 tokens y produce un resumen de compactación estructurado en nueve epígrafes, respetando el presupuesto de longitud que indique la instrucción.

El modelo base es Granite 4.0 h-micro de IBM, una arquitectura híbrida Mamba-2 y transformer (granitemoehybrid) con aproximadamente 3.190 millones de parámetros totales. El ajuste se realizó con LoRA aplicado a todas las proyecciones lineales (entrada y salida de Mamba, atención y MLP compartido), fusionado en fp32 y convertido a bf16. La arquitectura, la configuración y el tokenizador no se modificaron respecto al modelo base.

Su relevancia es acotada pero específica: se trata de un modelo de competición para la arena ctx_compress-3b-120k de Microtensor, orientado a resolver el problema de gestión de contexto en agentes de programación de larga duración. La licencia es "microtensor-submission", con enlace a los términos de Microtensor, lo que condiciona su uso comercial. Con solo 2 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (híbrida Mamba-2 + transformer, heredada del modelo base) |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | 122.880 tokens (ventana de la tarea de compactación; contexto nativo del base no disponible) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), términos en microtensor.cloud/terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en el commit d5f01a3ea75f (licencia Apache 2.0). La arquitectura es la del base, una híbrida Mamba-2/transformer con etiqueta granitemoehybrid; el ajuste no altera configuración, arquitectura ni tokenizador. El método de entrenamiento consistió en LoRA aplicado a todas las proyecciones lineales: entrada y salida de Mamba, proyecciones de atención y MLP compartido. Los adaptadores se fusionaron en fp32 y el resultado se convirtió a bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor remite a un directorio `training/` del repositorio como registro del entrenamiento, pero los detalles de ese registro no están incluidos en la información disponible. La tarea objetivo es la compactación de sesiones de agente: leer hasta 122.880 tokens de una sesión de codificación y escribir un resumen de compactación con nueve epígrafes dentro del presupuesto indicado en la instrucción.

## Capacidades

- Compactación de sesiones de agentes de codificación: genera resúmenes estructurados en nueve epígrafes a partir de sesiones de hasta 122.880 tokens.
- Respeto de presupuesto de longitud: ajusta la extensión del resumen al límite indicado en la instrucción.
- Procesamiento de contexto largo: ventana de trabajo de hasta 122.880 tokens, adecuada para sesiones de agente prolongadas.
- Generación de texto y resumen: capacidad heredada del modelo base Granite 4.0 h-micro.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Compactación de contexto en agentes de programación: cuando una sesión de agente supera la ventana útil, el modelo resume la sesión en nueve epígrafes y libera contexto para continuar, manteniendo la información esencial del trabajo previo.
- Memoria persistente entre sesiones de un asistente de código: al cerrar una sesión larga, el modelo genera un resumen compacto que puede almacenarse y reinyectarse al inicio de la siguiente sesión para conservar el estado del proyecto.
- Reducción de costes de inferencia en pipelines de agentes: al sustituir el historial completo por un resumen acotado, se reduce el número de tokens enviados al modelo principal en cada turno.
- Registro y auditoría de sesiones de desarrollo: el resumen estructurado en nueve epígrafes sirve como acta automática de lo que hizo el agente, útil para revisión posterior o cumplimiento.
- Integración en orquestadores de agentes (LangChain, LlamaIndex, frameworks propios): el modelo actúa como componente de compactación invocado cuando el historial supera un umbral de tokens.
- Evaluación comparativa en la arena ctx_compress-3b-120k de Microtensor: el modelo está diseñado para competir en esa tarea, por lo que sirve como referencia de calidad en resúmenes de sesión con presupuesto fijo.
- Procesamiento por lotes de transcripciones de sesiones de codificación: permite resumir de forma masiva sesiones almacenadas para construir índices o bases de conocimiento internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3.191 millones de parámetros × 2 bytes), más memoria para la caché KV y el contexto largo; con 122.880 tokens de contexto la caché puede dominar el consumo.
- Cuantización: no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ); habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: para contexto completo de 122.880 tokens se recomienda A100 80 GB o H100; en GPUs de consumo el contexto máximo será mucho menor.
- GPU de consumo: los pesos caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16, pero el contexto completo probablemente no; con cuantización a 8 o 4 bits podría ejecutarse en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama requerirían convertir previamente los pesos a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3.191 M | 122.880 tokens (tarea) | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3.000 M (aprox.) | contexto nativo no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas comparables de resumen de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en compactación de sesiones de agente con los que comparar rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: "microtensor-submission" con términos en microtensor.cloud/terms; el uso comercial está condicionado y debe revisarse antes de cualquier despliegue en producción.
- Especialización estrecha: el modelo está entrenado para una única tarea (compactación de sesiones en nueve epígrafes); su rendimiento en tareas generales de generación no está documentado y probablemente sea inferior al del base.
- Sin datos de evaluación: no hay benchmarks publicados, por lo que la calidad real del resumen no puede verificarse de forma independiente.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles de la sesión resumida; en un contexto de agente de codificación esto puede propagar errores al estado del proyecto.
- Idiomas: no se especifican los idiomas soportados; se desconoce si el resumen funciona igual de bien en castellano que en inglés.
- Contexto largo: aunque la ventana declarada es de 122.880 tokens, no hay datos sobre la degradación de calidad en longitudes cercanas al máximo.
- Sesgos: no hay información sobre los datos de entrenamiento, por lo que no pueden evaluarse sesgos conocidos.
- Madurez: 2 descargas y 0 likes; es un artefacto reciente y sin validación comunitaria.
- Fecha de creación: el repositorio figura creado el 2026-12-02, fecha futura respecto a la información habitual, lo que conviene verificar en la página del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MstJeon410/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
