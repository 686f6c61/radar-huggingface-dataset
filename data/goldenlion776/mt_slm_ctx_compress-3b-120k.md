# goldenlion776/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `goldenlion776/mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado del modelo `ibm-granite/granite-4.0-h-micro` de IBM, podado estructuralmente desde su tamaño original hasta 1.996.019.456 parámetros (aproximadamente 2B) y entrenado por el autor `goldenlion776` para una tarea concreta: la compactación de sesiones de agentes de código. El modelo lee una sesión completa de un agente de programación de hasta 120.000 tokens, representada canónicamente dentro de etiquetas `session`, y genera un resumen de compactación estructurado en nueve epígrafes dentro de un presupuesto de tokens determinado.

La relevancia de este modelo es acotada pero clara: resuelve el problema del desbordamiento de contexto en agentes de código de larga duración, donde las sesiones acumulan decenas de miles de tokens y el modelo principal necesita un resumen fiel y compacto para continuar operando. No es un modelo de propósito general, sino un componente especializado dentro de un pipeline de agentes.

El modelo se publica bajo la licencia `microtensor-submission` (licencia `other`), vinculada a los términos de Microtensor, y se distribuye en formato safetensors con un tamaño de repositorio de 4,0 GB. No se dispone de información sobre idiomas soportados ni de la pipeline declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (MoE híbrido, podado estructuralmente desde granite-4.0-h-micro) |
| Parametros totales | 1.996.019.456 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (sesión de agente); salida limitada a 3.072 tokens nuevos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (license: other) |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Tamaño del repositorio | 4,0 GB |
| Decodificación | greedy, parada en `<|end_of_text|>` |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, una arquitectura híbrida MoE (tag `granitemoehybrid`), y se poda estructuralmente hasta 1.996.019.456 parámetros mediante la reducción de la MLP compartida de 8192 a 3328. Según la model card, la atención de la capa 5 se mantiene sin cambios para preservar la procedencia, y tras la poda el modelo se somete a un ajuste fino completo.

El entrenamiento se organiza en varias fases documentadas en `training/recipe.json` (esta revisión corresponde a stage5, stage7 y round1). El prompt utilizado es la plantilla de la arena `ctx_compress-3b-120k`, con decodificación greedy y un máximo de 3.072 tokens nuevos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agentes de código con estructura fija de nueve epígrafes.
- Lectura de contextos largos de hasta 120.000 tokens en una sola pasada.
- Comprensión de sesiones de agente renderizadas canónicamente dentro de etiquetas `session`.
- Generación de texto estructurado sujeto a un presupuesto de tokens de salida (3.072 tokens nuevos).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes multi-paso: no documentado más allá de su función como componente de compactación.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo lee una sesión completa de hasta 120.000 tokens y produce un resumen de nueve epígrafes que el agente principal puede usar para continuar la tarea sin desbordar su ventana de contexto. Es su caso de uso principal y el único para el que fue entrenado.
- Gestión de memoria en agentes de larga duración: en pipelines donde el agente acumula historial de herramientas, errores y decisiones, este modelo actúa como paso periódico de compactación para mantener el contexto manejable.
- Reducción de costes de inferencia en producción: al sustituir el historial completo por un resumen compacto, se reduce el número de tokens enviados al modelo principal en cada turno, con el ahorro económico asociado.
- Integración en orquestadores de agentes: el modelo puede insertarse como nodo de preprocesado en frameworks de agentes que necesiten una representación condensada y estructurada del estado de la sesión.
- Auditoría y trazabilidad de sesiones: el resumen de nueve epígrafes proporciona una vista estructurada del desarrollo de una sesión, útil para registrar qué se hizo, qué falló y qué quedó pendiente.
- Evaluación dentro de la arena `ctx_compress-3b-120k`: el modelo está diseñado para competir en esa arena concreta, por lo que sirve como referencia para comparar estrategias de compactación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV para contextos de hasta 120.000 tokens, que puede elevar el requisito de forma significativa.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB para pesos, más caché KV.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB para pesos, más caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 4090 o RTX 3090 en cuantización, aunque la ventana de 120.000 tokens exige atención a la memoria de la caché KV.
- Cabe en GPU de consumo: probable en cuantización de 4-8 bits para contextos moderados; para el contexto máximo de 120.000 tokens se recomienda verificar el consumo de caché KV.
- Opciones de despliegue: no documentadas en la información disponible; al ser safetensors, sería compatible con stacks como vLLM, TGI o transformers, sujeto a soporte de la arquitectura granitemoehybrid podada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ~2B | 120.000 tokens de entrada | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Propósito general | no disponible | Hugging Face |
| Otros modelos de compactación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni sobre modelos directamente comparables en la misma categoría de compactación de sesiones de agente.

## Limitaciones y advertencias

- Modelo especializado: está entrenado exclusivamente para la tarea de compactación de sesiones dentro de la arena `ctx_compress-3b-120k`; su rendimiento en tareas generales de generación, código o razonamiento no está documentado y probablemente sea deficiente tras la poda y el ajuste fino específico.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor (`https://www.microtensor.cloud/terms`); es imprescindible revisarlos antes de cualquier uso comercial.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles en el resumen de la sesión, lo que en un contexto de agente de código podría propagar información incorrecta al modelo principal.
- Contexto de entrada muy largo: aunque admite 120.000 tokens, el rendimiento en los extremos de la ventana no está documentado y puede degradarse.
- Idiomas: no se especifican los idiomas soportados; no se garantiza un comportamiento correcto fuera del idioma de entrenamiento.
- Procedencia y mantenimiento: modelo publicado por un autor individual con 18 descargas y 0 likes; no hay garantía de soporte, actualizaciones ni corrección de errores.
- Formato de prompt rígido: requiere la plantilla de la arena y el renderizado canónico dentro de etiquetas `session`; usarlo fuera de ese formato puede producir resultados no válidos.
- Sin datos de cuantización ni de despliegue: no se documentan formatos GGUF ni recetas de inferencia, lo que complica su puesta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldenlion776/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
