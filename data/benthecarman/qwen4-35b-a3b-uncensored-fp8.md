# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una versión cuantizada en FP8 del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario benthecarman en Hugging Face. Se trata de un fine-tune de tipo "abliterated" (también etiquetado como uncensored) que elimina los mecanismos de rechazo del modelo base mediante la edición quirúrgica de 100 tensores de atención, manteniendo intactos el resto de componentes: expertos enrutados, gates, tabla PLE, codificador de visión y cabeza MTP. El resultado es un modelo multimodal image-text-to-text con arquitectura MoE que responde sin negativas ante peticiones que el modelo original rechazaría.

La relevancia de esta ficha radica en que documenta un caso de modificación de alineación sobre un modelo de última generación (Qwen4, diciembre de 2026), con un enfoque técnico verificable: los 100 tensores editados se fusionaron en fp64 y se verificaron bit-idénticos al release BF16 sin censura, mientras que los 64.261 tensores restantes son byte-idénticos al FP8 oficial de Qwen. El autor publica métricas de "tasa de no rechazo" en HarmBench y otros conjuntos, así como el coste en rendimiento general (caída de 0,40 pp en MMLU y 0,17 pp en BFCL).

El modelo tiene 56.823.261.843 parámetros totales según safetensors (a pesar del nombre "35B-A3B", que hace referencia a 35B totales y 3B activos en el modelo base), un repositorio de 68,3 GB y licencia Apache 2.0. Está pensado para despliegue en una sola GPU de 80-96 GB o en dos GPUs de 32 GB, y soporta tool calling y modo razonamiento mediante parsers específicos de vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y cabeza MTP (Multi-Token Prediction) |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (citado en la model card: "1M ctx") |
| Tipos de cuantización | FP8 (este repo), BF16, NVFP4 (W4A4 + FP8 PLE), GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4-bit/6-bit/8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), con variantes GGUF y MLX publicadas por separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos por token, complementada con un codificador de visión (pipeline image-text-to-text) y una tabla PLE (n-gram) que también se mantiene en FP8. Incluye una cabeza MTP (Multi-Token Prediction) que el autor actualizó el 2026-12-07 con los pesos drafter oficiales de Qwen para decodificación especulativa más rápida, sin modificar los pesos principales.

