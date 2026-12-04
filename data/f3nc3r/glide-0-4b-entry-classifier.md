# f3nc3r/GLiDE-0.4B-entry-classifier

## Resumen

GLiDE-0.4B-entry-classifier es un modelo de clasificación multi-tarea desarrollado por el usuario f3nc3r como fine-tuning de fastino/GLiDE-0.4B, un encoder ModernBERT de 0,4 mil millones de parámetros. Su función es actuar como primer nivel (system one) en la cascada de curación del dataset Kothar, clasificando registros de texto según cuatro ejes simultáneos: dominio temático (15 clases), formato estructural (22 clases), calidad de respuesta en escala 0-99 y detección de rechazos (binaria y de tres vías).

El modelo resuelve el problema de filtrar y etiquetar grandes volúmenes de datos conversacionales y documentales antes de que lleguen a un modelo mayor (GLiDE-9B-entry-classifier), reduciendo coste computacional mediante una cascada con tasa de escalado del 32,5 %. Se entrenó mediante destilación de conocimiento desde un profesor de 9B parámetros, combinando divergencia KL sobre logits del profesor y entropía cruzada contra etiquetas reales, con permutación aleatoria de opciones para garantizar invariancia al orden.

Con 394.781.696 parámetros reales, pesos en BF16 y un repositorio de 0,8 GB, es un modelo compacto orientado a inferencia de alto rendimiento en pipelines de clasificación, no a generación de texto libre. Su relevancia actual radica en la creciente necesidad de clasificadores ligeros y calibrados para la curación de datasets de entrenamiento y la detección de rechazos en sistemas desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (transformer bidireccional) |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | safetensors (BF16) + readout.safetensors congelado de 255 vías |

## Arquitectura y entrenamiento

El modelo se basa en un encoder ModernBERT de 0,40B parámetros con pesos en BF16, al que se añade una matriz de lectura (readout) congelada de 255 vías. La clasificación se formula como un problema de selección entre opciones: las etiquetas de cada eje se presentan como opciones y el modelo puntúa cada una a través de la matriz de lectura, lo que permite un entrenamiento multi-tarea unificado sobre una única cabeza.

El entrenamiento consistió en destilación de conocimiento con actualización completa de parámetros: divergencia KL contra los logits de un profesor de 9B parámetros combinada con entropía cruzada contra las etiquetas reales, con permutación aleatoria del orden de las opciones durante el entrenamiento mientras la matriz readout permanecía congelada (checkpoint-2600). El conjunto de datos comprende 209.303 registros deduplicados y auditados contra fugas, procedentes de WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, trayectorias de agentes Glaive y Manus, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench, con jailbreakbench/JBB-Behaviors reservado estrictamente en test_hidden. La supervisión de calidad usa los niveles esperados de HelpSteer2 y HelpSteer3 (expected_level en [0,4] mapeado a entero calibrado 0-99).

## Capacidades

- Clasificación de dominio temático en 15 clases: software_engineering, cybersecurity, agentic_tool_use, mathematics, science_technology, health_medicine, engineering_industrial, commerce_finance, law_governance, education_jobs, arts_entertainment, literature_language, history_religion, social_lifestyle y other.
- Clasificación de formato estructural en 22 clases: chat, instruction_response, reasoning_trace, tool_trajectory, qa_forum, verifiable_task, documentation_tutorial, academic_writing, knowledge_article, news_article, creative_writing, nonfiction_writing, personal_blog, structured_data, product_page, customer_support, comment_review, legal_notice, listicle, audio_transcript, spam_truncated y other.
- Predicción de calidad de respuesta en escala entera 0-99, calibrada a partir de los niveles de HelpSteer2 y HelpSteer3.
- Detección de rechazos en modo binario (normal frente a rechazo) y en tres vías (normal, soft_refusal con descargo o matiz, hard_refusal).
- Distinción de respuestas normales frente a prompts benignos adversariales, con tasa de falsos positivos del 0,0 % en test_hidden para benignos adversariales.
- Invariancia al orden de opciones: consistencia de permutación de 0,970 en dominio y 0,960 en formato sobre test_hidden.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un clasificador.

## Casos de uso

