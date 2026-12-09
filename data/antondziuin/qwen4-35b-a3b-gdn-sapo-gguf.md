# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF

## Resumen

Qwen4-35B-A3B-GDN-SAPO-GGUF es una cuantización GGUF de 2 bits (familia IQ2) del modelo Qwen4-35B-A3B, un transformer MoE de Qwen con 35B de parámetros totales y aproximadamente 3B activos por token, que incorpora capas de atención lineal Gated DeltaNet. La publica AntonDziuin como un "injerto quirúrgico" (surgical graft) sobre el donante Unsloth Dynamic v3.1 UD-IQ2_M: solo sustituye los tensores Gated DeltaNet modificados por un ajuste RLVR y deja el resto de pesos bit-idénticos al donante original.

El problema que aborda es el despliegue de un MoE de 35B en GPUs de consumo de 16 GB de VRAM. El autor consigue un shard activo de 13,88 GiB en GPU más un shard PLE (embeddings posicionales) fijado en CPU de 10,73 GiB, con contexto configurable hasta 262K-1M tokens mediante atención de estado constante en las capas GDN.

Es relevante porque combina tres técnicas poco habituales en un mismo artefacto: cuantización dinámica 2-bit, ajuste RLVR (SAPO) limitado a las capas de atención lineal y decodificación especulativa con un draft MTP. La licencia es Apache-2.0 y el modelo está pensado para llama.cpp con soporte de los pre-tokenizadores qwen4exp y qwen4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 30 capas de atención lineal Gated DeltaNet (GDN) y capas de atención completa; incluye tensor NextN/MTP (blk.40) |
| Parámetros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parámetros activos | Aproximadamente 3B (denominación A3B); el ajuste LoRA entrena 25,62M parámetros (0,073% del núcleo de 35B) |
| Longitud de contexto | Hasta 262.144-1.000.000 tokens según configuración; 32K recomendado en 16 GB de VRAM |
| Tipos de cuantización | GGUF: mezcla IQ2_M del donante Unsloth, más Q4_K (attn_qkv_gate), Q8_0 (ssm_beta_alpha), Q6_K (ssm_out) en tensores GDN injertados; Q2_K en los tensores MTP blk.40 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 13,8804 GiB activo en GPU + 10,7291 GiB PLE fijado en CPU) |

## Arquitectura y entrenamiento

El modelo base es un MoE con atención híbrida: 30 capas usan Gated DeltaNet, un mecanismo de atención lineal con estado constante que evita el crecimiento cuadrático de la KV cache y permite contextos muy largos con memoria acotada. Sobre esa base, el autor aplica un ajuste RLVR denominado SAPO (True-SAPO) con LoRA de r=32 y alpha=64, restringido exclusivamente a los 30 tensores de las capas GDN. El ciclo v2 cycle_10 usa 160 prompts y 46 pasos SAPO durante 3,34 horas, con datos de allenai/IF_multi_constraints_upto5 (sin solapamiento con IFBench: 0/58), KodCode/KodCode-Light-RL-10K (344 filas bloqueadas contra HumanEval+), MATH-lighteval y gsm8k.

El injerto reemplaza solo 90 tensores GDN (30 x Q4_K attn_qkv_gate, 30 x Q8_0 ssm_beta_alpha, 30 x Q6_K ssm_out) y reduce los 3 tensores MTP blk.40 de Q4_K a Q2_K (-180 MiB en disco). Los 818 tensores restantes de 911 (93,96% de los bytes del shard 1, 95,8% de los pesos activos de blk.0..39) permanecen bit-idénticos por SHA-256 al donante Unsloth. Incluye un draft MTP de 0,46 GiB para decodificación especulativa en la variante LoRA.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo thinking (etiquetas think) y modo sin thinking.
- Razonamiento matemático y resolución de problemas de competición (entrenado con MATH-lighteval y GSM8K).
- Generación de código, con datos de KodCode-Light-RL-10K y evaluación en HumanEval+.
- Seguimiento de instrucciones con múltiples restricciones (IF_multi_constraints_upto5).
- Soporte de contexto largo real (NIAH 32K: 60/60 en todas las variantes).
- Compatibilidad con tool calling y function calling heredada del modelo base Qwen4.
- Capacidad multimodal opcional mediante el mmproj del Qwen4-35B-A3B original pasado con `--mmproj`.
- Decodificación especulativa con draft MTP (blk.40) en la variante LoRA v3 cycle_15.
- Idiomas: únicamente inglés declarado en la model card.

## Casos de uso

- Asistente de código en local: con 13,88 GiB en GPU y tool calling, se puede integrar en un servidor llama.cpp para autocompletado y refactorización en un equipo con RTX 5080 (134-136 tok/s medidos).
- Razonamiento matemático en el borde: el ajuste sobre MATH-lighteval y GSM8K lo hace útil para tutores o validadores de ejercicios ejecutados en una sola GPU de 16 GB.
- Agentes multi-paso con contexto largo: las capas GDN de estado constante permiten mantener 262K-1M tokens con KV cache q4_0, adecuado para analizar repositorios o documentos extensos.
- Procesamiento de instrucciones con restricciones: útil para generar respuestas que cumplan varias condiciones simultáneas (formato, longitud, contenido), evaluado con IFBench.
- Despliegue en estaciones de trabajo modestas: con 12 GB de GPU y 16 GB de RAM se pueden descargar 10 capas MoE a CPU (`--n-cpu-moe 10`) y mantener 16K de contexto.
- Servicio de chat conversacional self-hosted: el formato de razonamiento deepseek y la plantilla de chat de Qwen4 permiten montar una API compatible con endpoints en una máquina de consumo.
- Investigación en cuantización: el repositorio incluye 56 tests offline y `recompute_stats.py` para reproducir métricas, útil para estudiar el impacto del injerto selectivo.

