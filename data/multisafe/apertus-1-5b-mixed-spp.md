# multisafe/apertus-1.5b-mixed-spp

## Resumen

`multisafe/apertus-1.5b-mixed-spp` es un conjunto de checkpoints de investigación derivados de `swiss-ai/Apertus-v1.1-1.5B`, un modelo base de 1,5B parámetros con soporte multilingüe (inglés, francés, turco y árabe). El autor, multisafe, lo publica como experimento de "midtraining" controlado: dos brazos de entrenamiento que leen los mismos artículos marcados y texto adicional de FineWeb filtrado por seguridad, donde uno predice el texto del artículo y el otro aprende a predecir reflexiones guiadas por una constitución.

El interés técnico está en que se trata de un experimento reproducible con estado de reinicio completo (optimizador, scheduler y estados del generador aleatorio), pensado para estudiar el efecto del entrenamiento sintético con personas sobre la seguridad y el comportamiento del modelo. El repositorio describe el plan de entrenamiento, no resultados finales: los checkpoints son previos al ajuste por instrucciones y, según la propia model card, pueden producir texto inseguro o inexacto.

La licencia es Apache 2.0 y los pesos están pensados para cargarse desde subcarpetas concretas mediante la API de Transformers, fijando la revisión del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Apertus v1.1 1.5B; detalles no disponibles en la información proporcionada) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), francés (fr), turco (tr), árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente (se indica compatibilidad con Transformers y subcarpetas de checkpoint) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `swiss-ai/Apertus-v1.1-1.5B` (revisión `dbe8919b2f0389888bada6b3a19e81e0ef4286c1`). Sobre esa base se ejecuta un experimento de midtraining con dos brazos emparejados que leen el mismo corpus: artículos marcados (que incluyen material inseguro) más texto adicional de FineWeb filtrado por seguridad. El brazo "plain" predice el texto del artículo; el brazo "reflections" aprende a predecir reflexiones guiadas por una constitución sobre los artículos marcados.

El plan de entrenamiento contempla 2 epochs con hitos de pasos de optimizador en cada brazo: 2.187 pasos para 0,5 epochs, 4.374 para 1,0, 6.561 para 1,5 y 8.748 para 2,0. Cada checkpoint se organiza en carpetas con el patrón `<plan SHA-256>/<plain o reflections>/checkpoint-<step>/` y se acompaña de un manifiesto de reinicio verificado (`restart.json`). El bucket de checkpoints contiene el estado completo de reinicio, incluidos optimizador, scheduler y estados del generador aleatorio. No se indican en la ficha datos sobre número de tokens de entrenamiento, composición exacta del dataset, RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto autoregresiva en inglés, francés, turco y árabe.
- Modelo base sin ajuste por instrucciones: no es un asistente conversacional afinado.
- Predicción de texto y de reflexiones guiadas por constitución en el contexto del experimento.
- No se documentan herramientas (tool calling), capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Punto de partida para investigación sobre entrenamiento con personas sintéticas y su impacto en seguridad.

## Casos de uso

- Investigación sobre seguridad en LLM: comparar los brazos "plain" y "reflections" para medir cómo el entrenamiento con reflexiones guiadas por constitución afecta a la generación de contenido inseguro frente a la predicción directa de artículos marcados.
- Reproducibilidad de experimentos de midtraining: usar los manifiestos `restart.json` y el bucket de checkpoints para reanudar o auditar el entrenamiento desde un paso concreto.
- Análisis de sesgo multilingüe: evaluar el comportamiento del modelo base en inglés, francés, turco y árabe sobre el mismo corpus de seguridad.
- Estudio de degradación por sobreentrenamiento: comparar los hitos de 0,5, 1,0, 1,5 y 2,0 epochs para medir la evolución de la perplejidad y de las métricas de seguridad.
- Línea base para posteriores ajustes por instrucciones: los checkpoints previos al SFT sirven como punto de partida controlado en pipelines de investigación.
- Evaluación de corpus sintético: analizar si el esquema de personas sintéticas mejora la generalización frente a texto plano en tareas de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3-4 GB para los 1,5B parámetros más activaciones y caché KV.
- Cuantización a 8 bits: aproximadamente 2 GB; a 4 bits: aproximadamente 1-1,5 GB (estimaciones orientativas, no publicadas por el autor).
- Cabe en GPU de consumo: tarjetas con 4 GB o más (por ejemplo RTX 3050, RTX 4060, RTX 4090) son suficientes en fp16; con cuantización puede ejecutarse incluso en GPUs de 2-4 GB.
- Despliegue: compatible con la API de Transformers, cargando la subcarpeta del checkpoint como `subfolder` y fijando la revisión del repositorio. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| multisafe/apertus-1.5b-mixed-spp | 1,5B | No disponible | en, fr, tr, ar | Apache 2.0 | Checkpoints de investigación previos a SFT |
| swiss-ai/Apertus-v1.1-1.5B | 1,5B | No disponible | No disponible | No disponible en la información proporcionada | Modelo base del que deriva |
| Otros modelos de ~1,5B multilingües | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparables en la información disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente de que estos checkpoints son previos al ajuste por instrucciones y pueden producir texto inseguro o inexacto.
- El conjunto de artículos marcados incluye material inseguro; el entrenamiento no garantiza comportamientos seguros.
- La model card no reclama ninguna conclusión sobre la seguridad del modelo ni sobre la finalización del entrenamiento: describe el plan.
- Un bucket de checkpoints subido parcialmente no constituye por sí solo un checkpoint completo; debe verificarse cada archivo con `restart.json`.
- No hay evidencia publicada de rendimiento, benchmarks ni evaluación de sesgos en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo no está destinado a producción sin un ajuste y una evaluación posteriores.
- Debe cargarse especificando la subcarpeta del checkpoint y fijando la revisión del repositorio para evitar estados inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/multisafe/apertus-1.5b-mixed-spp
- Archivos y versiones: https://huggingface.co/multisafe/apertus-1.5b-mixed-spp/tree/main
- Bucket de checkpoints: https://huggingface.co/buckets/multisafe/apertus-1.5b-mixed-spp-checkpoints
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-1.5B/tree/dbe8919b2f0389888bada6b3a19e81e0ef4286c1
