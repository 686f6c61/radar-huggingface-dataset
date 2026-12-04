# codex176743/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k` es un ajuste fino (finetune) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, desarrollado por el usuario `codex176743` para una tarea muy concreta: comprimir sesiones de programación (coding sessions) en un resumen estructurado de nueve secciones en Markdown, tal y como exige el entorno de evaluación "ctx_compress-3b-120k" del proyecto Microtensor. No es un modelo de propósito general, sino una herramienta especializada de compactación de contexto.

El modelo parte de la arquitectura híbrida MoE de Granite 4.0 (etiqueta `granitemoehybrid` en Hugging Face) y conserva los 3.191.396.096 parámetros totales del modelo base. El repositorio ocupa 12,8 GB en formato safetensors y BF16, lo que es coherente con ese recuento de parámetros. Su relevancia es acotada: sirve como candidato dentro de un arena de compresión de contexto, con resultados de evaluación publicados sobre cohortes de desarrollo e independientes.

La licencia es `microtensor-submission` (licencia "other" con enlace a los términos de Microtensor), y el modelo base Granite se distribuye bajo Apache 2.0. Los idiomas soportados no están declarados en la información disponible y el pipeline no está especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE (etiqueta `granitemoehybrid`), derivada de Granite 4.0 |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 120k, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (other); base Granite bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de mezcla de expertos de Granite 4.0 (`granitemoehybrid`), aunque la model card no detalla la configuración interna de expertos ni el reparto de parámetros activos. El ajuste se realizó en BF16 sobre el checkpoint `ibm-granite/granite-4.0-h-micro` (revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`). El registro de entrenamiento indica 2316 pasos de optimizador sobre 4632 ejemplos muestreados, contando repeticiones; las etapas exactas, adaptadores y digests de las fuentes están en `training/recipe.json`.

La tarea de entrenamiento es la compactación de sesiones de programación en nueve secciones Markdown, usando como objetivos el dataset público del arena `microtensor-io/ctx-compress-3b-120k`. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación. La evaluación se realizó con una imagen P1 fijada sobre una RTX 4090 y el código de puntuación del arena.

## Capacidades

- Compresión de contexto: resume sesiones de programación en nueve secciones Markdown según el formato exigido por el arena `ctx_compress-3b-120k`.
- Fidelidad de identificadores: la model card reporta una tasa de alucinación de identificadores del 0,39 % en la cohorte independiente.
- Cumplimiento de formato: mantiene las cabeceras Markdown requeridas (0 fallos de cabecera en la cohorte independiente).
- Baja repetición: 1 bandera de repetición en la cohorte independiente.
- Generación de texto en el dominio de resúmenes técnicos de código; no se documentan capacidades de visión, audio, tool calling ni agentes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Compactación de historiales de sesiones de programación: el modelo toma una sesión larga y la reduce a un resumen estructurado de nueve secciones, útil para alimentar contextos posteriores sin exceder la ventana.
- Memoria de proyecto en asistentes de código: integrar el modelo como paso previo a un agente de programación para condensar el estado de una sesión y reducir el consumo de tokens.
- Generación de actas técnicas: producir resúmenes normalizados de sesiones de desarrollo para documentación interna o revisión de equipos.
- Preprocesado en pipelines RAG sobre código: comprimir conversaciones y trazas antes de indexarlas, mejorando la densidad de información por fragmento.
- Evaluación y benchmarking de compresión de contexto: servir como candidato de referencia en el arena de Microtensor y en comparativas internas.
- Filtrado de contexto en entornos con ventana limitada: reducir sesiones largas a un resumen fiel antes de pasarlas a un modelo mayor, controlando el coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (cohortes de 100 originales; puntuación con el código del arena y sonda de continuación Qwen fijada, sobre una RTX 4090):

| Modelo y cohorte | Clean recall | Item passes | Repetition flags | Heading failures |
|---|---:|---:|---:|---:|
| Este modelo, desarrollo | 0.9490 | 98/100 | 1 | 1 |
| Este modelo, independiente | 0.9475 | 96/100 | 1 | 0 |
| Checkpoint privado previo, independiente | 0.9137 | 89/100 | 7 | 0 |
| Ganador de testnet, independiente | 0.8641 | 64/100 | 17 | 32 |
| Base IBM Granite, independiente | 0.3063 | 5/100 | 4 | 22 |

En la cohorte independiente, la alucinación de identificadores fue del 0,39 % y el límite inferior unilateral emparejado por familia para la mejora de clean recall frente al checkpoint previo fue de 0,0198. Los resultados oficiales de la ronda están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,4 GB solo para pesos (3,19 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV.
- Cuantización: no se publican variantes GGUF ni cuantizadas; el repositorio solo contiene safetensors en BF16.
- GPU recomendadas: la evaluación se realizó en una RTX 4090; cabe en GPUs de consumo con 16 GB o más en BF16.
- Despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo de 3B en safetensors, es compatible con frameworks estándar de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clean recall (independiente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 3,19B | no disponible | 0.9475 | microtensor-submission | Hugging Face |
| Checkpoint privado previo | no disponible | no disponible | 0.9137 | no disponible | privado |
| Ganador de testnet | no disponible | no disponible | 0.8641 | no disponible | no disponible |
| IBM Granite base | 3,19B | no disponible | 0.3063 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compactación de sesiones de programación no está evaluado.
- Licencia `microtensor-submission` con términos propios en microtensor.cloud; revisar las restricciones de uso comercial antes de desplegarlo.
- Los resultados oficiales de la ronda del arena están pendientes; las cifras publicadas son internas del autor.
- Riesgo de alucinación de identificadores del 0,39 % en la cohorte independiente; en producción conviene validar los identificadores generados.
- Idiomas soportados no declarados; no se garantiza un comportamiento correcto fuera del inglés técnico.
- Longitud de contexto no confirmada en la model card (el nombre sugiere 120k, sin verificación).
- Solo 5 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/codex176743/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro/tree/d5f01a3ea75f088947be3aae039f4ad52837dfde
- Dataset del arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k/blob/2d574cba39a1ca4ac0c5c29174dde94e047bbd24/README.md
- Licencias de las fuentes de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k/blob/2d574cba39a1ca4ac0c5c29174dde94e047bbd24/LICENSE.md
- Términos de licencia: https://www.microtensor.cloud/terms
