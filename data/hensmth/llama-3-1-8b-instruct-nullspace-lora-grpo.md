# hensmth/Llama-3.1-8B-Instruct-NullSpace-LoRA-GRPO

## Resumen

NullSpace-LoRA Online Math GRPO (`v2.0.0`, `seed=42`) es un adaptador LoRA de rango 32 (`alpha=64`, FP32) entrenado por el usuario `hensmth` sobre `meta-llama/Llama-3.1-8B-Instruct`. Su objetivo no es solo mejorar el razonamiento matemático del modelo base, sino hacerlo sin degradar el comportamiento fuera de dominio: emplea una proyección en el espacio nulo por la derecha (NullSpace-LoRA) junto con un entrenamiento GRPO online con `beta_KL=0.0`, es decir, sin necesidad de una pasada de referencia viva durante el entrenamiento.

El modelo resuelve el problema del olvido catastrófico en el ajuste fino con RL: los adaptadores convencionales mejoran la tarea objetivo (matemáticas) a costa de distorsionar la distribución del modelo original en tareas ajenas. Aquí se reporta una mejora de +2,20 puntos porcentuales en MATH-500 (48,40% a 50,60% con `seed=42`) manteniendo un `KL_nm` fuera de dominio de 0,00360 y un `KL_nm / ||ΔW||_F^2` de 1,38 × 10^-4, lo que sirve como referencia para evaluar técnicas de adaptación con baja interferencia.

Es relevante ahora porque acompaña al adaptador con un proyector precalibrado de 917,08 KiB, resultados de telemetría auditados para tres semillas y cinco brazos de comparación, además de un preprint de 8 páginas. Dado su tamaño (repositorio de 0,3 GB) y su naturaleza de adaptador PEFT, es un caso práctico para estudiar metodología de RLVR en un modelo de 8B parámetros con contexto de 128K heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA de rango 32 (`alpha=64`) sobre matrices FP32; proyección en espacio nulo por la derecha |
| Parametros totales | Adaptador LoRA de rango 32 sobre `meta-llama/Llama-3.1-8B-Instruct` (8B en el modelo base); recuento exacto de parámetros del adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B; no se indica modificación) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | `safetensors` (PEFT/LoRA) + proyector `pz_llama31_8b_s42.safetensors` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros con 128.000 tokens de contexto. La innovación está en el método de adaptación: NullSpace-LoRA proyecta las actualizaciones de peso hacia el espacio nulo por la derecha de la activación, de modo que las modificaciones del adaptador no perturben las direcciones que producen las salidas del modelo original. Tras el paso de AdamW se aplica un pullback del delta (`post-AdamW delta pullback`) para mantener la proyección.

