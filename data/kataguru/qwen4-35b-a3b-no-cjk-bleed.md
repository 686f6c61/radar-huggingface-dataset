# kataguru/Qwen4-35B-A3B-No-CJK-Bleed

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed es un ajuste fino (fine-tuning) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicado por el desarrollador independiente kataguru bajo licencia Apache-2.0. El modelo parte de los pesos completos en BF16 del MoE original (56.800 millones de parametros totales segun safetensors, con 3.000 millones activos por token) y aplica una intervencion quirurgica sobre la matriz `lm_head` para eliminar la fuga de caracteres Han (CJK) en generaciones en lenguas europeas, un artefacto conocido como script bleed.

El problema que resuelve es concreto: el modelo base tiende a emitir caracteres chinos, japoneses o coreanos en medio de texto en finlandes, aleman, italiano, frances, checo o hungaro. El autor reporta una reduccion de `31/117 (26,50%)` a `0/120 (0,00%)` casos de fuga en su suite Euro-120, con una prueba exacta de McNemar `p = 9,31 × 10⁻¹⁰`. Ademas incorpora un ajuste modular (Kataguru v1.2-a050) que mejora la morfologia finlandesa (Kotus) y refina prosa europea y codigo.

La relevancia actual es doble: por un lado, demuestra una tecnica de mitigacion de sesgo linguistico reproducible sobre la matriz de salida; por otro, publica los pesos BF16 canonicos para que terceros cuantizadores (GGUF, MLX, FP8, AWQ, EXL3) y ajustadores construyan encima de una base verificada. El modelo conserva la torre de vision ViT nativa, lo que lo hace apto para tareas image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 256 expertos, 30 capas GDN + 10 QSA, capa MTP 40, torre de vision ViT nativa |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); variantes derivadas NVFP4, GGUF (APEX-Small/Medium/Good, IQ3_S, Q4_K_M, Q5_K_M), FP8, AWQ, EXL3 |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, BF16); GGUF y NVFP4 en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 256 expertos con enrutamiento disperso, 30 capas de atencion GDN (Gated Delta Network, atencion lineal) mas 10 capas QSA (Query-Sparse Attention), una capa MTP (Multi-Token Prediction) en la posicion 40 y una torre de vision ViT nativa para entrada de imagen. La tabla PLE (Probabilistic Layer Embedding) de Layer-1 contiene 20.480 millones de parametros de n-gramas. El modelo usa `tie_word_embeddings = False`, es decir, `lm_head` y `embed_tokens` estan desacoplados.

El ajuste fino del autor se estructura en cuatro actualizaciones de expertos completos bajo un enrutador congelado: Step 1A (descensura selectiva geopolitica), Step 1B/1C/1D (refinamiento de finlandes Kotus, prosa europea y codigo con `α_1D = 0.50`, `‖ΔW_1D‖_F = 3,12`). La innovacion principal es el "Soft Han Damping": se escala por `γ = 0.55` unicamente las 55.328 filas de `lm_head.weight` que contienen caracteres Han (`[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]`), dejando intactas las 192.992 filas no Han, las 3.560 de kana japones y las 6.793 de hangul coreano. Esto preserva la capacidad multilingue en el resto de scripts mientras suprime la fuga CJK. No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con torre ViT nativa.
- Razonamiento matematico y cientifico (MATH-500, GPQA Diamond reportados en variante NVFP4).
- Generacion de codigo con auditoria de fidelidad (`0/11.896` flips greedy en el audit teacher-forced).
- Tool calling y function calling (BFCL v4 single-turn AST `82,25%` en NVFP4).
- Seguimiento de instrucciones estricto (IFEval Strict `82,81%` en NVFP4).
- Capacidades multilingues en 11 idiomas europeos con fuga CJK suprimida.
- Modo thinking con etiquetas think, con reduccion de truncamientos vacios (`58 → 29`, `p = 6,36 × 10⁻⁴`).
- Descensura selectiva geopolitica (12/12 casos segun el autor).
- OCR y comprension de documentos (OCRBench-1000 `88,10%`).

## Casos de uso

- Atencion al cliente en lenguas europeas: el modelo mantiene conversaciones multi-turno en finlandes, aleman, frances o espanol sin contaminacion con caracteres CJK, lo que evita artefactos visibles en produccion que el modelo base si generaba.
- Generacion de codigo en produccion: la auditoria teacher-forced confirma cero flips en 11.896 posiciones, lo que permite integrarlo en pipelines de CI/CD con confianza en la estabilidad de la salida.
- Procesamiento de documentos escaneados con OCR: la torre ViT nativa y su `88,10%` en OCRBench-1000 lo hacen apto para extraccion de texto y comprension de formularios en idiomas europeos.
- Agentes con tool calling: su `82,25%` en BFCL v4 permite construir asistentes que invocan APIs y ejecutan razonamiento multi-paso.
- Localizacion y redaccion editorial en finlandes: la mejora Kotus (`+15,5 pp`, `68,50%` en Kotus-Unseen-200) lo hace util para generacion de contenido con morfologia correcta en ese idioma.
- Despliegue en hardware de consumo: las variantes GGUF derivadas (APEX-Small `17,6 GiB`, APEX-Good `25,7 GiB`) permiten ejecutar el modelo en GPUs de 20-32 GB o Macs de 36-64 GB.
- Investigacion sobre sesgos linguisticos: sirve como caso de estudio reproducible de mitigacion de script bleed mediante escalado selectivo de filas en `lm_head`.

## Benchmarks y rendimiento

Datos reportados por el autor, mayoritariamente sobre la variante NVFP4 derivada. No se han publicado resultados independientes en la informacion disponible.

| Evaluacion | Qwen4-35B-A3B stock | No-CJK-Bleed | Notas |
|---|---:|---:|---|
| Euro-120 Han Bleed (FI/DE/IT/FR/CS/HU) | 31/117 (26,50%) | 0/120 (0,00%) | p = 9,31 × 10⁻¹⁰ |
| MultiIFEval-fi (n=524) | 39/466 (8,37%) | 0/495 (0,00%) | p = 3,64 × 10⁻¹²; ITT limpio 81,49% → 94,47% |
| Compuesto oficial Σ₁₅ | 70,95% | 70,79% | puerta prereg. −0,16 pp |
| GPQA Diamond | 72,05% | 74,24% | +2,19 pp |
| MATH-500 | 83,00% | 85,30% | +2,30 pp |
| BFCL v4 single-turn AST | 81,36% | 82,25% | +0,89 pp |
| IFEval Strict | 82,53% | 82,81% | +0,28 pp |
| OCRBench-1000 | ~87,90% | 88,10% | 881/1.000 |
| Audit codigo teacher-forced (11.896 pos.) | — | 0 flips (0,0000%) | TV mediana 5,9 × 10⁻⁷ |
| Kotus-Unseen-200 (finlandes) | no disponible | 68,50% | +15,5 pp |

## Requisitos de hardware

- BF16 completo: ~113,7 GB de repo; requiere multiples GPUs (A100 80GB, H100 80GB) o nodos con suficiente VRAM agregada.
- NVFP4: pensado para RTX 5090 / Blackwell de 32 GB o superior con SGLang.
- GGUF APEX-Small: `17,6 GiB` de VRAM, apto para GPUs de 20-24 GB (RTX 3090, 4090, 4080 Super).
- GGUF APEX-Good: `25,7 GiB` de VRAM, requiere 32 GB (RTX 5090) o Mac de 36-64 GB.
- Variante REAP208 (29B-A3B): `14,21-15,19 GiB`, apta para GPUs de 16-24 GB con `Q4_K_M`/`Q5_K_M`.
- Variante REAP224 (31B-A3B): `22,97 GiB` en `Q5_K_M`, para 24 GB o Mac de 36-48 GB.
- Opciones de despliegue: SGLang (NVFP4), llama.cpp y Ollama (GGUF), vLLM y TGI (BF16/FP8), MLX (Apple Silicon).
- Latencia y throughput: el autor reporta inferencia `2,10×` mas rapida en la variante ajustada respecto al base con damping solo, atribuido a la reduccion de truncamientos en modo thinking; no se publican tokens/s absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed | ~56,8B | 3B | no disponible | Apache-2.0 | Vision nativa, fuga CJK suprimida, finlandes mejorado |
| Qwen4-35B-A3B (base) | ~56,8B | 3B | no disponible | Apache-2.0 | Fuga CJK 26,50% en Euro-120; sin ajuste Kotus |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed | ~29B | 3B | no disponible | Apache-2.0 | Version podada (208 expertos), 16-24 GB VRAM |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed | ~31B | 3B | no disponible | Apache-2.0 | Version podada (224 expertos), 24 GB VRAM |

Las variantes REAP son del mismo autor y familia; no se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido validado por terceros independientes; todos los benchmarks proceden del autor y en su mayoria sobre la variante NVFP4, no sobre los pesos BF16 publicados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales que conviene verificar antes de desplegar en produccion.
- El ajuste de `lm_head` reduce pero no elimina necesariamente la fuga CJK en dominios no cubiertos por la suite Euro-120; el autor reporta `0,57%` de masa Han residual en top-1.
- Riesgo de alucinacion inherente a modelos de 3B activos con enrutamiento disperso; no se reportan tasas de factualidad especificas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- El ajuste Kotus esta orientado a finlandes; otros idiomas europeos solo reciben refinamiento de prosa, no morfologico.
- La descensura selectiva geopolitica puede no ser deseable en despliegues con requisitos de moderacion estrictos.
- Para cuantizadores: es necesario mantener `lm_head.weight` en BF16 o en formato de bloque intra-fila cuyo tamano divida `d_model = 2.048` (por ejemplo `Q6_K`/`Q5_K` con bloques de 256); la cuantizacion entre filas rompe el aislamiento de escala no Han.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante REAP208: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper Zenodo (concept DOI): https://doi.org/10.5281/zenodo.25027679
- Paper Zenodo (version): https://doi.org/10.5281/zenodo.25027680