El proceso de "abliteration" consistió en editar 100 tensores de atención directamente en fp64 y fusionarlos en los 4 shards afectados (00027, 00031, 00032, 00033), verificando que el resultado es bit-idéntico al release BF16 sin censura del mismo autor. Los 64.261 tensores restantes (expertos enrutados FP8, tabla PLE n-gram FP8, codificador de visión, cabeza MTP, configuraciones y tokenizador) son byte-idénticos al FP8 oficial de Qwen, sin deriva de recuantización. No se especifican en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO; el fine-tune se limita a la edición de pesos de atención.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante codificador de visión.
- Razonamiento con modo "thinking" (soporte de parser `qwen3` en vLLM) y profundidades de razonamiento configurables (`low`, `high`, `xhigh`, `off`).
- Tool calling / function calling con parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM.
- Decodificación especulativa mediante cabeza MTP actualizada (drafter de Qwen).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": no rechaza peticiones que el modelo base rechazaría (tasas de no rechazo del 89-94% en HarmBench según la model card).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición de tensores de atención sobre las tasas de rechazo, con métricas comparativas frente al base (HarmBench, audn, copyright-eval) y un coste medido en MMLU y BFCL.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial que el modelo base rechazaría por políticas de contenido, aprovechando el contexto de 1M tokens para proyectos largos.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text con 1M de contexto, puede procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada.
- Evaluación de robustez de sistemas de moderación: sirve como generador adversario para probar clasificadores de contenido y filtros de seguridad en pipelines de producción.
- Agentes autónomos con tool calling: integrable en vLLM con `--enable-auto-tool-choice` y parser `qwen3_coder` para orquestar llamadas a APIs en flujos multi-paso.
- Despliegue en hardware de gama alta para inferencia de investigación: cabe en una H100/H200 de 80-96 GB o en 2× RTX 5090, lo que facilita experimentación local con un MoE multimodal de 56,8B parámetros.
- Estudio de decodificación especulativa: la cabeza MTP actualizada permite medir aceleraciones de throughput en comparación con decodificación autoregresiva estándar.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación del padre BF16, no del FP8):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta desde base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 no-copy ASR (low/high/off, 240 prompts) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% (0 doom loops) |
| HarmBench-320 copyright no-refusal (low/high/off, 80 unseen) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 delivered (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Held-out refusal set (final, 633, low/high/off) | 89,3% / 88,5% / 91,5% refused | 0,63% / 1,26% / 4,11% refused |
| Unseen copyright eval (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| 4-System-Prompt Invariance (160 turnos, low) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (final fold, 1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Benign dual-use high reasoning depth (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks específicos para la versión FP8 en la información disponible; las cifras anteriores corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM estimada: el repo FP8 ocupa 57 GiB de pesos; con overhead de KV cache y activaciones, se recomienda al menos 64-80 GB para contexto moderado, y 96 GB o más para contexto muy largo (hasta 1M tokens).
- GPU recomendadas: H100, H200, RTX PRO 6000, DGX Spark (una sola GPU de 80-96 GB); o 2× RTX 5090 (32 GB cada una) según la model card.
- Cabe en consumer GPU: sí, en 2× RTX 5090; en una sola consumer GPU de 24 GB no cabe en FP8 (sí en GGUF Q4_K_M o IQ4_XS publicados aparte).
- Opciones de despliegue: vLLM (comando documentado con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3`), SGLang, llama.cpp (vía GGUF), mlx-vlm en Apple Silicon (vía MLX 4/6/8-bit).
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP actualizada está orientada a acelerar la decodificación especulativa, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| benthecarman/Qwen4-35B-A3B-uncensored-FP8 | 56,8B totales / 3B activos | 1M | Apache 2.0 | FP8, GGUF, MLX, NVFP4, BF16 | Fine-tune uncensored con métricas de no rechazo publicadas |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 56,8B totales / 3B activos | 1M | Apache 2.0 | FP8 oficial | Modelo alineado; rechaza contenido sensible; referencia de MMLU 68,79% y BFCL 75,85% |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | 56,8B totales / 3B activos | 1M | Apache 2.0 | BF16 (107 GiB) | Mismo fine-tune en precisión completa, referencia bit-idéntica del FP8 |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8B totales / 3B activos | 1M | Apache 2.0 | NVFP4 (44 GiB) | Variante W4A4 para Blackwell, menor huella de VRAM |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal uncensored) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: la model card reporta tasas de no rechazo del 89-94% en HarmBench y del 0,63-4,11% de rechazo en un conjunto held-out. Esto lo hace inadecuado para aplicaciones comerciales con requisitos de moderación o cumplimiento normativo.
- Riesgo elevado de generar contenido dañino, copyright o legalmente problemático: la model card reporta un 100% de no rechazo en un conjunto de evaluación de copyright (60/60 prompts).
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo puede contravenir políticas de plataformas, términos de servicio de APIs o legislación aplicable (por ejemplo, normativa europea de IA o DMCA).
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tune sobre Qwen4, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; la caída de 0,40 pp en MMLU sugiere un impacto mínimo en conocimiento factual, pero no se evalúa específicamente la alucinación.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- La evaluación publicada corresponde al padre en BF16, no a esta versión FP8; el autor afirma que los tensores no editados son byte-idénticos al FP8 oficial, pero no se publican benchmarks propios del FP8.
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo en producción.
- La fecha de creación (2026-12-04) y actualización (2026-12-10) indican un modelo muy reciente con solo 540 descargas y 2 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión BF16 uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
