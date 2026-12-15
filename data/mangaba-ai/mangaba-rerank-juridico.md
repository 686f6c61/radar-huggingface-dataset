# mangaba-ai/Mangaba-Rerank-Juridico

## Resumen

Mangaba-Rerank-Juridico es un modelo de reranking (cross-encoder) desarrollado por Mangaba AI, afinado a partir de BAAI/bge-reranker-v2-m3, para ordenar fragmentos de legislación brasileña por relevancia respecto a una consulta. Se utiliza como segunda etapa en un pipeline de recuperación híbrida (BM25 + búsqueda densa) dentro de los especialistas jurídicos de Mangaba, después de la fase de recuperación inicial.

El modelo se basa en la arquitectura XLM-RoBERTa con 567.755.777 parámetros y una longitud máxima de entrada de 512 tokens. Está especializado en portugués (pt-BR) y en el dominio de la legislación brasileña, cubriendo áreas como tributario, telecomunicaciones, salud suplementaria, derecho civil, laboral, financiero, licitaciones y agro.

Su relevancia radica en la mejora medible del recall en la recuperación de artículos legales: según la model card, eleva la precisión media de los 6 fragmentos finales del 93,5 % al 99,0 % y la de los 30 candidatos de búsqueda del 96,4 % al 99,6 % en un conjunto de 60 preguntas de prueba por área. Se distribuye con licencia Apache 2.0 y en formato safetensors, compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder para reranking) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Pipeline | text-ranking |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa, derivado mediante fine-tuning de BAAI/bge-reranker-v2-m3. Recibe pares (consulta, fragmento) y produce una puntuación de relevancia, lo que permite reordenar candidatos devueltos por una búsqueda híbrida previa (BM25 + densa). La longitud máxima de entrada configurada en el ejemplo de uso es de 512 tokens.

El entrenamiento se realizó con 10.854 preguntas realistas procedentes de 8 áreas del derecho brasileño. Cada pregunta se acompaña del fragmento de ley correcto y de 3 fragmentos similares obtenidos de la propia búsqueda, empleados como negativos difíciles. Las preguntas de test se excluyeron del conjunto de entrenamiento. Se entrenó durante 1 época en una GPU L40S de Mangaba AI en Brasil, con una duración de 19 minutos. No se especifica en la información disponible si se emplearon técnicas adicionales como DPO o RLHF.

## Capacidades

- Reranking de fragmentos de texto legal en portugués: puntúa pares (pregunta, fragmento) para ordenar candidatos por relevancia.
- Integración en pipelines RAG de dos etapas: recuperación híbrida (BM25 + densa) seguida de reranking.
- Especialización en 8 áreas del derecho brasileño: tributario, telecomunicaciones, salud suplementaria, jurídico (CF, CC, CPC, CDC), laboral, financiero, licitaciones y agro.
- Manejo de negativos difíciles: entrenado con fragmentos similares al correcto para discriminar entre candidatos próximos.
- Compatible con sentence-transformers (CrossEncoder) y con text-embeddings-inference.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- Búsqueda jurídica en producción: el modelo reordena los 30 candidatos devueltos por una búsqueda híbrida (BM25 + densa) y selecciona los 6 fragmentos finales más relevantes, alcanzando un 99,0 % de acierto medio según la model card. Es adecuado porque su entrenamiento con negativos difíciles le permite discriminar entre artículos de ley muy similares.
- Asistentes legales con RAG: se integra como etapa de reranking en pipelines de recuperación aumentada para que el generador reciba fragmentos de legislación precisos, reduciendo respuestas basadas en artículos irrelevantes.
- Sistemas de consulta sobre legislación brasileña por área: cubre 8 áreas (tributario, telecom, salud suplementaria, civil, laboral, financiero, licitaciones, agro), lo que permite desplegarlo en portales de consulta especializados por dominio.
- Recuperación de artículos concretos en bases normativas extensas: con 512 tokens de entrada por par, puede puntuar fragmentos de ley individuales y ordenarlos por relevancia para una pregunta concreta.
- Evaluación y mejora de pipelines de búsqueda existentes: la model card reporta el impacto incremental del reranker (solo el reranker lleva la media de los 6 finales al 96,0 %; solo el embedding afinado, al 95,2 %; ambos juntos, al 99,0 %), lo que permite medir su aportación en un sistema ya desplegado.
- Clasificación y priorización de normativa en flujos de compliance: ordena fragmentos normativos por relevancia ante consultas de cumplimiento en áreas reguladas como telecomunicaciones, salud suplementaria o licitaciones.

