# BellXP/SubPolar-RLVR-Checkpoints

## Resumen

SubPolar-RLVR-Checkpoints es un repositorio de 22 checkpoints independientes en BF16 (132 archivos, 218,92 GB) generados mediante RLVR (Reinforcement Learning with Verifiable Rewards) con el algoritmo Dr.GRPO sobre los modelos base Qwen3-4B-Base y Qwen3-8B-Base. El repositorio lo publica el usuario BellXP como material complementario del artículo "SubPolar: Subspace Polar Optimization for Memory-Efficient Full-Parameter LLM Pretraining and Post-Training", una técnica de optimización en subespacios orientada a reducir el estado del optimizador durante el entrenamiento completo de parámetros.

Cada subcarpeta contiene un checkpoint autónomo con pesos `model.safetensors` en BF16 y tokenizer propio, entrenado durante 300 pasos online de Dr.GRPO sobre el dataset DAPO-Math-17k de BytedTsinghua-SIA, especializado en razonamiento matemático. El repositorio compara sistemáticamente distintos optimizadores (Muon, AdamW, AdamW-8bit, APOLLO, LoRA y SubPolar con distintos rangos y vocabularios) bajo un protocolo de evaluación dual-temperature sobre MATH-500, AIME24, AIME25, AMC23 y OlympiadBench.

