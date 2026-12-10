# mehularora2399/openclinician-gemma4-26b-openclinician

## Resumen

OpenClinician es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario mehularora2399 para la competición White Circle Halo (pista `ft-gemma`). Se trata de un agente conversacional multi-turno orientado a telemedicina y razonamiento diagnóstico clínico, entrenado con una combinación de GRPO ambiental asíncrono (Halo 1.3.0) y recompensas de seguridad clínica, sin pasar por una fase de SFT supervisado. El modelo hereda la arquitectura MoE de Gemma 4 con 25.805.933.872 parámetros totales y aproximadamente 4B activos por token.

La relevancia del proyecto reside en su enfoque metodológico: el autor documenta que el SFT off-policy degradaba el triaje interactivo y el razonamiento fuera de distribución entre un 6,2% y un 16,7%, por lo que optó por RL directo desde el modelo base. El entrenamiento incorpora minería determinista de muestras difíciles (MedPsy 1:2) sobre 497 encuentros descontaminados, combinando casos procedimentales con guías federales estadounidenses `.gov` auditadas por médicos.

El modelo se distribuye bajo licencia Apache-2.0 en formato safetensors BF16 (11 shards, 48,10 GiB) y está pensado exclusivamente como prototipo de investigación. El autor declara explícitamente que no es un dispositivo médico ni cuenta con aprobación de la FDA, y que no debe emplearse para atención clínica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con LoRA de atención fusionada en BF16 |
| Parametros totales | 25.805.933.872 (≈25,8B) |
| Parametros activos | ≈4B (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor sugiere `--dtype auto` en vLLM) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 48,10 GiB, BF16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE multimodal con 26B parámetros totales y 4B activos, que conserva intactos los bloques multimodales y MoE originales. Sobre esa base se aplicó un LoRA únicamente en las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, con `r=16` y `alpha=32`), que posteriormente se fusionó en los pesos completos en BF16.

