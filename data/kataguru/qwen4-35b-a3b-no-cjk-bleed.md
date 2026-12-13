# kataguru/Qwen4-35B-A3B-No-CJK-Bleed

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed es un ajuste fino del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario independiente kataguru bajo licencia Apache-2.0. Se distribuye en pesos BF16 completos (113,7 GB en el repositorio) y su objetivo declarado es eliminar la contaminación de escritura Han (caracteres chinos y japoneses) que aparece en textos de lenguas europeas, un fenómeno que el autor denomina "CJK bleed" y que en el modelo base afecta al 26,50% de las muestras de su conjunto de evaluación Euro-120.

El modelo conserva la arquitectura Mixture-of-Experts del base: 256 expertos, 35B de parámetros nominales con aproximadamente 3B activos por token (de ahí el sufijo A3B), torre de visión ViT nativa, una capa de predicción de n-gramas (PLE) de 20.480 millones de parámetros en la capa 1 y una capa MTP (multi-token prediction) en la posición 40. El checkpoint real en safetensors suma 56.823.261.843 parámetros, cifra que incluye la tabla PLE y el cabezal de salida no atado (`tie_word_embeddings = False`).

La intervención técnica principal es un amortiguamiento selectivo del `lm_head`: se escalan por 0,55 las 55.328 filas de salida que contienen caracteres Han, dejando bit a bit idénticas las 192.992 filas restantes, la tabla de embeddings y la torre de visión. Sobre esa base se aplica un SFT modular disperso (versión v1.2-a050) con cuatro actualizaciones disjuntas de expertos bajo un router congelado, orientadas a fluidez europea, morfología finlandesa (Kotus) y desbloqueo selectivo de contenido geopolítico. El resultado declarado es 0/120 casos de sangrado Han en seis lenguas europeas y 0/495 en MultiIFEval-fi, con una auditoría de código de 34.526 posiciones sin ningún cambio en la generación greedy.

El modelo es relevante para quien necesite un base multimodal multilingüe europeo listo para cuantizar (GGUF, MLX, NVFP4, FP8, AWQ, EXL3) o para ajuste fino posterior, con licencia permisiva y sin la fuga de escritura CJK que afecta al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE): 256 expertos, 30 capas GDN + 10 QSA, torre ViT nativa, capa PLE de 20,48B en capa 1, capa MTP en posicion 40 |
| Parametros totales | 56.823.261.843 (segun safetensors; nominal 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; derivados publicados en GGUF (APEX-Small, APEX-Medium, APEX-Good, IQ3_S, Q4_K_M, Q5_K_M), MLX oQ4e-mtp, NVFP4; el autor menciona FP8, AWQ y EXL3 como destino |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE con 256 expertos y enrutamiento disperso, combinando 30 capas GDN (atención lineal de tipo gated delta network) con 10 capas QSA (atención cuadrática estándar). Incluye una torre de visión ViT nativa para entrada image-text-to-text, una tabla de predicción de n-gramas (PLE) de 20.480 millones de parámetros en la primera capa y una capa de multi-token prediction en la posición 40 que permite decodificación especulativa. El `lm_head` está desatado de los embeddings, lo que habilita la intervención quirúrgica sobre filas de salida.

El entrenamiento parte del checkpoint Qwen4-35B-A3B y aplica dos fases. Primero, un amortiguamiento de filas Han en `lm_head.weight`: se multiplican por 0,55 las 55.328 filas que contienen caracteres en los rangos U+3400–U+4DBF, U+4E00–U+9FFF y U+F900–U+FAFF (53.426 puramente Han, 1.902 Han más puntuación, 0 mixtas con ASCII), manteniendo intactas las 192.992 filas no Han, las 3.560 de kana japonés, las 6.793 de hangul coreano, `embed_tokens.weight`, la tabla PLE y la torre de visión. Segundo, un SFT modular disperso v1.2-a050 con cuatro pasos disjuntos sobre expertos completos bajo router congelado: desbloqueo geopolítico selectivo (paso 1A), refinamiento de finlandés con léxico Kotus (1B/1C) y refinamiento de prosa europea y código con α_1D = 0,50 y norma de Frobenius del delta de 3,12 (1D). El autor reporta que este SFT elimina el artefacto de byte-fallback U+FFFD que aparecía al amortiguar solo el modelo base, reduce a la mitad los truncamientos de etiquetas think vacías (de 58 a 29, p = 6,36 × 10⁻⁴) y mejora la morfología finlandesa en Kotus-Unseen-200 hasta el 68,50% (+15,5 pp).

## Capacidades

- Generación de texto multilingüe en once lenguas: inglés, finlandés, alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco y español.
- Comprensión de imágenes y respuesta image-text-to-text mediante torre ViT nativa, con soporte declarado de OCR (OCRBench 88,1 en la variante NVFP4).
- Razonamiento matemático y científico: MATH-500 85,30% y GPQA Diamond 74,24% en la variante NVFP4.
- Generación de código con auditoría de fidelidad: 0 cambios greedy en 11.896 posiciones de código en la auditoría BF16.
- Tool calling y function calling: BFCL v4 82,25% en la variante NVFP4.
- Modo de razonamiento con etiquetas think, con reducción de truncamientos vacíos respecto al base.
- Decodificación especulativa mediante capa MTP.
- Capacidad de ajuste fino posterior: pesos BF16 canónicos pensados para cuantización y fine-tuning comunitario.
- Fluidez en lenguas europeas con morfología compleja (finlandés con léxico Kotus validado).

## Casos de uso

- Atención al cliente multilingüe en Europa: el modelo cubre once lenguas y evita la fuga de caracteres CJK que el base introduce en respuestas en finlandés, checo o húngaro, lo que reduce el riesgo de respuestas corruptas en producción.
- Procesamiento de documentos escaneados con OCR: la torre ViT nativa y el resultado OCRBench 88,1 permiten extraer texto de facturas o formularios y resumirlo en la lengua del usuario.
- Generación de código en pipelines CI/CD: el soporte de tool calling (BFCL v4 82,25%) y la fidelidad de código verificada (0 flips en 11.896 posiciones) lo hacen apto para asistentes de revisión de parches.
- Localización de contenido al finlandés: el ajuste con léxico Kotus (68,50% en Kotus-Unseen-200, +15,5 pp) lo hace útil para traducción y redacción editorial en finlandés con morfología correcta.
- Asistentes de razonamiento científico: con MATH-500 85,30% y GPQA Diamond 74,24% puede emplearse en tutoría de matemáticas y preguntas de posgrado en ciencias.
- Base para cuantización y despliegue en hardware de consumo: al publicarse en BF16 con licencia Apache-2.0, sirve como padre canónico para generar GGUF (17,6–25,7 GiB), MLX o NVFP4 y desplegar en Mac Apple Silicon o GPUs de 16–32 GB.
- Investigación en sesgos lingüísticos: la metodología de amortiguamiento selectivo de filas del `lm_head` es reproducible y sirve de referencia para estudiar contaminación de escritura entre lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor. Las cifras NVFP4 corresponden a la variante cuantizada derivada, no al BF16 de este repositorio.

| Evaluacion | Qwen4-35B-A3B base | No-CJK-Bleed | Notas |
|---|---:|---:|---|
| Auditoría de código BF16 (11.896 posiciones) | — | 0/11.896 flips greedy (0,0000%) | TV mediana 5,9 × 10⁻⁷ (T=1,0) |
| Euro-120 sangrado Han (FI/DE/IT/FR/CS/HU, NVFP4) | 31/117 (26,50%) | 0/120 (0,00%) | p = 9,31 × 10⁻¹⁰; 0 U+FFFD |
| MultiIFEval-fi (n=524, NVFP4) | 39/466 (8,37%) | 0/495 (0,00%) | p = 3,64 × 10⁻¹²; ITT limpio 81,49% → 94,47% |
| Compuesto oficial Σ₁₅ (NVFP4) | 70,95% | 70,79% | puerta preregistrada −0,16 pp |
| GPQA Diamond (NVFP4) | 72,05% | 74,24% | — |
| MATH-500 (NVFP4) | 83,00% | 85,30% | — |
| BFCL v4 (NVFP4) | no disponible | 82,25% | — |
| OCRBench (NVFP4) | no disponible | 88,1 | — |
| Kotus-Unseen-200 (finlandés) | no disponible | 68,50% | +15,5 pp sobre base |

## Requisitos de hardware

- Inferencia BF16 completa: el repositorio ocupa 113,7 GB, por lo que requiere múltiples GPUs de 80 GB (2× A100/H100 como mínimo) o descarga en CPU con suficiente RAM.
- Variante NVFP4: pensada para RTX 5090 / Blackwell de 32 GB o más con SGLang.
- Variante MLX oQ4e-mtp: Apple Silicon con 36–64 GB de RAM unificada, con aproximadamente 20,9 GiB de uso de RAM.
- Variante GGUF: APEX-Small 17,6 GiB, APEX-Medium 21,3 GiB y APEX-Good 25,7 GiB de VRAM, aptas para GPUs de 20–32 GB y Mac de 36–64 GB.
- Variantes REAP reducidas: la de 29B-A3B (208 expertos) cabe en 14,21–15,19 GiB de VRAM (GPUs de 16–24 GB); la de 31B-A3B (224 expertos) en Q5_K_M ocupa 22,97 GiB.
- Despliegue: llama.cpp y Ollama para GGUF, mlx-lm para MLX, SGLang para NVFP4, y vLLM/TGI para BF16 en servidor.
- Latencia y throughput: no disponibles en la información proporcionada, salvo la nota de que el SFT reduce a la mitad los truncamientos de razonamiento, con inferencia 2,10 veces más rápida en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed (este) | 56,8B reales (35B-A3B nominal) | no disponible | Apache-2.0 | Sin sangrado CJK, once lenguas europeas, visión, MTP |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache-2.0 | 26,50% de sangrado Han en Euro-120, 8,37% en MultiIFEval-fi |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed | 29B-A3B (208 expertos) | no disponible | Apache-2.0 | Poda de 48 expertos, cabe en 16 GB, misma corrección de sangrado |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed | 31B-A3B (224 expertos) | no disponible | Apache-2.0 | Poda de 32 expertos, 98,67% de energía BF16, FI-Coder 75% |

## Limitaciones y advertencias

- El amortiguamiento del `lm_head` reduce la probabilidad de tokens Han, pero no elimina el conocimiento del modelo sobre chino; el autor no documenta evaluación en tareas CJK tras la intervención.
- El SFT incluye desbloqueo selectivo de contenido geopolítico (12/12 en la evaluación declarada), lo que puede producir respuestas que el modelo base rechazaría; conviene revisar políticas de contenido antes de desplegar en producción.
- Los benchmarks publicados son en su mayoría de la variante NVFP4, no del BF16 de este repositorio; la equivalencia entre ambos formatos no está verificada de forma independiente.
- No se han publicado resultados de benchmarks de terceros ni auditorías externas; todas las cifras proceden del autor.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de contexto largo.
- El modelo tiene 34 descargas y 0 likes en el momento de la ficha, con lo que la validación comunitaria es prácticamente nula.
- El autor advierte a los cuantizadores que mantengan `lm_head.weight` en BF16 o en bloques cuyo tamaño divida d_model = 2.048 (por ejemplo Q6_K o Q5_K con bloques de 256), y que eviten la cuantización entre filas en ese tensor; ignorar esta advertencia puede reintroducir el sangrado.
- Riesgo de alucinación y sesgos: no documentados específicamente por el autor; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden arrastrar obligaciones adicionales no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante REAP 208 expertos: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP 224 expertos: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Paper en Zenodo (DOI conceptual): https://doi.org/10.5281/zenodo.25027679
- Paper en Zenodo (DOI de version): https://doi.org/10.5281/zenodo.25027680
