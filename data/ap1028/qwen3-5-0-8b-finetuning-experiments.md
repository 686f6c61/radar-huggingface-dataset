# AP1028/Qwen3.5-0.8B-FineTuning-Experiments

## Resumen

Repositorio experimental de ajuste fino sobre Qwen/Qwen3.5-0.8B, un checkpoint multimodal de tipo image-text-to-text (Qwen3_5ForConditionalGeneration) utilizado aquí en entrenamiento solo de texto. El autor, AP1028, documenta dos variantes: un checkpoint raíz entrenado únicamente con SFT (BF16) y una variante `kd/` que añade destilación de logits top-20 de un profesor Qwen4-35B-A3B-NVFP4. El modelo tiene 852.985.920 parámetros y un tamaño de repositorio de 3,4 GB.

El objetivo no es ofrecer un modelo listo para producción, sino un registro reproducible del proceso de tuning, incluidos los fallos (bucles de razonamiento, regresión en TruthfulQA, resultados planos en código). La relevancia actual reside en que documenta con datos concretos un flujo de SFT + destilación de logits sobre un modelo de menos de 1B parámetros, con evaluación detallada y advertencias explícitas sobre las limitaciones derivadas del hardware (2× RTX 2080 Ti de 22 GB) y del profesor cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), entrenado en modo solo texto; detalles internos no disponibles |
| Parámetros totales | 852.985.920 (aproximadamente 0,85B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para inferencia; entrenamiento limitado a 6K tokens (7K/8K provocaban OOM) |
| Tipos de cuantización | no disponible (checkpoint publicado en BF16; el profesor usó NVFP4) |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3.5-0.8B bajo el envoltorio multimodal Qwen3_5ForConditionalGeneration, aunque todo el entrenamiento fue solo de texto. El checkpoint raíz se entrenó con SFT durante una época sobre 17.878 ejemplos y 42,71M de tokens, con longitud máxima de 6K y formato thinking. El checkpoint `kd/` añadió destilación de logits top-20 sobre 2.263 ejemplos y 7,93M de tokens.

El profesor fue Qwen4-35B-A3B-NVFP4 (35B totales, 3B activos), servido con vLLM y paralelismo tensorial 2, pesos NVFP4, decodificación especulativa DFlash2, caché KV en FP8 y contexto nominal de 1M. La generación del profesor se realizó con `reasoning_effort="low"` y hasta 6.144 tokens nuevos por prompt; de 8.100 prompts se obtuvieron 1.477 trazas utilizables tras descartar las que superaban 6K. El entrenamiento corrió en 2× RTX 2080 Ti de 22 GB (SM75) con autocast FP16 y GradScaler inicializado a 1.0, dado que Turing no soporta BF16 de forma nativa. Se descartaron 5.573 ejemplos de más de 6K, la mayoría de OpenCodeReasoning, por lo que todos los datos de SFT y del profesor tienen contexto corto. Los datasets citados incluyen Jackrong/DeepSeek-V4-Distill-8000x, nohurry/Opus-4.6-Reasoning-3000x-filtered, open-r1/OpenR1-Math-220k, nvidia/OpenCodeReasoning, HuggingFaceTB/smol-smoltalk, HuggingFaceH4/no_robots, AI-MO/NuminaMath-CoT y allenai/sciq.

## Capacidades

- Generación de texto y conversación en inglés con formato thinking (etiquetas think en las trazas).
- Razonamiento aritmético y matemático de cadena de pensamiento, con mejora notable en GSM8K tras SFT.
- Generación de código (HumanEval, MBPP) y SQL agéntico (Spider), con mejora sustancial en este último gracias al checkpoint `kd/`.
- Soporte declarado de text-generation y endpoints_compatible en el Hub.
- Capacidad multimodal declarada por el modelo base (image-text-to-text), aunque no se ejercitó en este ajuste.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Investigación reproducible sobre destilación de logits: el repositorio incluye `recipe/` con scripts y argumentos exactos, y `eval/` con resúmenes y modos de fallo, lo que permite replicar y auditar el experimento en modelos de menos de 1B parámetros.
- Evaluación comparativa de SFT frente a SFT + KD: útil para medir el efecto del top-20 logit distillation en un estudiante pequeño, comparando las cifras de GSM8K, HumanEval y Spider entre las dos variantes.
- Generación de SQL para consultas analíticas sencillas: el checkpoint `kd/` alcanza un 29,0% en Spider frente al 7,0% del base, lo que lo convierte en un punto de partida para pipelines de generación de SQL en tareas limitadas de contexto.
- Prototipado de resolución matemática de nivel escolar: GSM8K pasa del 30,0% al 60,5% con SFT, adecuado para pruebas de razonamiento en entornos con presupuesto de VRAM reducido.
- Estudio de regresiones por ajuste fino: la caída consistente de 1,5-1,8 puntos en TruthfulQA sirve como caso de estudio de alineación y veracidad en modelos pequeños.
- Base para experimentos de thinking mode: el modelo explora razonamiento de cadena de pensamiento, y sus bucles documentados sirven para investigar técnicas de control de longitud de razonamiento.
- Punto de partida para ajustes de dominio en inglés con presupuesto de hardware bajo: cabe en GPU de consumo con cuantización y se puede adaptar con datasets propios de menos de 6K tokens.

## Benchmarks y rendimiento

Modo thinking, HumanEval con 2.048 tokens nuevos y re-puntuación usando el último bloque de código tras la etiqueta think:

| Suite | n | Base | SFT (root) | SFT + KD (`kd/`) |
|---|---|---|---|---|
| GSM8K | 200 | 30,0% | 60,5% | 58,0% |
| HumanEval | 164 | 22,56% | 24,39% | 21,95% |
| Spider (SQL agéntico) | 100 | 7,0% | 20,0% | 29,0% |
| MBPP | 164 | 1,22% | 1,83% | 1,22% |

Suites completas de opción múltiple:

| Suite | n | Base | SFT | SFT + KD |
|---|---|---|---|---|
| MMLU | 14.042 | 46,16% | 47,30% | 47,35% |
| ARC-Easy | 2.376 | 81,86% | 82,62% | 82,66% |
| ARC-Challenge | 1.172 | 64,68% | 65,36% | 65,44% |
| HellaSwag | 10.042 | 38,62% | 40,01% | 39,65% |
| Winogrande | 1.267 | 51,38% | 50,99% | 51,14% |
| TruthfulQA | 817 | 21,66% | 20,20% | 19,83% |

Resumen: GSM8K y Spider mejoran de forma sustancial; la mayoría de resultados de opción múltiple y código quedan planos o ligeramente al alza. TruthfulQA baja de forma consistente 1,5-1,8 puntos, un efecto pequeño y no fuertemente significativo con n=817. La variante KD mejora Spider respecto a SFT pero cede algo en GSM8K y HumanEval. No hay comparativa con modelos similares en la información disponible.

## Requisitos de hardware

- El modelo tiene 852.985.920 parámetros; en BF16 ocupa aproximadamente 1,7 GB de pesos, y en cuantizaciones de 4 bits bajaría de 1 GB, aunque no se publican checkpoints cuantizados ni cifras de VRAM verificadas.
- Cabe en GPU de consumo de gama media y alta (por ejemplo, RTX 2080 Ti de 22 GB, la propia GPU usada en el entrenamiento), siempre que se ejecute con precisión reducida o cuantización.
- El entrenamiento se hizo en 2× RTX 2080 Ti de 22 GB con 128 GB de RAM de sistema, con FP16 autocast y GradScaler a 1.0.
- El contenedor de entrenamiento fue `ghcr.io/weicj/vllm-2080ti-definitive:v0.3.5-post8` (Python 3.12, PyTorch 2.14.0+cu130, Transformers 5.x), sin `flash-linear-attention` ni `causal-conv1d`, usando kernels de atención lineal de referencia en PyTorch, lo que reduce el throughput.
- Para el servicio del profesor se usó vLLM con tensor parallelism 2, pesos NVFP4, decodificación especulativa DFlash2 y caché KV en FP8; la captura de logprobs top-20 tardó alrededor de 55 minutos.
- Latencia y throughput del modelo estudiante no disponibles.

## Comparativa con modelos similares

No hay datos en la información proporcionada sobre modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Checkpoint exploratorio: el propio autor indica que no es un modelo de producción, sino un registro experimental con fallos documentados (bucles de razonamiento, regresiones).
- Sesgos: no documentados; el entrenamiento es mayoritariamente en inglés y sobre datasets generales, de matemáticas y de código, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: la baja puntuación en TruthfulQA (21,66% base, 19,83% con KD) y la caída tras el ajuste son señales de aviso sobre la veracidad.
- Contexto limitado a 6K durante el entrenamiento: los datos son de contexto corto, y el modelo puede degradarse en prompts largos; no se publica la ventana de inferencia.
- Idiomas: solo inglés declarado; el soporte multilingüe no está verificado.
- Licencia Apache-2.0 para el modelo base y los pesos, pero cada uno de los datasets de entrenamiento tiene su propia licencia, reseñada en `data/README.md`; el repositorio no redistribuye datos crudos.
- Posibles causas no probadas del rendimiento débil: entrenamiento en FP16 sin BF16 nativo, profesor cuantizado en NVFP4 con caché KV FP8 y top-k pequeño, generación del profesor con esfuerzo bajo, y brecha de capacidad entre el profesor de 35B MoE y el estudiante de 0,8B; no se realizó ninguna ablación de precisión, profesor o esfuerzo.
- 5.573 ejemplos de más de 6K fueron descartados, incluida la mayor parte de OpenCodeReasoning, lo que limita la cobertura de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AP1028/Qwen3.5-0.8B-FineTuning-Experiments
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Datasets citados: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x, https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered, https://huggingface.co/datasets/open-r1/OpenR1-Math-220k, https://huggingface.co/datasets/nvidia/OpenCodeReasoning, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk, https://huggingface.co/datasets/HuggingFaceH4/no_robots, https://huggingface.co/datasets/AI-MO/NuminaMath-CoT, https://huggingface.co/datasets/allenai/sciq
- Paper, blog, repositorio de código o demos: no disponibles en la información proporcionada.
