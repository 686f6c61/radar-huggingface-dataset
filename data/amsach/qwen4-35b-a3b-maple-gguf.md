# AmSach/Qwen4-35B-A3B-MAPLE-GGUF

## Resumen

Qwen4-35B-A3B-MAPLE-GGUF es una version podada y cuantizada del modelo MoE Qwen4-35B-A3B de Alibaba, publicada por el usuario AmSach bajo el proyecto MAPLE (Mixture-of-Experts pruning y quantizacion). Parte de 256 expertos en el modelo original y los reduce a 160 expertos (variante "TechAgent" recomendada), empaquetando el resultado en formato GGUF IQ2 para ejecucion en llama.cpp.

El objetivo del proyecto es llevar un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos a equipos con 6 GB de VRAM, delegando el resto del trunk y una capa Engram PLE al hospedador (CPU/RAM). La variante 160exp-TechAgent alcanza 96,67 % en HumanEval@30, 93,33 % en GSM8K@30 y 68,57 % en MMLU-Pro (N=70) ejecutandose en una RTX 4050 con `ncmoe=28` y 3.920 MiB de VRAM.

Es relevante por la combinacion de licencia Apache 2.0, soporte nativo en llama.cpp y un metodo reproducible de poda y recuperacion publicado en el repositorio GitHub del autor. La ventana de contexto evaluada es de 8192 tokens. El autor mantiene tambien checkpoints heredados (128exp y 88exp-EN) con notas de auditoria explicitas sobre su perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa Engram PLE (per-layer embeddings) redirigida al host |
| Parametros totales | 35B (Qwen4-35B-A3B de base); el checkpoint podado retiene 160 de 256 expertos |
| Parametros activos | 3B (sobre el modelo base) |
| Longitud de contexto | 8192 tokens (configuracion evaluada) |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (variante 160exp) y UD-IQ2_S (variante 128exp y 88exp-EN); exportacion de manifiestos MXFP4/NVFP4/FP8 mediante compressed-tensors |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en shards `-00001-of-00002` y `-00002-of-00002` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales y 3B activos. MAPLE aplica una poda de expertos guiada por un mapa ganador ("winning expert map"), reduciendo el numero de expertos de 256 a 160 en la variante recomendada. La capa Engram PLE se separa del checkpoint principal y se comparte entre variantes: el shard `-00002` (11,52 GB) se enlaza mediante hardlink con el del modelo `UD-IQ2_S` sin duplicar espacio en disco.

El pipeline MAPLE v2/v3/v4 incluye poda de salida con firma, asignacion exacta de presupuesto por bytes `(k, bits)` mediante programacion dinamica, recuperacion on-policy ShortOPD, QAT por bloques anclado en L2 y exportacion a manifiestos compressed-tensors para vLLM, SGLang, TRT-LLM y MLX. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor publica informes de descontaminacion (`data/contamination_report_tech_agent.json`) y registros completos de evaluacion en el repositorio.

## Capacidades

- Generacion de texto con modo de razonamiento configurable (`--reasoning-effort low`, `--reasoning-budget 512`); con razonamiento desactivado el rendimiento en MMLU-Pro cae al 46,0 % en la variante 160exp.
- Programacion y agentes tecnicos: 96,67 % en HumanEval@30 y 95,0 % en TechAgent@20.
- Razonamiento matematico: 93,33 % en GSM8K@30.
- Tool calling y salida JSON: 100 % en el conjunto de evaluacion Tool/JSON (N=4).
- Capacidades multilingues declaradas en la model card (etiquetas `en` y `multilingual`), sin evaluacion detallada por idioma.
- Ejecucion en llama.cpp con offload parcial de expertos por capa (`ncmoe`) y placement selectivo de tensores en CPU.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistencia de codigo en portatiles o equipos con GPU de 6 GB: el checkpoint 160exp ocupa 7,87 GB en el shard principal y deja el resto en RAM, permitiendo completar codigo con 96,67 % en HumanEval@30 sin GPU de datacenter.
- Agente tecnico local con tool calling: 95,0 % en TechAgent@20 y 100 % en Tool/JSON lo hacen apto para agentes de automacion que generan llamadas JSON estructuradas en entornos sin salida a internet.
- Soporte resolutivo de matematicas basicas: 93,33 % en GSM8K@30 es suficiente para calculos encadenados en herramientas de asistencia o educacion.
- Prototipado en edge AI: el objetivo declarado por el autor es ejecucion sub-8GB y sub-6GB, adecuado para entornos donde no cabe un modelo de 35B sin poda.
- Evaluacion comparativa de poda de MoE: el repositorio incluye checkpoints legacy (128exp, 88exp-EN) y un ablation `--strip-ple`, util como estudio de caso para investigadores que evalúan tecnicas de pruning.
- Despliegue con llama-server en modo API local: el quickstart con `--port 8080` permite integrar el modelo como endpoint compatible OpenAI en pruebas de fiabilidad de pipelines.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos con llama.cpp en RTX 4050 (6 GB) + RAM del host, con `--reasoning-effort low --reasoning-budget 512` salvo donde se indique:

