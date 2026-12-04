# diceofgod/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino especializado del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario diceofgod para la arena de competición "ctx_compress-3b-120k" de Microtensor. El modelo está diseñado para una tarea muy concreta: leer una sesión de agente de programación de hasta 122.880 tokens y generar un resumen de compactación estructurado en nueve encabezados. No es un modelo de propósito general, sino una herramienta de compresión de contexto para pipelines de agentes.

La arquitectura subyacente es GraniteMoEHybrid, un transformer híbrido que combina atención con capas Mamba (state space model), lo que le permite manejar contextos largos con un coste computacional menor que un transformer puro. El modelo tiene 3.191.396.096 parámetros totales y se distribuye en formato safetensors con un tamaño de repositorio de 19,1 GB.

Su relevancia es acotada pero específica: resuelve el problema de la compactación de sesiones largas en agentes de código, un cuello de botella habitual cuando las ventanas de contexto se llenan y es necesario resumir el estado de la conversación sin perder información crítica. La licencia es "other" bajo el nombre "microtensor-submission", lo que restringe su uso fuera del marco de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer híbrido con capas Mamba) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (según la tarea de la arena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (Apache 2.0, commit d5f01a3ea75f), un transformer híbrido que intercala atención con capas Mamba. Sobre esa base se aplicó un ajuste LoRA con r=64 y alpha=128, dirigido a las proyecciones de atención q/k/v/o, a la proyección de entrada de Mamba (in_proj) y a la MLP compartida. Los adaptadores se fusionaron en float32 y se guardaron en bf16, lo que explica el tamaño del repositorio.

El entrenamiento utilizó el split de train del dataset microtensor-io/ctx-compress-3b-120k, con objetivos construidos a partir de etiquetas (label-built targets) y sin modelo profesor. Es decir, no hay destilación: el modelo aprende directamente a producir el resumen de nueve encabezados a partir de las etiquetas del dataset. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La tarea está acotada a la compactación de sesiones de agente, no a un ajuste generalista.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agente de programación en un formato fijo de nueve encabezados.
- Lectura de contextos de hasta 122.880 tokens, gracias a la arquitectura híbrida con capas Mamba del modelo base.
- Compresión de estado de conversación multi-turno para agentes de código.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de compactación.
- No se documentan capacidades multilingües específicas; los idiomas soportados figuran como no disponibles.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Compactación de sesiones de agente de código: cuando una sesión de programación supera la ventana de contexto, el modelo lee la sesión completa (hasta 122.880 tokens) y emite un resumen estructurado en nueve encabezados que el agente puede usar como estado comprimido para continuar.
- Integración en pipelines de agentes autónomos: el modelo actúa como paso de "checkpoint" entre turnos, sustituyendo el historial completo por un resumen compacto y liberando espacio en la ventana de contexto.
- Herramientas de desarrollo asistido: un IDE o CLI de agente puede invocar este modelo para resumir sesiones largas de depuración o refactorización antes de continuar con la siguiente tarea.
- Evaluación en la arena Microtensor: el modelo está pensado para ser puntuado en la tarea ctx_compress-3b-120k, por lo que su caso de uso principal es la competición y la comparación de estrategias de compactación.
- Investigación sobre compresión de contexto: sirve como referencia para estudiar cómo un ajuste LoRA sobre un modelo híbrido Mamba puede especializarse en resumir sesiones largas sin modelo profesor.
- Prototipado de agentes con memoria limitada: en entornos donde el coste de mantener el historial completo es alto, el modelo permite reducir el estado a un resumen de tamaño fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV para contextos de hasta 122.880 tokens, que puede elevar el requisito muy por encima de los 6 GB.
- GPU recomendadas: para contexto completo de 122.880 tokens se recomienda A100 80 GB o H100; para contextos más cortos, una RTX 4090 (24 GB) o RTX A6000 (48 GB) puede ser suficiente.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) si se limita la longitud de contexto o se cuantiza, aunque no se documentan tipos de cuantización.
- Opciones de despliegue: al cargar con AutoModelForCausalLM, es compatible con frameworks estándar como vLLM, TGI o transformers; no se documenta soporte específico para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 122.880 tokens | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos de compactación de contexto de propósito general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de compactación de sesiones de agente; no es adecuado para generación de texto general, código o razonamiento fuera de ese formato.
- La licencia "microtensor-submission" (other) restringe el uso comercial; es necesario consultar los términos en el enlace de licencia antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un comportamiento correcto fuera del inglés o del idioma del dataset de entrenamiento.
- Riesgo de alucinación en los resúmenes generados: al tratarse de un modelo pequeño ajustado con etiquetas, puede omitir o distorsionar información crítica de la sesión original.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repositorio incluye un directorio training/ que forma parte del registro del archivo y no se puntúa; no debe confundirse con pesos utilizables.
- No se documentan tipos de cuantización ni herramientas de despliegue específicas, lo que limita las opciones de optimización en producción.

## Enlaces

- Hugging Face: https://huggingface.co/diceofgod/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
