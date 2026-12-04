# gidshd2003522/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado del modelo base `ibm-granite/granite-4.0-h-micro`, publicado por el usuario `gidshd2003522` en Hugging Face. Su propósito es concreto: actuar como modelo de compactación de sesiones de agentes de programación, es decir, leer el historial completo de una sesión de un agente de código (hasta 120.000 tokens, renderizado dentro de etiquetas `session`) y producir un resumen de compactación estructurado en nueve secciones que respete un presupuesto de tokens determinado.

El modelo parte de una arquitectura híbrida MoE (granitemoehybrid) y ha sido podado estructuralmente hasta 1.996.019.456 parámetros, reduciendo la MLP compartida de 8192 a 3328, y posteriormente ajustado de forma completa. La atención de la capa 5 se mantiene intacta según la model card, presumiblemente como mecanismo de trazabilidad. El resultado es un modelo por debajo de los 2B parámetros con una ventana de contexto de 120.000 tokens, diseñado para un pipeline de compactación de contexto en entornos de agentes.

Es relevante porque aborda un problema práctico y creciente en el despliegue de agentes de código: la gestión del contexto cuando las sesiones superan la ventana del modelo principal. En lugar de truncar o descartar información, este modelo genera resúmenes estructurados que preservan lo esencial de la sesión. Su licencia `microtensor-submission` y su vinculación a la plataforma Microtensor limitan su uso general, y la información pública disponible es escasa (15 descargas, sin benchmarks publicados ni idiomas declarados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer hibrido con MoE), podada estructuralmente |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (segun nombre y model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `ibm-granite/granite-4.0-h-micro`, una arquitectura híbrida de tipo granitemoehybrid. Sobre esa base se aplicó una poda estructural que redujo la MLP compartida de dimensión 8192 a 3328, dejando el modelo en 1.996.019.456 parámetros. Según la model card, la atención de la capa 5 se mantiene sin modificar, presumiblemente como referencia de procedencia. Tras la poda, el modelo fue ajustado de forma completa (full fine-tuning).

El entrenamiento se organiza en etapas encadenadas: stage5, stage7, round1 y round4, según el archivo `training/recipe.json`. La model card referencia también `training/data/sources.json` y `training/runs/*/metrics.jsonl` como registro del proceso, aunque no se detalla el número de tokens de entrenamiento ni la composición del dataset. La tarea de entrenamiento es la compactación de sesiones de agentes de código: el prompt sigue la plantilla de la arena `ctx_compress-3b-120k`, con decodificación greedy, un máximo de 3072 tokens nuevos y parada en `<|end_of_text|>`. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agentes de código, estructurados en nueve secciones (nine-heading compaction summary).
- Procesamiento de sesiones de hasta 120.000 tokens, renderizadas dentro de etiquetas `session`.
- Respeto de un presupuesto de tokens de salida (máximo 3072 tokens nuevos en la configuración indicada).
- Decodificación greedy según la plantilla de la arena `ctx_compress-3b-120k`.
- Capacidad de parada controlada mediante el token `<|end_of_text|>`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo lee el historial completo de una sesión (hasta 120.000 tokens) y genera un resumen estructurado en nueve secciones, permitiendo que el agente principal continúe trabajando sin perder el hilo tras superar su ventana de contexto.
- Gestión de memoria en pipelines de agentes de código: integrado como paso previo a la llamada al modelo principal, resume sesiones largas para mantener el contexto dentro de límites manejables y reducir coste por token.
- Archivado y trazabilidad de sesiones: los resúmenes de nueve secciones permiten almacenar un registro compacto y estructurado de lo ocurrido en una sesión de desarrollo, útil para auditoría o revisión posterior.
- Traspaso de contexto entre agentes: un agente puede delegar en otro pasando el resumen compactado en lugar del historial completo, manteniendo la información esencial y reduciendo el payload.
- Evaluación de la arena `ctx_compress-3b-120k`: el modelo está diseñado específicamente para esa competición, por lo que sirve como participante o referencia en la evaluación de modelos de compactación de contexto.
- Prototipado de sistemas de compactación en investigación: al ser un modelo por debajo de 2B parámetros, permite experimentar con técnicas de poda y ajuste fino para tareas de resumen estructurado sin requerir hardware de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.996.019.456 parámetros, en fp16 se requieren aproximadamente 4 GB de pesos; en cuantización de 8 bits, unos 2 GB; en 4 bits, alrededor de 1 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, según el recuento de parámetros, aunque el autor no lo confirma.
- Opciones de despliegue: no disponible. Al usar safetensors y arquitectura granitemoehybrid, sería compatible con frameworks que soporten dicha arquitectura (por ejemplo, transformers con soporte de Granite), pero no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 1.996.019.456 | 120.000 tokens | Compactación de sesiones de agentes | microtensor-submission | Hugging Face (15 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | no disponible | Hugging Face |
| Alternativas de compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de compactación de sesiones de agentes en la documentación proporcionada.

## Limitaciones y advertencias

- La información pública es muy escasa: no se declaran idiomas soportados, benchmarks, ni detalles del dataset de entrenamiento.
- La licencia `microtensor-submission` remite a los términos de Microtensor (https://www.microtensor.cloud/terms); es necesario revisarlos antes de cualquier uso comercial, ya que no es una licencia de código abierto estándar.
- El modelo está especializado en una única tarea (compactación de sesiones en el formato de la arena `ctx_compress-3b-120k`); su uso fuera de ese formato o tarea probablemente degrade su rendimiento.
- Riesgo de alucinación en los resúmenes generados: al tratarse de un modelo de resumen, puede omitir detalles relevantes o introducir información no presente en la sesión original.
- La poda estructural de la MLP compartida (8192 a 3328) puede afectar a la calidad general del modelo base en tareas distintas a la de compactación.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de propósito general, puede heredar los sesgos de este.
- El uso de decodificación greedy y un máximo de 3072 tokens nuevos limita la longitud de los resúmenes; sesiones muy densas podrían requerir más espacio.
- Solo 15 descargas y 0 likes: modelo con validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gidshd2003522/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
