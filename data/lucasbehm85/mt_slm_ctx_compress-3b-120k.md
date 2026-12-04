# lucasbehm85/mt_slm_ctx_compress-3b-120k

## Resumen

`lucasbehm85/mt_slm_ctx_compress-3b-120k` es un modelo especializado en compactación de sesiones de agentes de codificación, desarrollado por el usuario lucasbehm85 para el arena `ctx_compress-3b-120k` de Microtensor. El modelo lee la transcripción completa de una sesión de agente (hasta 120.000 tokens, renderizada de forma canónica dentro de etiquetas `session`) y produce un resumen estructurado de compactación con nueve encabezados fijos, respetando un presupuesto de tokens determinado.

Se trata de un ajuste fino del modelo `0pentensor/mt_slm_ctx_compress-3b-120k` (checkpoint 180 de 240), que a su vez deriva de `ibm-granite/granite-4.0-h-micro`. A pesar de la nomenclatura "3b" del identificador, el modelo tiene 1.996.019.456 parámetros reales en safetensors bf16, es decir, por debajo de los 2.000 millones. La arquitectura declarada es `granitemoehybrid`, lo que indica una mezcla híbrida de expertos y mecanismos de atención propios de la familia Granite 4.0.

Su relevancia es acotada pero concreta: resuelve el problema de la compactación de contexto en agentes de codificación de larga duración, donde la ventana de contexto se agota y es necesario resumir el estado de la sesión sin perder información operativa. El modelo no es de propósito general: está entrenado y evaluado contra un grader oficial de un arena específico, con decodificación greedy y un máximo de 3.072 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (herencia de IBM Granite 4.0 H Micro) |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (sesión de agente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), enlace a términos de Microtensor |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, etiquetado como `granitemoehybrid`, lo que sugiere una arquitectura híbrida con componentes de mezcla de expertos y atención, aunque la model card no detalla la configuración interna de capas, número de expertos ni mecanismo exacto de atención. El ajuste se realizó sobre el modelo `0pentensor/mt_slm_ctx_compress-3b-120k` en el checkpoint `14c0791`, con un entrenamiento de 240 pasos del cual se publica el checkpoint 180. Según la model card, los tensores y ficheros son idénticos al modelo de partida, con la atención de la capa 5 sin modificar.

El entrenamiento se orientó a sesiones largas de agentes de codificación. El modelo recibe la sesión renderizada dentro de etiquetas `session` y genera un resumen de compactación con nueve encabezados, con decodificación greedy, un máximo de 3.072 tokens nuevos y parada en el token `<|end_of_text|>`. La model card referencia artefactos de trazabilidad del entrenamiento (`training/recipe.json`, `training/data/sources.json`, `training/runs/*/metrics.jsonl` y `training/finetune.json`) que documentan linaje, fuentes de datos, métricas por ejecución y la configuración de la etapa de ajuste fino, aunque no se proporcionan en el texto disponible los detalles cuantitativos del dataset (número de tokens, composición ni uso de RLHF/DPO).

## Capacidades

- Compactación de sesiones de agentes de codificación: lee una sesión completa de hasta 120.000 tokens y genera un resumen estructurado con nueve encabezados dentro de un presupuesto de tokens.
- Manejo de contexto largo: diseñado específicamente para entradas de decenas de miles de tokens (el conjunto de evaluación principal se filtra a elementos de 40.000 tokens o más).
- Generación estructurada: produce secciones con encabezados canónicos, lo que facilita el parseo posterior por parte de un agente.
- Decodificación determinista: el flujo recomendado es greedy, lo que reduce variabilidad en producción.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Compactación de contexto en agentes de codificación de larga duración: cuando una sesión supera la ventana del modelo principal, este modelo resume el estado (objetivos, cambios realizados, pendientes) en nueve secciones, permitiendo continuar la tarea con un contexto reducido y estructurado.
- Traspaso de sesión entre agentes o entre turnos: el resumen con encabezados fijos sirve como memoria intermedia que un agente orquestador puede inyectar en el prompt del siguiente paso sin arrastrar 120.000 tokens.
- Integración en pipelines de CI/CD de agentes: el modelo puede ejecutarse como paso previo a la invocación de un modelo mayor, reduciendo coste de tokens y latencia en cada iteración del bucle agéntico.
- Evaluación y benchmarking interno de compactadores: al estar alineado con el grader oficial del arena `ctx_compress-3b-120k`, sirve como referencia para comparar estrategias de resumen de sesiones.
- Registro y auditoría de sesiones: el resumen estructurado puede almacenarse como traza legible de lo ocurrido en una sesión larga, útil para revisión posterior por parte de un equipo de desarrollo.
- Prototipado de memorias de agente: investigadores que trabajen en memoria episódica de agentes pueden usar el modelo como componente de compresión de historial antes de almacenarlo en una base de datos vectorial o en un fichero de estado.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una RTX 4090 con la configuración del motor del arena y el grader oficial:

| Test | Modelo de partida | Este modelo |
|---|---|---|
| 299 originales de dev que cumplen la regla de ítems ocultos (>= 40K tokens): recall limpio | - | 0.970 |
| Mismos 299: bucles / encabezados omitidos | - | 3 / 0 |
| Conjunto H (100 originales + gemelos): recall limpio | 0.927 | 0.962 |
| Runner oficial, 200 ítems de dev (scoring del validador): rank / cinco condiciones / puntuación de sistema con nuestro harness | 0.984 / pass / 0.549 | 0.988 / pass / 0.542 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos (1.996 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; con contextos de 120.000 tokens la KV cache puede dominar el consumo y requerir GPUs con 24 GB o más.
- GPU recomendadas: RTX 4090 (la model card reporta evaluaciones en esta GPU), A100 y H100 para despliegues con concurrencia o contextos máximos.
- Cabe en GPU de consumo: sí, en bf16 los pesos caben en GPUs de 8-12 GB, pero el contexto largo exige más memoria; cuantizaciones adicionales no están documentadas.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors compatible con transformers, es desplegable con vLLM, TGI o llama.cpp previa conversión a GGUF (no confirmada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este modelo | 1.996.019.456 | 120.000 tokens de entrada | microtensor-submission | Compactación de sesiones de agente |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible | no disponible en la información | Modelo base de propósito general |
| 0pentensor/mt_slm_ctx_compress-3b-120k | no disponible en la información | 120.000 tokens (arena) | no disponible en la información | Compactación de sesiones (modelo de partida) |

No se dispone de datos de benchmarks comparables con modelos de la misma categoría fuera del arena.

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado para generación general, código, matemáticas ni conversación abierta; su rendimiento fuera de la tarea de compactación no está documentado.
- Riesgo de bucles en la generación: la propia evaluación reporta 3 casos de bucles sobre 299, lo que exige control de parada y validación del formato de salida en producción.
- Dependencia del formato: espera la plantilla del arena, renderizado canónico dentro de etiquetas `session` y parada en `<|end_of_text|>`; desviarse de este formato puede degradar el resultado.
- Licencia `microtensor-submission` con términos externos: es necesario revisar el enlace de Microtensor antes de cualquier uso comercial.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento en castellano u otros idiomas distintos del de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Trazabilidad parcial: los artefactos de entrenamiento se referencian pero no se detallan en el texto disponible, lo que dificulta auditar la composición del dataset.
- Contexto de 120.000 tokens: aunque el modelo lo soporta, la memoria necesaria para la KV cache en producción puede ser elevada y limitar el despliegue en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/lucasbehm85/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo de partida: https://huggingface.co/0pentensor/mt_slm_ctx_compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
