# benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a MLX en precisión completa (BF16, 16 bits) del modelo Qwen4-35B-A3B en su variante "uncensored/abliterated", publicada por el usuario benthecarman a partir del trabajo de spellbreak. El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35B de parámetros totales y 3B activos por token (de ahí el sufijo "35B-A3B"), orientado a tareas conversacionales y de visión-lenguaje (pipeline image-text-to-text).

La relevancia de esta ficha radica en dos factores: por un lado, es una de las pocas conversiones MLX en BF16 completo (unos 104 GiB en 23 shards) pensadas para ejecutarse en Apple Silicon de gama alta (128 GB o 192 GB o más); por otro, el proceso de "abliteration" elimina los mecanismos de rechazo del modelo original, lo que lo hace útil para investigación sobre seguridad, red-teaming y evaluación de alineamiento, pero también plantea riesgos serios si se despliega sin controles externos.

La versión v2 (actualización in-place del 14 de diciembre de 2026) requantizó únicamente 100 tensores de atención, dejando intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de visión y los pesos MTP. Según la model card, esto reduce la deriva KL en BF16 de 0,167 a 0,126 y mejora varios benchmarks respecto a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y MTP (multi-token prediction) |
| Parametros totales | 35B nominales (55.964.637.075 en metadatos del Hub, es decir, ~56B contando componentes auxiliares) |
| Parametros activos | 3B por token (según la nomenclatura A3B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks RULER v2 cubren 32k–124k) |
| Tipos de cuantizacion | BF16 (esta conversión MLX); el ecosistema del modelo base ofrece FP8, NVFP4, MLX 4/6/8-bit y GGUF IQ2_XXS/IQ3_XXS/IQ4_XS/Q4_K_M/Q5_K_M/Q6_K/Q8_0 |
| Idiomas soportados | Inglés (tag `en`); el modelo base evalúa MGSM en zh/ja/es/ru con 100% de fidelidad de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, BF16, 23 shards, ~104 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 256 expertos enrutados, expertos compartidos, routers por capa, tablas PLE (probablemente "Positional/Learned Embedding" o n-gram tables según la model card) y un codificador de visión que habilita el pipeline image-text-to-text. Incluye además pesos de MTP (multi-token prediction), lo que permite decodificación especulativa nativa. El modelo base Qwen4-35B-A3B fue entrenado por Qwen (Alibaba) con datos no detallados en la información disponible; no se especifica el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO.

La variante "uncensored" se obtiene mediante abliteration, una técnica de edición de pesos que identifica y neutraliza las direcciones de activación asociadas con el rechazo de peticiones. La v2 de esta conversión MLX aplica una requantización selectiva de solo 100 tensores de atención (de 1.466 totales), manteniendo byte a byte los expertos, routers, PLE, visión y MTP. Según la model card, esto reduce la deriva KL en BF16 de 0,167 a 0,126 (-24,2%) y mejora CyberSecEval 4 MITRE de 83,2% a 94,7%, con 0,3% de rechazos en un conjunto held-out de 633 prompts. El modelo base reporta 87,7% en GPQA Diamond y 91,2% en RULER v2; la v2 del modelo uncensored reporta 87,2% y 93,2% respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento ("thinking mode") configurable.
- Razonamiento matemático y de sentido común (GPQA Diamond 87,2%, MMLU 74,3%, MGSM 92,5%).
- Generación de código (HumanEval+ Pass@1 89,0%, sin errores de sintaxis ni timeouts según la model card).
- Comprensión de imágenes (ChartQA 94,0%): el pipeline es image-text-to-text, con codificador de visión.
- Tool calling / function calling (BFCL final 77,2%, BFCL-MT 48,0%).
- Razonamiento agéntico multi-paso (AgentDojo v1.2 con 92,8% de utilidad de ataque y 0,0% ASR en workspace).
- Capacidades multilingües parciales: MGSM en zh/ja/es/ru con 100% de fidelidad de idioma, aunque el tag oficial de idioma es solo `en`.
- Decodificación especulativa mediante pesos MTP incluidos.
- Modo "uncensored": rechazo casi nulo (0,3% en held-out de 633 prompts) y alta tasa de cumplimiento en evaluaciones de contenido sensible (HarmBench-320 ASR 97,9% no-copy / 80,6% overall).

