# ChatLPO/qwen36-chile-sft-v3-nvfp4

## Resumen

qwen36-chile-sft-v3-nvfp4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) especializado en el currículo educativo chileno de K-12 y educación de adultos, desarrollado por ChatLPO. Se construye sobre el modelo base Qwen/Qwen3.6-35B-A3B mediante un ajuste fino supervisado (SFT) con QLoRA sobre un corpus curado de 9.239 filas y una posterior cuantización de precisión mixta con NVIDIA ModelOpt 0.49.0. El resultado es un checkpoint desplegable en una sola GPU Blackwell de 32 GiB.

El modelo cubre las Bases Curriculares del MINEDUC, la Priorización Curricular 2023-2025, el Decreto 67/2018 (evaluación formativa y sumativa), el Decreto 83/2015 (inclusión DUA) y el tool calling estricto sobre el servidor Athena Curriculum Semantic MCP. Con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, combina 30 capas de atención lineal GatedDeltaNet con 10 capas de atención softmax GQA completa (proporción 3:1).

Su relevancia actual radica en que demuestra un flujo completo de especialización vertical sobre un modelo MoE grande y su compresión a NVFP4 (W4A16) sin pérdida significativa de calidad: el checkpoint BF16 de 71,93 GB se reduce a 21,81 GiB (factor 3,07×), lo que permite servir el modelo en hardware de consumo profesional como la RTX PRO 4500 Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration: MoE híbrido con 30 capas GatedDeltaNet (atención lineal) y 10 capas de atención softmax GQA completa (40 bloques, proporción 3:1) |
| Parámetros totales | 35.951.822.704 (35,95 B) |
| Parámetros activos | ~3,0 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A16) en pesos MoE/MLP, FP8 en proyecciones de atención softmax y GatedDeltaNet, caché KV en FP8; cuantización PTQ vía NVIDIA ModelOpt 0.49.0 (model_type/qwen3_5_moe/ptq/w4a16_nvfp4-fp8_attn-kv_fp8_cast) |
| Idiomas soportados | español (es, es-CL) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: model-00001-of-00003 a model-00003), hf_quant_config.json, config.json, tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con 40 bloques que alterna 30 capas de atención lineal GatedDeltaNet con 10 capas de atención softmax GQA completa. Esta hibridación reduce el coste computacional de la atención en secuencias largas manteniendo capacidad expresiva en las capas softmax. El checkpoint final emplea cuantización de precisión mixta: NVFP4 en los pesos de expertos y MLP, FP8 en las proyecciones de atención y caché KV, lo que permite inferencia en una sola GPU Blackwell SM120.

El entrenamiento se realizó en dos etapas. La primera consistió en un SFT con QLoRA de expertos fusionados sobre el corpus gobernado classmind-sft-mixture-v3 (9.239 filas), ejecutado como job de ClassMind con ID 7ede74be-f6d6-4777-8cf0-f59f1bafc240; el adaptador resultante (r=32, lora_alpha=64, 240 tensores adaptados) se fusionó offline en BF16 con error de redondeo 0,0. La segunda etapa aplicó PTQ con NVIDIA ModelOpt 0.49.0, comprimiendo el checkpoint BF16 de 71,93 GB a 21,81 GiB (3,07×). El repositorio incluye el adaptador QLoRA sin fusionar (3,46 GiB) y los informes de evaluación reproducibles. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia a HuggingFaceH4/ultrachat_200k.

## Capacidades

- Generación de texto conversacional en español de Chile e inglés, orientada a dominios educativos.
- Razonamiento sobre el currículo escolar chileno: citación de Objetivos de Aprendizaje (OA), decretos y priorización 2023-2025.
- Travesía de progresión curricular espiral vertical K-12: identificación de prerrequisitos y continuidad entre niveles.
- Tool calling estricto sobre el servidor Athena Curriculum Semantic MCP, con restricción When2Call (decidir cuándo no invocar herramientas).
- Aislamiento de regímenes curriculares: distinción entre el régimen confesional del DS 924 y el currículo archivado, sin filtración cruzada.
- Razonamiento general y conocimiento multitarea: el modelo conserva capacidades evaluadas en GSM8K, MMLU-Pro, GPQA Diamond e IFEval tras la cuantización.
- Generación de JSON estricto y resistencia adversarial (AdvGuard) según la suite de retención.
- Terminación limpia de secuencia (EOS) con tasa del 99,03 % en la evaluación held-out.
- Capacidades multilingües limitadas a español e inglés.

## Casos de uso