| Modelo | Shard -00001 | Placement | pp512 / tg128 | WT2 PPL | MMLU | ARC-C | MMLU-Pro | GSM8K | HumanEval | Tool/JSON | TechAgent@20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source 256exp (UD-IQ2_S) | trunk + PLE | ncmoe=36 | no disponible | 6,90 ± 0,24 (20ch) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MAPLE 160exp TechAgent (UD-IQ2_XXS, recomendado) | 7,87 GB | ncmoe=28, 3.920 MiB | 483,82 / 8,24 | 8,25 ± 0,30 (20ch) | 77,19 % (44/57) | 73,33 % (22/30) | 68,57 % (48/70) | 93,33 % (28/30) | 96,67 % (29/30) | 100 % (4/4) | 95,0 % (19/20) |
| MAPLE 128exp (UD-IQ2_S, legacy, effort=off) | 7,76 GB | ncmoe=26, 4.067 MiB | 409,30 / 21,81 | 8,05 ± 0,21 (40ch) | 75,00 % (171/228) | 94,00 % (141/150) | 56,25 % (63/112) | 73,00 % (73/100) | 27,44 % (45/164) | 100 % (4/4) | 75,0 % (off) / 70,0 % (low) |
| MAPLE 88exp-EN (UD-IQ2_S, legacy, effort=off) | 5,96 GB | ncmoe=12, 4.685 MiB | 816,85 / 29,26 | 9,84 ± 0,26 (40ch) | 57,02 % (130/228) | 80,67 % (121/150) | 38,39 % (43/112) | 54,00 % (54/100) | 7,32 % (12/164) | 100 % (4/4) | no disponible |
| k'=128 (--strip-ple ablation) | standalone | ncmoe=26 | no disponible | 49,52 ± 2,42 (20ch) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los TPS medidos en la variante 128exp y 88exp-EN son superiores porque usan `effort=off` y menor numero de expertos activos, pero con perdida severa de calidad (27,44 % y 7,32 % en HumanEval respectivamente).

## Requisitos de hardware

- VRAM: la variante recomendada funciona con 3.920 MiB de VRAM en RTX 4050 (6 GB) usando `ncmoe=28`, `-fa on` y `--lazy-mode on` con `per_layer_token_embd` en CPU.
- Descarga total: 19,39 GB entre el shard `-00001` (7,87 GB) y el shard Engram PLE compartido `-00002` (11,52 GB); el repo completo ocupa 33,1 GB.
- GPU recomendadas: RTX 4050 6 GB (configuracion evaluada por el autor). Con mas VRAM se puede reducir `-ncmoe` hacia 0 para acelerar la generacion; no se publican medidas en A100, H100 ni RTX 4090.
- Consumer GPU: si cabe en 6 GB de VRAM con offload a RAM del host; no se han publicado pruebas en GPUs de 8 GB o 16 GB.
- Despliegue: llama.cpp (`llama-server`) es el backend evaluado; el pipeline MAPLE exporta manifiestos compressed-tensors para vLLM, SGLang, TRT-LLM y MLX, aunque no se aportan resultados de inferencia en esos motores.
- Throughput: 483,82 pp512 / 8,24 tg128 en RTX 4050 con `ncmoe=28`; la generacion es lenta por el offload de expertos a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (source, UD-IQ2_S) | 35B totales, 3B activos, 256 expertos | no disponible | WT2 PPL 6,90 (20ch) | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| MAPLE 160exp TechAgent (este) | 35B totales, 160 expertos retenidos | 8192 | HumanEval 96,67 %, MMLU-Pro 68,57 %, WT2 PPL 8,25 | Apache 2.0 | Hugging Face (AmSach) |
| MAPLE 128exp (legacy) | 35B totales, 128 expertos | no disponible | HumanEval 27,44 %, MMLU-Pro 56,25 %, WT2 PPL 8,05 | Apache 2.0 | Hugging Face (AmSach) |
| MAPLE 88exp-EN (legacy) | 35B totales, 88 expertos | no disponible | HumanEval 7,32 %, WT2 PPL 9,84 | Apache 2.0 | Hugging Face (AmSach) |

No se dispone de comparacion con otros modelos de la misma categoria fuera de la familia MAPLE y del modelo base.

## Limitaciones y advertencias

- La poda introduce degradacion medible: el WT2 PPL sube de 6,90 en el source a 8,25 en 160exp; con 128exp y 88exp-EN la caida de calidad es severa y el autor desaconseja explicitamente 88exp-EN para programacion general.
- El ablation `--strip-ple` dispara el PPL a 49,52, lo que confirma que la capa Engram PLE es critica; los shards deben mantenerse enlazados correctamente o el modelo degrada drasticamente.
- El razonamiento desactivado pierde calidad: MMLU-Pro cae a 46,0 % en 160exp con reasoning off.
- El conjunto Tool/JSON evaluado tiene solo 4 muestras; el 100 % tiene poco valor estadistico.
- Los benchmarks se midieron con un mismo hanware (RTX 4050) y configuracion concreta; no se ha validado en otras GPUs ni en vLLM/SGLang.
- El idioma principal evaluado es ingles; la etiqueta `multilingual` no viene acompanada de tests por idioma.
- La generacion es lenta (8,24 tg128) cuando se usa offload a RAM, lo que limita su uso en produccion interactiva.
- Licencia Apache 2.0 permite uso comercial; no se declaran restricciones adicionales en la model card.
- Repositorio de terceros (AmSach), no oficial de Alibaba: la trazabilidad del proceso de poda depende de los logs y scripts del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio MAPLE (motor de poda y exportacion): https://github.com/AmSach/maple
