# hermitdave/LFM3-1.7B-MLX-MACaQ-4.25bpw

## Resumen

LFM3-1.7B-MLX-MACaQ-4.25bpw es una cuantización comunitaria del modelo LiquidAI/LFM3-1.7B, publicada por el usuario hermitdave. Se trata de un checkpoint en formato MLX (Apple Silicon) que aplica una técnica propietaria de cuantización denominada MACaQ con rotación de Hadamard, reduciendo los pesos del decodificador a 4,25 bits por peso en formato MXFP4 W4A16, mientras mantiene embeddings y capas de normalización en BF16. El resultado es un artefacto de 1,305 GB frente a los 3,458 GB del modelo base en BF16.

El modelo base LFM3-1.7B es un transformer híbrido de 1,7 mil millones de parámetros desarrollado por Liquid AI, con 24 capas que combinan convolución, atención deslizante y atención completa, tamaño oculto de 2048 y un vocabulario de 128.000 tokens. Esta ficha describe la variante cuantizada, no el modelo original, por lo que las capacidades funcionales heredan las del base mientras que el rendimiento medido corresponde al checkpoint cuantizado.

La relevancia de esta publicación radica en que documenta con rigor la pérdida de fidelidad introducida por la cuantización: el autor reporta perplejidad, acuerdo top-1 frente al profesor BF16, recuperación en tareas zero-shot y throughput en un M3 Max. Es un ejemplo poco habitual de transparencia metodológica en cuantizaciones comunitarias, aunque su uso práctico está limitado al ecosistema MLX y requiere `trust_remote_code=True` por el shim de runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `lfm3` (24 capas: convolución, atención deslizante y atención completa) |
| Parametros totales | 492.084.992 (según safetensors del checkpoint; el modelo base se describe como 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 W4A16, 4,25 bpw promedio, group_size=32, escala D1 por canal + Hadamard ortonormal de bloque 32 |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | MLX empaquetado (`mxfp4`), safetensors, requiere shim de runtime (`macaq_model.py`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 24 capas que alterna convolución, atención deslizante y atención completa, con tamaño oculto de 2048, tamaño intermedio de 7680 y vocabulario de 128.000 tokens. La clase de implementación es `Lfm3ForCausalLM`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización se generó con el script `macaq-mlx/macaq_hadamard.py` a partir del checkpoint BF16. Para cada una de las 153 capas lineales del decodificador se captura la Hessiana de activaciones sobre 200.000 tokens de entrenamiento de WikiText-2, se deriva una escala D1 por canal de entrada, se aplica una transformada de Walsh-Hadamard ortonormal de bloque 32 a pesos y activaciones, se criban los exponentes de bloque MXFP4 y se ejecutan 256 barridos de Flip-Refinement ponderado por Hessiana en la base rotada. El objetivo de capa rotada pasó de 1,437e8 a 1,014e8 (−29,4 %). En inferencia, el shim aplica la transformación en línea, lo que penaliza el throughput de decodificación.

## Capacidades

- Generación de texto conversacional y continuaciones de prosa, heredadas del modelo base LFM3-1.7B.
- Razonamiento de propósito general y respuesta a preguntas, con recuperación medida del 93,28 % en MMLU respecto al BF16.
- Comprensión lectora y sentido común evaluados en arc_challenge, arc_easy, hellaswag y winogrande.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling / function calling: no documentado para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Ejecución en Apple Silicon mediante MLX con API Python (`mlx_lm.load` + `mlx_lm.generate`).

## Casos de uso

- Prototipado local en Mac Apple Silicon: cargar el checkpoint con `mlx_lm` y `trust_remote_code=True` para iterar sobre prompts conversacionales sin depender de servicios en la nube, aprovechando el tamaño reducido de 1,305 GB.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para comparar MACaQ con Hadamard frente a DWQ o cuantizaciones weight-only, ya que el autor publica perplejidad, KL y acuerdo top-1 sobre el mismo corpus.
- Generación de texto en aplicaciones de escritorio: integrable en herramientas macOS que requieran un modelo de 1,7B con huella de memoria moderada (pico de 4,41 GB a contexto de ~1K según medición del autor).
- Investigación sobre fidelidad de cuantización: el checkpoint incluye índices por ítem en `validation/zero_shot_4way.json`, útil para análisis estadísticos pareados (McNemar) sobre degradación de tareas.
- Experimentación con arquitecturas híbridas conv/atención: permite estudiar el comportamiento de LFM3 en tareas de comprensión y sentido común con un coste de cómputo bajo.
- Benchmarking de throughput en MLX: los datos de prompt tok/s y decode tok/s a ~1K y ~8K permiten calibrar pipelines de inferencia local en hardware Apple.
- Educación y demostraciones: modelo pequeño y ligero para mostrar flujos de cuantización avanzada (Hadamard, Hessian-aware) en cursos o talleres.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 test (256 filas × 512 tokens, 130.816 tokens):

| Modelo | Perplejidad ↓ | vs BF16 |
|---|---:|---:|
| BF16 | 30,839 ± 0,289 | — |
| MACaQ weight-only (histórico) | 35,472 ± 0,336 | +4,63 |
| DWQ de Liquid AI 4-bit | 29,382 ± 0,262 | −1,46 |
| Este modelo (Hadamard) | 33,732 ± 0,319 | +2,89 |

Fidelidad a nivel de token (8 filas compartidas × 256 tokens):

| Modelo | PPL | KL(ref‖q) ↓ | Acuerdo top-1 ↑ |
|---|---:|---:|---:|
| MACaQ weight-only | 47,184 | 0,2881 | 73,53 % |
| DWQ | 37,049 | 0,1534 | 80,00 % |
| Este modelo (Hadamard) | 39,597 | 0,1251 | 82,16 % |

Zero-shot (5 tareas × 400 ítems idénticos, intervalos Wilson 95 %):

| Tarea | BF16 | Hadamard | Recuperación |
|---|---:|---:|---:|
| arc_challenge | 0,2175 | 0,2100 | 0,9655 |
| arc_easy | 0,4175 | 0,3900 | 0,9341 |
| hellaswag | 0,3800 | 0,3700 | 0,9737 |
| winogrande | 0,4800 | 0,5050 | 1,0521 |
| mmlu | 0,2975 | 0,2775 | 0,9328 |
| Media | — | — | 0,9716 |

Rendimiento medido en M3 Max (64 GB), 256 tokens generados, warmup de 8 tokens:

| Contexto | Modelo | Prompt tok/s | Decode tok/s | Pico GB |
|---|---|---:|---:|---:|
| ~1K | BF16 | 3244,7 | 79,0 | 4,41 |
| ~1K | MACaQ weight-only | 3245,5 | 167,6 | 4,41 |
| ~1K | DWQ | 3245,7 | 167,0 | 4,41 |
| ~1K | Este modelo (Hadamard) | 2900,6 | 132,6 | 4,41 |
| ~8K | BF16 | 3281,6 | 75,4 | 4,95 |
| ~8K | MACaQ weight-only | 3071,9 | 161,6 | 4,95 |
| ~8K | DWQ | 3162,7 | 156,5 | 4,95 |
| ~8K | Este modelo (Hadamard) | 2851,5 | 129,0 | 4,95 |

## Requisitos de hardware

- VRAM/RAM unificada estimada: pico de 4,41 GB a contexto de ~1K y 4,95 GB a ~8K, según mediciones del autor en M3 Max.
- Hardware validado: Apple Silicon con MLX (M3 Max de 64 GB en las pruebas publicadas). No se han publicado mediciones en GPUs NVIDIA.
- GPU consumer: no aplica directamente, ya que el formato es MLX empaquetado (`mxfp4`) y requiere el shim `macaq_model.py`; no es un GGUF estándar para llama.cpp.
- Opciones de despliegue: `mlx-lm` mediante API Python (`mlx_lm.load` con `trust_remote_code=True`). La CLI `mlx_lm.generate --trust-remote-code` falla en LFM3 por un `KeyError: 'conv'` en la configuración de rope híbrido.
- Throughput: 132,6 tok/s de decodificación a ~1K y 129,0 tok/s a ~8K en M3 Max; el procesamiento de prompt ronda los 2900 tok/s a ~1K. La transformación en línea cuesta aproximadamente un 21 % de throughput de decodificación frente a la variante weight-only.
- No se ha medido el rendimiento con oMLX para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LFM3-1.7B-MLX-MACaQ-4.25bpw) | 492 M (checkpoint); base 1,7B | No disponible | MLX `mxfp4` + shim | lfm1.0 | 1,305 GB, requiere `trust_remote_code` |
| MACaQ weight-only (histórico, mismo autor) | 492 M | No disponible | MLX `mxfp4` | lfm1.0 | 0,919 GB, mayor throughput (167,6 tok/s), peor PPL (35,47) |
| DWQ de Liquid AI 4-bit | No disponible | No disponible | No disponible | lfm1.0 | Mejor PPL (29,38) y mejor KL (0,1534) que este checkpoint |
| LiquidAI/LFM3-1.7B (BF16) | 1,7B | No disponible | safetensors BF16 | lfm1.0 | 3,458 GB, referencia de fidelidad (PPL 30,839) |

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` para cargar; sin él el proceso falla de forma explícita, pero implica ejecutar código personalizado del autor (`macaq_model.py`).
- La CLI de `mlx-lm` está rota para LFM3 en la versión 0.32.2 por el `KeyError: 'conv'` en la configuración de rope híbrido; solo es fiable la API Python.
- El checkpoint no es estadísticamente task-lossless según la regla del 0,99, aunque el autor no detecta degradación significativa bajo McNemar pareado con corrección de Bonferroni (alfa=0,01).
- Pérdida de fidelidad medible: perplejidad +2,89 frente a BF16 y recuperación media del 97,16 % en zero-shot.
- El artefacto es un 42 % más grande que la variante weight-only previa porque embeddings y normas permanecen en BF16.
- El throughput de decodificación cae ~21 % frente a la variante weight-only por la transformación Hadamard en línea.
- Licencia `lfm1.0`: es necesario revisar las condiciones del modelo base LiquidAI/LFM3-1.7B para uso comercial; la model card no detalla restricciones adicionales.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera del inglés, dado que las evaluaciones publicadas son en inglés.
- Riesgo de alucinación inherente a un modelo de 1,7B; no se han publicado evaluaciones específicas de veracidad.
- El autor no conservó las pérdidas de perplejidad por fragmento, por lo que no se aporta p-valor pareado para la comparación de PPL.
- No se han publicado mediciones en GPUs NVIDIA ni con otros runtimes (vLLM, llama.cpp, TGI, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/LFM3-1.7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Paper referenciado en tags (arXiv:2611.10649): https://arxiv.org/abs/2611.10649
- Script de cuantización mencionado: `macaq-mlx/macaq_hadamard.py` (referenciado en la model card, sin URL directa en la información disponible)
- Artefactos de validación citados: `validation/zero_shot_4way.json` y `validation/tps.json` (incluidos en el repositorio del modelo)
