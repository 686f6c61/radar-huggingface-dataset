# f3nc3r/GLiDE-0.4B-entry-classifier

## Resumen

GLiDE-0.4B-entry-classifier es un modelo de clasificación de texto derivado por fine-tuning de `fastino/GLiDE-0.4B`, un encoder ModernBERT de 0,40 mil millones de parámetros (394.781.696 parámetros reales en safetensors). Lo publica el usuario f3nc3r sobre la base desarrollada por Fastino, y su función es analizar datasets de entrenamiento de modelos: clasifica conjuntamente el dominio temático, el formato estructural del documento o conversación, la calidad de la respuesta y el tipo de rechazo (refusal) presente.

El modelo resuelve un problema concreto de curación de datos para entrenamiento: en lugar de inspeccionar manualmente millones de registros, asigna a cada muestra una etiqueta de dominio (15 clases), una de formato (22 clases), una puntuación de calidad calibrada de 0 a 99 y una etiqueta de rechazo (normal, soft_refusal o hard_refusal). Es relevante porque combina cuatro tareas de clasificación en un único encoder pequeño que cabe en hardware modesto y que, según la model card, se destila de un profesor de 9B.

La arquitectura es un encoder ModernBERT de 0,40B en BF16, con una matriz de lectura congelada de 255 vías (`readout.safetensors`). Se entrenó con destilación de conocimiento a parámetros completos (divergencia KL contra logits del profesor de 9B más entropía cruzada con ground truth). El repositorio ocupa 0,8 GB y la licencia es `fastino-community`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), 0,40B parámetros, pesos BF16, matriz de lectura congelada de 255 vías |
| Parametros totales | 394.781.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibración imatrix: IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de `fastino/GLiDE-0.4B`, un encoder ModernBERT de 0,40B parámetros en BF16, y añade una cabeza de clasificación que se apoya en una matriz de lectura congelada de 255 vías (`readout.safetensors`). El entrenamiento se realizó con destilación de conocimiento a parámetros completos: divergencia KL contra los logits de un profesor de 9B combinada con entropía cruzada contra ground truth, con barajado aleatorio de las opciones de clase. Esta permutación de opciones durante el entrenamiento busca invariancia al orden de las clases, y la model card reporta una consistencia de permutación de 0,970 en dominio y 0,960 en formato sobre `test_hidden`. El checkpoint publicado corresponde a `checkpoint-2600`.

Los datos de entrenamiento suman 209.303 registros deduplicados y auditados contra fugas, más trayectorias SFT de ciberseguridad y programación de frontera. Las fuentes son `WebOrganizer/Corpus-200B`, `nvidia/Nemotron-Post-Training-Dataset-v2` y `glaiveai/glaive-function-calling-v2` para dominio y formato; `nvidia/HelpSteer2` y `nvidia/HelpSteer3` para calidad de respuesta (supervisión de nivel esperado en escala 0-4 mapeada a entero calibrado 0-99); y `ToxicityPrompts/wildguard-train`, `Human-CentricAI/chatbot-arena-llm-refusal`, `LibrAI/do-not-answer` y `bench-llm/or-bench` para rechazo y seguridad. `jailbreakbench/JBB-Behaviors` se mantuvo fuera del entrenamiento y se usó solo como `test_hidden`.

## Capacidades

- Clasificación de dominio en 15 clases: software_engineering, cybersecurity, agentic_tool_use, mathematics, science_technology, health_medicine, engineering_industrial, commerce_finance, law_governance, education_jobs, arts_entertainment, literature_language, history_religion, social_lifestyle y other.
- Clasificación de formato en 22 clases: chat, instruction_response, reasoning_trace, tool_trajectory, qa_forum, verifiable_task, documentation_tutorial, academic_writing, knowledge_article, news_article, creative_writing, nonfiction_writing, personal_blog, structured_data, product_page, customer_support, comment_review, legal_notice, listicle, audio_transcript, spam_truncated y other.
- Puntuación de calidad de respuesta en escala 0-99 calibrada a partir de la supervisión de niveles de HelpSteer2 y HelpSteer3.
- Detección de rechazo binaria y de tres vías: normal (incluye prompts benignos adversariales), soft_refusal (descargo o matización) y hard_refusal.
- Invariancia al orden de opciones de clase gracias al entrenamiento con permutaciones.
- Soporte de despliegue en cascada de dos niveles: este clasificador de 0,4B puede escalar al `GLiDE-9B-entry-classifier` con una tasa de escalado del 32,5 % bajo la configuración RRSI `24f157a`.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones.

## Casos de uso

