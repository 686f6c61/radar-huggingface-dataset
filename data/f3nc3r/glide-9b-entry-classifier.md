# f3nc3r/GLiDE-9B-entry-classifier

## Resumen

GLiDE-9B-entry-classifier es un modelo de clasificación multi-tarea desarrollado por el usuario f3nc3r, obtenido mediante fine-tuning del modelo base fastino/GLiDE-9B. Su propósito no es la generación de texto conversacional, sino el análisis y etiquetado automático de datasets de entrenamiento: clasifica cada registro en una taxonomía de dominio (15 clases), una taxonomía de formato (22 clases), una puntuación de calidad de respuesta (0-99) y una detección de rechazos (binaria y de tres vías). Esto lo convierte en una herramienta de curación de datos más que en un asistente.

El modelo emplea un backbone decoder Qwen3.5-9B con 7.936.684.544 parámetros totales y un cabezal de lectura congelado de 255 vías (readout.safetensors). Se entrenó con QLoRA de 4 bits (NF4, r=16, alpha=32) en dos fases sobre 209.303 registros deduplicados y auditados contra fugas, y los pesos finales se fusionaron en BF16 sobre el modelo base.

Su relevancia actual radica en que automatiza una tarea costosa en pipelines de datos para LLM: filtrar, etiquetar y puntuar grandes corpus antes del entrenamiento. La licencia fastino-community y la disponibilidad de cuantizaciones GGUF (desde IQ2_XXS hasta BF16) facilitan su despliegue en distintos entornos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer Qwen3.5-9B con cabezal de clasificación de 255 vías (readout.safetensors congelado) |
| Parámetros totales | 7.936.684.544 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QLoRA 4-bit NF4 en entrenamiento; GGUF: IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | No disponible |
| Licencia | fastino-community (other) |
| Formato de pesos | safetensors (BF16 fusionado), GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone decoder Qwen3.5-9B de fastino/GLiDE-9B, con los pesos fusionados en BF16 y un cabezal de lectura de 255 vías congelado durante todo el ajuste. El entrenamiento se realizó con QLoRA de 4 bits NF4 (r=16, alpha=32) en dos fases: una Fase 2 de 960 pasos y una Fase 7 de 1.500 pasos adicionales partiendo de checkpoint-720, con el mejor punto en ext_1500/checkpoint-1150. Posteriormente los adaptadores se fusionaron en CPU sobre los pesos BF16 del modelo base.

Una innovación destacable es la invariancia al orden de opciones: durante el entrenamiento las opciones de clase se permutaron aleatoriamente mientras la matriz readout de 255 vías permanecía congelada. Esto se traduce en una consistencia de permutación medida de 0,995 en dominio y 0,980 en formato sobre test_hidden. El dataset de entrenamiento comprende 209.303 registros deduplicados y auditados contra fugas, procedentes de WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, glaiveai/glaive-function-calling-v2, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench, además de trayectorias SFT de ciberseguridad y código. El conjunto jailbreakbench/JBB-Behaviors se mantuvo estrictamente fuera del entrenamiento como evaluación test_hidden.

## Capacidades

- Clasificación de dominio en 15 clases: software_engineering, cybersecurity, agentic_tool_use, mathematics, science_technology, health_medicine, engineering_industrial, commerce_finance, law_governance, education_jobs, arts_entertainment, literature_language, history_religion, social_lifestyle y other.
- Clasificación de formato en 22 clases: chat, instruction_response, reasoning_trace, tool_trajectory, qa_forum, verifiable_task, documentation_tutorial, academic_writing, knowledge_article, news_article, creative_writing, nonfiction_writing, personal_blog, structured_data, product_page, customer_support, comment_review, legal_notice, listicle, audio_transcript, spam_truncated y other.
- Puntuación de calidad de respuesta en escala calibrada de 0 a 99, derivada de la supervisión de cinco niveles de HelpSteer2 y HelpSteer3.
- Detección de rechazos en modo binario y de tres vías: normal (incluidos prompts benignos adversariales), soft_refusal (descargo o matización) y hard_refusal.
- Clasificación multi-tarea conjunta en una sola pasada, con invariancia al orden de las opciones de clase.
- Capacidad de operar en cascada de dos niveles con GLiDE-0.4B-entry-classifier, con una tasa de escalado del 32,5 % bajo la configuración RRSI 24f157a.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo; el modelo es un clasificador, no un generador.

## Casos de uso

