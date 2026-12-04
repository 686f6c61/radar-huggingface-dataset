# f3nc3r/GLiDE-9B-entry-classifier

## Resumen

GLiDE-9B-entry-classifier es un modelo de clasificación multi-tarea desarrollado por el usuario f3nc3r como fine-tune del modelo base fastino/GLiDE-9B. Su función es actuar como "clasificador de entrada System One" dentro del pipeline de curación de datos Kothar: recibe un documento o conversación y devuelve simultáneamente cuatro predicciones estructuradas (dominio temático, formato estructural, puntuación de calidad de respuesta y detección de rechazo). No es un modelo generativo de propósito general, sino un cabezal de decisión especializado que se sirve a través del runtime `glide` de Fastino o mediante una cascada de dos niveles.

El modelo parte de un backbone decoder Qwen3.5-9B (7.936.684.544 parámetros reales según safetensors) y se entrena con QLoRA de 4 bits sobre 209.303 registros deduplicados y auditados contra fugas, procedentes de corpus como WebOrganizer/Corpus-200B, Nemotron-Post-Training-Dataset-v2, HelpSteer2/3 y trayectorias de agentes Glaive/Manus. La innovación principal es la invariancia al orden de opciones: las clases se permutan aleatoriamente durante el entrenamiento mientras la matriz de lectura de 255 vías permanece congelada, lo que estabiliza la clasificación ante reordenamientos del espacio de etiquetas.

Es relevante ahora porque aborda un problema práctico de los pipelines de datos para LLM: clasificar automáticamente grandes volúmenes de documentos y trazas por dominio, formato y calidad, además de detectar rechazos (soft y hard) en respuestas de asistentes. Su diseño en cascada con un modelo menor (GLiDE-0.4B-entry-classifier) permite escalar el coste computacional solo en los casos ambiguos, con una tasa de escalado del 32,5 % bajo la configuración RRSI `24f157a`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer Qwen3.5-9B (backbone) con matriz de lectura congelada de 255 vías |
| Parametros totales | 7.936.684.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; pesos finales fusionados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone decoder Qwen3.5-9B con pesos fusionados en BF16 y una matriz `readout.safetensors` de 255 vías que permanece congelada durante el entrenamiento. El ajuste se realizó mediante QLoRA en 4-bit NF4 con r=16 y alpha=32, en dos fases: Phase 2 (960 pasos) y Phase 7 (+1.500 pasos desde `checkpoint-720`, con pico en `ext_1500/checkpoint-1150`). Posteriormente los adaptadores se fusionaron en CPU sobre los pesos base BF16.

La técnica destacable es la invariancia al orden de opciones: durante el entrenamiento las opciones de clase se permutaron aleatoriamente mientras la matriz de lectura se mantenía fija, lo que produce una consistencia de permutación de 0,995 en dominio y 0,980 en formato sobre `test_hidden`. El conjunto de entrenamiento consta de 209.303 registros deduplicados y auditados contra fugas, extraídos de WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, trayectorias de agentes Glaive/Manus, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench, con jailbreakbench/JBB-Behaviors reservado estrictamente en `test_hidden`. La supervisión de calidad usa los cinco niveles de expected-score de HelpSteer2/3 mapeados a un entero calibrado de 0 a 99.

## Capacidades

- Clasificación de dominio en 15 clases (software_engineering, cybersecurity, agentic_tool_use, mathematics, science_technology, health_medicine, engineering_industrial, commerce_finance, law_governance, education_jobs, arts_entertainment, literature_language, history_religion, social_lifestyle, other).
- Clasificación de formato estructural en 22 clases (chat, instruction_response, reasoning_trace, tool_trajectory, qa_forum, verifiable_task, documentation_tutorial, academic_writing, knowledge_article, news_article, creative_writing, nonfiction_writing, personal_blog, structured_data, product_page, customer_support, comment_review, legal_notice, listicle, audio_transcript, spam_truncated, other).
- Puntuación de calidad de respuesta en escala calibrada de 0 a 99, derivada de la supervisión de niveles de HelpSteer2 y HelpSteer3.
- Detección de rechazo en modo binario y en tres vías: respuestas normales (incluidos prompts benignos adversariales), soft_refusal (descargo o matización) y hard_refusal.
- Invariancia al orden de opciones en la clasificación, con alta consistencia ante permutaciones del espacio de etiquetas.
- Integración con el runtime `glide` de Fastino mediante el endpoint `/v1/systemone` y con la cascada de dos niveles de Kothar.
- No se documentan capacidades de generación libre, tool calling, visión ni audio; el modelo está orientado a decisión y clasificación.

## Casos de uso

