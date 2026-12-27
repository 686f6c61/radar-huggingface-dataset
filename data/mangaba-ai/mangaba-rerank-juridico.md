# mangaba-ai/Mangaba-Rerank-Juridico

## Resumen

Mangaba Rerank Jurídico es un modelo de reranking (cross-encoder) desarrollado por Mangaba AI, afinado a partir de `BAAI/bge-reranker-v2-m3` para ordenar fragmentos de legislación brasileña según su relevancia respecto a una consulta en portugués. Se integra en la búsqueda de los especialistas de Mangaba después de una fase de recuperación híbrida (BM25 + búsqueda densa), actuando como segunda etapa que refina los candidatos antes de entregarlos al usuario.

El modelo resuelve un problema concreto de los sistemas RAG jurídicos en portugués de Brasil: la recuperación inicial devuelve decenas de fragmentos léxicamente próximos pero jurídicamente irrelevantes, y el reranker reordena esos candidatos para que el artículo de ley correcto quede entre los primeros puestos. Sobre 60 preguntas de test por área (fuera de entrenamiento), el modelo eleva la tasa de acierto en el top-6 final del 93,5 % al 99,0 % de media en ocho áreas del derecho.

Con 567.755.777 parámetros de pesos completos y una ventana de 512 tokens configurada en el ejemplo de uso, es un modelo de tamaño base pensado para despliegue en producción en pipelines de retrieval, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder de ranking, base `BAAI/bge-reranker-v2-m3`) |
| Parámetros totales | 567.755.777 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`max_length=512` en el ejemplo de uso) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (`pt`); el autor etiqueta explícitamente `pt-br` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la familia XLM-RoBERTa, heredado de `BAAI/bge-reranker-v2-m3`. Recibe pares (consulta, fragmento) y produce una puntuación de relevancia, en lugar de generar representaciones independientes como un bi-encoder. Esta arquitectura permite capturar interacciones token a token entre la pregunta y el texto legal, lo que explica el salto de precisión respecto a la fase de recuperación.

El ajuste se realizó con 10.854 preguntas realistas procedentes de ocho áreas del derecho brasileño (tributario, telecomunicaciones, salud suplementaria, jurídico general —CF, CC, CPC, CDC—, laboral, financiero, licitaciones y agro). Cada pregunta se emparejó con el fragmento de ley correcto y con tres fragmentos similares devueltos por el propio sistema de búsqueda como negativos difíciles. Se entrenó durante 1 época en una GPU L40S, con una duración de 19 minutos. Las preguntas de test quedaron fuera del conjunto de entrenamiento. No se indica en la información disponible si se emplearon técnicas de RLHF o DPO (es un modelo de ranking, por lo que no resulta esperable).

## Capacidades

- Reranking de fragmentos de texto en portugués mediante puntuación de pares consulta-documento.
- Ordenación de candidatos legales brasileños por relevancia jurídica para una consulta.
- Integración en pipelines RAG de dos etapas: recuperación híbrida (BM25 + denso) seguida de reranking.
- Cobertura de ocho áreas del derecho brasileño: tributario, telecomunicaciones, salud suplementaria, jurídico general (CF, CC, CPC, CDC), laboral, financiero, licitaciones y agro.
- Salida de puntuaciones compatibles con `sentence_transformers.CrossEncoder.predict`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad: es exclusivamente un modelo de ranking.

## Casos de uso

- Búsqueda legal en RAG jurídico brasileño: el modelo se coloca como segunda etapa tras una recuperación híbrida BM25 + densa y reordena los 30 candidatos iniciales para que el artículo de ley correcto aparezca entre los primeros 6 resultados, con una tasa de acierto media del 99,0 %.
- Asistentes legales para despachos: al responder consultas de abogados sobre normativa federal (CF, CC, CPC, CDC), el reranker filtra los fragmentos irrelevantes antes de que el modelo generador construya la respuesta, reduciendo citas incorrectas.
- Cumplimiento normativo en el sector financiero: para consultas sobre regulación bancaria y de valores, el modelo ordena los fragmentos candidatos y permite que el sistema de cumplimiento cite el artículo exacto con base en los resultados de la evaluación (98 % en el top-6 final).
- Búsqueda en licitaciones públicas: un sistema de consulta sobre normativa de contratación administrativa puede beneficiarse del 100 % de acierto en el top-6 documentado por el autor para el área de licitaciones.
- Soporte en telecomunicaciones: operadoras que necesitan localizar requisitos regulatorios (Anatel y afines) pueden usar el reranker para priorizar los artículos aplicables (97 % en el top-6 final según el autor).
- Búsqueda en normativa de salud suplementaria: aseguradoras y operadoras de planes de salud pueden integrar el modelo en sus sistemas de consulta normativa, con un 100 % de acierto en el top-6 final reportado.
- Búsqueda en derecho laboral y agro: el modelo cubre estas áreas con un 100 % y un 98 % respectivamente en el top-6 final, lo que permite construir buscadores sectoriales sobre legislación laboral y agraria.
- Integración vía Text Embeddings Inference: el tag `text-embeddings-inference` y `endpoints_compatible` permiten desplegar el reranker como microservicio HTTP detrás de un orquestador RAG sin reescribir el pipeline.