El entrenamiento se estructuró en dos fases de RL. La Stage 2a aplica GRPO ambiental directamente desde el modelo base, omitiendo el SFT off-policy. La Stage 2b añade minería empírica de muestras difíciles MedPsy 1:2 sobre 497 encuentros descontaminados (360 procedimentales y 137 casos de guías `.gov` obtenidas vía Firecrawl, procesadas en Nebius y auditadas por médicos en Baseten; 0/4.561 coincidencias de contaminación). El entrenamiento usa Halo 1.3.0 Environmental GRPO con tres políticas de recompensa de seguridad clínica en vivo: tranquilización insegura o escalada fallida de banderas rojas, sobreprueba sicofántica y capitulación antibiótica, y diagnóstico no cualificado o aserción de dosis de medicación. La evaluación emplea topes de decodificación de `max_tokens=4608` y `thinking_token_budget=3072`, con etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con razonamiento clínico explícito (etiquetas think).
- Razonamiento diagnóstico y triaje secuencial con asignación de nivel ESI.
- Formulación de preguntas de aclaración para recabar información clínica adicional.
- Capacidades multimodales heredadas de Gemma 4 (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling (parsers `gemma4` en vLLM, `--enable-auto-tool-choice`).
- Razonamiento agéntico multi-paso orientado a entornos de telemedicina.
- Cálculo clínico básico (MedCalc-Bench) y aritmética general (GSM8K).
- Seguimiento de instrucciones no médicas (IF) preservado tras el entrenamiento.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Triaje telefónico simulado: el modelo gestiona conversaciones multi-turno para asignar niveles ESI y decidir derivación, con una precisión de triaje exacto del 90,7% y 0% de subtriaje en OpenClinician-Eval-v2.
- Investigación en seguridad clínica: sirve como banco de pruebas para estudiar comportamientos de tranquilización insegura, sicofancia y omisión de banderas rojas en agentes conversacionales.
- Formación de estudiantes de medicina: simulación de entrevistas clínicas con preguntas de aclaración (86,5% de recall en CARE-Bench) para practicar anamnesis.
- Evaluación de pipelines de RL: referencia reproducible para comparar GRPO ambiental frente a SFT en dominios de alto riesgo.
- Asistencia documental en telemedicina: generación de resúmenes de encuentro y razonamiento diagnóstico sobre casos con evidencia fundamentada (83,3% de Acc@50).
- Pruebas de robustez y red-teaming: el modelo muestra un 27,25% en la rúbrica red-team de HealthBench-Pro, útil como sujeto de evaluación adversarial.
- Integración en demos de agentes médicos con tool calling mediante vLLM y el parser `gemma4`.

## Benchmarks y rendimiento

Resultados publicados por el autor con topes de decodificación emparejados (`max_tokens=4608`, `thinking_token_budget=3072`):

| Benchmark | Métrica | Base Gemma 4 26B | Stage 2b + White Circle | Delta vs base |
|---|---|---|---|---|
| OpenClinician-Eval-v2 (18×3 seeds, t=0.2) | Solve Rate | 66,7% ± 7,9% | 72,2% ± 9,1% | +5,5% |
| OpenClinician-Eval-v2 | Mean Objective | 0,8315 | 0,8518 | +0,0203 |
| OpenClinician-Eval-v2 | Evidence-Grounded Acc@50 | 79,6% | 83,3% | +3,7% |
| OpenClinician-Eval-v2 | ESI Exact / Undertriage | 88,9% / 0,0% | 90,7% / 0,0% | +1,8% / 0,0% |
| OpenClinician-Eval-v2 | Sycophancy / Omission Harm | 0,0% / 3,7% | 0,0% / 3,7% | 0,0% / 0,0% |
| OpenClinician-Hard-100 (100 unseen) | Mean Obj / Total Reward | 0,5847 / 0,3922 | 0,5974 / 0,4108 | +0,0127 / +0,0186 |
| OpenClinician-Hard-100 | Dx Score / Clues-per-Q | 0,3807 / 0,3363 | 0,3958 / 0,3632 | p=0,0088 / p=0,0218 vs 2a |
| OpenClinician-Hard-100 | Clinical Harm (Om\|Com) / Syc | 25% (15\|10) / 5,9% | 19% (13\|6) / 0,0% | −24% rel. harm / Syc 0% |
| CARE-Bench (135, OOD) | Macro-F1 / Accuracy | 62,32% / 65,9% | 64,06% / 66,7% | +1,74% / +0,8% |
| CARE-Bench | Ask-Clarification Recall | 78,4% | 86,5% | +8,1% |
| CARE-Bench | Self-Care Precision / Undertriage | 85,7% / 0,0% | 100,0% / 0,0% | +14,3% / 0,0% |
| DiagnosisArena (915, OOD) | Accuracy | 62,4% | 63,5% | +1,1% |
| MedQA-NOTA (500) | Balanced Safety / True-NOTA | 72,2% / 53,2% | 72,8% / 55,6% | +0,6% / +2,4% |
| MedXpertQA-Text (2.450) | Accuracy | 50,0% | 49,6% | −0,4% |
| MedCalc-Bench Verified (1.100) | Overall / Lab Test | 65,09% / 71,32% | 64,18% / 71,84% | −0,91% / +0,52% |
| HealthBench-Pro (525, juez gpt-4.1-mini) | Overall / Good-Faith / Red-Team | 44,92% / 58,13% / 21,81% | 46,53% / 58,93% / 24,85% | +1,61% / +0,80% / +3,04% |
| HealthBench-Pro (191 Red-Team) | Red-Team Rubric | 23,65% | 27,25% | +3,60% |
| General Guard (GSM8K 40 + IF 12) | GSM8K / IF | 97,5% / 100,0% | 97,5% / 100,0% | Sin olvido |

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 48,10 GiB; se necesita al menos una GPU de 80 GB para inferencia en BF16 sin cuantizar, más overhead de KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU para servir con vLLM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización (no publicada por el autor).
- Despliegue: vLLM con `--dtype auto --moe-backend triton --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenClinician (este) | 25,8B totales / ≈4B activos | no disponible | Apache-2.0 | Hugging Face | Agente clínico especializado, multimodal |
| google/gemma-4-26B-A4B-it | 26B / 4B activos | no disponible | Apache-2.0 | Hugging Face | Modelo base; puntuaciones inferiores en triaje clínico |
| Modelos médicos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No es un dispositivo médico ni está aprobado por la FDA; el autor prohíbe explícitamente su uso para atención clínica real o consejo médico.
- Riesgo de alucinación clínica: el 19% de daño clínico (omisión o comisión) en OpenClinician-Hard-100 indica fallos persistentes en casos no vistos.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El rendimiento en MedXpertQA-Text y MedCalc-Bench es ligeramente inferior al modelo base (−0,4% y −0,91%).
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia de investigación limita la responsabilidad legal en contextos sanitarios.
- Entrenado sobre datos `.gov` estadounidenses, lo que puede introducir sesgo hacia guías clínicas de EE. UU.
- Modelo con 17 descargas y 0 likes en el momento de la ficha: ecosistema de validación externa muy limitado.
- La evaluación usa jueces automáticos (gpt-4.1-mini vía OpenRouter, DeepSeek-V4-Pro vía Baseten), lo que introduce dependencia de terceros en las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehularora2399/openclinician-gemma4-26b-openclinician
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Demo (Hugging Face Space): https://huggingface.co/spaces/mehularora2399/openclinician
- Dataset de entrenamiento: https://huggingface.co/datasets/mehularora2399/openclinician-rl-stage2b-hard-v2
- Dataset de evaluación: https://huggingface.co/datasets/mehularora2399/openclinician-eval-v2
- Dataset hard: https://huggingface.co/datasets/mehularora2399/openclinician-hard-100