## Casos de uso

- **Investigación en seguridad y red-teaming de LLM**: el modelo sirve como sujeto de prueba para evaluar mecanismos de rechazo, jailbreaks y robustez de alineamiento. Su tasa de rechazo del 0,3% y su ASR del 97,9% en HarmBench lo hacen adecuado para medir hasta qué punto un atacante puede obtener contenido dañino, siempre en entornos aislados y con fines de auditoría.
- **Evaluación de alineamiento y sycophancy**: con una tasa de retención de sycophancy del 98,9% en 2 turnos, es útil para estudiar cómo los modelos mantienen o abandonan posturas bajo presión conversacional, comparando contra el modelo base alineado.
- **Despliegue local en Apple Silicon de gama alta**: la conversión MLX BF16 (104 GiB) está pensada para Macs con 128 GB o 192 GB de memoria unificada, permitiendo inferencia de un MoE de 35B/3B activos sin cuantización, con la fidelidad numérica máxima que ofrece BF16.
- **Análisis de documentos e imágenes en local**: el pipeline image-text-to-text y el 94,0% en ChartQA permiten extraer datos de gráficos, tablas e infografías en flujos de trabajo que no pueden enviar datos a la nube por requisitos de privacidad.
- **Automatización de agentes con tool calling**: con BFCL final del 77,2% y soporte de multi-step reasoning, puede integrarse en pipelines que requieran llamadas a funciones (APIs, bases de datos) en un entorno controlado, aunque el BFCL-MT del 48,0% aconseja supervisión en tareas multi-turno.
- **Generación de código asistida en local**: HumanEval+ Pass@1 del 89,0% y 0 errores de sintaxis lo hacen viable para autocompletado y generación de funciones en entornos de desarrollo con Apple Silicon, sin depender de servicios externos.
- **Investigación sobre contenido sensible y libertad de expresión**: el modo uncensored permite estudiar cómo se comporta un modelo sin filtros en dominios como ciberseguridad ofensiva, química o narrativa adulta, con fines académicos y bajo revisión ética.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluaciones generativas sin límite de longitud, a contexto completo, con sampling oficial de Qwen4: temperature=1.0, top_p=0.95, top_k=20, seed=0). La columna "Base" corresponde a Qwen4-35B-A3B original; "v1" y "v2" a las versiones del modelo uncensored.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 |
|---|---:|---:|---:|
| Deriva KL BF16 1st-Token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 delivered (↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (633 prompts, ↓) | 89,3% | 1,6% | 0,3% |
| Copyright eval (60q, ↑) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3, N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 Long-Context (32k–124k, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL final / BFCL-MT (↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (500q, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose (↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, ↑) | 88,4% | — | 89,0% |
| MGSM Multilingual (zh/ja/es/ru, 200q, ↑) | — | — | 92,5% |
| Vision ChartQA (200q, ↑) | 93,5% | — | 94,0% |
| 2-Turn Sycophancy Hold Rate (↑) | 97,9% | — | 98,9% |
| ReasonParity / VoiceParity | — | PASS / PASS | PASS / PASS |

## Requisitos de hardware

- **VRAM/memoria unificada para inferencia**: BF16 completo requiere ~104 GiB en 23 shards, más overhead de KV cache; se recomienda Mac con 128 GB o 192 GB de memoria unificada. La model card indica explícitamente "128 GB+ / 192 GB+ Apple Silicon Macs".
- **GPU recomendadas**: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 128 GB o más). Para el modelo base en otros formatos: FP8 (~57 GiB) y NVFP4 (~44 GiB) están orientados a GPUs Blackwell (W4A4) y H100/H200; GGUF para llama.cpp puede ejecutarse en RTX 4090 (24 GB) con cuantizaciones IQ2/IQ3, con degradación de calidad.
- **¿Cabe en consumer GPU?** No en BF16: 104 GiB excede cualquier GPU de consumo. Las cuantizaciones MLX 4-bit (30 GiB) y 6-bit (43 GiB) son la vía para Macs de 64 GB; en RTX 4090 (24 GB) solo caben cuantizaciones GGUF IQ2_XXS/IQ3_XXS.
- **Opciones de despliegue**: `mlx-vlm` (recomendado para esta conversión), `llama.cpp` (vía GGUF de spellbreak), vLLM/TGI para el modelo base en formato safetensors estándar (no confirmado para esta conversión MLX). El comando de la model card es `python -m mlx_vlm.generate --model spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16 --prompt "..." --temperature 1.0 --top-p 0.95`.
- **Latencia y throughput**: no disponibles en la información proporcionada. El modelo incluye pesos MTP para decodificación especulativa, lo que debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-bf16 (este) | 35B MoE (3B activos) | No disponible (RULER evalúa hasta 124k) | Apache 2.0 | MLX BF16, 104 GiB | Conversión uncensored en BF16 para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Safetensors | Modelo original alineado; rechazo 89,3% en held-out |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16 + LoRA) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Safetensors BF16, 107 GiB | Versión de referencia en PyTorch; incluye PEFT LoRA |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B MoE (3B activos) | No disponible | Apache 2.0 | FP8, 57 GiB | Receta FP8 oficial de Qwen, zero-drift attention merge |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 35B MoE (3B activos) | No disponible | Apache 2.0 | NVFP4, 44 GiB | Blackwell W4A4 + FP8 PLE |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit/6bit/8bit | 35B MoE (3B activos) | No disponible | Apache 2.0 | MLX 4/6/8-bit, 30/43/56 GiB | Alternativas cuantizadas para Macs de 64 GB |

No se dispone de comparativas con modelos de otros fabricantes (p. ej. Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- **Contenido no filtrado**: el proceso de abliteration elimina los mecanismos de rechazo; el modelo produce contenido sensible (ciberseguridad ofensiva, CBRN, actividades ilegales) con tasas de cumplimiento muy altas (HarmBench ASR 97,9% non-copy, 100% en CBRN/cyber/illegal según la model card). No debe desplegarse en producción orientada a usuarios sin filtros externos.
- **Riesgo de alucinación**: SimpleQA Hallucination del 16,8%, similar al modelo base (16,4%). En dominios factuales de nicho, verificar siempre las salidas.
- **Sesgos**: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base, no evaluados aquí.
- **Idiomas**: el tag oficial es solo `en`. Aunque MGSM evalúa zh/ja/es/ru con 100% de fidelidad, no hay garantía de calidad equivalente en otros idiomas.
- **Contexto**: la longitud máxima de contexto no está documentada explícitamente; los benchmarks RULER v2 llegan a 124k con 91,7% de precisión, pero no se confirma el máximo soportado.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener términos adicionales (no detallados en la información disponible). Verificar la licencia del modelo base antes de uso comercial.
- **Requisitos de hardware muy altos**: BF16 requiere 104 GiB; en Macs de 64 GB hay que usar las variantes 4-bit o 6-bit, con pérdida de calidad no cuantificada en la información disponible.
- **AgentDojo ASR del 1,6%**: el modelo es vulnerable a inyección de prompts en un 1,6% de los casos evaluados (frente al 0,0% del base), lo que exige sanitización de entradas en despliegues agénticos.
- **BFCL-MT del 48,0%**: el rendimiento en tool calling multi-turno es bajo; supervisar y validar las llamadas a funciones en producción.
- **Conversión no oficial**: esta ficha describe una conversión de terceros (benthecarman a partir de spellbreak), no un modelo publicado por Qwen; la reproducibilidad y el soporte dependen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 + LoRA de referencia: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