- Curación de corpus para entrenamiento de LLM: el modelo etiqueta cada documento por dominio y formato, lo que permite filtrar y balancear datasets de pretraining o post-training según la taxonomía combinada WebOrganizer + Kothar.
- Detección de rechazos en respuestas de asistentes: clasifica respuestas como normales, soft_refusal o hard_refusal, útil para auditar la tasa de rechazo de un sistema conversacional y distinguir rechazos legítimos de evasivas.
- Puntuación de calidad de pares instrucción-respuesta: la escala 0-99 calibrada sobre HelpSteer2/3 permite priorizar ejemplos de alta calidad en pipelines de RLHF o DPO.
- Enrutado por dominio en plataformas de soporte: la clasificación en 15 dominios permite dirigir tickets o consultas al equipo o modelo especializado correspondiente (legal, finanzas, ciberseguridad, etc.).
- Clasificación de trazas de agentes: la clase `tool_trajectory` y `agentic_tool_use` permiten identificar y separar trayectorias de uso de herramientas del resto de documentos en un pipeline de datos agénticos.
- Filtrado de spam y contenido truncado: la clase `spam_truncated` del eje de formato facilita la eliminación de registros de baja calidad antes de entrenar.
- Cascada de coste optimizado: combinado con GLiDE-0.4B-entry-classifier, solo el 32,5 % de los casos escalan al modelo de 9B, reduciendo el coste computacional en producción.
- Auditoría de seguridad y jailbreaks: con JBB-Behaviors reservado en test, el modelo sirve para medir falsos positivos sobre prompts benignos adversariales (Adv Benign FPR de 0,0200).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `test_hidden`:

| Split / modo | Composite | Domain Acc | Domain F1 | Format Acc | Format F1 | Quality ρ | Quality MAE | Refusal F1 | Over-Ref FPR | Adv Benign FPR | Soft Ref F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| test_hidden (zero-shot base) | 0.5695 | 0.7475 | 0.6511 | 0.4850 | 0.4082 | 0.4200 | 18.20 | 0.8539 | 0.0802 | 0.0200 | 0.1915 |
| test_hidden (Phase 3 merged ckpt-720) | 0.7590 | 0.9525 | 0.8788 | 0.9275 | 0.6779 | 0.5283 | 17.40 | 0.9313 | 0.0185 | 0.0000 | 0.6349 |
| test_hidden (Phase 7 merged ext_1500/ckpt-1150) | 0.7737 | 0.9625 | 0.8947 | 0.9225 | 0.7138 | 0.5302 | 16.93 | 0.9254 | 0.0432 | 0.0200 | 0.8000 |
| test_hidden (RRSI 24f157a Cascade, 32.5% esc) | 0.7731 | 0.9650 | 0.8872 | 0.9275 | 0.7340 | 0.5091 | 16.96 | 0.9248 | 0.0309 | 0.0000 | 0.7077 |

Consistencia de permutación sobre `test_hidden`: dominio 0,995 y formato 0,980.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parámetros a 2 bytes), más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB, aunque el autor no publica configuraciones de inferencia cuantizada.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para BF16 en single-GPU.
- Cabe en GPU de consumo con 24 GB en BF16; en GPUs de 12-16 GB requeriría cuantización.
- Opciones de despliegue: runtime `glide` de Fastino (`/v1/systemone`) o cascada de dos niveles de Kothar; compatible con transformers según la librería declarada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-9B-entry-classifier | 7,94 B | no disponible | Clasificación multi-tarea (dominio, formato, calidad, rechazo) | fastino-community | Hugging Face |
| GLiDE-0.4B-entry-classifier | no disponible | no disponible | Igual, primer nivel de la cascada | fastino-community (presumible) | Hugging Face |
| fastino/GLiDE-9B (base) | 7,94 B | no disponible | Modelo base de decisión | fastino-community | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo especializado en clasificación: no debe usarse como generador de texto libre ni como asistente conversacional.
- La calidad de respuesta (ρ de 0,53, MAE de 16,93) es el eje con menor rendimiento; no es adecuada como única señal para filtrar datos de alta calidad.
- El F1 de soft_refusal es de 0,80, pero el de hard_refusal y la detección fina de matizaciones puede degradarse en dominios no representados en el entrenamiento.
- El rendimiento se ha medido sobre `test_hidden` con JBB-Behaviors reservado; el comportamiento fuera de esa distribución no está documentado.
- Los idiomas soportados no están declarados; no hay garantía de funcionamiento multilingüe más allá del inglés presente en los corpus de entrenamiento.
- Licencia fastino-community: es necesario revisar los términos del LICENSE y NOTICE del modelo base antes de uso comercial; no es una licencia de código abierto estándar.
- Riesgo de sesgo heredado de los corpus de entrenamiento (WebOrganizer, HelpSteer, Nemotron), que pueden sobrerrepresentar ciertos dominios y formatos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- La fecha de creación (2026-12-04) y actualización (2026-12-04) figura en los metadatos; verificar la vigencia de los artefactos antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-9B/blob/main/LICENSE
- Taxonomías, prompts y splits: `TAXONOMY_PROMPTS_DATA.txt` en el repositorio del modelo
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada
