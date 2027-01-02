# BellXP/SubPolar-RLVR-Checkpoints

## Resumen

SubPolar-RLVR-Checkpoints es una colección de 31 checkpoints de RLVR (Reinforcement Learning with Verifiable Rewards) publicada por el autor BellXP, derivada de los modelos base Qwen3-4B-Base y Qwen3-8B-Base de Alibaba Qwen. El repositorio recoge los pesos resultantes de distintos regímenes de entrenamiento —Dr.GRPO online, ciclos SFT-to-RLVR y una cascada Math-to-Code de 8B— generados con el optimizador SubPolar (optimización polar en subespacio móvil), objeto del preimpreso asociado.

El modelo no es un checkpoint único sino un catálogo de variantes: cada subcarpeta contiene un modelo completo en `bfloat16 safetensors` listo para servirse con vLLM, con 6 ficheros por subcarpeta. La colección ocupa 341,1 GB en total y cubre 186 ficheros. Su relevancia radica en que documenta el efecto de aplicar RLVR con GRPO sobre modelos Qwen3 pequeños (4B y 8B) usando datasets matemáticos y de código, con métricas duales de temperatura y trazas de entropía terminal.

La arquitectura subyacente es la de Qwen3 (transformer decoder-only denso), con 4B y 8B parámetros totales según la variante. El repositorio está orientado a investigación y a servir inferencia en inglés, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4B y 8B según subcarpeta (Qwen3-4B-Base / Qwen3-8B-Base) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en `bfloat16` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bfloat16), 6 ficheros por subcarpeta |

## Arquitectura y entrenamiento

Cada checkpoint parte de Qwen3-4B-Base o Qwen3-8B-Base, un transformer decoder-only denso. Sobre esos modelos base se aplican distintos regímenes de RLVR con GRPO en su variante Dr.GRPO: 300 pasos online sobre `BytedTsinghua-SIA/DAPO-Math-17k` para los checkpoints R1-Zero, y 200 pasos adicionales sobre `KodCode/KodCode-Light-RL-10K` (descontaminado) en la cascada Math-to-Code de 8B. También se incluyen variantes de ciclo SFT-to-RLVR y baselines comparativos con LoRA r=64 (PEFT), Muon y AdamW 8-bit.

La innovación central es el optimizador SubPolar: una actualización polar en un subespacio móvil con rango reducido (por ejemplo, r=8 o r=64) y vocabulario limitado (Voc16 o Voc64), que mantiene el estado del optimizador en decenas de MiB frente a los más de 22 000 MiB de Muon. El preimpreso reporta además dos fenómenos: contracción de rango sin pérdida al cambiar de SFT r=64 a RLVR r=8 (preserva el 100,0 % de las 214,5 señales bi-ULP del SFT) y una ley de entropía terminal, con correlación de Spearman ρ = -0,8117 (p = 9,91e-9) entre entropía terminal y precisión a T=1.0 en 33 ejecuciones.

## Capacidades

- Generación de texto autoregresiva sobre Qwen3-4B/8B-Base.
- Razonamiento matemático entrenado con RLVR sobre DAPO-Math-17k (evaluación Math-5 a T=0.6 y T=1.0).
- Razonamiento de código y generación de soluciones en la cascada Math-to-Code (evaluación Code-4, pass@4 y avg@4).
- Soporte de modos de pensamiento de Qwen3 (etiquetas think), heredados del modelo base.
- Retención general medida en General-3 (MMLU, IFEval y GSM8K) en la variante 8B R1-Zero.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente.

## Casos de uso

- Investigación en RLVR y optimizadores: los checkpoints permiten reproducir y comparar SubPolar frente a Muon, LoRA r=64 y AdamW 8-bit bajo el mismo protocolo de 300 pasos Dr.GRPO, útil para estudiar estabilidad y coste de estado del optimizador.
- Servicio de razonamiento matemático en inglés: el checkpoint `qwen3-8b/math-to-code/subpolar/r8-lr1e-6` alcanza 41,66 % en Math-5 a T=0.6, adecuado para tutoría o verificación de soluciones en pipelines de evaluación educativa.
- Generación de código con verificación: la cascada Math-to-Code obtiene 86,80 % en Code-4 pass@4 y 77,20 % en avg@4, útil para generar y filtrar soluciones de programación en tareas con test ejecutable.
- Destilación y ajuste fino posterior: la variante SFT-to-RLVR 4B conserva el 100 % de las señales del SFT con un estado de optimizador de 37,72 MiB, práctica para experimentos en GPU de gama media.
- Evaluación comparativa de temperatura de muestreo: la colección incluye medidas a T=0.6 y T=1.0, lo que permite calibrar políticas de decodificación en producción.
- Despliegue en vLLM: cada subcarpeta es un modelo standalone en bfloat16 apto para servir con vLLM mediante `snapshot_download` y ruta al subdirectorio, sin necesidad de recompilar pesos.
- Análisis de entropía terminal: los logs de campaña (dataset SubPolar-Logs) permiten estudiar la relación entre entropía final y precisión a T=1.0 como criterio de selección de checkpoints.

## Benchmarks y rendimiento

