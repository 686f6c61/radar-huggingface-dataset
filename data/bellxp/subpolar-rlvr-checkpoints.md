# BellXP/SubPolar-RLVR-Checkpoints

## Resumen

SubPolar RLVR Checkpoints es una colección de 27 checkpoints de investigacion publicados por BellXP que documentan el entrenamiento con refuerzo verificable (RLVR) mediante Dr.GRPO sobre los modelos base Qwen3-4B-Base y Qwen3-8B-Base. El repositorio acompana al trabajo "SubPolar: Moving-Subspace Polar Optimization Across Language Model Training", que propone un optimizador de subespacios en movimiento para actualizar pesos lineales `m x n` con estado `O(r(m + n))`.

El interes practico del repositorio no es un modelo final listo para produccion, sino la evidencia empirica: 27 checkpoints comparables (162 ficheros, 275,88 GB) entrenados bajo un protocolo identico de 300 pasos online sobre DAPO-Math-17k, evaluados a dos temperaturas (`T=0.6, top_p=0.95` y `T=1.0, top_p=1.0`) en un conjunto de matematicas denominado Math-5. Esto permite comparar directamente optimizadores (Muon, AdamW, AdamW-8bit, APOLLO, LoRA y SubPolar) y regimens de rango (`r=8`, `r=16`, `r=64`) sobre la misma base.