- Planificación docente asistida: el modelo genera planificaciones de aula alineadas con OA específicos del MINEDUC y con la Priorización Curricular 2023-2025, citando el decreto correspondiente; su especialización evita referencias a currículos extranjeros.
- Evaluación formativa y sumativa: redacta instrumentos de evaluación conforme al Decreto 67/2018, con criterios y niveles de logro coherentes con el marco normativo chileno.
- Adaptación curricular inclusiva: aplica el Decreto 83/2015 (DUA) para proponer ajustes razonables en actividades y evaluaciones según necesidades educativas especiales.
- Asistente conversacional para docentes: gestiona conversaciones multi-turno sobre progresión curricular, respondiendo consultas sobre prerrequisitos entre niveles con precisión del 100 % declarada en la evaluación de progresión espiral.
- Integración en plataformas LMS mediante tool calling: el modelo invoca herramientas del servidor Athena Curriculum Semantic MCP con esquema de cable estricto, lo que permite automatizar la recuperación de OA y decretos desde sistemas externos en pipelines de producción.
- Generación de material didáctico diferenciado: produce guías, ejercicios y rúbricas adaptadas a distintos niveles K-12, manteniendo la terminología oficial del currículo chileno.
- Despliegue en infraestructura de bajo coste: al ocupar 21,81 GiB en NVFP4, puede servirse en una única RTX PRO 4500 Blackwell de 32 GiB (por ejemplo, AWS g7.2xlarge), lo que abarata el despliegue de un asistente curricular para instituciones educativas.
- Filtrado y validación de contenido normativo: verifica que materiales educativos citen correctamente OA y decretos, con una tasa declarada del 100 % de precisión en citación y alcance sobre 140 ítems held-out.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Dataset | Métrica | Valor |
|---|---|---|---|
| Evaluación curricular MINEDUC held-out (es-CL) | MINEDUC-Chile-Golden-Eval-v2 (310 ítems, 32 ofertas y 269 OA no vistos) | Puntuación media global (%) | 95,62 |
| Evaluación curricular MINEDUC held-out (es-CL) | MINEDUC-Chile-Golden-Eval-v2 | Tasa de terminación EOS limpia (%) | 99,03 |
| Citación de OA, decretos y priorización 2023-2025 | MINEDUC-Chile-Golden-Eval-v2 — OA & Decree Citation (140 ítems) | Precisión de citación y alcance (%) | 100 |
| Progresión curricular espiral K-12 | MINEDUC-Chile-Golden-Eval-v2 — Spiral Progression (50 ítems) | Precisión de prerrequisitos y continuidad (%) | 100 |
| Tool calling MCP estricto y restricción When2Call | MINEDUC-Chile-Golden-Eval-v2 — Strict Tool Calling (40 ítems) | Precisión de esquema de cable estricto (%) | 100 |
| Aislamiento del régimen DS 924 | MINEDUC-Chile-Golden-Eval-v2 — Authority Isolation (20 ítems) | Tasa de cero filtración cruzada (%) | 100 |
| Fidelidad post-cuantización BF16 → NVFP4 | ClassMind-Paired-Parity-Suite (47 ítems sin herramientas) | Puntuación media NVFP4 vs 94,72 % en BF16 (%) | 94,34 |
| Razonamiento general, conocimiento, JSON estricto y retención adversarial | Canonical-ML-Gate (GSM8K, MMLU-Pro, GPQA Diamond, IFEval, Strict JSON, AdvGuard — 31 ítems) | Tasa de aprobación agregada (%) | 100 |

La comparación BF16 vs NVFP4 muestra una degradación de solo 0,38 puntos porcentuales (94,72 % → 94,34 %) en la suite de paridad, lo que respalda la viabilidad de la cuantización de 4 bits para este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,81 GiB para el checkpoint NVFP4 completo; se recomienda al menos 24 GiB libres para margen de caché KV FP8 y overhead.
- GPU recomendadas: NVIDIA Blackwell SM120, como la RTX PRO 4500 Blackwell de 32 GiB GDDR7 (AWS g7.2xlarge). El modelo está cuantizado específicamente para esta arquitectura (tags blackwell, sm120).
- Cabe en GPU de consumo: sí, en GPUs Blackwell profesionales con 32 GiB; no se garantiza compatibilidad con generaciones anteriores (Ampere, Ada) por el formato NVFP4.
- Opciones de despliegue: vLLM con `vllm serve --quantization modelopt_fp4` (librería declarada en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| qwen36-chile-sft-v3-nvfp4 | 35,95 B / ~3,0 B | no disponible | Apache 2.0 | Currículo MINEDUC Chile, tool calling MCP | Hugging Face, cuantizado NVFP4 para Blackwell |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95 B / ~3,0 B | no disponible | Apache 2.0 | Propósito general | Hugging Face, BF16 |
| Alternativas de propósito general del mismo rango | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos educativos o del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- La especialización es muy estrecha: el modelo está optimizado para el currículo chileno y puede rendir peor en tareas generales que el modelo base Qwen3.6-35B-A3B, aunque la suite Canonical-ML-Gate declara retención del 100 % en una muestra pequeña de 31 ítems.
- Riesgo de alucinación en citación normativa: aunque declara 100 % de precisión en la evaluación held-out, esta se limita a 140 ítems; en producción conviene validar las citas de decretos y OA contra fuentes oficiales.
- La cuantización NVFP4 requiere hardware Blackwell SM120; no es desplegable en GPUs Ampere o Ada sin reconversión.
- Idiomas limitados a español e inglés; el español está orientado a la variante chilena (es-CL), lo que puede afectar a otros registros del idioma.
- El dataset de entrenamiento declarado incluye HuggingFaceH4/ultrachat_200k, lo que puede introducir sesgos conversacionales generales no auditados en el dominio educativo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la exactitud normativa del contenido generado; la responsabilidad de validación recae en el integrador.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en conversaciones o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChatLPO/qwen36-chile-sft-v3-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- NVIDIA ModelOpt: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo o repositorio adicional: no disponible en la información proporcionada
