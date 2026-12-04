# JokerJorkerJoke/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado del modelo base `ibm-granite/granite-4.0-h-micro`, desarrollado por el usuario JokerJorkerJoke para la arena de compactación de contexto de Microtensor (`ctx_compress-3b-120k`). Su función concreta es leer sesiones de agentes de programación de hasta 120.000 tokens y producir un resumen de compactación estructurado en nueve encabezados, respetando un presupuesto de tokens determinado. No es un modelo de propósito general, sino una herramienta de un solo cometido orientada a pipelines de agentes.

A pesar del sufijo "3b" en su nombre, el modelo cuenta con 1.996.019.456 parámetros reales en safetensors (aproximadamente 2B), en precisión bf16. Hereda la arquitectura `granitemoehybrid` del modelo base de IBM, aunque el ajuste se ha realizado sobre un checkpoint intermedio (`0pentensor/sn129-ctx-compress-granite-2b-s7-final`, paso 180 de 240), podado por debajo de 2B de parámetros. La capa de atención del nivel 5 se mantiene sin cambios respecto al modelo de partida.

Su relevancia es acotada pero específica: demuestra que un modelo pequeño (sub-2B) puede alcanzar una tasa de acierto del 100% en tareas de compactación de contexto de agentes largos, con una recall limpia de 0,9704 sobre originales y 0,9761 sobre gemelos, según la evaluación local del autor con el grader oficial de la arena. Es un caso de estudio de especialización extrema sobre un modelo base pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (MoE híbrida, heredada de Granite 4.0 H Micro) |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (sesión de agente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission) |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Checkpoint de partida | 0pentensor/sn129-ctx-compress-granite-2b-s7-final (paso 180/240) |
| Salida máxima | 3.072 tokens nuevos |
| Decodificación | greedy |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del modelo base de IBM, una combinación de mezcla de expertos (MoE) con componentes híbridos. El ajuste fino se realizó sobre el checkpoint `0pentensor/sn129-ctx-compress-granite-2b-s7-final` en el paso 180 de 240, un modelo ya podado por debajo de 2B de parámetros. Los tensores y ficheros son idénticos a los del modelo de partida, con la excepción de la capa de atención del nivel 5, que se mantiene sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en esta etapa.

La innovación principal del modelo no está en la arquitectura, sino en su especialización: está entrenado para procesar sesiones de agentes de programación renderizadas canónicamente dentro de etiquetas `session` y generar un resumen de compactación con nueve encabezados dentro de un presupuesto de tokens. El prompt utilizado es la plantilla de la arena, con decodificación greedy, un máximo de 3.072 tokens nuevos y parada en `<|end_of_text|>`. El registro de entrenamiento se documenta en `training/recipe.json` (linaje), `training/data/sources.json`, `training/runs/*/metrics.jsonl` y `training/finetune.json` (etapa de ajuste, configuración y log de validación).

## Capacidades

- Compactación de sesiones de agentes de programación: lee sesiones de hasta 120.000 tokens y genera un resumen estructurado en nueve encabezados.
- Procesamiento de contexto largo: ventana de entrada de hasta 120.000 tokens, adecuada para sesiones de agente extensas.
- Generación de resúmenes con presupuesto de tokens controlado: salida limitada a 3.072 tokens nuevos.
- Decodificación determinista: el uso de decodificación greedy garantiza reproducibilidad en la compactación.
- Especialización en un único dominio: no está diseñado para generación de texto general, código, matemáticas ni visión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; su rol es como componente dentro de un pipeline de agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales: etiquetas `session` para el renderizado canónico de la sesión de entrada.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo lee una sesión completa de hasta 120.000 tokens y genera un resumen en nueve encabezados que permite al agente continuar tras alcanzar el límite de contexto, con una tasa de acierto del 100% en la evaluación del autor.
- Gestión de memoria a largo plazo en asistentes de código: integrado en un pipeline de agente, se invoca cuando la ventana de contexto se llena para producir un resumen compacto que sustituya a la sesión original, manteniendo la información relevante.
- Reducción de costes de inferencia en agentes: al sustituir sesiones largas por resúmenes de hasta 3.072 tokens, reduce el número de tokens procesados en turnos posteriores por el modelo principal del agente.
- Pipeline de CI/CD para agentes autónomos: el modelo puede ejecutarse como paso de compactación entre iteraciones de un agente que opera sobre repositorios, garantizando que el contexto se mantiene dentro de los límites del modelo principal.
- Evaluación y benchmarking de compactación de contexto: sirve como referencia para comparar estrategias de compactación en la arena `ctx_compress-3b-120k`, dado que su evaluación se realizó con el grader oficial.
- Despliegue en hardware de consumo: con menos de 2B de parámetros en bf16 (aproximadamente 4 GB de pesos), puede ejecutarse en una RTX 4090, como demuestra la evaluación local del autor, lo que facilita su integración en entornos de desarrollo locales.
- Investigación sobre especialización de modelos pequeños: caso de estudio de cómo un modelo sub-2B ajustado puede superar a su modelo de partida en una tarea concreta (recall limpia de 0,9629 a 0,9704 en originales).

