# defqon-1/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino del modelo base ibm-granite/granite-4.0-h-micro, desarrollado por el usuario defqon-1 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo especializado en compresión de contexto: recibe sesiones de agente de programación de hasta 120.000 tokens y produce un resumen de compactación estructurado en nueve secciones. El modelo no es un asistente conversacional general, sino una herramienta de un solo propósito integrada en el ecosistema Microtensor, concretamente en la arena `ctx_compress-3b-120k`.

El ajuste se realizó mediante LoRA fusionado a bf16 sobre el checkpoint `d5f01a3ea75f088947be3aae039f4ad52837dfde` de Granite 4.0 H Micro, utilizando el split de entrenamiento del dataset `microtensor-io/ctx-compress-3b-120k`. Con 3.191.396.096 parámetros totales y un repositorio de 6,4 GB, el modelo mantiene la arquitectura híbrida GraniteMoEHybrid del original, aunque no se especifican los parámetros activos en la información disponible.

Su relevancia es acotada pero concreta: resuelve el problema de gestionar ventanas de contexto largas en agentes de código, donde el historial de una sesión puede desbordar la ventana del modelo principal. En lugar de truncar, este modelo condensa la sesión en un resumen con estructura fija que puede reinyectarse en el contexto. Está pensado para decodificación greedy con el prompt propio de la arena, no para uso genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (hereda de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (sesión de entrada que el modelo procesa y compacta) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoEHybrid del base ibm-granite/granite-4.0-h-micro, una mezcla de expertos híbrida de IBM. El ajuste fino se aplicó mediante LoRA y posteriormente se fusionó a bf16, de modo que los pesos publicados son los del modelo resultante sin adaptadores separados. La información disponible no detalla la composición exacta de la arquitectura, el número de expertos ni los parámetros activos por token.

El entrenamiento utilizó el split de entrenamiento del dataset `microtensor-io/ctx-compress-3b-120k`, con la receta documentada en `training/recipe.json` y el registro de métricas en `training/runs/r5/metrics.jsonl`. La tarea es de compresión de contexto: dada una sesión de agente de programación de hasta 120.000 tokens, el modelo genera un resumen de compactación con nueve encabezados fijos. La inferencia en la arena emplea el prompt propio `slm_prompt` con decodificación greedy. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Compresión de contexto: lee sesiones de agente de programación de hasta 120.000 tokens y emite un resumen estructurado en nueve encabezados.
- Resumen estructurado: el formato de salida sigue un esquema fijo de nueve secciones definido por la arena.
- Procesamiento de contexto largo: diseñado específicamente para entradas que superan la ventana típica de modelos conversacionales.
- Decodificación greedy: el flujo previsto utiliza el prompt `slm_prompt` de la arena con decodificación determinista.
- Herencia del base Granite 4.0 H Micro: conserva las capacidades generales del modelo original, aunque el ajuste está orientado a la tarea de compactación.
- Tool calling, agentes multi-paso, visión, audio y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Compactación de sesiones de agente de código: cuando el historial de una sesión supera la ventana del modelo principal, este modelo lo resume en nueve secciones para reinyectarlo como contexto reducido.
- Memoria a largo plazo en asistentes de programación: condensar sesiones largas en un resumen persistente que se recupere en turnos posteriores sin arrastrar los 120k tokens completos.
- Pipeline de resumen previo en entornos de CI: integrar el modelo como paso que comprime logs o trazas de sesión antes de pasarlas a un modelo mayor, reduciendo el coste de tokens de entrada.
- Evaluación en la arena Microtensor: el modelo está pensado para participar en la tarea `ctx_compress-3b-120k`, donde se compara su calidad de compactación con otros modelos.
- Gestión de contexto en herramientas de edición asistida: resumir la conversación acumulada entre el desarrollador y el asistente para mantener coherencia sin exceder límites de contexto.
- Investigación sobre compresión de contexto: servir como referencia reproducible para estudiar cómo un modelo de 3B se comporta en tareas de compactación con prompts estructurados y decodificación greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más memoria para el estado de activaciones y la caché KV, que con entradas de hasta 120.000 tokens puede crecer de forma significativa.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB para pesos, más caché KV.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,6 GB para pesos, más caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, modelos como RTX 4090, A100 o H100 podrían alojar los pesos, pero la ventana de 120k tokens condiciona la memoria real necesaria.
- Cabe en GPU de consumo: probablemente sí para los pesos en cuantización de 4 u 8 bits, pero la caché KV para 120k tokens puede exceder la VRAM de tarjetas de consumo.
- Opciones de despliegue: no se especifican en la información; al ser un modelo safetensors con arquitectura GraniteMoEHybrid, requeriría frameworks compatibles con dicha arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3.191.396.096 | 120.000 tokens de entrada | Compresión de contexto | apache-2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | apache-2.0 | Hugging Face |
| Alternativas especializadas en compresión de contexto | no disponible | no disponible | Compresión de contexto | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para una única tarea de compactación con un prompt y un esquema de salida concretos; su uso fuera de ese flujo no está validado.
- Dependencia del prompt de la arena: el rendimiento está ligado al `slm_prompt` propio de Microtensor y a la decodificación greedy; otros prompts pueden degradar la calidad del resumen.
- Riesgo de alucinación: al ser un modelo generativo de resumen, puede introducir información no presente en la sesión original o omitir detalles relevantes.
- Contexto de 120k tokens: procesar entradas tan largas exige memoria considerable para la caché KV y puede no ser viable en hardware de consumo.
- Idiomas: no se especifican los idiomas soportados; no hay garantía de calidad multilingüe.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base general puede heredar los del original.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Madurez: el modelo tiene 20 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/defqon-1/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