## Benchmarks y rendimiento

Datos de la model card (semilla única, seed=42, top_p=0.95, top_k=20, T=1.0 en Think, límite de 16.384 tokens en Think y 4.096 en HumanEval+):

| Modelo | Tamaño (GiB) | WikiText-2 KLD / Top-1 | GPQA (198) | HumanEval+ (164) | IFB-Think S / L (300) | IFB-NT S / L (300) | Media 4 bench | NIAH 32K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Q8_0 | 35,61 | 0,00000 / 100,0% | 79,80% | 89,02% | 39,67% / 48,67% | 23,00% / 28,00% | 57,87% | 60/60 |
| Q8_0 + LoRA v3 c15 | 35,68 | no disponible | 79,80% | 91,46% | 44,67% / 52,33% | 24,67% / 31,00% | 60,15% | 60/60 |
| Unsloth UD-IQ2_M (donante) | 14,06 | 0,13495 / 85,00% | 77,78% | 86,59% | 37,67% / 48,00% | 23,67% / 27,67% | 56,42% | 60/60 |
| Unsloth UD-IQ2_S | 13,06 | 0,16318 / 83,66% | 76,77% | 88,41% | 40,33% / 49,00% | 22,00% / 27,0% | no disponible | no disponible |

El propio autor indica que su build v2 c10 obtiene 44,00% en IFBench-Think, por encima de sus builds v3 c15 de 2 bits (37,67-39,33%), y que la variante Q8_0 con LoRA v3 c15 alcanza 60,15% de media en cuatro benchmarks. Rendimiento medido en llama.cpp: 134-136 tok/s en RTX 5080 con 32K de contexto y KV q8_0.

## Requisitos de hardware

- VRAM mínima: 13,88 GiB para el shard activo en GPU; el shard PLE de 10,73 GiB se fija en CPU.
- RAM del host: 12-16 GB como mínimo; con 16 GB de RAM se recomienda `--load-mode mmap --lazy-mode on --cache-ram 0`.
- GPU recomendadas: RTX 5080 (medido), RTX 4090, RTX 4080, A100 y H100; en GPUs de 12 GB se descargan 10 capas MoE a CPU.
- Cabe en GPU de consumo de 16 GB; en 12 GB requiere offload parcial de capas MoE a CPU.
- Despliegue: llama.cpp con `llama-server -hf` (imprescindible versión con pre-tokenizadores qwen4exp y qwen4); no se menciona soporte de vLLM para la variante GGUF (el autor remite a la LoRA para vLLM).
- Contexto largo: 262K-1M tokens con KV q4_0, `-ub 64` y `--n-cpu-moe 4` en GPU de 16-24 GB.
- Throughput: 134-136 tok/s en RTX 5080 a 32K de contexto; no se publican datos de latencia para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GDN-SAPO-GGUF (este) | 56,4B totales / ~3B activos | hasta 1M | IQ2_M + injertos Q4_K/Q8_0/Q6_K | Apache-2.0 | GGUF en HF, llama.cpp |
| Unsloth UD-IQ2_M (donante) | 56,4B totales | hasta 1M (según base) | IQ2_M dinámica | Apache-2.0 | GGUF en HF |
| Unsloth UD-IQ2_S | 56,4B totales | hasta 1M (según base) | IQ2_S dinámica | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B base Q8_0 | 56,4B totales | hasta 1M | Q8_0 | Apache-2.0 | safetensors/GGUF |

Frente al donante UD-IQ2_M, este build mejora HumanEval+ (89,02% vs 86,59% en Q8_0; el dato comparable del donante es 86,59%) y la media de cuatro benchmarks (57,87% vs 56,42%), con un KLD de WikiText-2 no publicado para el build injertado. No hay datos de benchmarks frente a otros modelos de la misma categoría fuera de la familia Qwen4.

## Limitaciones y advertencias

- Solo inglés declarado; no se garantiza calidad multilingüe.
- Cuantización de 2 bits: el KLD de WikiText-2 del donante es 0,13495 con 85,00% de Top-1, lo que implica degradación medible frente a Q8_0.
- El ajuste SAPO se limita a las capas GDN; las capacidades fuera de ese subconjunto dependen íntegramente del donante.
- Riesgo de alucinación inherente al modelo base, no mitigado por el ajuste RLVR.
- Los benchmarks son de semilla única (seed=42) y no incluyen intervalos de confianza; el autor lo advierte explícitamente.
- Requiere una versión muy reciente de llama.cpp con pre-tokenizadores qwen4exp y qwen4; versiones anteriores fallan.
- El shard PLE debe residir en CPU; intentar cargarlo en VRAM de 16 GB no es viable.
- Los tensores MTP blk.40 se degradan a Q2_K, lo que puede afectar a la calidad de la decodificación especulativa.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo es solo texto en formato GGUF; la visión requiere el mmproj externo del Qwen4-35B-A3B original.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- Repositorio de código y tests: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- LoRA standalone (v3 c15 y v2 c10) y draft MTP: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA
- Variante abliterada: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
