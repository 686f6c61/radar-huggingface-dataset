# hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8

## Resumen

Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8 es una cuantización y fusión comunitaria del modelo base Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hostkimjang. Combina tres linajes: el backbone abliterated de orcarouter, los pesos oficiales de Multi-Token Prediction (MTP) de la revisión 1207 de Qwen y un adaptador LoRA rank-24 de LPFchan orientado a corregir la salida en coreano. El resultado es un modelo MoE multimodal (image-text-to-text) con capacidades de razonamiento, código y visión, distribuido en FP8 con licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una de las primeras variantes cuantizadas en FP8 del supuesto Qwen4-35B-A3B, con decodificación especulativa MTP verificada tensor a tensor contra el checkpoint oficial. El autor reporta métricas de drift de cuantización, throughput con MTP-3 y evaluaciones de código (HumanEval, MBPP) y coreano (KMMLU, KoMT) sobre una A100-80GB, lo que permite evaluar el impacto real de la cuantización FP8 frente a BF16 y NVFP4.

El modelo tiene 56.823.261.843 parámetros totales según safetensors (a pesar del "35B-A3B" del nombre, que refleja la nomenclatura del modelo base, no el recuento real de pesos), un repositorio de 90,4 GB y soporte declarado para coreano, inglés y multilingüe. Está pensado para despliegue en vLLM con soporte de tool calling y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con MTP (Multi-Token Prediction) y componentes Engram/PLE |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN con bloques 128×128 en expertos enrutados y activaciones dinámicas); capas densas, Engram/PLE, lm_head, visión y MTP en BF16; el autor menciona también variantes NVFP4 y BF16 |
| Idiomas soportados | ko, en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 31 tensores MTP y 333 tensores de visión en BF16. La cuantización FP8 se aplica únicamente a los expertos enrutados (bloques de peso 128×128, E4M3FN, activaciones dinámicas), mientras que las capas densas, Engram/PLE, lm_head, visión y MTP permanecen en BF16. El backbone lingüístico procede del checkpoint abliterated de orcarouter, sobre el que se injertan los pesos MTP oficiales de la revisión 1207 de Qwen (commit e45bb952), verificados por SHA-256 en 31 de 31 tensores. Adicionalmente se fusiona a escala 1.0 un adaptador LoRA rank-24 de LPFchan (revisión 1807ec86) en lm_head.weight para corregir la salida en coreano.

La innovación técnica principal es la decodificación especulativa MTP con tres tokens de borrador (MTP-3), que el autor mide en términos de longitud media aceptada y tasa de aceptación del tercer token (p3). También se aplica un parche de parser (HF #7) en encoding_qwen4.py y qwen4_detector.py para preservar líneas `</parameter>` embebidas dentro de argumentos de herramientas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable (límite de tokens configurable, p. ej. 512 o 1.024).
- Generación de código y matemáticas: evaluado en HumanEval, HumanEval+, MBPP y MBPP+.
- Capacidades de visión: pipeline image-text-to-text con 333 tensores de visión en BF16.
- Soporte de tool calling / function calling, con parser corregido para argumentos que contienen etiquetas de parámetro.
- Decodificación especulativa MTP con hasta 3 tokens de borrador.
- Capacidades multilingües con foco en coreano e inglés; corrección específica de pureza en coreano (reducción de caracteres Hanzi y extranjeros).
- Variante "uncensored" (abliterated): el autor reporta pocos rechazos (1/8 con thinking on, 0/8 con thinking off en la prueba de refusals).
- Despliegue optimizado para vLLM.

## Casos de uso

- Generación de código en producción: el modelo obtiene 93,3% pass@1 en HumanEval y 92,9% en MBPP en FP8, por lo que puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests.
- Asistentes de código con tool calling: el parser corregido permite pasar argumentos que contienen etiquetas `</parameter>` sin romper la llamada, útil en agentes que editan ficheros o ejecutan comandos.
- Atención al cliente en coreano: la fusión del LoRA rank-24 en lm_head reduce la contaminación de caracteres extranjeros (263,64 por 10k Hangul en FP8 frente a 283,02 en BF16) y elimina errores de petición en KMMLU y KoMT.
- Procesamiento de documentos con visión: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas en flujos de digitalización.
- Razonamiento multi-paso con thinking mode: útil en tareas de análisis que requieren cadena de pensamiento acotada por un límite de tokens (512 o 1.024).
- Servicio de inferencia de alto throughput: con MTP-3 y FP8 alcanza 208,88 tok/s en decodificación single-stream y 510,20 tok/s en agregado batch-4 sobre A100-80GB, adecuado para despliegues con vLLM.
- Investigación sobre cuantización: las métricas de drift (ΔPPL -0,323%, Top-1 agreement 95,19%) lo convierten en un caso de estudio para evaluar FP8 frente a BF16 y NVFP4.

## Benchmarks y rendimiento

Resultados del autor sobre A100-80GB (arquitectura `849378c8`, thinking activado en evals):

| Métrica | BF16 | FP8 | NVFP4 |
|---|---:|---:|---:|
| PPL | 3,7000 | 3,6880 | 3,6982 |
| ΔPPL vs OrcaRouter BF16 | 0,000% | -0,323% | -0,048% |
| Top-20 KL (mean / p95) | 0,00000 / 0,00000 | 0,02629 / 0,0970 | 0,05312 / 0,2245 |
| Top-1 agreement | 100,00% | 95,19% | 92,93% |
| Top-5 overlap | 100,00% | 90,10% | 86,01% |
| VRAM en server ready (MiB) | 76.722 | 75.928 | 75.930 |
| HumanEval / HumanEval+ pass@1 (164) | 94,5% / 87,8% | 93,3% / 88,4% | 93,3% / 87,8% |
| MBPP / MBPP+ pass@1 (378) | 91,3% / 70,1% | 92,9% / 72,0% | 92,1% / 72,2% |
| KMMLU accuracy (100q) | 66,0% | 72,0% | 64,0% |
| KMMLU / KoMT request errors | 12 / 4 | 0 / 0 | 0 / 0 |
| KoMT Hanzi por 10k Hangul (10q) | 0,00 | 6,16 | 4,06 |
| Pureza coreana: caracteres extranjeros por 10k Hangul | 283,02 | 263,64 | 88,78 |
| Pureza coreana: respuestas limpias | 4/5 | 4/5 | 3/5 |
| Refusals marcados (thinking on / off) | 2/8 · 0/8 | 1/8 · 0/8 | 1/8 · 0/8 |
| Throughput (1× decode / B4 agregado, tok/s) | 178,78 / 73,56 | 208,88 / 510,20 | 212,90 / 560,52 |
| Aceptación MTP (1× / B4) | 49,21% / 47,90% | 48,76% / 48,56% | 47,46% / 48,17% |
| Longitud media aceptada MTP (1× / B4) | 2,476 / 2,437 | 2,463 / 2,457 | 2,424 / 2,445 |

Aceleración con MTP oficial 1207 (MTP-3, A100-80GB SXM4):

| Formato | Thinking | Carga | Throughput (tok/s) | Speedup | Longitud media aceptada | p3 |
|---|---|---|---:|---:|---:|---:|
| NVFP4 | off (512) | Single-stream | 210,57 → 251,21 | +19,3% | 2,391 → 2,832 | 15,1% → 45,5% |
| NVFP4 | off (512) | Batch-4 | 573,10 → 657,95 | +14,8% | 2,487 → 2,867 | 17,8% → 44,9% |
| NVFP4 | on (1.024) | Single-stream | 205,29 → 221,82 | +8,1% | 2,347 → 2,523 | 15,0% → 33,0% |
| NVFP4 | on (1.024) | Batch-4 | 523,59 → 618,64 | +18,2% | 2,205 → 2,683 | 12,8% → 39,1% |
| BF16 | off (512) | Single-stream | 178,40 → 211,02 | +18,3% | 2,476 → 2,911 | 16,4% → 47,6% |
| BF16 | off (512) | Batch-4 | 77,62 → 94,85 | +22,2% | 2,465 → 3,018 | 15,4% → 52,1% |
| BF16 | on (1.024) | Single-stream | 167,38 → 192,30 | +14,9% | 2,323 → 2,663 | 13,8% → 38,6% |
| BF16 | on (1.024) | Batch-4 | 75,56 → 81,87 | +8,4% | 2,313 → 2,599 | 14,3% → 35,5% |

Nota del autor: las mediciones FP8 de la tabla de speedup son la línea base archivada de la era `849378c8`; FP8 porta los mismos 31/31 tensores MTP oficiales que NVFP4 y BF16. No se han publicado resultados de benchmarks estándar de razonamiento general (MMLU, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~75.928 MiB (aproximadamente 74,1 GiB) en server ready para FP8 sobre A100-80GB; BF16 requiere ~76.722 MiB. El repositorio completo ocupa 90,4 GB.
- GPU recomendadas: A100-80GB SXM4 (mediciones del autor), H100-80GB por capacidad equivalente; no cabe en GPUs consumer de 24 GB en FP8 sin particionado o cuantizaciones adicionales.
- Cabe en consumer GPU: no con los pesos FP8 completos; se requeriría cuantización adicional (p. ej. GGUF de menor precisión) no documentada en la información disponible.
- Opciones de despliegue: vLLM (soporte declarado en tags), con MTP-3 habilitado; NVFP4 requiere Marlin según el autor.
- Latencia y throughput: 208,88 tok/s en decodificación single-stream y 510,20 tok/s en agregado batch-4 con FP8 y MTP-3 (thinking off, cap 512). Con MTP oficial 1207 en BF16 se alcanzan 211,02 tok/s single-stream y 94,85 tok/s batch-4.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8 (este) | 56,8B | no disponible | HumanEval 93,3%, MBPP 92,9% (FP8) | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen/Qwen4-35B-A3B (oficial) | no disponible | no disponible | Referencia BF16 del autor; HumanEval 94,5%, MBPP 91,3% | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | no disponible | no disponible | Backbone abliterated; sin cifras propias en la información | no disponible | Hugging Face |
| Variante Heretic V2 (mencionada por el autor) | no disponible | no disponible | Comparación de logprobs alineados contra stock Qwen4; sin cifras en la información | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de otras familias (p. ej. Llama o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- El nombre "35B-A3B" no coincide con los 56,8B parámetros totales de safetensors; conviene verificar el recuento real antes de dimensionar hardware.
- Modelo abliterated ("uncensored"): los filtros de seguridad del modelo base están parcialmente eliminados, lo que incrementa el riesgo de generar contenido dañino o no alineado en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni de MMLU/GSM8K en la información disponible.
- La pureza en coreano no es perfecta: 263,64 caracteres extranjeros por 10k Hangul y solo 4/5 respuestas limpias en FP8; el autor reporta 6,16 Hanzi por 10k Hangul en KoMT.
- El drift de cuantización FP8 reduce el Top-1 agreement al 95,19% y el Top-5 overlap al 90,10% frente a BF16, con KL Top-20 medio de 0,02629.
- Los benchmarks de código y coreano se ejecutaron con thinking activado y sobre conjuntos pequeños (100 preguntas en KMMLU, 10 en KoMT), por lo que la significación estadística es limitada.
- Las mediciones de throughput FP8 corresponden a la línea base archivada `849378c8`, no a los pesos MTP oficiales 1207; el speedup FP8 con MTP 1207 no se reporta de forma explícita.
- Longitud de contexto no documentada; no debe asumirse un valor concreto sin verificar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated y los posibles sesgos heredados del backbone requieren auditoría previa.
- Dependencia de vLLM y de parches de parser específicos (encoding_qwen4.py, qwen4_detector.py) para el correcto funcionamiento del tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8
- Commit de pesos: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-OrcaRouter-MTP-KO-FP8/commit/63376fce248bebe874b8c0d45d078d486790d039
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit MTP oficial 1207: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Backbone abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador LoRA coreano: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