| Checkpoint | Regimen | Math-5 T=0.6 (%) | Math-5 T=1.0 (%) | Estado (MiB) | Pico VRAM (GB) |
|---|---|---:|---:|---:|---:|
| `qwen3-8b/math-to-code/subpolar/r8-lr1e-6` | 8B Math to Code Cascade | 41,66 | 34,51 | 53,51 | 41,00 |
| `qwen3-8b/r1-zero/subpolar/r8-lr1e-6` | 8B R1-Zero | 40,71 | 25,36 | 53,51 | 43,60 |
| `qwen3-8b/r1-zero/subpolar/r64` | 8B R1-Zero | 40,78 | 18,13 | 373,51 | 43,93 |
| `qwen3-8b/r1-zero/muon/lr1e-6` | 8B R1-Zero | 39,93 | 22,42 | 22 746,35 | 83,64 |
| `qwen3-8b/r1-zero/lora/r64` | 8B R1-Zero | 40,40 | 19,11 | 1 332,00 | 46,20 |
| `qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8-lr1e-6` | 4B SFT to RLVR | 34,02 | 29,42 | 37,72 | 35,24 |
| `qwen3-4b/r1-zero/subpolar/r8-lr1e-6` | 4B R1-Zero | 35,76 | 21,67 | 37,72 | 35,24 |

Baselines de paso 0 citados a T=0.6: Qwen3-4B-Base 30,77 % y Qwen3-8B-Base 37,75 %. En 8B R1-Zero, General-3 alcanza 68,92 % (76,81 % MMLU, 46,40 % IFEval, 83,55 % GSM8K). En la cascada 8B Math-to-Code, Code-4 pass@4 es 86,80 % y Math-5 T=0.6 sube a 41,66 % (+0,95 pp), mientras LoRA r=64 se estanca en 75,07 % avg@4. En 4B R1-Zero, media de tres semillas: 35,93 ± 0,16 % (T=0.6) y 21,00 ± 0,97 % (T=1.0), con H_term = 0,191 y 0 skips.

## Requisitos de hardware

- Pico de VRAM reportado: 43,60 GB en 8B R1-Zero con SubPolar r=8 en una GPU; 46,37 GB en ejecución DDP de 2 GPU; 83,64 GB para el baseline Muon 8B.
- Pico de VRAM para 4B: 35,24 GB en los checkpoints SubPolar r=8 reportados.
- Estado del optimizador (si se reentrena): 37,72–53,51 MiB con SubPolar frente a 1 332 MiB con LoRA r=64 y 22 746 MiB con Muon.
- GPU recomendadas: tarjetas con al menos 48 GB para los 8B en bfloat16 según los picos medidos; los 4B caben con holgura en 40 GB.
- En GPU de consumo (RTX 4090, 24 GB) no caben los checkpoints en bfloat16 sin cuantización; no se proporcionan pesos cuantizados.
- Despliegue: vLLM nativo (instrucciones explícitas en la model card mediante `snapshot_download` y ruta a subcarpeta) y `transformers` con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubPolar RLVR 8B r=8 | 8B | No disponible | Math-5 40,71 % (T=0.6), 25,36 % (T=1.0) | Apache 2.0 | HF, 341 GB totales en 31 checkpoints |
| Qwen3-8B-Base | 8B | No disponible | Math-5 37,75 % (T=0.6) | Apache 2.0 | HF |
| SubPolar 8B con Muon lr1e-6 | 8B | No disponible | Math-5 39,93 % (T=0.6), 22,42 % (T=1.0) | Apache 2.0 | HF, baseline en el mismo repo |
| LoRA r=64 8B (PEFT) | 8B (+adaptadores) | No disponible | Math-5 40,40 % (T=0.6), 19,11 % (T=1.0) | Apache 2.0 | HF, baseline en el mismo repo |
| Qwen3-4B-Base | 4B | No disponible | Math-5 30,77 % (T=0.6) | Apache 2.0 | HF |

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; no hay evaluación multilingüe y el rendimiento en castellano no está medido.
- Ventana de contexto: no se especifica en la información disponible; no debe asumirse más que la del Qwen3 base sin verificación.
- Riesgo de alucinación: son modelos de 4B y 8B entrenados con RLVR matemático; no se reportan evaluaciones de fidelidad factual fuera de General-3.
- Benchmarks propios: todas las cifras provienen del autor y del preimpreso asociado; no hay evaluaciones independientes publicadas.
- Licencia: Apache 2.0 permite uso comercial, pero los checkpoints heredan las condiciones del modelo base Qwen3, que conviene revisar.
- No hay soporte documentado de tool calling, agentes ni visión; el pipeline es `text-generation`.
- Algunos checkpoints (por ejemplo, `qwen3-8b/r1-zero/muon/lr3e-6`) registran 132 skips y H_term = 3,270, lo que indica inestabilidad en ese régimen; no deben desplegarse sin revisar las métricas por subcarpeta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ausencia de validación comunitaria.
- Es un catálogo de investigación, no un checkpoint final depurado; la selección de subcarpeta es responsabilidad del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Preimpreso (PDF): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- GitHub del proyecto: https://github.com/BellXP/subpolar
- Colección HF: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Dataset de logs de campaña: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de pretrain: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints SFT: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base y https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset matemático: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset de código: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K
