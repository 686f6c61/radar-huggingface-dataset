# AmSach/Qwen4-35B-A3B-MAPLE-GGUF

## Resumen

Qwen4-35B-A3B-MAPLE-GGUF es una versión podada (pruned) y cuantizada del modelo Qwen4-35B-A3B, un transformer MoE de tipo "Engram/PLE hybrid" con 40 capas de tronco, 256 expertos enrutados por capa y top-8 expertos activos por token, desarrollado por el usuario AmSach aplicando su framework MAPLE (Manifold-Activated Pruning of Latent Experts) sobre los pesos del modelo base de Qwen.

El objetivo del proyecto es reducir el tamaño del shard principal a menos de 8 GB (y hasta menos de 6 GB) para permitir su ejecución en GPUs de consumo como una RTX 4050 Laptop de 6 GB, combinando la poda de expertos enrutados con el streaming del shard Engram PLE (11,52 GB) desde RAM/SSD mediante `--lazy-mode on -ot per_layer_token_embd=CPU` en llama.cpp.

Es relevante ahora porque demuestra empíricamente que la poda agresiva de expertos MoE (de 256 a 128 o 88) mantiene un rendimiento razonable en tareas de razonamiento y conocimiento (MMLU 75,00%, ARC-C 94,00%, GSM8K 73,00% con `k'=128`) mientras que la eliminación del shard Engram PLE colapsa la perplejidad. No obstante, el propio autor publica un aviso de auditoría de calidad advirtiendo de pérdidas severas en HumanEval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Engram Per-Layer Embedding (PLE) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (top-8 expertos activos por token) |
| Longitud de contexto | no disponible (evaluado con `ctx=8192`) |
| Tipos de cuantización | UD-IQ2_S (base), UD-IQ2_XXS (checkpoint en preparación) |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de tronco, 256 expertos enrutados por capa y top-8 activos por token. La variante `qwen4exp` incorpora una tabla Engram Per-Layer Embedding (PLE) de gran tamaño (11,52 GB en el shard `-00002`) que actúa como memoria de vocabulario ortogonal a la capacidad de los expertos MoE.

MAPLE (Manifold-Activated Pruning of Latent Experts) poda los expertos enrutados según una saliencia calculada sobre un corpus de calibración general local. Los checkpoints publicados aplican podas a `k'=128` (50% de poda, 7,76 GB de shard principal), `k'=88-EN` (65,6% de poda, solo inglés, 5,96 GB) y `k'=63` (control de "acantilado negativo", 4,83 GB). El autor documenta que la calibración local general (`gen100`, PPL 8,9305 ± 0,3289) supera al blending con datos upstream. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés y multilingüe.
- Razonamiento y conocimiento general (MMLU 75,00% en `k'=128`; ARC-Challenge 94,00%).
- Matemáticas (GSM8K 73,00% en `k'=128`; MGSM 66,00%).
- Cumplimiento de tool/JSON calling (100% en N=4 según el autor).
- Modo thinking desactivado por defecto en las evaluaciones; el autor indica que `low` thinking mejora HumanEval@30 a 56,67% y GSM8K@25 a 84,0% en `k'=128`.
- Capacidad de ejecución en GPU de 6 GB combinando shard podado en VRAM y shard PLE en CPU/SSD (`--lazy-mode on -ot per_layer_token_embd=CPU`).
- Generación de código muy degradada en las versiones actuales (HumanEval 26,22% en `k'=128`; 7,32% en `k'=88-EN`).

## Casos de uso

- Asistente local en portátil con GPU de 6 GB: el shard principal (`k'=128`, 7,76 GB) se coloca parcialmente en VRAM (`ncmoe=26`, 4.067 MiB) y el shard Engram PLE se transmite desde RAM/SSD, permitiendo ejecutar un MoE de 35B en hardware de consumo.
- Razonamiento y preguntas de conocimiento general: con MMLU 75,00% y ARC-C 94,00%, es adecuado para tareas de QA y clasificación en inglés donde no se requiera generación de código.
- Resolución de problemas matemáticos de nivel escolar: GSM8K 73,00% y MGSM 66,00% lo hacen viable para tutores o asistentes de ejercicios en entornos sin conexión.
- Integración en pipelines con tool/JSON calling: el 100% de cumplimiento (N=4) permite usarlo como backend de agentes simples que emiten JSON estructurado.
- Evaluación e investigación de técnicas de poda MoE: el repositorio incluye corpus de calibración, auditores de contaminación cero, slicer binario de expertos GGUF y suite de bakeoff para reproducir los experimentos.
- Despliegue en edge AI con llama.cpp: compatible con llama.cpp `b13004+`, con velocidades documentadas de 409,30 TPS en prompt processing y 21,81 TPS en generación en RTX 4050 Laptop para `k'=128`.
- Servicio multilingüe ligero: soporte de inglés y multilingüe, aunque la variante `k'=88-EN` está restringida a inglés.

## Benchmarks y rendimiento

Evaluados localmente con llama.cpp `b13004+` en NVIDIA GeForce RTX 4050 Laptop (6.140 MiB VRAM, `ctx=8192`, greedy `T=0.0`, thinking desactivado):

| Variante | Shard principal | WT2 PPL | MMLU (N=228) | ARC-C (N=150) | MMLU-Pro (N=112) | GSM8K (N=100) | MGSM (N=100) | HumanEval (N=164) | Tool/JSON (N=4) |
|---|---|---|---|---|---|---|---|---|---|
| Source 256exp (UD-IQ2_S) | Tronco completo + PLE | 6,90 ± 0,24 | - | - | - | - | - | - | - |
| MAPLE k'=128 | 7,76 GB | 8,05 ± 0,21 | 75,00% | 94,00% | 56,25% | 73,00% | 66,00% | 26,22% | 100,0% |
| MAPLE k'=88-EN | 5,96 GB | 9,84 ± 0,26 | 57,02% | 80,67% | 38,39% | 54,00% | Excluido (EN) | 7,32% | 100,0% |
| k'=63 (control) | 4,83 GB | 13,63 ± 0,38 | 42,54% | - | - | - | - | 0,0% | 75,0% |
| k'=128 sin PLE | Tronco aislado | 49,52 ± 2,42 | - | - | - | - | - | - | - |

Nota de auditoría del autor (2026-12-22): HumanEval(164) en `k'=128` es 27,44% según la revisión posterior (el README listaba 26,22%); MMLU 75,0% con 15/228 salidas vacías; MMLU-Pro 56,25% con 6/112 salidas vacías. En `k'=88-EN`: HumanEval 7,32%, GSM8K 54,0%, MMLU 57,02% (36/228 vacías), MMLU-Pro 38,39% (15/112 vacías), WT2 PPL 9,84. El checkpoint `160/256` UD-IQ2_XXS en preparación reporta TechAgent@20 = 95,0%, HumanEval@30 = 96,67%, GSM8K@30 = 96,67% y WT2 PPL 8,25.

## Requisitos de hardware

- VRAM estimada: 4.067 MiB para `k'=128` con `ncmoe=26`; 4.685 MiB para `k'=88-EN` con `ncmoe=12` y para `k'=63` con `ncmoe=0` (RTX 4050 Laptop, 6.140 MiB).
- Descarga total real: 17,5-19,3 GB (shard principal de 5,96-7,76 GB más shard Engram PLE de 11,52 GB), con hardlinking manual requerido.
- GPU recomendadas: RTX 4050 Laptop 6 GB validada por el autor; GPUs con 8 GB o más permiten mayor `ncmoe` y menor dependencia de CPU.
- Cabe en GPU de consumo: sí, en RTX 4050 6 GB con streaming del shard PLE desde CPU/SSD.
- Opciones de despliegue: llama.cpp `b13004+` con `--lazy-mode on -ot per_layer_token_embd=CPU`. No se documenta soporte para vLLM, Ollama o TGI.
- Rendimiento: `k'=128` 409,30 TPS pp512 / 21,81 TPS tg128; `k'=88-EN` 816,85 / 29,26 TPS; `k'=63` 1204,05 / 38,80 TPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | WT2 PPL 6,90 (UD-IQ2_S) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MAPLE k'=128 | 35B totales, 3B activos (podado a 128 expertos) | no disponible | MMLU 75,00%, GSM8K 73,00%, HumanEval 26,22% | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B-MAPLE k'=88-EN | 35B totales, 3B activos (podado a 88 expertos, EN) | no disponible | MMLU 57,02%, GSM8K 54,00%, HumanEval 7,32% | Apache 2.0 | Hugging Face (este repo) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | WT2 PPL 6,90 (UD-IQ2_S) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- HumanEval severamente degradado: 26,22-27,44% en `k'=128` y 7,32% en `k'=88-EN`; el autor desaconseja `k'=88-EN` para uso general.
- Salidas vacías significativas: 15/228 en MMLU y 6/112 en MMLU-Pro para `k'=128`; 36/228 y 15/112 para `k'=88-EN`.
- El shard Engram PLE (11,52 GB) es obligatorio: sin él, WT2 PPL colapsa de 8,93 a 49,52. La descarga total real es de 17,5-19,3 GB, no los 5,96-7,76 GB del shard principal.
- Requiere hardlinking manual y flags específicas de llama.cpp (`--lazy-mode on -ot per_layer_token_embd=CPU`).
- La variante `k'=88-EN` está restringida a inglés y excluye MGSM.
- El control `k'=63` muestra un acantilado negativo: HumanEval 0,0% y MMLU 42,54%.
- No hay baseline sin podar de HumanEval/GSM8K/MMLU, por lo que la degradación de la cuantización de 2 bits y la de la poda están confundidas.
- Riesgo de alucinación no cuantificado en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada en código limita su idoneidad en producción para tareas de programación.

## Enlaces

- Hugging Face: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
- Repositorio GitHub del proyecto: https://github.com/AmSach/qwen4-maple
- Repositorio del framework MAPLE: https://github.com/AmSach/maple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