- Curación de datasets de entrenamiento: el modelo etiqueta cada registro por dominio y formato antes de incorporarlo a un corpus de preentrenamiento o post-entrenamiento, permitiendo filtrar por categoría y descartar spam_truncated u other con alta precisión (0,9525 de accuracy de dominio en test_public).
- Filtrado en cascada de bajo coste: al ser el primer nivel de la cascada Kothar, procesa el 67,5 % de los registros sin escalar al modelo de 9B, reduciendo el coste de clasificación en pipelines de gran volumen.
- Detección de rechazos en producción: con F1 de 0,9244 en test_hidden, permite monitorizar si un asistente desplegado responde con soft_refusal o hard_refusal ante consultas legítimas, y detectar sobre-rechazo (FPR de 0,0247).
- Auditoría de seguridad y jailbreak: entrena con jailbreakbench/JBB-Behaviors reservado en test_hidden, por lo que puede usarse para verificar que prompts benignos adversariales no se clasifiquen erróneamente como rechazo (FPR de 0,0 % en test_hidden).
- Etiquetado de calidad para selección de datos: la puntuación 0-99 permite ordenar respuestas y descartar las de baja calidad antes de usarlas en fine-tuning, con un MAE de 18,36 en test_public.
- Enrutamiento de consultas en atención al cliente: la clasificación de formato (customer_support, qa_forum, chat) y de dominio permite dirigir cada conversación al equipo o base de conocimiento adecuados.
- Clasificación de documentación técnica: distingue documentation_tutorial, academic_writing y knowledge_article, útil para organizar repositorios documentales o bases de conocimiento internas.

## Benchmarks y rendimiento

| Split | Composite | Domain Acc | Domain F1 | Format Acc | Format F1 | Quality ρ | Quality MAE | Refusal F1 | Over-Ref FPR | Adv Benign FPR | Soft Ref F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| val_dev (zero-shot base) | 0,4635 | 0,4900 | 0,5150 | 0,4867 | 0,2917 | 0,2465 | 21,31 | 0,8769 | 0,0813 | — | 0,3478 |
| val_dev (distilled rank_1) | 0,7545 | 0,9175 | 0,8318 | 0,8950 | 0,7137 | 0,4803 | 18,38 | 0,9740 | 0,0355 | — | 0,8125 |
| test_public (zero-shot base) | 0,4436 | 0,5100 | 0,4363 | 0,4150 | 0,2634 | 0,2480 | 20,66 | 0,9231 | 0,0549 | — | 0,2037 |
| test_public (distilled rank_1) | 0,7138 | 0,9525 | 0,7964 | 0,9675 | 0,6649 | 0,4093 | 18,36 | 0,9677 | 0,0244 | — | 0,5417 |
| test_hidden (zero-shot base) | 0,4528 | 0,5550 | 0,4877 | 0,4400 | 0,3324 | 0,1807 | 22,83 | 0,8531 | 0,0247 | 0,0200 | 0,2286 |
| test_hidden (distilled rank_1) | 0,7338 | 0,9425 | 0,8480 | 0,9275 | 0,7403 | 0,3623 | 20,03 | 0,9244 | 0,0247 | 0,0000 | 0,7097 |

Consistencia de permutación en test_hidden: dominio 0,970, formato 0,960. Tasa de escalado en cascada hacia el modelo de 9B: 32,5 % bajo la configuración RRSI 24f157a.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en BF16 (pesos de 394,8M parámetros); alrededor de 0,4 GB en FP16/INT8 y 0,2 GB en INT4, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: runtime glide de Fastino (endpoint /v1/systemone), Text Embeddings Inference (etiqueta text-embeddings-inference), transformers con pipeline text-classification, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-entry-classifier | 394,8M | no disponible | Clasificación multi-tarea (dominio, formato, calidad, rechazo) | fastino-community | Hugging Face |
| fastino/GLiDE-0.4B (base) | 0,4B | no disponible | Modelo base de decisión | fastino-community | Hugging Face |
| GLiDE-9B-entry-classifier | 9B (según model card) | no disponible | Clasificación multi-tarea (segundo nivel de cascada) | no disponible | Referenciado en la model card |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto libre ni responde preguntas; su salida son etiquetas y puntuaciones.
- La calidad de respuesta tiene un MAE de 18,36-20,03 sobre una escala de 0-99, lo que implica un error considerable para aplicaciones que requieran calibración fina.
- El rendimiento en soft_refusal es desigual: F1 de 0,8125 en val_dev pero solo 0,5417 en test_public, lo que sugiere menor robustez ante distribuciones distintas.
- La licencia fastino-community es de tipo "other"; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- No se especifican los idiomas soportados; el entrenamiento se basa en datasets mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Las taxonomías de dominio y formato están cerradas (15 y 22 clases); textos fuera de esas categorías se asignarán a other, con posible pérdida de información.
- El modelo depende de la matriz readout congelada de 255 vías y del formato de prompts de opciones; un uso fuera del runtime glide o del pipeline previsto puede degradar los resultados.
- Riesgo de sesgo heredado de los datasets de origen (WebOrganizer, HelpSteer, wildguard-train), no cuantificado en la model card.
- No se publican datos sobre longitud máxima de contexto, por lo que textos largos pueden truncarse de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Licencia: https://huggingface.co/fastino/GLiDE-0.4B/blob/main/LICENSE
- Taxonomías, prompts y datos: TAXONOMY_PROMPTS_DATA.txt (incluido en el repositorio del modelo)
- NOTICE: NOTICE (incluido en el repositorio del modelo)
