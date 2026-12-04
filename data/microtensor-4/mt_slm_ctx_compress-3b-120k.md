# microtensor-4/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo IBM Granite 4.0 H Micro, desarrollado por el usuario microtensor-4 para el arena de compresión de contexto denominado ctx_compress-3b-120k. Su tarea es concreta: recibe la sesión completa de un agente de programación y genera un resumen estructurado en nueve secciones (encabezados). No es un modelo generalista, sino una herramienta especializada en compactar el historial de una sesión de agente en un formato predecible.

El modelo parte de la arquitectura híbrida Granite MoE de IBM (etiquetada como granitemoehybrid en los tags) y conserva los 3.191.396.096 parámetros del modelo base, empaquetados en safetensors bf16 con un tamaño de repositorio de 6,4 GB. El ajuste se realizó mediante LoRA con rango 32 fusionado en bf16, según la receta de entrenamiento incluida en el repositorio.

Es relevante para quienes construyen agentes de código que necesitan gestionar ventanas de contexto largas: en lugar de truncar el historial, el modelo lo resume en un formato de nueve encabezados que puede reinyectarse en el prompt. La licencia es propia (microtensor-submission), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Granite MoE híbrida (granitemoehybrid), derivada de ibm-granite/granite-4.0-h-micro |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del arena sugiere 120k, sin confirmación oficial) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other); modelo base Apache 2.0 |
| Formato de pesos | safetensors (carga con AutoModelForCausalLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Granite MoE híbrida de IBM Granite 4.0 H Micro, un transformer con mezcla de expertos y componentes híbridos. Sobre esa base se aplicó un ajuste fino mediante LoRA con rango 32, posteriormente fusionado en pesos bf16. La receta completa está documentada en training/recipe.json dentro del repositorio.

Los datos de entrenamiento provienen del split de entrenamiento del dataset microtensor-io/ctx-compress-3b-120k. El proceso se organizó en cinco etapas: las etapas 1 a 4 construyen los resúmenes en código a partir de las etiquetas, y la etapa 5 utiliza las propias respuestas del modelo corregidas en código, sin intervención de otro modelo de lenguaje. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de resúmenes estructurados de sesiones de agentes de programación en un formato fijo de nueve encabezados.
- Compresión de contexto: transforma un historial largo de sesión en un resumen compacto reutilizable.
- Procesamiento de conversaciones multi-turno propias de un agente de código.
- Carga estándar mediante AutoModelForCausalLM de la librería transformers.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso genérico, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Compresión de historial en agentes de código: el modelo recibe la sesión completa de un agente y devuelve un resumen de nueve encabezados que se reinyecta en el prompt, permitiendo continuar sesiones largas sin agotar la ventana de contexto.
- Memoria persistente entre sesiones: el resumen generado puede almacenarse y recuperarse al inicio de una nueva sesión para restaurar el estado del trabajo previo.
- Reducción de costes de inferencia: al sustituir historiales largos por resúmenes compactos, se reduce el número de tokens enviados al modelo principal en cada turno.
- Documentación automática de sesiones de desarrollo: el resumen estructurado sirve como registro legible de lo que hizo el agente, útil para auditoría o revisión posterior.
- Pipeline de evaluación de agentes: integrado en un harness que mida la calidad de la compresión comparando el resumen con las etiquetas del dataset ctx-compress-3b-120k.
- Preprocesado en sistemas RAG de código: condensar el historial de una sesión antes de indexarlo o de pasarlo a un modelo mayor para tareas de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales en la información disponible. La model card indica que existe una medición de desarrollo propia en training/runs/m30/final_eval.json, pero sus cifras no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 3,2 GB de pesos; a 4 bits: alrededor de 1,6 GB, aunque no se documentan ficheros GGUF publicados.
- GPU recomendadas: A100 o H100 para despliegues con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para uso individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16; en 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM o TGI para servir; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no incluidas en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | no disponible | Compresión de contexto de agentes | microtensor-submission |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B | no disponible | Propósito general | Apache 2.0 |
| Alternativas de resumen de contexto de 3 B | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en compresión de contexto no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en la tarea de resumen de nueve encabezados y la licencia restrictiva.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de resumen de sesiones de agentes de código su rendimiento no está documentado.
- Licencia microtensor-submission: restringe el uso comercial; es necesario revisar los términos en microtensor.cloud/terms antes de cualquier despliegue en producción.
- El modelo base es Apache 2.0, pero la licencia del fine-tune es distinta y prevalece sobre los pesos derivados.
- Riesgo de alucinación en los resúmenes: al ser un modelo generativo, puede inventar detalles de la sesión que no aparecen en el historial original.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés.
- Longitud de contexto no confirmada oficialmente, aunque el nombre del arena sugiere 120k.
- Sin datos de benchmarks oficiales ni evaluación independiente; solo existe una medición de desarrollo interna no publicada en la información disponible.
- Solo 8 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No se publican cuantizaciones GGUF, lo que dificulta el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microtensor-4/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
