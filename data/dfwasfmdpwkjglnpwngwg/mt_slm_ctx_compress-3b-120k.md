# dfwasfmdpwkjglnpwngwg/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario dfwasfmdpwkjglnpwngwg para la tarea de compactación de sesiones de agentes (agent session compaction) dentro de la arena ctx_compress-3b-120k de la plataforma Microtensor. El modelo lee una sesión completa de un agente de programación de hasta 120.000 tokens y genera un resumen de compactación estructurado en nueve encabezados, lo que permite reducir el contexto acumulado de una sesión de codificación sin perder la información esencial para continuar el trabajo.

El modelo parte de ibm-granite/granite-4.0-h-micro (Apache 2.0) y se ha afinado mediante LoRA aplicado a todas las capas lineales, con los adaptadores fusionados en bf16. El resultado es un checkpoint de 3.191.396.096 parámetros (aproximadamente 3,2 mil millones) que conserva la arquitectura híbrida MoE del modelo base (etiqueta granitemoehybrid) y que se distribuye en formato safetensors con un tamaño de repositorio de 31,9 GB.

Su relevancia es acotada pero clara: resuelve un problema concreto y creciente en el despliegue de agentes de código, donde las sesiones largas agotan la ventana de contexto y encarecen cada turno. Al estar especializado exclusivamente en la generación de resúmenes de compactación de nueve secciones, no es un modelo de propósito general, sino un componente de infraestructura para pipelines de agentes. La licencia es propietaria (microtensor-submission), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (etiqueta `granitemoehybrid`), derivado de ibm-granite/granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (ventana de entrada de la tarea de compactación) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other, licencia `microtensor-submission` (enlace a términos en microtensor.cloud) |
| Formato de pesos | safetensors (carga con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, etiquetada como granitemoehybrid, es decir, una combinación de mezcla de expertos con componentes híbridos. El checkpoint publicado tiene 3.191.396.096 parámetros en bf16 y se carga directamente con `AutoModelForCausalLM`. No se detalla en la información disponible el número de parámetros activos por token ni la composición exacta de los expertos.

El entrenamiento consistió en un ajuste LoRA aplicado a todas las capas lineales, posteriormente fusionado en bf16; el autor remite a `training/recipe.json` para los detalles de la receta. Los datos de entrenamiento provienen del split de entrenamiento del dataset público de la arena `microtensor-io/ctx-compress-3b-120k`, donde cada petición se empareja con un resumen objetivo generado por scripts propios del autor a partir de la petición y su etiqueta publicada (documentado en `training/data/data_card.md`). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Los resultados sobre el conjunto de validación se encuentran en `training/runs/`, pero no se reproducen en la información disponible.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agentes de programación: lee hasta 120.000 tokens de una sesión y produce un resumen estructurado en nueve encabezados.
- Comprensión de contexto largo: maneja sesiones completas de codificación con múltiples turnos, herramientas y resultados intermedios.
- Formato de salida fijo: la tarea está definida por la arena ctx_compress-3b-120k, con una estructura de nueve secciones de encabezado.
- Especialización estrecha: no está diseñado como modelo conversacional general ni como generador de código; su función es la compactación de contexto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: indirecto, como componente de compactación dentro de pipelines de agentes, no como agente autónomo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Compactación de sesiones en agentes de código: el modelo recibe el historial completo de una sesión de programación (hasta 120.000 tokens) y devuelve un resumen de nueve encabezados que sustituye al historial original, reduciendo el consumo de contexto en turnos posteriores.
- Gestión de memoria a largo plazo en asistentes de IDE: integrado en un plugin de editor, compacta periódicamente el estado de la sesión para que el agente mantenga coherencia sin reenviar todo el historial al modelo principal.
- Reducción de costes en pipelines multiagente: al condensar el contexto acumulado en un resumen estructurado, disminuye el número de tokens de entrada facturados por las APIs de modelos mayores.
- Traspaso de sesiones entre agentes o entre modelos: el resumen de compactación sirve como artefacto de handoff cuando una sesión migra de un agente a otro o de un modelo a otro.
- Registro y auditoría de sesiones de codificación: los resúmenes de nueve secciones generados pueden archivarse como trazas legibles de lo ocurrido en cada sesión, útiles para revisión posterior.
- Evaluación y benchmark de compactación: el modelo sirve como referencia dentro de la arena ctx_compress-3b-120k de Microtensor para comparar estrategias de compactación sobre el mismo dataset público.
- Preprocesado de datos para entrenamiento: los resúmenes estructurados pueden emplearse para construir datasets de sesiones compactadas destinados a otros ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `training/runs/` para los resultados sobre el conjunto de validación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para los pesos (3,2 B de parámetros × 2 bytes), más el coste de caché KV para contextos de hasta 120.000 tokens, que puede dominar el consumo total.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,2 GB para pesos; en 4 bits, en torno a 1,6 GB, siempre añadiendo la caché KV del contexto largo.
- GPU recomendadas: A100 40/80 GB o H100 para contextos cercanos a los 120.000 tokens; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos con holgura, pero el contexto máximo requiere planificación cuidadosa de la memoria.
- Cabe en GPU de consumo: sí, los pesos en bf16 caben en GPUs de 8-12 GB; el contexto completo de 120.000 tokens exige GPUs de 24 GB o superiores, o técnicas de atención eficiente.
- Opciones de despliegue: vLLM y TGI para servir con `AutoModelForCausalLM`; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,2 B | 120.000 tokens | Compactación de sesiones de agentes | microtensor-submission (other) | Hugging Face, 20 descargas |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | Apache 2.0 | Hugging Face, público |
| Modelos de compactación alternativos de la arena ctx_compress-3b-120k | no disponible | no disponible | Compactación de sesiones | no disponible | no disponible |

La comparación directa con otros modelos de compactación de sesiones no está disponible en la información proporcionada. El base granite-4.0-h-micro es el punto de referencia natural, pero se desconoce su rendimiento en esta tarea específica.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para producir resúmenes de compactación de nueve encabezados; su uso fuera de esa tarea producirá salidas de baja calidad.
- Licencia restrictiva: la licencia microtensor-submission (other) remite a los términos de microtensor.cloud; es necesario revisarlos antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación: al resumir sesiones largas, puede omitir detalles relevantes o introducir información no presente en la sesión original; conviene validar los resúmenes en flujos críticos.
- Idiomas soportados no documentados: se desconoce si el modelo mantiene el multilingüismo del base o si el ajuste lo ha restringido al inglés.
- Datos de entrenamiento sintéticos: los resúmenes objetivo fueron generados por scripts del autor a partir de etiquetas publicadas, lo que puede introducir sesgos sistemáticos en el estilo y contenido de los resúmenes.
- Sin benchmarks publicados: no hay cifras verificables de rendimiento en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Contexto máximo de 120.000 tokens: sesiones más largas quedan fuera de su ventana de diseño.
- Adopción muy baja (20 descargas, 0 likes) y repositorio reciente: menor garantía de mantenimiento y soporte comunitario.
- Tamaño del repositorio de 31,9 GB: incluye material de entrenamiento (`training/`) no destinado a inferencia, lo que aumenta el coste de descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfwasfmdpwkjglnpwngwg/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
- Receta de entrenamiento: `training/recipe.json` (dentro del repositorio)
- Resultados de validación: `training/runs/` (dentro del repositorio)
- Data card de entrenamiento: `training/data/data_card.md` (dentro del repositorio)