Su relevancia radica en que documenta de forma reproducible el compromiso entre memoria del estado del optimizador, pico de VRAM y rendimiento matemático en RLVR, incluyendo checkpoints de control con divergencia deliberada. No es un modelo único listo para producción, sino una colección de artefactos de investigación para estudiar métodos de optimización con memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4B y 8B (según checkpoint base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 6 archivos por subcarpeta |
| Modelo base | Qwen/Qwen3-4B-Base y Qwen/Qwen3-8B-Base |
| Dataset de entrenamiento | BytedTsinghua-SIA/DAPO-Math-17k |
| Algoritmo | Dr.GRPO (RLVR online, 300 pasos) |
| Tamaño del repositorio | 218,92 GB (132 archivos) |

## Arquitectura y entrenamiento

Los checkpoints parten de la arquitectura Qwen3 densa (transformer decoder-only con atención causal estándar) en variantes de 4B y 8B parámetros. El entrenamiento es RLVR online con Dr.GRPO durante 300 pasos sobre DAPO-Math-17k, un dataset matemático de verificación automática. La evaluación se realiza en dos configuraciones de muestreo: T=0,6 con top_p=0,95 y T=1,0 con top_p=1,0, sobre cinco benchmarks (MATH-500, AIME24, AIME25, AMC23 y OlympiadBench), agregados como "Math-5".

La innovación principal es SubPolar, un optimizador que proyecta las actualizaciones en un subespacio de baja dimensión para reducir el estado del optimizador manteniendo el entrenamiento de parámetros completos. Los checkpoints SubPolar con r=8 y vocabulario 16 reducen el estado a 37,72 MiB y el pico de VRAM a 35,24 GB, frente a los 30.689 MiB de estado y 75,30 GB de pico de AdamW en FP32. El repositorio incluye además checkpoints LoRA (exportados como pesos BF16 fusionados), APOLLO, Muon y AdamW-8bit, así como un control de divergencia con LoRA r=64 y LR 3e-5 que colapsa a 3,88% en Math-5 a T=0,6.

## Capacidades

- Generación de texto en inglés orientada a razonamiento matemático.
- Resolución de problemas matemáticos de competición (MATH-500, AIME, AMC, OlympiadBench).
- Razonamiento multi-paso implícito en el protocolo RLVR (cadenas de razonamiento verificables).
- Evaluación bajo dos temperaturas de muestreo (0,6 y 1,0) para medir robustez.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.
- No se documenta modo thinking explícito ni etiquetas think en la información disponible.

## Casos de uso

- Investigación en optimizadores de memoria reducida: los checkpoints SubPolar r=8 permiten reproducir experimentos de RLVR con un pico de VRAM de 35,24 GB, adecuado para estudiar el compromiso memoria-rendimiento frente a AdamW (75,30 GB).
- Estudio de estabilidad de RLVR: el checkpoint LoRA r=64 con LR 3e-5 (divergencia a 3,88% en Math-5) sirve como control negativo para analizar colapsos de entrenamiento.
- Evaluación de estrategias de muestreo: la comparación dual-temperature (T=0,6 vs T=1,0) permite analizar cómo varía el rendimiento matemático con la temperatura; por ejemplo, el checkpoint SFT-to-RLVR SubPolar r64-to-r8 alcanza 34,02% a T=0,6 y 29,42% a T=1,0.
- Reproducción de resultados del preprint SubPolar: cada subcarpeta es un checkpoint autónomo cargable con `transformers` y desplegable en vLLM sin configuración raíz adicional.
- Fine-tuning posterior sobre Qwen3-4B/8B: los checkpoints RLVR pueden servir como inicialización para tareas matemáticas específicas en inglés.
- Benchmarking de infraestructura de entrenamiento: los registros de estado del optimizador y pico de VRAM permiten calibrar requisitos de hardware para campañas RLVR de 300 pasos.

## Benchmarks y rendimiento

Resultados Math-5 (media de MATH-500 / AIME24 / AIME25 / AMC23 / OlympiadBench) a T=0,6 y T=1,0. Líneas base step-0 a T=0,6: Qwen3-4B-Base 30,77%, Qwen3-8B-Base 37,75%.

| Checkpoint | Optimizador | Estado (MiB) | Pico (GB) | Math-5 T=0,6 (%) | Math-5 T=1,0 (%) |
|---|---|---:|---:|---:|---:|
| qwen3-4b/r1-zero/muon/lr3e-6 | Muon | 9.899,00 | 53,50 | 38,48 | 13,42 |
| qwen3-4b/r1-zero/muon/lr1e-6 | Muon | 9.899,00 | 53,50 | 37,82 | 22,86 |
| qwen3-4b/r1-zero/lora/r64/seed-1337 | LoRA r=64 | 1.008,00 | 37,18 | 36,79 | 20,10 |
| qwen3-4b/r1-zero/adamw/seed-1337 | AdamW FP32 | 30.689,00 | 75,30 | 36,78 | 15,95 |
| qwen3-4b/r1-zero/subpolar/r8/seed-1338 | SubPolar r=8 | 37,72 | 35,24 | 36,67 | 8,15 |
| qwen3-4b/r1-zero/subpolar/r8/seed-1339 | SubPolar r=8 | 37,72 | 35,24 | 36,67 | 7,42 |
| qwen3-4b/r1-zero/adamw/8bit | AdamW-8bit | 10.007,28 | 53,61 | 36,59 | 19,70 |
| qwen3-4b/r1-zero/apollo/r64 | APOLLO r=64 | 3.846,50 | 47,15 | 36,13 | 9,28 |
| qwen3-4b/r1-zero/adamw/seed-1338 | AdamW FP32 | 30.689,00 | 75,30 | 36,05 | 10,22 |
| qwen3-4b/r1-zero/lora/r64/seed-1338 | LoRA r=64 | 1.008,00 | 37,18 | 35,63 | 13,60 |
| qwen3-4b/r1-zero/subpolar/r64 | SubPolar r=64 | 272,42 | 35,49 | 34,98 | 6,07 |
| qwen3-4b/r1-zero/lora/r16 | LoRA r=16 | 252,00 | 35,60 | 33,73 | 18,08 |
| qwen3-4b/r1-zero/lora/r64-lr3e-5 | LoRA r=64 (divergente) | 1.008,00 | 37,18 | 3,88 | 0,00 |
| qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8-lr1e-6 | SubPolar r64→r8 | 37,72 | 35,24 | 34,02 | 29,42 |
| qwen3-4b/sft-to-rlvr/subpolar/r64-to-r64-lr3e-6 | SubPolar r64→r64 | 272,42 | 35,49 | 32,71 | no disponible |

Desglose por sub-tarea del mejor checkpoint a T=0,6 (Muon lr3e-6): MATH-500 75,00 / AIME24 12,29 / AIME25 12,71 / AMC23 53,44 / OlympiadBench 38,95. A T=1,0 el mejor checkpoint es SFT-to-RLVR SubPolar r64→r8 con 29,42% Math-5 (62,90 / 6,04 / 5,63 / 44,06 / 28,45).

## Requisitos de hardware

- Inferencia en BF16 de un checkpoint Qwen3-4B: aproximadamente 8 GB de VRAM para pesos más overhead de activaciones y KV cache.
- Inferencia en BF16 de un checkpoint Qwen3-8B: aproximadamente 16 GB de VRAM.
- GPU recomendadas para entrenamiento según los registros del repositorio: los picos de VRAM durante RLVR oscilan entre 35,24 GB (SubPolar r=8) y 75,30 GB (AdamW FP32), lo que exige GPUs de 40-80 GB como A100 40/80GB o H100.
- En consumer GPU: los checkpoints 4B en BF16 caben en RTX 4090 (24 GB) para inferencia; el entrenamiento RLVR documentado no cabe en GPUs de consumo.
- Despliegue: compatible con `transformers` (carga por subcarpeta) y con vLLM usando `snapshot_download` y la ruta de la subcarpeta como `vllm_model_path`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubPolar-RLVR (Qwen3-4B/8B) | 4B / 8B | No disponible | RLVR matemático, comparativa de optimizadores | Apache 2.0 | Hugging Face (22 checkpoints) |
| Qwen3-4B-Base | 4B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base | 8B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |

Los checkpoints SubPolar parten de Qwen3-4B-Base y Qwen3-8B-Base y se diferencian por el post-entrenamiento RLVR sobre DAPO-Math-17k. A T=0,6, los checkpoints 4B alcanzan hasta 38,48% en Math-5 frente al 30,77% de la línea base Qwen3-4B-Base; la línea base Qwen3-8B-Base parte de 37,75%. No se proporcionan resultados comparativos con otros modelos RLVR matemáticos como DeepSeek-R1-Distill o Qwen2.5-Math en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en matemáticas en inglés; no se documenta rendimiento en otras tareas ni idiomas.
- Riesgo de alucinación inherente a modelos de razonamiento matemático; los benchmarks muestran resultados bajos en AIME24/AIME25 (por debajo del 13% en la mayoría de checkpoints), lo que indica capacidad limitada en problemas de competición de alta dificultad.
- Sensibilidad extrema a la temperatura: varios checkpoints caen drásticamente a T=1,0 (por ejemplo, SubPolar r=8 pasa de 36,67% a 8,15%), lo que desaconseja su uso con temperaturas altas.
- El checkpoint LoRA r=64 con LR 3e-5 diverge (3,88% a T=0,6, 0,00% a T=1,0) y no debe usarse en producción; está incluido como control.
- El repositorio no contiene un `config.json` raíz; la carga requiere especificar la subcarpeta o descargarla con `snapshot_download`.
- Licencia Apache 2.0 permite uso comercial, pero los checkpoints son artefactos de investigación sin garantías de calidad para producción.
- Tamaño del repositorio (218,92 GB) implica costes significativos de almacenamiento y descarga; se recomienda descargar solo la subcarpeta necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Colección Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- GitHub: https://github.com/BellXP/subpolar
- Preprint PDF: https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Dataset de logs: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretraining: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints de SFT: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
