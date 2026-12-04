# doiceladev/ateneo-bge-m3-ecuador-v3

## Resumen

Ateneo-BGE-M3-Ecuador v3 es un modelo de embeddings de frases en español especializado en dominio clínico, desarrollado por doiceladev. Se trata de un ajuste fino (fine-tuning) del modelo multilingüe BAAI/bge-m3 mediante aprendizaje contrastivo con la función de pérdida MultipleNegativesRankingLoss (temperatura τ=0,02), entrenado sobre 44 Guías de Práctica Clínica (GPC) oficiales del Ministerio de Salud Pública del Ecuador, que suman 6.895 fragmentos deduplicados.

El modelo resuelve el problema de la recuperación semántica de información en corpus clínicos ecuatorianos, un dominio y una variante lingüística escasamente cubiertos por los modelos de embeddings genéricos. Su relevancia radica en que supera de forma clara a BM25 y al modelo base BAAI/bge-m3 en tareas de recuperación de fragmentos clínicos, con una mejora en MRR@5 de más de 14 puntos porcentuales respecto al base y una significación estadística validada mediante la prueba de Wilcoxon Signed-Rank (p ≈ 1,0e-10).

Con 567.754.752 parámetros (aproximadamente 568 M), una arquitectura derivada de XLM-RoBERTa y una licencia Apache 2.0, el modelo está pensado para pipelines de generación aumentada por recuperación (RAG) en el ámbito sanitario ecuatoriano y, por extensión, en español clínico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en XLM-RoBERTa (derivado de BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | es (español) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder multilingüe basado en XLM-RoBERTa, y se ajusta mediante aprendizaje contrastivo supervisado con MultipleNegativesRankingLoss y temperatura τ=0,02. El corpus de entrenamiento son 44 Guías de Práctica Clínica oficiales del Ministerio de Salud Pública del Ecuador, con 6.895 fragmentos deduplicados que cubren áreas como Diabetes Mellitus Tipo 2, Diabetes en el Embarazo e Infección de Vías Urinarias en el Embarazo. La tarea es de embeddings de frases para recuperación densa (dense retrieval), no de generación.

La innovación principal no reside en la arquitectura sino en la especialización de dominio: el ajuste sobre un corpus clínico ecuatoriano concreto desplaza el espacio de embeddings hacia la terminología y las formulaciones de las GPC locales. La evaluación se realizó sobre un test ciego de 303 consultas clínicas contra los 6.895 fragmentos, y se comparó también un ensamble híbrido con Reciprocal Rank Fusion (RRF) v3, que combina la recuperación densa con BM25.

## Capacidades

- Generación de embeddings de frases para recuperación semántica densa (dense retrieval) en español clínico.
- Búsqueda semántica y ranking de fragmentos clínicos (Hit@k, MRR, NDCG).
- Soporte de pipelines RAG (retrieval-augmented generation) sobre corpus de guías clínicas.
- Capacidad de combinarse con BM25 en esquemas híbridos mediante Reciprocal Rank Fusion (RRF).
- Especialización en terminología del Ministerio de Salud Pública del Ecuador (diabetes, embarazo, infección urinaria, entre otras).
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- Capacidades multilingües limitadas al español según la model card (el base bge-m3 es multilingüe, pero el ajuste se documenta solo para es).

## Casos de uso

- RAG clínico sobre GPC ecuatorianas: indexar los 6.895 fragmentos de las guías y recuperar los pasajes más relevantes ante una consulta de un profesional sanitario; el modelo está entrenado exactamente sobre ese corpus y supera al base en Hit@5 (90,1 % frente a 80,86 %).
- Asistente de consulta de protocolos: dado un caso clínico (por ejemplo, manejo de diabetes en el embarazo), recuperar los apartados de la guía correspondiente para que un LLM genere una respuesta fundamentada.
- Búsqueda híbrida en sistemas documentales sanitarios: combinar los embeddings con BM25 mediante RRF; la model card reporta un ensamble con Hit@5 del 90,43 %, útil cuando se quiere robustez ante consultas con términos exactos (códigos, fármacos).
- Motor de recuperación para chatbots de atención al paciente: localizar recomendaciones oficiales del MSP ante preguntas frecuentes, reduciendo el riesgo de respuestas no fundamentadas al anclar la generación en documentos oficiales.
- Evaluación y auditoría de sistemas RAG clínicos: usar el test ciego de 303 consultas como referencia para medir Hit@k, MRR@5 y NDCG@5 de otros retrievers en el mismo dominio.
- Deduplicación y agrupación semántica de documentos clínicos: calcular similitudes entre fragmentos de guías para detectar contenido redundante o consolidar corpus antes de indexar.

## Benchmarks y rendimiento

Resultados en test ciego v3 (N = 303 consultas clínicas sobre 6.895 fragmentos), según la model card:

| Modelo / arquitectura | Hit@1 (%) | Hit@3 (%) | Hit@5 (%) | MRR@5 (%) | NDCG@5 (%) |
|---|---:|---:|---:|---:|---:|
| BM25 puro | 51,16 | 68,32 | 74,26 | 60,61 | 64,05 |
| BAAI/bge-m3 (base) | 53,47 | 73,60 | 80,86 | 64,09 | 68,29 |
| Ateneo-BGE-M3 v2 | 17,16 | 29,37 | 36,63 | 24,24 | 27,32 |
| Ateneo-BGE-M3 v3 (FT) | 70,96 | 85,15 | 90,10 | 78,11 | 81,11 |
| Ensamble híbrido RRF v3 | 67,66 | 85,48 | 90,43 | 76,85 | 80,27 |

Prueba de Wilcoxon Signed-Rank (MRR@5, v3 frente a BAAI/bge-m3 base): W = 922,0, p = 1,00934e-10.

## Requisitos de hardware

- VRAM estimada para inferencia: con 568 M parámetros, en fp32 ocupa aproximadamente 2,3 GB de pesos; en fp16 unos 1,1 GB; en int8 unos 0,6 GB. El tamaño del repositorio es de 2,3 GB, coherente con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en fp16; una RTX 4090, A100 o H100 permite procesar lotes grandes con alta concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores; también en GPUs con 4 GB en cuantización int8.
- Opciones de despliegue: sentence-transformers (librería nativa), integración con FAISS, Qdrant, Milvus o pgvector para el índice vectorial; también es compatible con Text Embeddings Inference (TEI) de Hugging Face para servir embeddings en producción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Hit@5 (%) | MRR@5 (%) |
|---|---|---:|---|---|---:|---:|
| Ateneo-BGE-M3-Ecuador v3 | 568 M | no disponible | Clínico Ecuador | apache-2.0 | 90,10 | 78,11 |
| BAAI/bge-m3 (base) | 568 M | no disponible en esta ficha | Multilingüe general | MIT (según su model card) | 80,86 | 64,09 |
| BM25 puro | no aplica | no aplica | Léxico | no aplica | 74,26 | 60,61 |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros embeddings clínicos en español para contrastar.

## Limitaciones y advertencias

- El modelo está especializado en un corpus muy concreto (44 GPC del MSP de Ecuador); su rendimiento puede degradarse fuera de ese dominio o con terminología clínica de otros países.
- La model card solo documenta el idioma español; no se garantiza un comportamiento óptimo en otras lenguas pese a que el base bge-m3 sea multilingüe.
- No es un modelo generativo: no responde preguntas por sí mismo, solo produce embeddings; requiere un LLM y un índice vectorial para construir un sistema RAG.
- Riesgo de alucinación del sistema completo: aunque la recuperación sea precisa, la generación posterior depende del LLM que consuma los fragmentos; conviene citar las fuentes recuperadas.
- Sesgos potenciales heredados del corpus de guías oficiales y del modelo base; no se han publicado análisis de sesgo en la información disponible.
- La versión v2 muestra un rendimiento muy inferior (MRR@5 del 24,24 %), lo que indica que ajustes previos sobre el mismo corpus pueden degradar el modelo; conviene validar cada versión antes de desplegarla.
- Licencia Apache 2.0 permite uso comercial, pero el contenido de las guías clínicas puede estar sujeto a condiciones de uso propias del MSP de Ecuador; verificar antes de redistribuir el corpus.
- Longitud máxima de contexto y comportamiento con secuencias largas no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doiceladev/ateneo-bge-m3-ecuador-v3
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference (TEI): https://github.com/huggingface/text-embeddings-inference
