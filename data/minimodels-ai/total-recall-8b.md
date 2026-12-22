# minimodels-ai/Total-Recall-8B

## Resumen

Total-Recall-8B es un modelo de embeddings densos de 8.000 millones de parámetros (7.952.683.008 pesos según los metadatos del Hub) desarrollado por minimodels-ai. Se trata de un encoder bidireccional de recuperación adaptado por ajuste fino de `nvidia/Nemotron-3-Embed-8B-BF16`, con arquitectura Ministral3 de 34 capas y dimensión de salida de 4096. Su función principal es la generación de embeddings de frases y pasajes para búsqueda semántica y RAG, tanto como `SentenceTransformer` estándar como encoder de una arquitectura de recuperación en dos etapas.

El modelo destaca por acompañar al encoder con una jerarquía de memoria de dos niveles: bitmaps SimHash de 512 bits (64 bytes por documento) en RAM caliente y vectores INT8 de 4 KB por documento en NVMe en frío, lo que permite indexar decenas de millones de pasajes en una sola máquina manteniendo el ranking denso exacto. Según la model card, conserva el 100,0 % del nDCG@10 exacto en FP32 en los tests BEIR bloqueados.

Es relevante ahora porque cubre 33 idiomas, soporta contexto de 4096 tokens y compite en tareas de recuperación legal, financiera, clínica, de código y SQL con modelos propietarios como voyage-4-large, con una media de nDCG@10 de 0,7989 en las 14 tareas públicas de RTEB(v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral3 bidireccional, transformer denso de 34 capas (`is_causal=False`), pooling por media sobre estados de 4096 dimensiones |
| Parametros totales | 7.952.683.008 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (`max_seq_length = 4096`) |
| Tipos de cuantizacion | BF16 (pesos publicados); el indice de recuperacion usa bitmaps SimHash de 512 bits y vectores INT8 |
| Idiomas soportados | 33: multilingue, en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (tamano del repo: 15,9 GB) |

## Arquitectura y entrenamiento

El encoder parte de Nemotron-3-Embed-8B-BF16 y congela las capas inferiores e intermedias (0 a 17) con los pesos exactos del modelo base, de modo que el emparejamiento léxico multilingüe, la sintaxis SQL y los números de tablas financieras no se degradan. Solo se adaptan las capas superiores de agregación semántica (18 a 33) mediante LoRA, con negativos duros minados con conciencia de positivos y un umbral de coseno de 0,95 para falsos negativos. La función de pérdida combina InfoNCE con un hinge de expansión de margen positivo sobre negativos duros, un coseno base puntual de 4096 dimensiones y un ancla MarginMSE.

La segunda innovación es la arquitectura Total Recall de indexación en dos etapas. Los embeddings del corpus se centran (`E_centered = E - mu`) y se proyectan a bitmaps SimHash de 512 bits (`uint64x8`, 64 bytes por documento), lo que supone 256 veces menos espacio que los vectores FP32 de 16 KB por documento (2,25 GB para 35,2 millones de pasajes frente a 563 GB). En consulta, la etapa 1 recorre toda la tabla de bitmaps con distancia de Hamming mediante `POPCNT` (unos 5 ms para 35,2 millones de pasajes) y selecciona los 512 mejores candidatos; la etapa 2 lee solo esos 512 vectores INT8 (4 KB por documento) desde NVMe con `mmap` para el re-ranking por coseno. La model card menciona además datos de entrenamiento y descontaminación, pero el texto disponible se corta antes de detallarlos.

## Capacidades

- Generación de embeddings densos L2-normalizados de 4096 dimensiones para similitud coseno directa.
- Recuperación semántica y búsqueda de pasajes en modo bi-encoder.
- Prefijos por defecto de consulta y documento (`"query: "` y `"passage: "`) configurados en `config_sentence_transformers.json` y aplicados automáticamente por `encode_query` y `encode_document`.
- Indexación escalable en dos etapas con bitmaps SimHash en RAM y vectores INT8 en NVMe.
- Cobertura multilingüe de 33 idiomas, incluidos español, árabe, hindi, chino, japonés, coreano y varias lenguas indias.
- Recuperación especializada en dominios legal, financiero, clínico, código y SQL, según las tareas RTEB evaluadas.
- Compatibilidad con `sentence-transformers`, `transformers` y `mteb`.
- No es un modelo generativo: no soporta tool calling, agentes ni modo de razonamiento, ya que su pipeline es `sentence-similarity` / `feature-extraction`.

## Casos de uso

- Búsqueda semántica en documentación legal: el modelo obtiene 0,5838 de nDCG@10 en AILAStatutes y 0,4988 en AILACasedocs, por lo que es adecuado para recuperar estatutos y jurisprudencia en sistemas de consulta jurídica con corpus multilingües.
- RAG sobre informes financieros: con 0,9527 en FinanceBenchRetrieval y 0,7996 en HC3FinanceRetrieval, puede alimentar pipelines de preguntas y respuestas sobre tablas y memorias anuales, aprovechando que las capas congeladas preservan la coincidencia de cifras.
- Recuperación de código en asistentes de programación: los resultados de 1,0000 en HumanEvalRetrieval, 0,9564 en MBPPRetrieval y 0,9595 en AppsRetrieval lo hacen apto para indexar repositorios y sugerir fragmentos relevantes.
- Búsqueda de consultas SQL: con 0,9950 en WikiSQLRetrieval, sirve para emparejar preguntas en lenguaje natural con consultas SQL existentes en catálogos internos.
- Atención clínica y recuperación de literatura médica: el 0,7690 en ChatDoctorRetrieval permite construir bases de conocimiento clínico para sistemas de apoyo a la decisión.
- Indexación a gran escala en una sola máquina: la etapa de bitmaps de 64 bytes por documento permite indexar 35,2 millones de pasajes en 2,25 GB de RAM con selección de candidatos en unos 5 ms, útil para motores de búsqueda internos sin clúster dedicado.
- Deduplicación y agrupación de documentos multilingües: los embeddings normalizados de 4096 dimensiones permiten calcular similitud coseno entre textos en distintos idiomas para clustering o detección de duplicados.

## Benchmarks y rendimiento

Evaluación pública RTEB(v1) con `mteb`, 14 tareas, `max_seq_length = 4096`, similitud coseno, métrica nDCG@10:

| Tarea | Total-Recall-8B | nvidia/Nemotron-3-Embed-8B-BF16 | voyage-4-large (evolved_prompts) |
|---|---:|---:|---:|
| AILACasedocs | 0,4988 | 0,4944 | 0,4794 |
| AILAStatutes | 0,5838 | 0,5830 | 0,5613 |
| LegalSummarization | 0,7662 | 0,7654 | 0,7966 |
| LegalQuAD | 0,7700 | 0,7700 | 0,7692 |
| ChatDoctorRetrieval | 0,7690 | 0,7689 | 0,7762 |
| FinanceBenchRetrieval | 0,9527 | 0,9526 | 0,9404 |
| HC3FinanceRetrieval | 0,7996 | 0,7992 | 0,7867 |
| FinQARetrieval | 0,8854 | 0,8873 | 0,8933 |
| DS1000Retrieval | 0,7633 | 0,7631 | 0,7152 |
| HumanEvalRetrieval | 1,0000 | 1,0000 | 1,0000 |
| MBPPRetrieval | 0,9564 | 0,9560 | 0,9633 |
| WikiSQLRetrieval | 0,9950 | 0,9951 | 0,9914 |
| AppsRetrieval | 0,9595 | 0,9595 | 0,9746 |
| FreshStackRetrieval | 0,4853 | 0,4846 | 0,5242 |
| Media 14 tareas | 0,7989 | 0,7985 | 0,7980 |

Según la model card, frente a Nemotron-3-Embed-8B-BF16 suma 7 victorias, 6 empates y 1 derrota; frente a voyage-4-large (evolved_prompts=True), 7 victorias, 1 empate y 6 derrotas. La ganancia sobre el modelo base es marginal (0,0004 en la media), mientras que la ventaja diferencial está en la arquitectura de indexación en dos etapas.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,95 mil millones de parámetros a 2 bytes), más memoria para activaciones y el lote; el repo ocupa 15,9 GB en disco.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en producción con lotes grandes; una RTX 4090 de 24 GB puede cargar los pesos en BF16 pero con margen ajustado para lotes.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 con lotes pequeños; en GPUs de 16 GB requeriría cuantización a 8 bits, no documentada en la model card.
- Despliegue: `sentence-transformers` y `transformers` con `attn_implementation="sdpa"` y `dtype=torch.bfloat16`; compatible con `mteb` y con endpoints del Hub (`endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para la inferencia del encoder. Para el índice de dos etapas, la model card indica unos 5 ms para la etapa 1 sobre 35,2 millones de pasajes, y un coste de almacenamiento de 2,25 GB en RAM más 4 KB por documento en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media RTEB 14 tareas (nDCG@10) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Total-Recall-8B | 7.952.683.008 | 4096 | 0,7989 | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3-Embed-8B-BF16 | no disponible en la informacion | no disponible | 0,7985 | no disponible en la informacion | Hugging Face |
| voyage-4-large (evolved_prompts) | no disponible | no disponible | 0,7980 | propietaria (API) | API de Voyage AI |

El modelo base y Total-Recall-8B comparten arquitectura y tamaño; la diferencia práctica es la adaptación de las capas 18 a 33 y la infraestructura de indexación asociada. Frente a voyage-4-large, el modelo abierto gana en tareas como AILACasedocs, AILAStatutes, FinanceBenchRetrieval, HC3FinanceRetrieval y DS1000Retrieval, y pierde en LegalSummarization, FinQARetrieval, MBPPRetrieval, AppsRetrieval y FreshStackRetrieval.

## Limitaciones y advertencias

- La mejora sobre el modelo base Nemotron-3-Embed-8B-BF16 es muy pequeña (0,0004 en la media de 14 tareas); el valor añadido está en la arquitectura de indexación, no en una ganancia sustancial de calidad de recuperación.
- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Contexto limitado a 4096 tokens; pasajes más largos requieren troceado previo.
- Riesgo de falsos negativos en el minado de negativos duros: la model card indica un umbral de coseno de 0,95, pero no detalla la tasa residual de errores.
- La licencia openmdw-1.1 está etiquetada como `other` en el Hub y enlazada a openmdw.ai; conviene revisar sus términos antes de uso comercial en producción.
- La model card no documenta sesgos conocidos, datos de entrenamiento completos ni resultados de benchmarks fuera de RTEB(v1).
- El modelo tiene 14 descargas y 0 likes en el Hub, por lo que la validación comunitaria es escasa.
- El uso de la arquitectura de dos etapas requiere implementar la proyección ortogonal `W_bin` y el centrado de embeddings; no se publica el procedimiento completo de generación de `W_bin` en el fragmento disponible.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/Total-Recall-8B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