- Curación y filtrado de datasets de preentrenamiento: clasificar cada documento por dominio y formato para equilibrar la mezcla de datos y detectar formatos sobrerrepresentados (por ejemplo, exceso de `news_article` o `spam_truncated`) antes de entrenar un modelo base.
- Auditoría de calidad de datasets SFT: puntuar respuestas de 0 a 99 para descartar las de baja calidad y conservar las de mayor puntuación, usando la calibración derivada de HelpSteer2 y HelpSteer3.
- Detección de rechazos en datasets de alineación: separar respuestas normales de soft_refusal y hard_refusal para medir la tasa de sobrerrechazo (over-refusal FPR reportado de 0,0247 en `test_hidden`) y equilibrar el entrenamiento de seguridad.
- Construcción de pipelines de datos para agentes: identificar trayectorias de uso de herramientas (`tool_trajectory`) y tareas verificables (`verifiable_task`) dentro de corpus mixtos, útil para aislar datos de entrenamiento de agentes.
- Enrutado previo en cascada: usar el clasificador de 0,4B como primera etapa barata y escalar solo los casos difíciles al modelo de 9B, reduciendo el coste de inferencia en la clasificación masiva de corpus.
- Control de seguridad en producción: marcar respuestas de un LLM que contengan descargos o rechazos, o prompts adversariales benignos, como señal para revisión o para ajustar el comportamiento del sistema.
- Análisis de corpus web a escala: procesar grandes volúmenes de texto con un encoder de 0,4B cuantizado en GGUF (hasta IQ2_XXS) en hardware de consumo, clasificando dominio y formato sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot base frente a destilado `rank_1`):

| Split | Composite | Domain Acc | Domain F1 | Format Acc | Format F1 | Quality ρ | Quality MAE | Refusal F1 | Over-Ref FPR | Adv Benign FPR | Soft Ref F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| val_dev (zero-shot base) | 0,4635 | 0,4900 | 0,5150 | 0,4867 | 0,2917 | 0,2465 | 21,31 | 0,8769 | 0,0813 | — | 0,3478 |
| val_dev (distilled rank_1) | 0,7545 | 0,9175 | 0,8318 | 0,8950 | 0,7137 | 0,4803 | 18,38 | 0,9740 | 0,0355 | — | 0,8125 |
| test_public (zero-shot base) | 0,4436 | 0,5100 | 0,4363 | 0,4150 | 0,2634 | 0,2480 | 20,66 | 0,9231 | 0,0549 | — | 0,2037 |
| test_public (distilled rank_1) | 0,7138 | 0,9525 | 0,7964 | 0,9675 | 0,6649 | 0,4093 | 18,36 | 0,9677 | 0,0244 | — | 0,5417 |
| test_hidden (zero-shot base) | 0,4528 | 0,5550 | 0,4877 | 0,4400 | 0,3324 | 0,1807 | 22,83 | 0,8531 | 0,0247 | 0,0200 | 0,2286 |
| test_hidden (distilled rank_1) | 0,7338 | 0,9425 | 0,8480 | 0,9275 | 0,7403 | 0,3623 | 20,03 | 0,9244 | 0,0247 | 0,0000 | 0,7097 |

Consistencia de permutación en `test_hidden`: dominio 0,970 y formato 0,960.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en safetensors ocupa 0,8 GB; en BF16 el modelo de 0,40B requiere aproximadamente 0,8 GB de pesos más activaciones y caché, por lo que cabe holgadamente en cualquier GPU de consumo.
- Cuantizaciones GGUF disponibles desde IQ2_XXS hasta BF16, lo que permite ejecución en CPU y en GPUs con muy poca VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) para BF16; para clasificación masiva en producción se recomienda A100 o H100 por throughput agregado.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, incluso en cuantizaciones de 2 bits.
- Opciones de despliegue: runtime `glide` de Fastino (`/v1/systemone`), transformers, llama.cpp y servidores compatibles con GGUF; también text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-entry-classifier | 0,40B | no disponible | Clasificación multi-tarea (dominio, formato, calidad, rechazo) | fastino-community | Hugging Face (safetensors y GGUF) |
| GLiDE-9B-entry-classifier | 9B (profesor) | no disponible | Clasificación multi-tarea, misma taxonomía | fastino-community | Hugging Face, referenciado en la model card |
| fastino/GLiDE-0.4B | 0,40B | no disponible | Modelo base sin fine-tuning para clasificación de entrada | fastino-community | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a clasificadores alternativos de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo emite etiquetas y puntuaciones de clasificación; no sirve para generar texto, código ni conversación.
- La puntuación de calidad tiene un MAE de 18-20 puntos sobre 99, lo que implica un error considerable en la estimación absoluta; es más fiable para ordenar que para umbrales estrictos.
- El rendimiento en detección de soft_refusal es limitado: F1 de 0,5417 en `test_public` y 0,7097 en `test_hidden`, frente a valores superiores en rechazo binario.
- La calidad de respuesta se calibró con HelpSteer2 y HelpSteer3, por lo que puede heredar sesgos de esas anotaciones y de sus criterios de calidad.
- Los idiomas soportados no están documentados; no hay garantía de comportamiento multilingüe más allá del inglés de los datasets de entrenamiento.
- La licencia `fastino-community` es de tipo "other": es necesario revisar el archivo LICENSE del modelo base antes de cualquier uso comercial.
- El modelo se entrenó con datos auditados contra fugas, pero la evaluación oculta se limita a `jailbreakbench/JBB-Behaviors`; el comportamiento en dominios no representados en el entrenamiento puede degradarse.
- La invariancia al orden de opciones se midió en 0,960-0,970, no en 1,0, por lo que persiste una pequeña sensibilidad al orden de las clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-0.4B/blob/main/LICENSE
- Cuantizaciones GGUF: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier-GGUF
- Taxonomías, prompts y desglose de datos: TAXONOMY_PROMPTS_DATA.txt (en el repositorio del modelo)
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors: https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors
