# arsinghin/llm-evolution-checkpoints

## Resumen

`llm-evolution-checkpoints` es un conjunto de pesos de inferencia en fp16 (formato safetensors) publicados en Hugging Face por el usuario arsinghin, que recoge los puntos de control finales de un estudio de ablación controlada de arquitecturas y optimizadores de modelos de lenguaje. El estudio, alojado en el repositorio GitHub `arsinghin/llm-evolution`, cubre 21 ejecuciones de entrenamiento con un total de 1.65B tokens procesados y unas 17.9 GPU-horas sobre una única NVIDIA Tesla T4, lo que lo convierte en una referencia reproducible de bajo coste para estudiar la evolución de arquitecturas transformer entre 2019 y 2026.

Tres son los checkpoints principales: un GPT-2 Pre-LN de 2019 (13.29M parámetros), un transformer híbrido MLA + MoE + QK-Norm de 2026 (30.75M totales, 13.20M activos) y un transformer denso con QK-Norm y optimizador Muon (13.17M parámetros). Todos comparten el mismo shard congelado de FineWeb-Edu 100M, vocabulario BPE de 8,192 tokens, longitud de secuencia 512 y un presupuesto de ~13.2M parámetros activos por token, lo que permite comparaciones justas entre arquitecturas.

Es relevante ahora porque ofrece, con licencia MIT y pesos abiertos en safetensors, una forma práctica de reproducir y comparar técnicas modernas como DeepSeek Multi-head Latent Attention (MLA), Mixture-of-Experts, QK-Norm y el optimizador Muon frente a un baseline GPT-2 clásico, todo entrenado en una GPU consumer/modesta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; variantes: GPT-2 Pre-LN (2019), MLA + MoE + QK-Norm (2026), Dense QK-Norm + Muon (2026) |
| Parametros totales | 13.29M (`v2`), 30.75M (`v6c`), 13.17M (`t2_v6b`) |
| Parametros activos | 13.20M en `v6c` (MoE); 13.29M y 13.17M en variantes densas |
| Longitud de contexto | 512 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | fp16 (safetensors); no se publican otras variantes cuantizadas |
| Idiomas soportados | Inglés (`en` según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16); tambien `.pt` legacy para retrocompatibilidad |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias arquitectónicas distintas bajo un contrato de validación idéntico. `v2_2019_gpt2` reproduce un transformer GPT-2 Pre-LN (13.29M parámetros, KV cache 1.0x). `v6c_2026_deepseek_qknorm` incorpora Multi-head Latent Attention (MLA) con compresión de KV cache (6.4x), Mixture-of-Experts con 30.75M parámetros totales y 13.20M activos por token, QK-Norm y entrenamiento con el optimizador Muon. `v6a_2025_qknorm` / `t2_v6b` es un transformer denso (13.17M parámetros) con QK-Norm y Muon.

Todos los modelos se entrenan sobre un shard congelado de 100M tokens de FineWeb-Edu con tokenizador BPE compartido de 8,192 tokens y `seq_len=512`. El contrato de validación es fijo (`targets[:, 256:]`), con una constante `val_loss / val_bpb = 2.68387`, lo que garantiza comparaciones apples-to-apples. El estudio agrega 21 ejecuciones, 1.65B tokens y ~17.9 GPU-horas sobre una única Tesla T4. No se menciona RLHF, DPO ni ajuste por instrucciones: los checkpoints son modelos base de lenguaje.

## Capacidades

- Generación de texto autoregresiva en inglés con vocabulario BPE de 8,192 tokens.
- Razonamiento de secuencia corta: ventana fija de 512 tokens, adecuada para continuaciones y pequeñas tareas de modelado de lenguaje.
- Capacidad de ablation comparativa: permite medir el efecto de MLA, MoE, QK-Norm y Muon frente a GPT-2 con el mismo presupuesto de parámetros activos.
- Inspección de routing MoE en `v6c` mediante la demo pública `arsinghin/llm-evolution-arena`, que incluye un scrubber de routing de 14 capas y una calculadora de KV cache.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (entrenado principalmente en inglés).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Estudio de ablación arquitectónica: usar los tres checkpoints en condiciones idénticas (mismo tokenizador, shard y contrato de validación) para medir la ganancia de MLA + MoE + QK-Norm sobre GPT-2 Pre-LN en un presupuesto de 50M tokens.
- Reproducción educativa en GPU consumer: entrenar o inferir sobre una Tesla T4 con 17.9 GPU-horas de coste total de referencia para ilustrar conceptos como QK-Norm o Muon en un curso avanzado.
- Investigación de compresión de KV cache: `v6c` con MLA permite comparar 6.4x de reducción de KV cache frente al baseline 1.0x en longitudes cercanas al límite de 512 tokens.
- Prototipado de enrutamiento MoE: la demo `llm-evolution-arena` permite visualizar la asignación de tokens expertos en un MoE de 14 capas, útil para depurar implementaciones propias.
- Línea base para benchmarks de optimizadores: usar `t2_v6b` (dense + Muon) como referencia de pérdida val_bpb = 1.2978 tras 200M tokens frente a optimizadores clásicos.
- Validación de pipelines de safetensors y tokenizadores BPE: el `tokenizer.json` y los ficheros `.safetensors` sirven para probar carga rápida y comparar frente a los `.pt` legacy en scripts de despliegue.
- Generación de continuaciones de texto científico-técnico breve: el modelo `t2_v6b` produce continuaciones plausibles en el dominio FineWeb-Edu con prompts de hasta ~256 tokens de contexto real útil.

## Benchmarks y rendimiento

| Modelo | Presupuesto entrenamiento | `val_bpb` |
|---|---|---|
| `v2_2019_gpt2_fp16` | 50M tokens | 1.7648 |
| `v6c_2026_frontier_moe_fp16` | 50M tokens | 1.4355 |
| `t2_v6b_2026_muon_fp16` | 200M tokens | 1.2978 |

La comparación directa `v2_2019_gpt2` frente a `v6c_2026_frontier_moe` muestra una mejora de 0.3293 bpb a igual presupuesto de 50M tokens. El contrato de validación usa `targets[:, 256:]` con la constante `val_loss / val_bpb = 2.68387`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Los modelos tienen entre 13.17M y 30.75M parámetros totales en fp16, lo que supone aproximadamente 26-62 MB de pesos; con activaciones y KV cache para `seq_len=512` cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el estudio se entrenó en una única NVIDIA Tesla T4 (16 GB). Por tamaño, cualquier RTX 3060 o superior ejecuta inferencia sin problemas; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPUs con ≥4 GB de VRAM (e incluso en CPU según la model card).
- Opciones de despliegue: el repositorio `arsinghin/llm-evolution` proporciona un script `scripts/sample.py` (ejecutable con `uv run --extra cpu`) que descarga automáticamente `.safetensors` y `tokenizer.json` desde Hugging Face Hub. La librería base es PyTorch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única cifra de cómputo publicada es ~17.9 GPU-horas totales para 21 ejecuciones de entrenamiento sobre T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Val bpb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `v2_2019_gpt2` (este repo) | 13.29M | 512 | 1.7648 (50M tokens) | MIT | HF safetensors + `.pt` legacy |
| `v6c_2026_deepseek_qknorm` (este repo) | 30.75M tot / 13.20M act | 512 | 1.4355 (50M tokens) | MIT | HF safetensors + `.pt` legacy |
| `t2_v6b_2026_muon` (este repo) | 13.17M | 512 | 1.2978 (200M tokens) | MIT | HF safetensors + `.pt` legacy |

No se dispone de modelos externos comparables en la información proporcionada con métricas homogéneas (mismo shard FineWeb-Edu 100M, mismo tokenizador BPE 8,192, mismo contrato de validación). Para modelos GPT-2 pequeños de terceros (por ejemplo, GPT-2 124M de OpenAI) no hay datos de validación apples-to-apples en la información disponible.

## Limitaciones y advertencias

- Modelos base sin instrucciones ni alineación: no se ha aplicado RLHF ni DPO; no son adecuados para uso conversacional directo sin ajuste fino.
- Ventana de contexto muy corta: 512 tokens, con ~256 tokens de contexto útil si se sigue el contrato de validación del repo. No aptos para conversaciones multi-turno largas ni documentos extensos.
- Idioma: entrenados en inglés sobre FineWeb-Edu; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será bajo.
- Calidad lingüística limitada por tamaño y entrenamiento: las muestras del README muestran repeticiones y derivas semánticas, propias de modelos de ~13M parámetros entrenados con ≤200M tokens.
- Sesgos conocidos del dataset FineWeb-Edu no documentados en la información disponible; el sesgo heredado del corpus web-filtrado no está auditado.
- Riesgo alto de alucinación en tareas factuales: estos checkpoints son herramientas de investigación en ablación, no modelos de producción para preguntas y respuestas.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, pero el autor no ofrece garantías ni soporte.
- El repo pesa solo 0.3 GB e incluye los `.pt` legacy y las imágenes del README; conviene usar los `.safetensors` por seguridad y velocidad de carga.
- Las métricas `val_bpb` son solo comparables dentro del estudio dado el contrato de validación fijo (shard, tokenizador y `targets[:, 256:]`); no son extrapolables a benchmarks públicos.

## Enlaces

- Hugging Face: https://huggingface.co/arsinghin/llm-evolution-checkpoints
- Repositorio GitHub del estudio: https://github.com/arsinghin/llm-evolution
- Informe técnico: https://github.com/arsinghin/llm-evolution/blob/main/REPORT.md
- Guía de evolución arquitectónica: https://github.com/arsinghin/llm-evolution/blob/main/docs/EVOLUTION_GUIDE.md
- Guía de reproducción y runner Kaggle T4: https://github.com/arsinghin/llm-evolution/blob/main/REPRODUCE.md
- Demo interactiva (Arena): https://huggingface.co/spaces/arsinghin/llm-evolution-arena