## Benchmarks y rendimiento

La model card reporta resultados de recuperación sobre 60 preguntas de test por área, fuera del conjunto de entrenamiento. La métrica mide si el artículo correcto aparece entre los 6 fragmentos finales (tras el reranking) y entre los 30 candidatos de la búsqueda híbrida (BM25 + denso).

| Area | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97 % | 100 % | 98 % | 100 % |
| Telecom | 93 % | 97 % | 98 % | 98 % |
| Salud suplementaria | 93 % | 100 % | 98 % | 100 % |
| Juridico (CF, CC, CPC, CDC) | 87 % | 98 % | 88 % | 100 % |
| Laboral | 97 % | 100 % | 98 % | 100 % |
| Financiero | 93 % | 98 % | 97 % | 100 % |
| Licitaciones | 97 % | 100 % | 98 % | 100 % |
| Agro | 92 % | 98 % | 95 % | 98 % |
| **Media** | 93,5 % | **99,0 %** | 96,4 % | **99,6 %** |

Ablación reportada: solo el embedding afinado lleva la media de los 6 finales al 95,2 %; solo el reranker, al 96,0 %; ambos combinados, al 99,0 %.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 567,7 millones de parámetros, en precisión completa (fp32) los pesos ocupan aproximadamente 2,3 GB; en fp16/bf16, unos 1,1 GB; en int8, unos 0,57 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una NVIDIA L40S, lo que indica que el modelo cabe holgadamente en GPUs de gama profesional.
- GPU de consumo: no disponible como dato oficial; por tamaño de pesos, es previsible que quepa en GPUs de consumo con 8 GB o más de VRAM, aunque no se confirma en la información.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles. El ejemplo de uso procesa pares (pregunta, fragmento) con `max_length=512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Rerank-Juridico | 567,7 M | 512 tokens | Legislacion brasilena (pt-BR) | Apache 2.0 | Hugging Face (mangaba-ai) |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion | no disponible en la informacion | Multilingue general | Apache 2.0 | Hugging Face (BAAI) |
| Otros rerankers legales en portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base BAAI/bge-reranker-v2-m3 es el punto de partida del fine-tuning; la model card no reporta métricas comparativas frente a él de forma aislada, sino frente a la búsqueda híbrida previa al reranking. No se dispone de datos de otros modelos comparables de reranking jurídico en portugués.

## Limitaciones y advertencias

- Dominio restringido: especializado en legislación brasileña y en portugués; su rendimiento fuera de ese dominio o idioma no está documentado.
- Longitud de entrada limitada a 512 tokens por par: los fragmentos más largos deben dividirse antes de puntuarse.
- Riesgo de alucinación: no aplica directamente al ser un modelo de ranking sin generación, pero los sistemas que lo integren deben validar los fragmentos recuperados.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el entrenamiento con 10.854 preguntas de 8 áreas puede no representar de forma uniforme todas las ramas del derecho brasileño.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card declara que el ajuste, los pesos resultantes y la propia card son propiedad intelectual de Mangaba AI; conviene revisar los términos de atribución.
- Caveat para producción: los resultados reportados proceden de 60 preguntas de test por área generadas por el propio autor; no hay validación independiente ni benchmarks públicos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Sitio del autor: https://mangaba.ia.br