## Benchmarks y rendimiento

Evaluación local del autor en RTX 4090 con la configuración del motor de la arena y el grader oficial:

| Test (RTX 4090, grader oficial) | Modelo de partida s7-final | Este modelo |
|---|---|---|
| 100 originales largos de dev (>= 40K tokens) + gemelos: recall limpia | 0,9629 | 0,9704 |
| Mismo conjunto: recall limpia en gemelos | 0,9653 | 0,9761 |
| Mismo conjunto: bucles / encabezados omitidos | 1 / 0 | 0 / 0 |
| Mismo conjunto: tasa de aprobación originales / gemelos | 99% / 99% | 100% / 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para los pesos en bf16; el contexto de 120.000 tokens requiere memoria adicional para la caché KV, que puede elevar el requisito de forma significativa según la implementación.
- GPU recomendadas: RTX 4090 (validada por el autor en la evaluación local); A100 y H100 para despliegues con contexto máximo y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 y probablemente en GPUs con 8 GB o más de VRAM para contextos moderados; el contexto completo de 120.000 tokens puede requerir más memoria.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors en bf16, es compatible con frameworks de inferencia estándar (vLLM, TGI, transformers), aunque no se confirma soporte explícito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 1.996.019.456 | 120.000 tokens de entrada | Compactación de sesiones de agente | other (microtensor-submission) | Hugging Face |
| 0pentensor/sn129-ctx-compress-granite-2b-s7-final | ~2B (podado) | no disponible | Compactación de sesiones de agente | no disponible | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Propósito general | no disponible | Hugging Face |

El modelo de partida (`s7-final`) es la comparación más directa: este ajuste mejora su recall limpia de 0,9629 a 0,9704 en originales y de 0,9653 a 0,9761 en gemelos, y elimina los bucles y encabezados omitidos. El modelo base de IBM es de propósito general y no está especializado en compactación de contexto.

## Limitaciones y advertencias

- Especialización extrema: el modelo está diseñado exclusivamente para la tarea de compactación de sesiones de agentes en la arena `ctx_compress-3b-120k`; no es adecuado para generación de texto general, código, matemáticas ni otras tareas.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor (`https://www.microtensor.cloud/terms`); es necesario revisar las condiciones de uso comercial antes de cualquier despliegue en producción.
- Idiomas soportados: no disponibles; no se confirma soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de resumen de sesiones largas, la omisión o distorsión de información relevante es un riesgo inherente.
- Dependencia del formato de entrada: requiere el renderizado canónico de la sesión dentro de etiquetas `session` y la plantilla de prompt de la arena; desviarse de este formato puede degradar el rendimiento.
- Contexto máximo: la ventana de 120.000 tokens está validada para la tarea, pero el coste de memoria de la caché KV en contextos completos puede ser elevado.
- Trazabilidad limitada: con 17 descargas y 0 likes, el modelo tiene poca validación externa; los resultados provienen de la evaluación local del autor con el grader oficial.
- Sin datos de benchmarks estándar: no se han publicado resultados en MMLU, HumanEval, GSM8K ni similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JokerJorkerJoke/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Checkpoint de partida: https://huggingface.co/0pentensor/sn129-ctx-compress-granite-2b-s7-final
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