La relevancia actual reside en que SubPolar demuestra contraccion de rango in-place de `SFT r=64 -> RL r=8` manteniendo el 100,0% de los modos de senal bi-ULP del SFT (214,7 frente a 214,5), lo que abre la puerta a pipelines de ajuste con huella de estado muy reducida. La licencia es Apache 2.0 y los pesos se distribuyen como carpetas autonomas de safetensors en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con optimizador SubPolar / RLVR (Dr.GRPO) |
| Parametros totales | 4B y 8B (dos familias base: Qwen3-4B-Base y Qwen3-8B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en bfloat16 safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 6 ficheros por subcarpeta |

## Arquitectura y entrenamiento

El repositorio parte de Qwen3-4B-Base y Qwen3-8B-Base, transformers decoder-only, y sobre ellos aplica un protocolo de 300 pasos de RLVR online con Dr.GRPO sobre el dataset BytedTsinghua-SIA/DAPO-Math-17k. La innovacion tecnica es el optimizador SubPolar: actualiza pesos lineales `m x n` sin modificar la matriz original, con estado `O(r(m + n))`, desacoplando el rango instantaneo del paso `r` del rango acumulado del parametro a lo largo de `T` pasos (hasta el rango completo `min(m, n)`), mediante equivariancia de isometria izquierda y transporte de proyeccion continuo `Q_t = P_t^⊤ P_{t-1}`.

Esto permite contraer el rango en el sitio (`SFT r=64 -> RL r=8`) preservando el 100,0% de los modos de senal bi-ULP del SFT (214,7 frente a 214,5). Los checkpoints incluyen tanto corridas R1-Zero sobre la base como regimens SFT-to-RLVR, y tambien lineas base con Muon, AdamW, AdamW-8bit, APOLLO y LoRA (con las fusiones de LoRA). Todos los checkpoints, incluidas las lineas base LoRA fusionadas, se distribuyen como carpetas standalone de bfloat16 safetensors para carga uniforme.

## Capacidades

- Generacion de texto autoregresiva en ingles (`pipeline_tag: text-generation`, libreria `transformers`).
- Razonamiento matematico verificable entrenado mediante RLVR: el protocolo de evaluacion es Math-5 a dos temperaturas.
- Modo de razonamiento tipo R1-Zero en las corridas denominadas `r1-zero` (el modelo genera trazas de razonamiento antes de la respuesta).
- Ajuste de rango controlado: los checkpoints SubPolar permiten operar con `r=8`, `r=16` o `r=64` segun variante.
- Compatibilidad con `endpoints_compatible` en Hugging Face y con despliegue en vLLM (indicado en el quickstart).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion comparativa de optimizadores: los 27 checkpoints comparten protocolo (300 pasos, DAPO-Math-17k, mismo evaluador Math-5 a `T=0.6` y `T=1.0`), lo que permite aislar el efecto de Muon, AdamW, APOLLO, LoRA y SubPolar sin variaciones de datos.
- Estudio de la contraccion de rango SFT-to-RLVR: los pares `qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8` y `r64-to-r64` permiten medir el coste en precision (29,42% frente a 28,10% a `T=1.0`) de reducir el rango efectivo.
- Reproduccion de curvas de aprendizaje en RLVR: el estado por checkpoint (37,72 MiB en SubPolar r=8 frente a 30.689 MiB en AdamW) hace viable mantener y estudiar muchos puntos de la trayectoria.
- Analisis de estabilidad numerica: la linea base `qwen3-4b/r1-zero/lora/r64-lr3e-5` diverge (3,88% a `T=0.6`, 166 skips) y sirve como control negativo documentado.
- Seleccion de configuracion para ajuste con VRAM contenida: una corrida SubPolar r=8 alcanza 36,67% a `T=0.6` con pico de 35,24 GB, frente a 36,78% con 75,30 GB de pico en AdamW.
- Evaluacion de tecnicas de bajo rango para despliegue: los pesos fusionados en safetensors permiten cargar directamente con `AutoModelForCausalLM` y servir en vLLM desde la subcarpeta correspondiente.
- Docencia y benchmarking interno de RLVR: el protocolo dual-temperature (`T=0.6` y `T=1.0`) evidencia la caida de rendimiento a alta temperatura (por ejemplo, 35,76% frente a 21,67% en `r8-lr1e-6`), util para disenar evaluaciones mas realistas.

## Benchmarks y rendimiento

Evaluacion uniforme en Math-5 con el protocolo descrito (300 pasos Dr.GRPO sobre DAPO-Math-17k). Lineas base en paso 0 a `T=0.6`: Qwen3-4B-Base 30,77%; Qwen3-8B-Base 37,75%.

| Checkpoint (subcarpeta) | Regimen | Optimizador | LR | T=0.6 (%) | T=1.0 (%) | H_term | Estado (MiB) | Pico (GB) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `qwen3-4b/r1-zero/muon/lr3e-6` | 4B R1-Zero | Muon (3e-6) | 3e-6 | 38,48 | 13,42 | 7,212 | 9.899,00 | 53,50 |
| `qwen3-4b/r1-zero/muon/lr1e-6` | 4B R1-Zero | Muon | 1e-6 | 37,82 | 22,86 | 0,172 | 9.899,00 | 53,50 |
| `qwen3-4b/r1-zero/lora/r64/seed-1337` | 4B R1-Zero | LoRA r=64 (PEFT) | 1e-5 | 36,79 | 20,10 | 0,213 | 1.008,00 | 37,18 |
| `qwen3-4b/r1-zero/adamw/seed-1337` | 4B R1-Zero | AdamW | 1e-6 | 36,78 | 15,95 | 0,205 | 30.689,00 | 75,30 |
| `qwen3-4b/r1-zero/subpolar/r8/seed-1338` | 4B R1-Zero | SubPolar r=8, Voc16 | 3e-6 | 36,67 | 8,15 | 0,563 | 37,72 | 35,24 |
| `qwen3-4b/r1-zero/subpolar/r8/seed-1339` | 4B R1-Zero | SubPolar r=8, Voc16 | 3e-6 | 36,67 | 7,42 | 0,806 | 37,72 | 35,24 |
| `qwen3-4b/r1-zero/subpolar/r8-lr1e-6` | 4B R1-Zero | SubPolar r=8, Voc16 | 1e-6 | 35,76 | 21,67 | 0,190 | 37,72 | 35,24 |
| `qwen3-4b/r1-zero/adamw/8bit` | 4B R1-Zero | AdamW-8bit | 1e-6 | 36,59 | 19,70 | 0,252 | 10.007,28 | 53,61 |
| `qwen3-4b/r1-zero/apollo/r64` | 4B R1-Zero | APOLLO r=64 | 5e-6 | 36,13 | 9,28 | 0,356 | 3.846,50 | 47,15 |
| `qwen3-4b/r1-zero/adamw/seed-1338` | 4B R1-Zero | AdamW | 1e-6 | 36,05 | 10,22 | 0,390 | 30.689,00 | 75,30 |
| `qwen3-4b/r1-zero/lora/r64/seed-1338` | 4B R1-Zero | LoRA r=64 (PEFT) | 1e-5 | 35,63 | 13,60 | 0,372 | 1.008,00 | 37,18 |
| `qwen3-4b/r1-zero/subpolar/r64` | 4B R1-Zero | SubPolar r=64, Voc64 | 3e-6 | 34,98 | 6,07 | 0,604 | 272,42 | 35,49 |
| `qwen3-4b/r1-zero/lora/r16` | 4B R1-Zero | LoRA r=16 (fusionado) | 1e-5 | 33,73 | 18,08 | 0,242 | 252,00 | 35,60 |
| `qwen3-4b/r1-zero/lora/r64-lr3e-5` | 4B R1-Zero | LoRA r=64 (divergido) | 3e-5 | 3,88 | 0,00 | 4,915 | 1.008,00 | 37,18 |
| `qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8-lr1e-6` | 4B SFT to RLVR | SubPolar r64 to r8 | 1e-6 | 34,02 | 29,42 | 0,233 | 37,72 | 35,24 |
| `qwen3-4b/sft-to-rlvr/subpolar/r64-to-r64-lr1e-6` | 4B SFT to RLVR | SubPolar r64 to r64 | 1e-6 | 33,53 | 28,10 | 0,311 | 272,42 | 35,49 |
| `qwen3-4b/sft-to-rlvr/subpolar/r64-to-r8-lr3e-6` | 4B SFT to RLVR | SubPolar r64 to r8 | 3e-6 | 28,51 | 11,99 | 1,938 | 37,72 | 35,24 |

Notas de la model card: la media de 3 semillas de `qwen3-4b/r1-zero/subpolar/r8-lr1e-6` en el paper es `T=0.6 35,93 ± 0,16%`, `T=1.0 21,00 ± 0,97%`, `H_term = 0,191`, 0 skips. Para `qwen3-8b/r1-zero/subpolar/r8-lr1e-6` y `qwen3-8b/r1-zero/muon/lr1e-6` se listan estado canonico single-GPU sin sharding (53,51 / 22.746,35 MiB) y pico de VRAM (43,60 / 83,64 GB); las corridas DDP en 2 GPU alcanzaron 46,37 GB y 63,22 GB respectivamente. Los resultados de las variantes de 8B no se detallan en la informacion disponible.

## Requisitos de hardware

- Los checkpoints de 4B en bfloat16 requieren aproximadamente 8-9 GB de pesos; los de 8B, en torno a 16-17 GB, si bien no se detalla el desglose exacto en la documentacion.
- Pico de VRAM medido durante entrenamiento: SubPolar r=8 sobre 4B, 35,24 GB; LoRA r=64, 37,18 GB; APOLLO r=64, 47,15 GB; AdamW-8bit, 53,61 GB; AdamW completo, 75,30 GB. En 8B, SubPolar r=8 alcanza 43,60 GB y Muon 83,64 GB (single GPU); con DDP en 2 GPU, 46,37 GB y 63,22 GB.
- Estado del optimizador: 37,72 MiB para SubPolar r=8; 272,42 MiB para SubPolar r=64; 252 MiB para LoRA r=16 fusionado; 1.008 MiB para LoRA r=64; 3.846,50 MiB para APOLLO r=64; 9.899 MiB para Muon; 30.689 MiB para AdamW.
- GPU recomendadas: el entrenamiento de las corridas 4B en AdamW exige mas de 75 GB, por lo que necesita A100 80GB o H100; las corridas SubPolar r=8 (35,24 GB) caben en una A100 40GB y rozan las tarjetas de 32 GB. No se especifican GPU consumer soportadas para inferencia.
- Despliegue: el quickstart usa `transformers` con `torch_dtype=torch.bfloat16` y `device_map="auto"`; se documenta explicitamente el uso de vLLM con `snapshot_download` y `allow_patterns` sobre la subcarpeta, ya que el repositorio multi-checkpoint no tiene `config.json` en la raiz.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / linea base | Parametros | Contexto | Rendimiento Math-5 T=0.6 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base (paso 0) | 4B | No disponible | 30,77 | Apache 2.0 | Hugging Face |
| SubPolar r8-lr1e-6 (3 semillas) | 4B | No disponible | 35,93 ± 0,16 | Apache 2.0 | Este repositorio |
| Muon lr1e-6 | 4B | No disponible | 37,82 | Apache 2.0 | Este repositorio |
| AdamW seed-1337 | 4B | No disponible | 36,78 | Apache 2.0 | Este repositorio |
| LoRA r=64 seed-1337 | 4B | No disponible | 36,79 | Apache 2.0 | Este repositorio |
| Qwen3-8B-Base (paso 0) | 8B | No disponible | 37,75 | Apache 2.0 | Hugging Face |
| SubPolar r8-lr1e-6 (8B) | 8B | No disponible | No disponible | Apache 2.0 | Este repositorio |

No se dispone de comparativas frente a modelos RLVR de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo entre temperaturas: en varias configuraciones el rendimiento a `T=1.0` cae drasticamente respecto a `T=0.6` (por ejemplo, Muon lr3e-6 pasa de 38,48% a 13,42%; SubPolar r=64 de 34,98% a 6,07%). No conviene reportar un unico numero de temperatura.
- Las corridas de mayor LR muestran inestabilidad: `lora/r64-lr3e-5` diverge (3,88% a `T=0.6`, 166 skips, `H_term=4,915`); `muon/lr3e-6` registra 10 skips y `H_term=7,212`.
- Solo se evalua en Math-5 y solo en ingles; no hay evidencia de generalizacion a otros dominios ni a otros idiomas (`language: en`).
- Repositorio de investigacion con 0 descargas y 0 likes en el momento de la consulta: los checkpoints no han sido validados de forma independiente.
- Repositorio multi-checkpoint sin `config.json` en la raiz: cargar con `AutoModelForCausalLM` o vLLM requiere especificar la subcarpeta o usar `snapshot_download` con patrones.
- Algunos checkpoints de AdamW y Muon requieren 75-84 GB de VRAM para entrenamiento, lo que los descarta en hardware consumer.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se documentan evaluaciones de seguridad, sesgos ni alucinacion.
- No se documenta la longitud de contexto efectiva del ajuste ni se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Coleccion Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Preprint PDF: https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Datos de registro de la campana: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de preentrenamiento (39 modelos): https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints de SFT (21 modelos): https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