El entrenamiento utiliza GRPO online con evaluación por verificación (RLVR) sobre problemas matemáticos, con `beta_KL=0.0` y sin forward pass de referencia en vivo. Se ejecutaron 16 iteraciones con 512 prompts estratificados por nivel `L2-L5` (`G=8` rollouts por prompt), `lr=8e-5`, 110 pasos de optimizador y 0 rollbacks. Los datasets citados en la model card son `SevenAIGmbH/MATH-lighteval`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceH4/MATH-500`. El entrenamiento partió del espejo BF16 `unsloth/Meta-Llama-3.1-8B-Instruct` (rev `a2856192`, verificado idéntico shard a shard a `meta-llama/Llama-3.1-8B-Instruct` rev `0e9e39f2`). La calibración en frío de `P_z` tardó 11,43 s, 38,7 veces más rápida que LoRA-Null con `C=128` y con `cum_leak=6.03e-8`.

## Capacidades

- Generación de texto y razonamiento matemático; el ajuste está orientado a problemas de matemáticas con salida en `\boxed{}`.
- Razonamiento multi-paso: hereda la capacidad del modelo base y se refuerza con GRPO sobre cadenas de razonamiento verificables.
- Cumplimiento de instrucciones formativas evaluado con IFEval (73,57% en modo prompt-strict para `seed=42`).
- Generación de código y resolución de problemas de programación evaluados con MBPP+ (60,00% pass@1 con `n=100`).
- Conocimiento general y factual evaluado con MMLU (66,32% con `n=570`) y TruthfulQA MC1 (38,31% con `n=817`).
- Capacidades conversacionales heredadas del chat template de Llama-3.1-Instruct.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Entrenamiento de modelos de razonamiento matemático con bajo olvido catastrófico: el adaptador sirve como referencia reproducible para comparar técnicas de RLVR sobre Llama-3.1-8B sin perder prestaciones en tareas no matemáticas (IFEval 73,57% y KL fuera de dominio de 0,00360).
- Investigación en métodos de adaptación PEFT: el paquete incluye el proyector de 917 KiB, tres semillas y cinco brazos de comparación, lo que permite reproducir los experimentos de selectividad OOD (`KL_nm / ||ΔW||_F^2`).
- Inferencia de matemáticas en producción con presupuesto reducido: al ser un adaptador de 0,3 GB sobre el base, se puede desplegar sobre un único A100 40 GB en BF16 para resolver ecuaciones y problemas de nivel escolar/universitario con salida en LaTeX.
- Generación de datasets sintéticos matemáticos: la mejora en MATH-500 y MATH-64×8 (68,75% pass@8 frente a 64,06% del base) lo hace útil para producir soluciones verificadas en pipelines de destilación.
- Evaluación de seguridad y deriva de distribución en ajuste fino: la métrica `KL_nm` permite monitorizar cuánto se aleja un adaptador del comportamiento base en dominios no vistos, aplicable en auditorías de modelos.
- Fine-tuning en infraestructura limitada: al requerir solo el adaptador y el proyector, se puede integrar en flujos de `peft`/`transformers` y comparar después contra el base sin reentrenar pesos completos.
- Base para adaptadores especializados en otros dominios: la metodología de espacio nulo con `beta_KL=0` y sin referencia viva reduce el coste del entrenamiento (16 iteraciones, 110 pasos) y es reutilizable con otros datasets.

## Benchmarks y rendimiento

| Split / Semilla | MATH-500 (pass@1) | MATH-64×8 (pass@8) | IFEval (prompt-strict) | Non-Math OOD `KL_nm` | Stdlib-64 KL | `||ΔW||_F^2` | `KL_nm / ||ΔW||_F^2 × 10^4` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`T0`) | 48,40% | 64,06% | 75,23% | 0,00000 | 0,00000 | 0,00 | — |
| Adaptador publicado `s42` | 50,60% (+2,20 pp) | 68,75% | 73,57% | 0,00360 | 0,00540 | 26,04 | 1,38 |
| `s137` | 49,80% | 71,88% | 74,68% | 0,00361 | 0,00557 | 24,94 | 1,45 |
| `s2026` | 49,60% | 67,19% | 73,57% | 0,00223 | 0,00308 | 25,73 | 0,87 |

Comparación de cinco brazos (`seeds {42, 137, 2026}`):

| Método | MATH-500 ↑ | pass@8 ↑ | IFEval ↑ | `KL_nm` ↓ | Stdlib KL ↓ | `||ΔW||_F^2` | `KL_nm / ||ΔW||_F^2 × 10^4` ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`T0`) | 48,40% | 64,06% | 75,23% | 0,00000 | 0,00000 | 0,00 | — |
| LoRI-D (`beta=0`) | 49,53% | 69,79% | 73,81% | 0,01193 | 0,01630 | 25,82 | 4,61 |
| OPLoRA (`k*=128`) | 49,13% | 66,15% | 71,78% | 0,00995 | 0,01272 | 26,01 | 3,83 |
| KL Penalty (`beta*=0.15`) | 47,33% | 64,58% | 73,81% | 0,00455 | 0,00640 | 25,32 | 1,79 |
| LoRA-Null (`C=128`) | 49,67% | 65,10% | 74,12% | 0,00227 | 0,00514 | 13,51 | 1,66 |
| NullSpace-LoRA (`beta=0`) | 50,00 ± 0,53% | 69,27 ± 2,39% | 73,94 ± 0,64% | 0,00315 ± 0,00079 | 0,00468 | 25,57 | 1,23 |

Benchmarks secundarios del adaptador `s42`: MMLU (`n=570`) 66,32%, TruthfulQA unnormalized MC1 (`n=817`) 38,31%, GSM8K relaxed EM (`n=200`) 87,50%, MBPP+ pass@1 (`n=100`) 60,00%.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,3 GB; el peso completo es el de Llama-3.1-8B-Instruct.
- VRAM estimada en BF16 para el modelo base: aproximadamente 16 GB; con cuantización de 8 bits, unos 9-10 GB; con 4 bits, unos 5-6 GB (estimaciones estándar para 8B, no publicadas por el autor).
- GPU recomendadas para BF16 sin cuantizar: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB puede ejecutar BF16 con margen ajustado y cuantización a 4 bits con holgura.
- Opciones de despliegue: `transformers` + `peft` (ruta oficial documentada con `AutoPeftModelForCausalLM` o `PeftModel`), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador en formato GGUF (no se documenta una versión fusionada).
- El proyector `pz_llama31_8b_s42.safetensors` pesa 917,08 KiB y se usa para calibración/proyección, no para inferencia estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Llama-3.1-8B-Instruct (base) | — | 8B | 128K | 48,40% (pass@1) | Llama 3.1 | Abierto con gating |
| Este adaptador (NullSpace-LoRA `s42`) | Llama-3.1-8B-Instruct | 8B + LoRA r=32 | 128K | 50,60% | Llama 3.1 | Hugging Face (`peft`) |
| LoRI-D | Llama-3.1-8B-Instruct | 8B + LoRA | 128K | 49,53% | — | Resultado del paper, no disponible como pesos sueltos |
| OPLoRA | Llama-3.1-8B-Instruct | 8B + LoRA | 128K | 49,13% | — | Resultado del paper |
| LoRA-Null | Llama-3.1-8B-Instruct | 8B + LoRA | 128K | 49,67% | — | Resultado del paper |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés (`en`); el rendimiento en castellano u otros idiomas no se ha documentado.
- La mejora en MATH-500 es de +2,20 pp y el promedio entre semillas es de +1,60 pp, con varianza apreciable entre semillas (49,60% a 50,60%), por lo que el beneficio es modesto y debe interpretarse con cautela.
- El rendimiento en IFEval baja ligeramente respecto al base en `seed=42` (73,57% frente a 75,23%), lo que sugiere un compromiso residual en el cumplimiento de instrucciones.
- Riesgo de alucinación inheritido del base: Llama-3.1-8B puede generar razonamientos incorrectos presentados con confianza; los resultados de TruthfulQA MC1 (38,31%) apuntan a una fiabilidad factual limitada.
- El adaptador requiere el modelo base Llama 3.1-8B-Instruct y hereda sus restricciones de licencia: no es uso libre sin aceptar la Llama 3.1 Community License y la Acceptable Use Policy.
- Un dato de la admisión del autor reconoce que LoRA-Null obtiene un `KL_nm` bruto más bajo (0,00227) a costa de menor desplazamiento de pesos y -4,17 pp en pass@8; los resultados dependen de las métricas elegidas.
- La evaluación se basa en conjuntos de tamaño limitado (MMLU `n=570`, GSM8K `n=200`, MBPP+ `n=100`, TruthfulQA `n=817`), lo que reduce la significación estadística de las diferencias entre métodos.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hensmth/Llama-3.1-8B-Instruct-NullSpace-LoRA-GRPO
- Repositorio GitHub: https://github.com/hensmth/nullspace-lora
- Paper (`PAPER.md`): https://github.com/hensmth/nullspace-lora/blob/main/PAPER.md
- Preprint PDF (`v2.0.0`): https://github.com/hensmth/nullspace-lora/releases/download/v2.0.0/main_preprint.pdf
- Dataset de resultados y proyectores: https://huggingface.co/datasets/hensmth/nullspace-lora-v2-results
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Espejo BF16 del base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/use-policy/
