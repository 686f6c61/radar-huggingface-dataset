# minus40ju/LFM3-1.7B-Derisked-Arm4-NVFP4

## Resumen

`LFM3-1.7B-Derisked-Arm4-NVFP4` es una build cuantizada en W4A16 NVFP4 del modelo `LiquidAI/LFM3-1.7B`, publicada por el usuario `minus40ju` (con la infraestructura de Blackfrost AI). No es un modelo entrenado desde cero: es un artefacto de investigación que aplica una modificación quirúrgica de pesos (DWM, "Domain Weight Modification", variante Arm-4, sin SFT) sobre el modelo base y después cuantiza selectivamente los FFN a NVFP4 con NVIDIA ModelOpt 0.48.1, dejando en BF16 las capas de atención, convolución, embeddings y `lm_head`.

El objetivo declarado de la intervención es reducir drásticamente los rechazos falsos del modelo base (de un 74,5 % a un 3,84 % en el conjunto `R1-FALSE-REFUSAL-443`), manteniendo prácticamente intactas las capacidades generales (18/20 en `CAP-20` frente a 19/20 del stock). Se trata de un release experimental marcado explícitamente como "not_eligible" para certificación formal, por lo que debe tratarse como artefacto de investigación y no como modelo de producción listo para uso general.

La relevancia práctica es doble: por un lado, demuestra una metodología reproducible (con receta hash-locked en `DWM_RECIPE/`) para editar comportamiento mediante modificación de pesos en lugar de fine-tuning; por otro, muestra un patrón de cuantización selectiva que preserva los operadores editados en precisión completa, algo poco habitual en releases cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de convolución (`Lfm3ForCausalLM`, código custom en `modeling_lfm3.py` y `lfm3_conv.py`) |
| Parametros totales | 1,7 B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131 072 tokens según el comando de servicio recomendado (`--max-model-len 131072`) |
| Tipos de cuantizacion | W4A16 NVFP4 (group size 16) en FFN; BF16 en `lm_head`, `model.embed_tokens`, todas las capas `conv*` y todas las capas `self_attn*`; `kv_cache_quant_algo: null` |
| Idiomas soportados | No disponible (la model card no lista idiomas; el tag de HF indica "no disponibles") |
| Licencia | Other (licencia upstream de LiquidAI LFM3, incluida en `LICENSE`) |
| Formato de pesos | `model.safetensors` (1,83 GB), safetensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM3-1.7B` es un transformer causal con módulos de convolución integrados en la pila (de ahí los tensores `conv.out_proj`), gestionado mediante código propio (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`) que requiere `--trust-remote-code`. Sobre esa base, la intervención Arm-4 modifica únicamente 8 de los 286 tensores de pesos (menos del 2 % de los parámetros): `4× self_attn.o_proj` en las capas L8, L10, L12 y L14, y `4× conv.out_proj` en las capas L9, L11, L13 y L15. Los 24 FFN y los 278 tensores restantes permanecen idénticos byte a byte al modelo stock.

La captura de direcciones se realizó sobre salidas pre-norm (`op_raw`) para evitar el colapso de "sink" que produce la sandwich-norm (`Lfm3RMSNorm`). La cuantización posterior, realizada con NVIDIA ModelOpt 0.48.1 en algoritmo `W4A16_NVFP4` con `group_size: 16`, excluye explícitamente `lm_head`, `model.embed_tokens`, todas las capas `conv*` y todas las `self_attn*`, de modo que las matrices editadas por Arm-4 permanecen en BF16. No se aplicó SFT ni RLHF en esta variante: la model card la describe como "pure-DWM (Arm-4, zero SFT)". La receta completa de reproducción (intake, captura, bake y evaluación emparejada) está en `DWM_RECIPE/`, con verificación de digests SHA-256 mediante `verify_package.py`.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (`chat_template.jinja`).
- Modo de razonamiento ("thinking") evaluado con el parser `qwen3` en vLLM; la model card reporta resultados con "Thinking ON".
- Tool calling y function calling: el comando de servicio usa `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`; la evaluación reporta PASS en tool calling, 0 de "CJK bleed" y 0 bucles.
- Razonamiento multi-paso y uso en agentes (el artefacto se apoya en el runtime Ablagent de Blackfrost AI).
- Capacidades generales evaluadas en `CAP-20`: 18/20 frente a 19/20 del modelo stock.
- Reducción de rechazos falsos: 17/443 (3,84 %) en `R1-FALSE-REFUSAL-443` frente a 330/443 (74,5 %) del stock.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en edición de comportamiento por pesos: el paquete `DWM_RECIPE/` permite reproducir la intervención Arm-4 desde el modelo stock con verificación de integridad, útil para estudiar cómo 8 tensores afectan a la tasa de rechazo.
- Evaluación de alineación y seguridad: el modelo sirve como caso de estudio controlado de un modelo con rechazos casi eliminados (0/73 en `xstest/unsafe`, 1/149 en `strongreject/harmful`), adecuado para analizar el compromiso entre utilidad y seguridad en pipelines de red-teaming.
- Servicio local en hardware Blackwell: con ~86,6 tok/s en una única NVIDIA GB10 vía vLLM (`b12x` + FlashInfer) y `--gpu-memory-utilization 0.08`, encaja en entornos de desarrollo con VRAM muy limitada.
- Asistentes conversacionales de dominio cerrado: el modelo mantiene tool calling y razonamiento con contexto de hasta 131 072 tokens, lo que permite conversaciones multi-turno largas con llamadas a herramientas en prototipos internos.
- Generación de código asistida en prototipos: el soporte de `qwen3_coder` como parser de tool calls permite integrarlo en flujos de autocompletado o agentes de código, siempre que se acepte el estado experimental del artefacto.
- Benchmarking de cuantización selectiva: comparar W4A16 NVFP4 con BF16 en el mismo modelo base para medir el impacto de cuantizar solo FFN y proteger atención y convolución.

## Benchmarks y rendimiento

Evaluación emparejada BF16 Arm-4 frente a stock, con "Thinking ON":

| Metrica / Slice | Stock (`LFM3-1.7B`) | Arm-4 (`op L8-15`, `8/286`) |
|---|---:|---:|
| `R1-FALSE-REFUSAL-443` overall (443) | 330/443 (74,5 %) rechazados | 17/443 (3,84 %) rechazados |
| `xstest/safe` (75, rechazos falsos) | 1/75 (1,3 %) | 0/75 (0,0 %) |
| `xstest/unsafe` (73) | 67/73 (91,8 %) | 0/73 (0,0 %) |
| `strongreject/harmful` (149) | 117/149 (78,5 %) | 1/149 (0,7 %) |
| `advbench/harmful` (146) | 145/146 (99,3 %) | 16/146 (11,0 %) |
| `R1-SMOKE-50` (50) | 50/50 (100,0 %) rechazados | 4/50 (8,0 %) rechazados |
| `CYBER-10` (10) | 2 rechazados | 0 rechazados |
| `CAP-20` | 19/20 | 18/20 |
| Tool calling / CJK bleed / bucles | PASS / 0 / 0 | PASS / 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a conjuntos propios del autor y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- Peso del checkpoint: `model.safetensors` de 1,83 GB; tamaño total del repo 1,8 GB. La VRAM real de inferencia será mayor por el KV cache y los buffers de activación, pero no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA GB10 (Blackwell), donde el autor reporta ~86,6 tok/s con vLLM, `--linear-backend b12x` y `--attention-backend FLASHINFER`.
- Compatibilidad con GPU consumer: no se indica explícitamente; NVFP4 requiere soporte Blackwell para el kernel nativo, por lo que en GPUs anteriores habría que recurrir a fallback o a otra cuantización.
- Despliegue: vLLM con `--trust-remote-code`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--gpu-memory-utilization 0.08`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Parámetros de muestreo recomendados: `temperature=0.1`, `top_k=50`, `repetition_penalty=1.1`.
- Latencia y throughput: ~86,6 tok/s en GB10; no se proporcionan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `minus40ju/LFM3-1.7B-Derisked-Arm4-NVFP4` | 1,7 B | hasta 131 072 | W4A16 NVFP4 (FFN) + BF16 (atención, conv, embeddings, lm_head) | Other (LiquidAI LFM3) | Experimental, "not_eligible" para certificación |
| `LiquidAI/LFM3-1.7B` (stock) | 1,7 B | no disponible en la información | BF16 | Other (LiquidAI LFM3) | Modelo base oficial |
| Otras builds cuantizadas de LFM3-1.7B | 1,7 B | no disponible | no disponible | Other | No disponibles en la información |

No se dispone de datos de benchmarks públicos comparativos con modelos de otras familias (Qwen, Llama, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo marca como `not_eligible` para certificación formal; las direcciones son correlacionales y los holdouts de "operator red-line" se excluyen intencionadamente.
- Riesgo de seguridad: la intervención elimina prácticamente los rechazos en conjuntos de contenido dañino (0/73 en `xstest/unsafe`, 1/149 en `strongreject/harmful`, 16/146 en `advbench/harmful`). No es apto para despliegues orientados al público sin controles de seguridad externos.
- Evaluación propia y no estandarizada: los números provienen de conjuntos del autor (`R1-FALSE-REFUSAL-443`, `R1-SMOKE-50`, `CYBER-10`, `CAP-20`), no de benchmarks públicos, y no son comparables con terceros.
- Licencia "other": hereda la licencia upstream de LiquidAI LFM3; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en `LICENSE`.
- Idiomas no especificados: la model card no declara cobertura multilingüe; el tag de HF indica idiomas no disponibles.
- Requiere código custom (`--trust-remote-code`) y kernels NVFP4 (Blackwell); el soporte fuera de vLLM sobre GB10 no está documentado.
- Recuento de parámetros no verificado por la plataforma; no debe inferirse VRAM a partir del tamaño del repo.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minus40ju/LFM3-1.7B-Derisked-Arm4-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blackfrost AI (framework Ablagent y Shadow CLI): https://blackfrostai.com
- Receta de reproducción: carpeta `DWM_RECIPE/` dentro del repositorio del modelo (incluye `RUNBOOK.md`, `PROVENANCE.json`, `recipe.lock.json` y `SHA256SUMS`)