- Curación de datasets de preentrenamiento: el modelo etiqueta cada documento por dominio y formato, lo que permite filtrar y equilibrar la composición del corpus antes de entrenar un LLM, sustituyendo revisiones manuales por clasificación automática a escala.
- Puntuación de calidad de pares instrucción-respuesta: la salida de calidad 0-99 permite ordenar y descartar ejemplos de baja calidad en datasets de SFT, usando la supervisión calibrada de HelpSteer2 y HelpSteer3.
- Detección de rechazos en datos de alineación: la clasificación de tres vías (normal, soft_refusal, hard_refusal) sirve para auditar respuestas de modelos y medir tasas de rechazo excesivo o insuficiente en conjuntos de evaluación.
- Auditoría de seguridad y jailbreaks: entrenado con wildguard-train, do-not-answer y chatbot-arena-llm-refusal, puede marcar prompts adversariales y respuestas problemáticas en pipelines de revisión de seguridad.
- Etiquetado de trayectorias de herramientas y razonamiento: las clases tool_trajectory y reasoning_trace permiten separar datos de agentes y de cadena de pensamiento del resto del corpus, útil para construir mezclas específicas de entrenamiento agéntico.
- Enrutamiento previo en pipelines de datos: combinado con GLiDE-0.4B-entry-classifier en cascada, el modelo pequeño resuelve los casos fáciles y el 9B se aplica solo al 32,5 % escalado, reduciendo el coste computacional del etiquetado masivo.
- Clasificación de documentación técnica y código: las clases software_engineering, cybersecurity y documentation_tutorial permiten separar documentación de producto, tutoriales y material de seguridad para corpus especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split test_hidden (jailbreakbench/JBB-Behaviors, fuera de entrenamiento):

| Split / modo | Compuesto | Domain Acc | Domain F1 | Format Acc | Format F1 | Quality ρ | Quality MAE | Refusal F1 | Over-Ref FPR | Adv Benign FPR | Soft Ref F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| test_hidden (base zero-shot) | 0,5695 | 0,7475 | 0,6511 | 0,4850 | 0,4082 | 0,4200 | 18,20 | 0,8539 | 0,0802 | 0,0200 | 0,1915 |
| test_hidden (Fase 3, ckpt-720) | 0,7590 | 0,9525 | 0,8788 | 0,9275 | 0,6779 | 0,5283 | 17,40 | 0,9313 | 0,0185 | 0,0000 | 0,6349 |
| test_hidden (Fase 7, ext_1500/ckpt-1150) | 0,7737 | 0,9625 | 0,8947 | 0,9225 | 0,7138 | 0,5302 | 16,93 | 0,9254 | 0,0432 | 0,0200 | 0,8000 |
| test_hidden (cascada RRSI 24f157a, 32,5 % escalado) | 0,7731 | 0,9650 | 0,8872 | 0,9275 | 0,7340 | 0,5091 | 16,96 | 0,9248 | 0,0309 | 0,0000 | 0,7077 |

Consistencia de permutación en test_hidden: dominio 0,995; formato 0,980.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parámetros), más overhead de activaciones y contexto.
- VRAM estimada en Q8_0: en torno a 8-9 GB; en Q4_K_M: en torno a 5-6 GB; en IQ2_XXS: en torno a 3 GB.
- GPU recomendadas: A100 o H100 para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 o Q8_0 en un solo dispositivo; RTX 3090 o 4080 para cuantizaciones Q4-Q6.
- Cabe en GPU de consumo: sí, en RTX 4090 a BF16 y en GPUs de 8-12 GB con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: runtime glide de Fastino (/v1/systemone), transformers, llama.cpp y Ollama mediante los GGUF publicados; no se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-9B-entry-classifier | 7,94 B | No disponible | Clasificación multi-tarea de datasets | fastino-community | Hugging Face, GGUF |
| GLiDE-0.4B-entry-classifier | No disponible (≈0,4 B por nombre) | No disponible | Clasificación de entrada, nivel 1 de cascada | No disponible | Hugging Face |
| fastino/GLiDE-9B (base) | 7,94 B | No disponible | Modelo base de decisión | fastino-community | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo especializado en clasificación: no debe usarse como generador de texto ni como asistente conversacional.
- Riesgo de alucinación en las etiquetas: al ser un clasificador, puede asignar categorías incorrectas en dominios ambiguos o en textos fuera de la distribución de entrenamiento.
- El rendimiento en calidad de respuesta es moderado (MAE de 16,93 y correlación de 0,5302), lo que limita su uso como filtro fino de calidad sin revisión adicional.
- La detección de rechazos suave (soft_refusal) alcanza F1 de 0,80, pero la tasa de falsos positivos en prompts benignos adversariales es del 2 % y la de sobre-rechazo del 4,32 %.
- Idiomas soportados no documentados: el comportamiento multilingüe es incierto y no se garantiza fuera del inglés.
- Longitud de contexto no disponible: no se puede confirmar el tamaño máximo de entrada.
- Licencia fastino-community: es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial; no es una licencia open source estándar.
- El modelo se distribuye con 38 descargas y 0 likes en el momento de la consulta, lo que implica una validación comunitaria muy limitada.
- Dependencia del runtime glide de Fastino para el modo de servicio documentado; el uso con transformers requiere integrar manualmente el cabezal readout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier
- Cuantizaciones GGUF: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Licencia: https://huggingface.co/fastino/GLiDE-9B/blob/main/LICENSE
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors (evaluación): https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors
