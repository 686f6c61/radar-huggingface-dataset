# nazunaex/llm-jp-4.1-32b-a3b-thinking-hope25-rkd

## Resumen

`llm-jp-4.1-32b-a3b-thinking-hope25-rkd` es una variante podada y destilada del modelo MoE japonés `llm-jp/llm-jp-4.1-32b-a3b-thinking`, publicada por el usuario `nazunaex`. Reduce el número de expertos enrutados por capa de 128 a 96 (un 25 % menos) mediante la técnica HOPE de poda estructurada en dos pasadas, seguida de una destilación de conocimiento del router (RKD) sobre 4 millones de tokens. El resultado pasa de 32,14B a 24,59B de parámetros totales con apenas pérdida de parámetros activos (~3,83B a ~3,82B), manteniendo intactos los pesos de self-attention y de los expertos conservados.

La relevancia práctica está en el ahorro de memoria: el checkpoint BF16 baja de unos 60 GiB a 45,80 GiB, y cuantizado en FP8 block-wise a 23,87 GiB cabe en una única GPU de 32 GB con caché KV para unos 119k tokens. El modelo conserva la arquitectura `qwen3_moe`, el formato de razonamiento OpenAI Harmony (con `reasoning_effort` bajo/medio/alto), la ventana de contexto de 65.536 tokens, el soporte de tool calling y la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3MoeForCausalLM`, `qwen3_moe`), 32 capas |
| Parametros totales | 24.586.660.352 (24,59B) en BF16 |
| Parametros activos | ~3,82B (Top-K = 8 de 96 expertos, `norm_topk_prob=true`) |
| Longitud de contexto | 65.536 tokens (evaluado a 32.768 en benchmarks) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); FP8 block-wise `[64, 64]` validado por el autor; compatible con GGUF (llama.cpp) |
| Idiomas soportados | Inglés y japonés (evaluado además en alemán, francés, coreano, ruso y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 45,80 GiB) |

Datos adicionales de arquitectura: `hidden_size` 2.560, `moe_intermediate_size` 960, 96 expertos enrutados por capa frente a los 128 del modelo original.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 32 capas con 96 expertos enrutados por capa y Top-K = 8 con normalización de probabilidades Top-K. La poda se aplicó con HOPE (Higher-Order Pruning of Experts) en dos pasadas secuenciales, calibrada sobre 4 millones de tokens mezclados de corpus japonés e inglés con trazas de razonamiento Harmony, y con protección de 11 "super expertos" detectados a lo largo de las capas (los índices conservados por capa están en `pruning_manifest.json`). El recorte es físico sobre los tensores, por lo que no requiere kernels de inferencia personalizados.

La recuperación se hizo con destilación de conocimiento del router (RKD) en una etapa offline: se optimizaron únicamente las 32 matrices de router (`model.layers.*.mlp.gate.weight`, 7,86M parámetros, el 0,032 % del total) minimizando divergencia KL forward sobre Top-64 más cola, con τ = 1,0 y `ce_alpha = 0.0`, frente a los logits del profesor original de 32B sobre 4 millones de tokens de `llm-jp/llm-jp-4.1-thinking-sft-data` (`max_seq_len=2048`, 1 época, LR coseno). Los pesos del router se fusionaron en el checkpoint BF16 (verificado `max_abs_diff = 0.0`). No hubo entrenamiento adicional de atención ni de expertos.

## Capacidades

- Generación de texto y razonamiento en modo thinking con formato OpenAI Harmony y control de esfuerzo (`reasoning_effort`: low, medium, high).
- Programación en C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript.
- Razonamiento matemático (Math 500, PolyMath JA High) y QA de conocimiento (JEMHopQA, JGPQA Diamond).
- Tool calling y flujos de agente: la categoría `agent_tool` se evaluó explícitamente y mejoró tras RKD.
- Seguimiento de instrucciones multi-turno (IFBench, MIFEval JA).
- Traducción EN↔JA (evaluada en WMT20).
- Multilingüe: inglés y japonés nativos, con mejora medida en alemán, francés, coreano, ruso y chino.
- Compatible con SGLang, vLLM, Transformers y llama.cpp vía conversión a GGUF; requiere `--trust-remote-code` para el tokenizador y plantilla Harmony de LLM-jp-4.

## Casos de uso

- Atención al cliente en japonés e inglés: con 65.536 tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso y trazas de razonamiento, y la licencia Apache-2.0 permite despliegue comercial.
- Despliegue en una sola GPU de 32 GB: cuantizado en FP8 block-wise ocupa 23,87 GiB y deja espacio para unos 119k tokens de caché KV, lo que permite servir el modelo en una RTX 5090 o A6000 sin sharding.
- Generación de código en pipelines: soporta 13 lenguajes de programación y tool calling, con `pass@1` de 0,8293 en HumanEval+ en la evaluación del autor; adecuado para autocompletado y revisión asistida en CI/CD.
- Razonamiento matemático y QA técnico en japonés: útil para asistentes de estudio o soporte técnico interno con Math 500 (0,8680) y PolyMath JA High (0,2800).
- Traducción automática EN↔JA en producción: BLEU de 22,05 (EN→JA) y 18,76 (JA→EN) en WMT20, suficiente para localización interna con revisión humana.
- Agentes con múltiples pasos: el formato Harmony y el soporte de tool calling permiten orquestar llamadas a APIs y consultas encadenadas con `reasoning_effort` ajustable según coste.
- Evaluación e investigación sobre poda de MoE: el checkpoint incluye `pruning_manifest.json` y los resultados pre/post RKD, lo que lo convierte en una referencia reproducible para estudiar destilación de router.

## Benchmarks y rendimiento

### Perplejidad y divergencia KL frente al profesor (BF16, 80k tokens en 7 idiomas)

| Modelo (BF16) | PPL global | KL frente al profesor | Top-1 match |
|---|---:|---:|---:|
| Original 32B (128E) | 6,2806 | 0,00000 | 100,00 % |
| HOPE 25 % podado (pre-RKD, 96E) | 6,2331 | 0,25420 | 82,40 % |
| HOPE 25 % + Router KD (este modelo) | 6,0601 | 0,22050 (-13,3 %) | 83,36 % (+0,96 pp) |

### Benchmark de 10 tareas (`swallow-evaluation-instruct`, SGLang, `reasoning_effort=high`, contexto 32.768, FP8 block-wise)

| Tarea | Metrica | 32B oficial (BF16) | HOPE 25 % pre-RKD (FP8) | HOPE 25 % + RKD (FP8) | Δ vs pre-RKD |
|---|---|---:|---:|---:|---:|
| JEMHopQA | f1_score | 0,6400 | 0,4800 | 0,5111 | +0,0311 |
| JGPQA Diamond | extractive_match | 0,5800 | 0,4293 | 0,4444 | +0,0151 |
| Math 500 | extractive_match | 0,9300 | 0,8660 | 0,8680 | +0,0020 |
| PolyMath JA High | extractive_match | 0,3300 | 0,2560 | 0,2800 | +0,0240 |
| IFBench (single-turn) | inst_level_strict_acc | 0,5700 | 0,5610 | 0,5640 | +0,0030 |
| MIFEval JA | inst_level_strict_acc | 0,8000 | 0,7301 | 0,7080 | -0,0221 |
| HumanEval+ @1 | pass@1 | 0,9000 | 0,8549 (N=10) | 0,8293 (N=1) | - |
| JamC-QA (500 muestras) | extractive_match | - | - | 0,4520 | - |
| WMT20 EN→JA | bleu | 23,00 | 21,34 | 22,05 | +0,71 |
| WMT20 JA→EN | bleu | 20,00 | 18,66 | 18,76 | +0,10 |

Las cuatro categorías evaluadas (`agent_tool`, `coding`, `creative`, `multilingual_base`) y los siete idiomas mejoraron simultáneamente tras la destilación del router, según el autor.

## Requisitos de hardware

- BF16: 45,80 GiB de pesos en 11 shards; requiere al menos 48 GB de VRAM (A6000, L40S, A100 80GB) o sharding en varias GPU.
- FP8 block-wise `[64, 64]`: 23,87 GiB; cabe en una GPU de 32 GB (RTX 5090, A6000 48GB, L40S) con ~119k tokens de caché KV FP8.
- GGUF cuantizado (Q4/Q5): no se han publicado cifras oficiales de tamaño ni calidad; por el tamaño de parámetros totales debería situarse en el rango de 14-18 GB para Q4, pero es una estimación no verificada.
- GPU recomendadas: H100/A100 80GB para BF16 en producción; RTX 5090, RTX 4090 (24 GB) o A6000 para cuantizaciones FP8/GGUF.
- Despliegue: SGLang (`--reasoning-parser gpt-oss`), vLLM (`--reasoning-parser openai_gptoss`), Transformers y llama.cpp vía GGUF; siempre con `--trust-remote-code`.
- Latencia y throughput: no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `nazunaex/llm-jp-4.1-32b-a3b-thinking-hope25-rkd` | 24,59B / ~3,82B | 65.536 | Apache-2.0 | Podado al 25 % + RKD; 45,80 GiB BF16 |
| `llm-jp/llm-jp-4.1-32b-a3b-thinking` (base) | 32,14B / ~3,83B | 65.536 | Apache-2.0 | Profesor original, 128 expertos/capa, ~60 GiB BF16 |
| `Qwen3-30B-A3B` | ~30B / ~3B | no disponible en la informacion | Apache-2.0 | MoE de referencia de la misma familia `qwen3_moe`; no evaluado aquí |

Frente al modelo base, la variante reduce 7,55B de parámetros totales y unos 14 GiB de checkpoint a cambio de caídas de 0,01 a 0,15 puntos en las tareas evaluadas (salvo MIFEval JA). No hay datos publicados que permitan comparar directamente con Qwen3-30B-A3B en las mismas tareas.

## Limitaciones y advertencias

- La poda introduce una pérdida no trivial en tareas de conocimiento japonés: JEMHopQA cae de 0,6400 a 0,5111 y JGPQA Diamond de 0,5800 a 0,4444 frente al 32B original.
- MIFEval JA empeora tras la destilación del router (-0,0221 respecto al modelo podado sin RKD), lo que indica que la RKD no es uniformemente beneficiosa.
- El modelo solo se ha entrenado y evaluado de forma nativa en inglés y japonés; el rendimiento en otros idiomas es una extrapolación de la evaluación de perplejidad, no de benchmarks completos.
- Riesgo de alucinación no cuantificado: no hay datos publicados de tasas de alucinación ni de calibración.
- Requiere `--trust-remote-code` para el tokenizador y la plantilla Harmony, lo que implica ejecutar código del repositorio.
- El autor es un usuario individual (`nazunaex`), no el equipo de LLM-jp; el mantenimiento y la reproducibilidad dependen de un único publicador. El modelo no está marcado como listo para inferencia (`inference: false` en la model card).
- La evaluación con FP8 block-wise no es directamente comparable con las cifras BF16 del modelo oficial.
- Sesgos: no se han publicado análisis de sesgo en la información disponible.

## Enlaces

- [Hugging Face: nazunaex/llm-jp-4.1-32b-a3b-thinking-hope25-rkd](https://huggingface.co/nazunaex/llm-jp-4.1-32b-a3b-thinking-hope25-rkd)
- [Modelo base: llm-jp/llm-jp-4.1-32b-a3b-thinking](https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking)
- [llm-jp-4-cookbook (plantilla Harmony y uso)](https://github.com/llm-jp/llm-jp-4-cookbook)
- Referencias arXiv citadas en los tags: `arxiv:2609.18916` y `arxiv:2603.02217` (HOPE y método relacionado; URLs no verificadas en la información disponible).
