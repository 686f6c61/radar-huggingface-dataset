# jacob361/mt_slm_ctx_compress-3b-120k

## Resumen

`jacob361/mt_slm_ctx_compress-3b-120k` es un modelo de lenguaje especializado en la compactación de sesiones de agentes de programación. Desarrollado por el usuario jacob361 para el arena `ctx_compress-3b-120k` de la plataforma Microtensor, parte del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, al que se le ha aplicado una poda estructural que reduce sus parámetros hasta 1.996.019.456 (aproximadamente 2B) y un ajuste fino completo posterior.

Su función es concreta: recibe la transcripción de una sesión de agente de código (hasta 120.000 tokens, renderizada de forma canónica dentro de etiquetas `session`) y genera un resumen de compactación estructurado en nueve secciones, respetando un presupuesto máximo de 3.072 tokens nuevos. Esto resuelve un problema recurrente en agentes de larga duración: la ventana de contexto se agota y es necesario condensar el historial sin perder información operativa relevante.

El modelo es relevante por su enfoque de especialización extrema sobre una arquitectura híbrida (Granite MoE Hybrid) podada, y por su licencia restringida a la competición Microtensor. No es un modelo de propósito general: está pensado para una tarea única y un entorno de evaluación concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (granitemoehybrid), podada estructuralmente |
| Parametros totales | 1.996.019.456 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (sesión de agente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), términos en microtensor.cloud/terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `ibm-granite/granite-4.0-h-micro`, una arquitectura híbrida de tipo MoE (granitemoehybrid). Sobre esa base se aplicó una poda estructural que reduce el MLP compartido de 8192 a 3328 unidades, dejando el modelo en 1.996.019.456 parámetros. La atención de la capa 5 se mantiene intacta, presumiblemente como referencia de procedencia ("provenance") según indica la model card. Tras la poda se realizó un ajuste fino completo.

El entrenamiento se documenta en artefactos del repositorio: `training/recipe.json`, `training/data/sources.json` y `training/runs/*/metrics.jsonl`. La revisión publicada corresponde a la transición de la etapa 5 a la etapa 7 final. El prompt de inferencia sigue la plantilla del arena, con decodificación greedy, un máximo de 3.072 tokens nuevos y parada en el token `<|end_of_text|>`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Compactación de sesiones de agentes de programación: lee una sesión completa (hasta 120.000 tokens) y produce un resumen estructurado en nueve secciones.
- Generación de resúmenes dentro de un presupuesto de tokens controlado (máximo 3.072 tokens nuevos).
- Procesamiento de contexto largo, adecuado para transcripciones extensas de interacciones agente-herramienta.
- Decodificación greedy determinista, orientada a la reproducibilidad en el arena.
- No se documentan capacidades de tool calling, visión, audio, agentes multi-paso ni multilingüismo más allá de lo que herede del modelo base.

## Casos de uso

- Compactación de historial en agentes de código de larga duración: cuando la sesión supera la ventana del agente principal, este modelo condensa el estado en un resumen de nueve secciones que puede reinyectarse como contexto.
- Evaluación en el arena Microtensor `ctx_compress-3b-120k`: el modelo está diseñado específicamente para esta competición, por lo que su uso principal es participar y medirse en dicho entorno.
- Investigación sobre poda estructural: sirve como caso de estudio de cómo una poda del MLP compartido (8192 a 3328) más un ajuste fino completo afecta a una tarea especializada.
- Reproducción de pipelines de compactación: los artefactos de entrenamiento (`recipe.json`, `sources.json`, `metrics.jsonl`) permiten replicar o auditar el proceso.
- Prototipado de resúmenes estructurados con presupuesto de tokens fijo, útil para diseñar esquemas de compactación en sistemas propios.
- Estudio de la preservación de información tras poda en arquitecturas híbridas MoE, comparando el rendimiento del modelo podado frente a la base completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente bf16/fp16): en torno a 4 GB para los pesos de ~2B parámetros, más el coste de la caché KV para contextos de hasta 120.000 tokens, que puede ser el factor dominante.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo con suficiente memoria para el contexto.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque el contexto largo de 120k tokens exige gestionar cuidadosamente la memoria de la caché KV.
- Opciones de despliegue: no se especifican en la información disponible (vLLM, llama.cpp, TGI, Ollama no confirmados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ~2B | 120k (entrada) | Compactación de sesiones | microtensor-submission |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Propósito general | no disponible |
| Otros modelos de compactación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de compactación de sesiones de agente su rendimiento no está documentado y probablemente sea limitado.
- Licencia restrictiva: `microtensor-submission` con términos en microtensor.cloud/terms; el uso comercial requiere revisar dichos términos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al resumir sesiones largas donde puede omitir o distorsionar detalles.
- La ventana de 120.000 tokens de entrada exige recursos de memoria considerables para la caché KV.
- Ausencia de benchmarks publicados impide evaluar su calidad frente a alternativas.
- El modelo se publica como participación en un arena; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jacob361/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia: https://www.microtensor.cloud/terms