## Benchmarks y rendimiento

El autor publica una evaluación con 60 preguntas de test por área, fuera del conjunto de entrenamiento. La métrica es el porcentaje de casos en los que el artículo correcto aparece entre los 6 fragmentos finales tras el reranking, y entre los 30 candidatos de la búsqueda híbrida (BM25 + denso).

| Área | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97 % | 100 % | 98 % | 100 % |
| Telecom | 93 % | 97 % | 98 % | 98 % |
| Salud suplementaria | 93 % | 100 % | 98 % | 100 % |
| Jurídico (CF, CC, CPC, CDC) | 87 % | 98 % | 88 % | 100 % |
| Laboral | 97 % | 100 % | 98 % | 100 % |
| Financiero | 93 % | 98 % | 97 % | 100 % |
| Licitaciones | 97 % | 100 % | 98 % | 100 % |
| Agro | 92 % | 98 % | 95 % | 98 % |
| Media | 93,5 % | 99,0 % | 96,4 % | 99,6 % |

El autor señala además que el efecto completo requiere los dos componentes: solo el embedding afinado lleva la media del top-6 final al 95,2 %, y solo el reranker al 96,0 %, mientras que la combinación alcanza el 99,0 %. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K; el modelo es un reranker y no un generador, por lo que ese tipo de benchmarks no resulta directamente aplicable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 567.755.777 parámetros y pesos en safetensors (repo de 2,3 GB), la inferencia en precisión completa requiere del orden de 2–3 GB de VRAM, aunque el autor no publica cifras medidas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S. Para inferencia, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente, aunque no se documentan mediciones específicas.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (2,3 GB en el repositorio), aunque no se aportan datos verificados de consumo en tarjetas concretas.
- Opciones de despliegue: `sentence-transformers` con `CrossEncoder`, y Text Embeddings Inference (TEI), según los tags `text-embeddings-inference` y `endpoints_compatible` de la ficha de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. El pipeline evaluado funciona con consultas al reranker sobre 30 candidatos, pero no se publican tiempos por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mangaba Rerank Jurídico | 567.755.777 | 512 tokens (configurado) | Apache 2.0 | Hugging Face (`mangaba-ai/Mangaba-Rerank-Juridico`) | Afinado para legislación brasileña en portugués; 99,0 % top-6 final según el autor |
| BAAI/bge-reranker-v2-m3 | No disponible en la información proporcionada | No disponible | Apache 2.0 | Hugging Face (`BAAI/bge-reranker-v2-m3`) | Modelo base; multilingüe; no especializado en legislación brasileña |
| Alternativas afinas en portugüés jurídico | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la información proporcionada |

La única comparación rigurosa disponible es frente al modelo base: Mangaba Rerank Jurídico ha sido afinado sobre `BAAI/bge-reranker-v2-m3`, pero la información proporcionada no incluye resultados del modelo base en el mismo conjunto de evaluación, por lo que no se puede cuantificar el salto atribuible al ajuste. Las métricas publicadas corresponden a la comparación antes y después de integrar el reranker en el pipeline de Mangaba, no a un head-to-head frente al modelo base original.

## Limitaciones y advertencias

- Sesgos: el ajuste se realizó con 10.854 preguntas de ocho áreas concretas del derecho brasileño; el rendimiento fuera de esas áreas (por ejemplo, derecho penal o ambiental) no está evaluado y puede degradarse.
- Alucinación: siendo un reranker, no genera texto; el riesgo de citas incorrectas lo asume el modelo generador que se coloque por detrás del pipeline. El reranker solo ordena candidatos ya recuperados.
- Cobertura de contexto: la longitud de contexto configurada en el ejemplo de uso es de 512 tokens; fragmentos legales más largos que ese límite serán truncados.
- Idioma: el modelo está afinado para portugués (etiquetado `pt-br`), aunque el modelo base XLM-RoBERTa es multilingüe; no se reporta rendimiento en otros idiomas.
- Dependencia del pipeline: los resultados publicados se obtienen con una fase de recuperación híbrida BM25 + densa con 30 candidatos; cambiar el sistema de recuperación puede alterar el rendimiento del reranker.
- Licencia: Apache 2.0 permite uso comercial, pero la ficha del autor declara que el ajuste, los pesos resultantes y la model card son propiedad intelectual de Mangaba AI, lo que introduce una posible ambigüedad sobre derechos sobre los pesos afinados.
- Sin datos de latencia ni de cuantización: la información disponible no documenta cuantizaciones oficiales ni mediciones de rendimiento fuera de la evaluación de precisión del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Colección «Modelos de tarea» de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Imagen de cabecera del espacio README: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-tar.png
