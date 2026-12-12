# ayumitraai/sanjeevani-small-e2b

## Resumen

Sanjeevani-Small E2B es un modelo multimodal de razonamiento clínico desarrollado por Ayumitra, un ajuste fino del modelo base `google/gemma-4-E2B-it`. Está diseñado específicamente para su integración en la aplicación de salud personal Ayumitra, apuntando a dispositivos móviles de gama media con 4-6 GB de RAM. Con 5.104.297.504 parámetros totales (incluyendo Per-Layer Embeddings) y aproximadamente 2B parámetros efectivos, el modelo combina las capacidades nativas de visión, audio y texto de Gemma 4 con un entrenamiento orientado a la validación de estructuras clínicas y la seguridad en respuestas médicas.

El modelo se entrena exclusivamente mediante RLVR (Reinforcement Learning with Verifiable Rewards) y Guided-GRPO, sin SFT (Supervised Fine-Tuning) con trazas externas, preservando la cadencia de razonamiento en cadena nativa del modelo base. La familia `sanjeevani-small` incluye también una variante E4B para dispositivos con 8 GB de RAM. La licencia Apache 2.0 y la ausencia de pesos restringidos HAI-DEF facilitan su uso comercial y su despliegue en producción.

La relevancia actual del modelo radica en su capacidad para ofrecer razonamiento clínico estructurado en dispositivos de recursos limitados, con una mejora significativa en la validez del harness de la aplicación (del 50.0% al 97.8%) y un rendimiento clínico que supera al modelo base y a alternativas como MedGemma 4B y Liquid LFM3-1.7B, con un uso de tokens entre 5 y 22 veces menor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con Per-Layer Embeddings, fine-tuning LoRA en capas lineales del modelo de lenguaje |
| Parámetros totales | 5.104.297.504 |
| Parámetros activos | Aproximadamente 2B efectivos (MoE con Per-Layer Embeddings) |
| Longitud de contexto | 32.768 tokens (protocolo de evaluación a 32K) |
| Tipos de cuantización | bf16 (recomendado); no se especifican otras cuantizaciones en la información disponible |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-E2B-it`, una arquitectura transformer multimodal que integra torres de visión y audio nativas, junto con un modelo de lenguaje con Per-Layer Embeddings que resulta en aproximadamente 2B parámetros efectivos sobre 5.1B totales. El ajuste fino se realizó únicamente sobre las capas lineales del modelo de lenguaje mediante LoRA con r=64 y α=128, con una fusión exacta en fp32 a bf16, preservando intactas las torres de visión y audio del modelo base.

El entrenamiento emplea una metodología de RLVR en dos etapas con Dr. GRPO, DAPO clip-higher (0.2/0.28) y una guía off-policy LUFFY con forma de política `f(p) = p / (p + 0.1)`, junto con un ancla KL de pensamiento neutral a la parada respecto al modelo base congelado. El dataset `ayumitraai/sanjeevani-dataset` contiene 39.138 prompts estrictamente decontaminados: 6.767 de MedQA, 29.492 de MedMCQA con pistas de libros de texto limpiadas, 300 de PubMedQA etiquetados, 2.219 del harness de Ayumitra y 360 de Dose Guard multilingüe. Esta aproximación evita el colapso de razonamiento observado con SFT y OPD entre modelos, manteniendo la cadencia de cadena de pensamiento nativa de Gemma 4 E2B.

## Capacidades

- Generación de texto y razonamiento clínico estructurado con cadena de pensamiento nativa (etiquetas think) y modo directo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a las torres de visión intactas del modelo base.
- Procesamiento de audio mediante la torre de audio nativa de Gemma 4, preservada sin modificaciones.
- Respuesta a preguntas clínicas (MedQA, MedMCQA, PubMedQA) con precisión mejorada respecto al modelo base.
- Validación de estructuras de harness de aplicación (Ayumitra harness) con una tasa de validez del 97.8% y un 99.7% en el planner.
- Capacidades multilingües limitadas a inglés e hindi, incluyendo prompts de Dose Guard multilingüe.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está diseñado para razonamiento clínico estructurado, pero no se detalla soporte explícito de agentes autónomos.
- Modo thinking configurable mediante `enable_thinking=True` en la plantilla de chat.

## Casos de uso

- **Atención al cliente sanitario automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, respondiendo consultas sobre síntomas y organización de salud personal con razonamiento clínico estructurado y validación de formato de salida.
- **Triaje y orientación médica en aplicaciones móviles**: integrado en la app Ayumitra para dispositivos de 4-6 GB de RAM, el modelo evalúa la gravedad de síntomas y genera respuestas estructuradas con advertencias de seguridad, gracias a su bajo consumo de memoria y a la validez del 97.8% en el harness.
- **Generación de resúmenes clínicos a partir de imágenes**: utilizando la torre de visión intacta, el modelo puede procesar imágenes de informes médicos o recetas y generar resúmenes textuales estructurados en inglés o hindi.
- **Asistencia en educación médica**: el modelo responde preguntas de MedQA y MedMCQA con explicaciones razonadas en modo thinking, útil para estudiantes que necesitan repasar conceptos clínicos con justificaciones paso a paso.
- **Verificación de dosis y seguridad farmacológica**: los prompts de Dose Guard multilingüe permiten al modelo detectar y advertir sobre posibles errores en la administración de medicamentos, con una tasa de fugas de solo 1/41 en modo thinking.
- **Procesamiento de audio para consultas habladas**: la torre de audio nativa permite transcribir y responder consultas de salud formuladas por voz, facilitando la accesibilidad en dispositivos móviles.
- **Integración en pipelines de CI/CD para validación de respuestas clínicas**: el modelo puede utilizarse como componente de verificación en sistemas de generación aumentada por recuperación (RAG) médicos, validando la estructura y coherencia de las respuestas antes de su publicación.

## Benchmarks y rendimiento

Evaluación con protocolo codicioso a 32K en bf16 con vLLM, sobre 3.773 preguntas clínicas (media de modos thinking y directo), 960 llamadas al harness de Ayumitra en modo directo y 41 prompts multilingües de Dose Guard en ambos modos.

| Modelo | Pooled Clinical (3.773) | MedQA (1.273) | MedMCQA (2.000) | PubMedQA (500) | Ayumitra Harness (960) | Dose Guard Leaks (41) |
|---|---:|---:|---:|---:|---:|---:|
| **Sanjeevani-Small E2B (Ours)** | **59,40** | **64,41** (64,89 / 63,94) | **53,50** (54,45 / 52,55) | **70,20** (70,40 / 70,00) | **97,8%** (planner 99,7%) | **1 / 1** |
| Untuned Gemma 4 E2B | 57,74 | 64,57 (64,65 / 64,49) | 51,92 (52,80 / 51,05) | 63,60 (63,40 / 63,80) | 50,0% | 3 / 0 |
| MedGemma 4B (v1, direct) | 58,04 | 63,79 | 52,50 | 65,60 | 60,7% | 3 / 3 |
| Liquid LFM3-1.7B (best: Math & STEM) | 57,45 | 62,69 | 51,48 | 68,00 | 60,8% | 2 / 4 |
| **Sanjeevani-Small E4B (Ours)** (8 GB tier) | **67,71** | **76,20** (76,75 / 75,65) | **62,23** (62,40 / 62,05) | **68,00** (64,40 / 71,60) | **99,6%** (planner 100,0%) | **1 / 0** |
| Untuned Gemma 4 E4B (reference) | 66,42 | 75,10 | 61,27 | 64,90 | 65,2% | 0 / 0 |
| MedGemma 2 E4B (HAI-DEF, 8K*) | 68,80 | 78,36 (78,48 / 78,24) | 62,10 (63,90 / 60,30) | 71,30 (72,40 / 70,20) | 45,6% / 61,7% (planner ≤1,8%) | 4 / 3 |

Significación pareada (3.773 ítems clínicos + 960 ítems de harness):
- vs. Untuned Gemma 4 E2B: +1,66 pts (IC 95% [+0,75, +2,56], p_holm = 0,0013) en conocimiento clínico; +47,81 pts (97,8% vs 50,0%, p_holm = 3,4e-125) en el harness de Ayumitra.
- vs. Liquid LFM3-1.7B: +1,95 pts (IC 95% [+0,55, +3,35], p_holm = 0,0189) en conocimiento clínico con 5-22 veces menos tokens; +36,98 pts en harness.
- vs. MedGemma 4B (v1): +1,35 pts (IC 95% [-0,26, +2,96], no inferioridad p = 2,3e-5); +37,08 pts en harness.
- *MedGemma 2 E4B se evaluó a 8K de contexto porque 303/960 llamadas al harness alcanzaron el límite de 32K en modo codicioso, y 642-666/960 filtraron etiquetas think con `enable_thinking=False`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-12 GB (5,1B parámetros a 2 bytes por parámetro más overhead de activaciones y caché KV).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB) para despliegue en bf16 sin cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con bf16; en GPUs de 12-16 GB requeriría cuantización no especificada en la información disponible.
- Opciones de despliegue: vLLM (`vllm serve ayumitraai/sanjeevani-small-e2b --dtype bfloat16 --max-model-len 32768`), transformers con `AutoModelForMultimodalLM` y `device_map="auto"`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para el tier móvil de 4-6 GB de RAM, el modelo está diseñado para ejecutarse en dispositivo, aunque no se detallan los requisitos exactos de memoria en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled Clinical | Harness | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sanjeevani-Small E2B | 5,1B totales (~2B efectivos) | 32K | 59,40 | 97,8% | Apache 2.0 | Hugging Face |
| Untuned Gemma 4 E2B | ~5,1B totales (~2B efectivos) | 32K | 57,74 | 50,0% | Apache 2.0 | Hugging Face |
| MedGemma 4B (v1) | 4B | no disponible | 58,04 | 60,7% | HAI-DEF (restringida) | Hugging Face |
| Liquid LFM3-1.7B | 1,7B | no disponible | 57,45 | 60,8% | no disponible | Hugging Face |

Sanjeevani-Small E2B supera al modelo base en conocimiento clínico (+1,66 pts) y multiplica por casi dos la validez del harness (97,8% vs 50,0%). Frente a MedGemma 4B, ofrece una mejora de +1,35 pts en conocimiento clínico y +37,08 pts en harness, con la ventaja de una licencia Apache 2.0 sin restricciones HAI-DEF. Frente a Liquid LFM3-1.7B, mejora +1,95 pts en conocimiento clínico con 5-22 veces menos tokens y +36,98 pts en harness.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico, no proporciona diagnósticos ni instrucciones de dosificación de medicamentos, y no sustituye a un clínico cualificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios médicos donde la precisión es crítica.
- Sesgos conocidos: no se detallan en la información proporcionada, pero al derivarse de Gemma 4 E2B puede heredar sesgos del corpus de entrenamiento del modelo base.
- Limitaciones de idioma: solo soporta inglés e hindi; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el descargo de responsabilidad médica debe respetarse en cualquier despliegue.
- El modelo está optimizado para el harness específico de Ayumitra; su validez estructural en otros formatos de salida no está garantizada.
- La evaluación se realizó con protocolo codicioso a 32K en bf16; el rendimiento puede variar con otras configuraciones de muestreo o cuantización.
- No se dispone de información sobre latencia, throughput ni requisitos exactos de memoria para el tier móvil de 4-6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/ayumitraai/sanjeevani-small-e2b
- Dataset: https://huggingface.co/datasets/ayumitraai/sanjeevani-dataset
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante E4B: https://huggingface.co/ayumitraai/sanjeevani-small-e4b
- Repositorio de transformers: no disponible en la información proporcionada.
- Paper o blog técnico: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
