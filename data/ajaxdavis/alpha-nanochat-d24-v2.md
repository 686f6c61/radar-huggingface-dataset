# ajaxdavis/alpha-nanochat-d24-v2

## Resumen

`alpha-nanochat-d24-v2` es un modelo base de tipo GPT entrenado desde cero por ajaxdavis (Thomas Davis) siguiendo la receta del speedrun de nanochat de Andrej Karpathy. Se trata de un transformer denso de 1.384.122.122 parámetros (configuración d24 de nanochat) entrenado sobre 5.838.471.168 tokens del dataset ClimbMix (170 shards) durante 5.568 pasos, con productos de matriz en FP8 y optimizadores Muon + AdamW.

Su relevancia es doble. Por un lado, es la repetición corregida de un entrenamiento anterior (`ajaxdavis/alpha-nanochat-d24`) cuyo backward en FP8 tenía un defecto de direccionamiento de gradientes; la corrección reduce la pérdida final de 2.456 a 2.346 nats por token. Por otro, todo el entrenamiento se ejecutó con un compilador propio, Alpha, que genera código máquina sm_90 sin runtime de CUDA, NCCL ni PyTorch en la ruta de entrenamiento, lo que lo convierte en una demostración reproducible de entrenamiento de un LLM de 1.4B en dos H100 SXM en 6 horas y 30 minutos.

Es un modelo base: continúa texto, no sigue instrucciones. Para conversación existe un fine-tune SFT separado. El modelo también se publica bajo el nombre Otranto 1.4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (configuración d24 de nanochat) |
| Parametros totales | 1.384.122.122 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo de 4,2 GB; presumiblemente safetensors en bf16/fp8, sin confirmar) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; repo de 4,2 GB |

## Arquitectura y entrenamiento

Modelo transformer denso de 24 capas en la configuración d24 de nanochat, con inicialización propia de nanochat y tokenizador propio de nanochat (el mismo del primer run, con hashes verificados). El entrenamiento usó 170 shards de `karpathy/climbmix-400b-shuffle`, 5.568 pasos de 2²⁰ tokens cada uno (5.838.471.168 tokens en total), con productos de matriz en FP8 y optimizadores Muon + AdamW. La ejecución se hizo en 2× H100 SXM en RunPod, con 2 ranks (uno por tarjeta) y 16 micro-lotes por paso, entre el 25 de noviembre de 2026 a las 07:50:44 y las 14:21:16 UTC (23.432 s, 6 h 30 min, una invocación ininterrumpida). Los pesos finales de ambos ranks son idénticos.

La innovación técnica principal es el entrenador: `run/ranks-retrain.elf`, compilado con Alpha (commit `021f1f4`), que emite código máquina sm_90 directamente sin CUDA runtime, NCCL ni PyTorch en la ruta de entrenamiento. Esta versión corrige el defecto del backward FP8 del primer run (issue `thomasdavis/alpha#372`), en el que tres de los planos de gradiente bfloat16 de cada bloque se direccionaban a medio tensor de distancia, mezclando dV, dq y el gradiente de entrada con otros tensores. Con la corrección, los gradientes del entrenador coinciden con el autograd de nanochat en un checkpoint entrenado (coseno 0,98–0,99 por cada matriz de bloque) y los primeros 348 pasos coinciden con el run de nanochat dentro de +0,006 nats por token.

## Capacidades

