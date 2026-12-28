# nadineahmed89/medsearch-bge-small

## Resumen

MedSearch retriever es un modelo de recuperación densa de pasajes médicos obtenido mediante ajuste fino de `BAAI/bge-small-en-v1.5`, un encoder tipo BERT-small de la familia BGE. Lo publica la usuaria `nadineahmed89` en Hugging Face bajo la librería `sentence-transformers`, con pesos en `safetensors` y un repositorio de aproximadamente 0,2 GB. Su propósito es servir como retriever en pipelines de búsqueda semántica de literatura biomédica y pasajes médicos.

El ajuste fino se realizó sobre el conjunto de datos `tomaarsen/miriad-4.4M-split`, derivado de MIRIAD, cuyos documentos fuente proceden de S2ORC (Semantic Scholar) bajo licencia ODC-By 1.0. La model card reporta una mejora sustancial frente al modelo base en todas las métricas de recuperación evaluadas (Recall@1, Recall@5, Recall@10, MRR@10 y NDCG@10), aunque un sistema léxico BM25 sigue obteniendo mejores puntuaciones individuales en este benchmark, y la combinación híbrida de BM25 con el modelo ajustado supera a ambos por separado en varias métricas.

El modelo es relevante para desarrolladores e investigadores que necesitan un componente de búsqueda semántica ligero (encoder pequeño) en inglés para dominios médicos, desplegable en infraestructura modesta. Su principal caveat es que la model card declara explícitamente uso exclusivo para investigación («Research use only») y no proporciona información sobre licencia, idiomas o pipeline canónico en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder tipo transformer pequeño heredado de BGE-small; detalles no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en metadatos; la model card indica «Research use only» |
| Formato de pesos | safetensors (librería `sentence-transformers`, carpeta `model/` del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-small-en-v1.5`, un encoder pequeño de la familia BGE destinado a generación de embeddings para recuperación y búsqueda semántica. Sobre ese checkpoint se aplica un ajuste fino supervisado para recuperación de pasajes médicos. La model card no detalla la arquitectura interna, el número de capas, la dimensión del embedding, el tamaño de vocabulario ni el número de tokens de entrenamiento.

Los datos de entrenamiento proceden de `tomaarsen/miriad-4.4M-split`, una partición del conjunto MIRIAD, cuyos documentos fuente provienen de S2ORC (Semantic Scholar Open Research Corpus) y se distribuyen bajo ODC-By 1.0. No se documentan método de optimización, hiperparámetros, número de épocas, uso de minería de negativos duros, RLHF ni DPO; tampoco se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para recuperación densa de pasajes (passage retrieval).
- Búsqueda semántica en corpus médicos y de literatura científica, según el dominio declarado en la model card.
- Integración con la librería `sentence-transformers`, lo que permite codificar consultas y documentos como vectores y construir índices de vecinos más cercanos.
- Combinación con BM25 en un esquema híbrido, tal como evalúa la propia model card (fila «Hybrid (fine-tuned + BM25)»).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión ni audio: es un modelo de embeddings, no un modelo generativo.
- No se documentan capacidades multilingües ni un modo de pensamiento (thinking).

## Casos de uso

- Búsqueda semántica sobre bases de documentación clínica interna: el modelo codifica preguntas de profesionales y fragmentos de guías o protocolos en vectores para recuperar los pasajes más relevantes mediante similitud coseno, con la ventaja de operar como encoder pequeño desplegable en hardware modesto.
- Construcción de un sistema híbrido BM25 + embeddings: la model card reporta que la combinación de BM25 con el modelo ajustado alcanza Recall@10 de 0,9605 y MRR@10 de 0,8628, por lo que un pipeline de recuperación en dos fases (léxica y densa) es un caso de uso directamente respaldado por los datos publicados.
- Re-ranking de resultados en un buscador de literatura biomédica: tras una primera pasada léxica sobre un corpus tipo S2ORC, el encoder reordena los candidatos por similitud semántica con la consulta.
- Asistente de revisión sistemática en investigación: localizar pasajes de estudios primarios relevantes para una pregunta clínica concreta, usando el modelo como retriever y un generador posterior para sintetizar respuestas con citas.
- Enrutamiento de consultas a secciones de documentación médica: clasificar o recuperar la sección (resumen, métodos, resultados) más afín a una consulta mediante embeddings precalculados.
- Experimentación académica en recuperación de información: reproducir la comparativa BM25 frente a base model y modelo ajustado publicada en la model card para estudiar el efecto del ajuste fino en dominio médico.

## Benchmarks y rendimiento

Resultados reportados en la model card (métricas de recuperación):

| Modelo | Recall@1 | Recall@5 | Recall@10 | MRR@10 | NDCG@10 |
|---|---|---|---|---|---|
| BM25 | 0,8340 | 0,9300 | 0,9540 | 0,8757 | 0,8947 |
| Modelo base | 0,6655 | 0,8445 | 0,8785 | 0,7419 | 0,7753 |
| Fine-tuned (este modelo) | 0,7290 | 0,8925 | 0,9330 | 0,7998 | 0,8323 |
| Híbrido (fine-tuned + BM25) | 0,8030 | 0,9365 | 0,9605 | 0,8628 | 0,8869 |

Observaciones: el ajuste fino mejora al modelo base en todas las métricas (por ejemplo, MRR@10 pasa de 0,7419 a 0,7998 y NDCG@10 de 0,7753 a 0,8323), pero BM25 supera al modelo ajustado en Recall@1, Recall@10, MRR@10 y NDCG@10, y solo pierde en Recall@5 (0,9300 frente a 0,8925). El híbrido supera a BM25 en Recall@5, Recall@10 y MRR@10. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa aproximadamente 0,2 GB en safetensors.
- GPU recomendadas: no disponibles; por el tamaño del repositorio, el modelo es de la clase «small» de BGE y su inferencia de embeddings se puede ejecutar en GPU de gama media o directamente en CPU.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090 y superiores), aunque no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: `sentence-transformers` es la librería declarada; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en el benchmark de la model card | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSearch retriever (este modelo) | Encoder de embeddings ajustado sobre bge-small-en-v1.5 | no disponible | MRR@10 0,7998; NDCG@10 0,8323 | no disponible; «Research use only» | Repositorio HF `nadineahmed89/medsearch-bge-small` |
| BAAI/bge-small-en-v1.5 (modelo base) | Encoder pequeño de recuperación generalista | no disponible | MRR@10 0,7419; NDCG@10 0,7753 | no disponible en esta ficha | Repositorio HF `BAAI/bge-small-en-v1.5` |
| BM25 (línea base léxica) | Recuperación por frecuencia de términos, no neuronal | no aplica | MRR@10 0,8757; NDCG@10 0,8947 | no disponible en esta ficha | Implementaciones estándar (Lucene, rank_bm25) |

No se dispone de información sobre otros retrievers médicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card declara «Research use only»: el uso en producción comercial es dudoso y no hay licencia explícita en los metadatos de Hugging Face.
- BM25 obtiene mejores resultados que el modelo ajustado en Recall@1, Recall@10, MRR@10 y NDCG@10 en el benchmark publicado; el modelo por sí solo no es el mejor componente de recuperación en ese conjunto.
- No se especifican los idiomas soportados. El modelo base es de nombre `bge-small-en-v1.5`, lo que sugiere dominio del inglés, aunque la model card no lo confirma.
- No se publican datos sobre sesgos, tasas de alucinación (no aplica directamente a un encoder, pero sí a los pipelines generativos que lo usen aguas abajo), longitud máxima de secuencia ni comportamiento fuera del dominio médico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-28: no hay evidencia de uso comunitario ni validación independiente.
- No se detallan los datos exactos de entrenamiento (tamaño de la partición usada, composición, proceso de anotación de positivos), lo que dificulta evaluar la transferibilidad a otros corpus médicos.
- La evaluación se limita a un único conjunto derivado de MIRIAD/S2ORC; no hay validación cruzada en otros dominios clínicos.

## Enlaces

- Hugging Face: https://huggingface.co/nadineahmed89/medsearch-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Conjunto de datos: https://huggingface.co/datasets/tomaarsen/miriad-4.4M-split
- Librería `sentence-transformers`: https://sbert.net
