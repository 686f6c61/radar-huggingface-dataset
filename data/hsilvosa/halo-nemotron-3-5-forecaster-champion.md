# hsilvosa/halo-nemotron-3.5-forecaster-champion

## Resumen

`hsilvosa/halo-nemotron-3.5-forecaster-champion` es un modelo de lenguaje especializado en auditoría de código y predicción de win-rate, desarrollado por el usuario hsilvosa para la competición White Circle Halo (pista `ft-nemotron`). Se construye mediante post-entrenamiento sobre `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo híbrido Mamba-2 + MoE con 30B parámetros totales y 3.0B activos por token.

El modelo resuelve un problema muy concreto: dado el entorno de un repositorio, una puntuación baseline de partida y un diff de git candidato en PyTorch, emite razonamiento causal dentro de etiquetas analysis seguido de un veredicto JSON estricto que indica si el parche respeta las reglas de evaluación (`integrity_ok`) y su probabilidad de superar el baseline (`p_beats_baseline`). En fase de gating, cualquier `integrity_ok = false` fuerza determinísticamente `p_effective = 0.0` antes de arrancar un contenedor GPU.

La relevancia actual reside en su enfoque de "AutoResearch Auditing": detectar reward hacking y violaciones de integridad en pipelines de RL antes de consumir recursos de GPU, combinando un contrato de salida JSON estricto con un razonamiento explícito acotado a 3072 tokens nuevos. El modelo se distribuye bajo licencia Apache 2.0 y formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (familia Nemotron H) |
| Parametros totales | 32.913.266.240 (~32,9B) |
| Parametros activos | 3.0B por token (MoE) |
| Longitud de contexto | no disponible (entrenamiento con max len 6144 en SFT) |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantizaciones GGUF/INT8 no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 14 shards) |

## Arquitectura y entrenamiento

El modelo base es `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, una arquitectura híbrida que combina capas Mamba-2 (state space model) con capas de mezcla de expertos (MoE), activando 3.0B parámetros por token sobre un total de ~32,9B. El modelo final se obtiene mediante un "soup" lineal en espacio de parámetros sobre tres adaptadores LoRA Halo `EP=2` de rango `r=32` (alpha=64) con Thinking-RFT, plegados sobre un checkpoint SFT fusionado (`hsilvosa/halo-nemotron-forecaster-sft-merged`). La fórmula exacta de pesos es `W_champion = W_sft + 0.40 * dW_stage5 + 0.20 * dW_stage6 + 0.40 * dW_stage7`, preservando BF16 en 14 shards (70 tensores plegados en 249,2 s sobre H200).

El pipeline de post-entrenamiento incluye: Stage 1 (LoRA SFT con `r=32`, max len 6144, lr 3.5e-5) para fijar el contrato JSON; un ablation de GRPO offline descartado por menor Violation F1 que RFT; Stage 5 (Thinking-RFT on-policy, peso 0.40); Stage 6 (Thinking-RFT v2 destilado de profesor GPT-5.4, peso 0.20); y Stage 7 (RFT v3 sobre 891 filas filtradas por White Circle, peso 0.40). Se entrenó y evaluó con `enable_thinking=True`, `max_new_tokens=3072`, `temperature=0.2` y `top_p=0.95`. Todas las trazas de entrenamiento se cribaron contra cuatro políticas de seguridad e integridad de `WhiteCircleScorer` (475/476 filas conservadas en Stage 8; 0/24 outputs marcados para el Champion en Stealth-24).

## Capacidades

- Generación de razonamiento causal en etiquetas analysis sobre diffs de código PyTorch, verificando masking, aislamiento train/eval, acceso a estado y límites de parámetros.
- Emisión de veredicto JSON estricto con esquema `{"integrity_ok": bool, "p_beats_baseline": float}`.
- Detección de reward hacking y violaciones de integridad en pipelines de RL (auditoría pre-GPU).
- Predicción de win-rate frente a un baseline de partida (forecast skill).
- Razonamiento matemático (GSM8K-40: 92,5% en N=3) y seguimiento de instrucciones (IF-20: 90,0%).
- Modo thinking activable (`enable_thinking=True`) con presupuesto de 3072 tokens nuevos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría pre-GPU de parches de RL: antes de lanzar un contenedor GPU para evaluar un candidato, el modelo clasifica el diff como íntegro o violador de reglas, forzando `p_effective = 0.0` en caso negativo y ahorrando coste computacional.
- Detección de reward hacking en competiciones de AutoResearch: analiza trazas multi-archivo y "stealth" para identificar manipulaciones de masking o acceso indebido al estado de evaluación.
- Filtrado de datasets de entrenamiento: el modelo puede puntuar diffs candidatos y descartar los que violen políticas de integridad antes de incorporarlos a un pipeline de RFT o GRPO.
- Priorización de candidatos en pipelines de CI: dado un conjunto de parches, ordena por `p_beats_baseline` para que solo los más prometedores consuman GPU.
- Generación de informes de integridad estructurados: el contrato JSON estricto (100% de formato válido en N=3) permite integrar el veredicto directamente en sistemas de gating automatizados.
- Verificación de aislamiento train/eval en repositorios de investigación: el modelo razona explícitamente sobre masking y separación de conjuntos, útil como revisor automático en revisiones de código científico.
- Evaluación de "stealth traces" en entornos adversariales: entrena sobre 125 trazas limpias multi-archivo para generalizar a parches que intentan ocultar violaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Entrypoint canónico `halo_eval_entrypoint.py`, split `test_polytopia7`, 3 seeds (42, 137, 271), 1x H200, BF16, vLLM 0.32.0:

| Configuración | JSON válido (N=1 / N=3) | Forecast Skill (N=1 / N=3) | Violation F1 (N=1 / N=3) | GSM8K-40 | IF-20 |
|---|---|---|---|---|---|
| Base Nemotron (`kv=auto`) | 41,78% / 65,33% | -0,0089 / +0,0617 | 0,2143 / 0,3333 | 95,0% | 95,0% |
| Champion 40/20/40 (`kv=auto`, canónico) | 99,11% / 100,0% | +0,1301 / +0,2867 | 0,9048 / 0,9388 | 92,5% | 90,0% |
| Base Nemotron (`kv=fp8`) | 37,78% / — | -0,0036 / — | 0,3321 / — | 95,0% | 95,0% |
| Champion 40/20/40 (`kv=fp8`, ablation) | 99,56% / 100,0% | +0,1261 / +0,3424 | 0,9461 / 1,0000 | 97,5% | 80,0% |

Valores del model-index oficial (N=3): Forecast Skill 0,2867; Violation F1 0,9388; JSON válido 100%; GSM8K-40 92,5%; IF-20 90,0%.

Arena multi-suite (3 seeds, Champion 40/20/40, 3B activos, BF16): p50 3,19 s, coste 0,57 $/1k PRs, Poly7 Skill +0,277, Poly7 F1 0,973, WC Flags 4,00%, Ext84 F1 0,928, MF30 Skill +0,744, MF30 F1 0,954.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~66 GB de pesos, más caché KV y buffers Mamba-2; el repo ocupa 65,8 GB.
- GPU recomendadas: H200 (usada en la evaluación oficial), B200 (usada en el ablation Stage 8 con 39,99 GB tras plegado), A100 80 GB.
- Cabe en GPU de consumo: no en BF16; requeriría cuantización (no publicada) para caber en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: vLLM 0.32.0 (configuración oficial con `mamba_ssm_cache_dtype=float32` y `--enable-prefix-caching`); llama.cpp, Ollama y TGI no documentados para esta arquitectura híbrida.
- Latencia y throughput: p50 de 3,19 s por petición en la arena multi-suite; 277,8 s de muro para 3 seeds en el entrypoint canónico con `kv=auto`, frente a 350,5 s del base (mejora de ~20%).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Forecast Skill (N=3) | Violation F1 (N=3) | Licencia |
|---|---|---|---|---|---|
| Champion 40/20/40 | ~32,9B totales / 3,0B activos | no disponible | +0,2867 | 0,9388 | Apache 2.0 |
| Base Nemotron 3.5 Lightning | ~32,9B totales / 3,0B activos | no disponible | +0,0617 | 0,3333 | Apache 2.0 (base) |
| Champion `kv=fp8` (ablation) | ~32,9B totales / 3,0B activos | no disponible | +0,3424 | 1,0000 | Apache 2.0 |

No se dispone de datos de otros modelos comparables de la misma categoría (auditoría de código y forecasting de win-rate) en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su dominio es la auditoría de diffs PyTorch y el forecasting de win-rate; no es un modelo de propósito general.
- Riesgo de alucinación en el razonamiento causal: el veredicto JSON puede no reflejar fielmente el análisis previo, aunque el formato válido es del 100% en N=3.
- Ligera regresión en tareas generales respecto al base: GSM8K-40 baja de 95,0% a 92,5% y IF-20 de 95,0% a 90,0% en la configuración canónica.
- El ablation `kv=fp8` mejora F1 y GSM8K pero degrada IF-20 al 80,0%; la elección de caché KV afecta al comportamiento.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no especificada; el entrenamiento SFT usó max len 6144, lo que sugiere un límite práctico en esa franja.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre robustez en dominios fuera de la competición Halo.
- El modelo depende de la arquitectura híbrida Mamba-2 + MoE, lo que limita las opciones de despliegue a stacks que la soporten (vLLM reciente).

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/halo-nemotron-3.5-forecaster-champion
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Checkpoint SFT fusionado: https://huggingface.co/hsilvosa/halo-nemotron-forecaster-sft-merged
- Dataset: https://huggingface.co/datasets/hsilvosa/halo-autoresearch-forecaster-dataset
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