- Generación de texto y continuación de texto en inglés (modelo base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general limitados por su escala y presupuesto de entrenamiento (ver benchmarks).
- Capacidades de interpretabilidad: el modelo se usa en un programa de "knots" (direcciones en el residual stream asociadas a polos de conceptos) para medir lectura, empuje, guiado (steering) y edición de respuestas.
- No soporta tool calling ni function calling (es un modelo base).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Sin capacidades de visión, audio ni modo de pensamiento.
- Multilingüe: no; la model card declara únicamente inglés.
- Existe un fine-tune SFT (`ajaxdavis/alpha-nanochat-d24-v2-sft`) para uso conversacional.

## Casos de uso

- Investigación en interpretabilidad: el modelo está diseñado para experimentos de "knots" sobre el residual stream (medir AUC de lectura de un concepto, empuje de predicciones, steering con coste de fluidez fijo de 0,40 nats por token y edición de respuestas sobre una entidad). Su tamaño de 1.4B permite ejecutar estos experimentos en CPU.
- Reproducción de recetas de entrenamiento: sirve como referencia para validar entrenadores alternativos (Alpha) comparando curvas de pérdida y gradientes contra el autograd de nanochat.
- Punto de partida para fine-tuning: al ser un base model con licencia MIT, se puede ajustar con SFT o DPO para tareas concretas en inglés sin restricciones comerciales.
- Evaluación de compiladores de kernels: el par de runs (con y sin el defecto FP8) permite estudiar el impacto de errores de gradiente en la convergencia (diferencia de 0,11–0,14 nats por token en las ventanas intermedias).
- Generación de texto de continuación en demos ligeras: el Space base sirve el modelo en CPU gratuita para completar texto, útil para pruebas rápidas de prompts.
- Estudio de escalado y presupuesto de datos: con ratio datos:parámetros de 8 y 5.568 pasos, es un caso de estudio de qué rendimiento se obtiene con ~5.800M tokens en un modelo de 1.4B.
- Benchmarking de infraestructura: el run completo en 2× H100 SXM en 6,5 h sirve como referencia de throughput para entrenamiento de modelos de ~1.4B.

## Benchmarks y rendimiento

Resultados publicados en la model card (el CORE del modelo base v2 no se ha ejecutado; los valores de chat_eval corresponden al fine-tune SFT):

| Evaluación | v2 | Primer run |
|---|---|---|
| Pérdida de entrenamiento, último paso (nats/token) | 2,346 | 2,456 |
| Texto held-out, bits por byte (batería de knots) | 1,034 | 1,061 |
| nanochat `base_eval` CORE | no ejecutado | 0,2089 |
| nanochat `chat_eval` ARC-Easy | 60,44% | 48,70% |
| nanochat `chat_eval` ARC-Challenge | 49,57% | 38,91% |
| nanochat `chat_eval` MMLU | 36,22% | 33,34% |
| nanochat `chat_eval` HumanEval | 11,59% | 10,37% |
| nanochat `chat_eval` SpellingBee | 100,00% | 99,22% |

Medias de ventana de pérdida (nats/token), v2 frente al primer run:

| Pasos | Este run | Primer run | Diferencia |
|---|---|---|---|
| 1–100 | 5,6069 | 5,6548 | -0,0479 |
| 100–1.000 | 3,0485 | 3,1870 | -0,1384 |
| 1.000–3.000 | 2,6540 | 2,7818 | -0,1278 |
| 3.000–5.000 | 2,4588 | 2,5721 | -0,1133 |
| 5.000–5.568 | 2,3767 | 2,4875 | -0,1108 |

La media de los últimos 100 pasos es 2,366 (primer run: 2,478). El CORE del primer run (0,2089) queda por debajo del umbral de GPT-2 1.6B (0,2565). El CORE de v2 no se ha ejecutado porque requiere unos 220 millones de tokens (unos 35 minutos en una H100, semanas en CPU).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1,38B parámetros, en bf16 serían unos 2,8 GB de pesos; en FP8 unos 1,4 GB; en cuantizaciones de 4 bits, menos de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento usó 2× H100 SXM. Para inferencia no se especifican GPU; los Spaces oficiales se sirven en CPU gratuita.
- Cabe en GPU de consumo: no confirmado, pero por tamaño (1,4B) es esperable que quepa en tarjetas con 4–8 GB de VRAM en cuantización baja.
- Opciones de despliegue: el autor publica Spaces en Hugging Face (base y chat) que funcionan en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Como referencia de entrenamiento, 5.838M tokens en 23.432 s en 2× H100 SXM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alpha-nanochat-d24-v2 | 1,38B | no disponible | MIT | Base, inglés, 5,84B tokens de entrenamiento |
| alpha-nanochat-d24 (primer run) | 1,38B | no disponible | MIT | Misma receta con defecto FP8; pérdida final 2,456 |
| GPT-2 1.6B (referencia citada) | 1,6B | 1.024 tokens | MIT | Umbral CORE 0,2565; el primer run de nanochat d24 quedó por debajo |
| Otranto 1.4B | 1,38B | no disponible | MIT | Mismo modelo con nombre nuevo (`ajaxdavis/otranto-1.4b`) |

No se dispone de comparativas con otros modelos de 1.4B en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones; para conversación hay que usar el fine-tune SFT.
- Solo inglés; no hay soporte multilingüe declarado.
- Rendimiento bajo en tareas de conocimiento y código: MMLU 36,22% y HumanEval 11,59% en el fine-tune; el base es previsiblemente peor.
- El CORE del modelo base v2 no se ha medido; el del primer run (0,2089) está por debajo del umbral de GPT-2 1.6B.
- Riesgo de alucinación alto por escala y presupuesto de datos (~5,8B tokens, ratio datos:parámetros de 8).
- La longitud de contexto no está documentada; no asumir ventanas largas.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantías de calidad para producción.
- El proyecto se apoya en un compilador propio (Alpha) y en la receta nanochat; la reproducibilidad depende de commits concretos (`a825e63`, `021f1f4`).
- Los Spaces oficiales duermen tras 48 horas sin visitas y tardan uno o dos minutos en despertar.
- El modelo se publica con dos nombres (alpha-nanochat-d24-v2 y Otranto 1.4B); conviene verificar cuál se usa en cada pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2
- Alias Otranto 1.4B: https://huggingface.co/ajaxdavis/otranto-1.4b
- Primer run: https://huggingface.co/ajaxdavis/alpha-nanochat-d24
- Fine-tune SFT: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2-sft
- Space base: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-base
- Space chat: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-chat
- Colección Alpha nanochat d24: https://huggingface.co/collections/ajaxdavis/alpha-nanochat-d24-6ada89a40d163e293d4ed764
- Repositorio nanochat: https://github.com/karpathy/nanochat
- Compilador Alpha: https://github.com/thomasdavis/alpha
- Issue del defecto FP8: https://github.com/thomasdavis/alpha/issues/372
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Evaluaciones del fine-tune: https://evals.blah.dev
