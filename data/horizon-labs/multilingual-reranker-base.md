# Horizon-Labs/multilingual-reranker-base

## Resumen

Horizon-Labs/multilingual-reranker-base es un modelo cross-encoder de reordenación (reranking) multilingüe de 308 millones de parámetros, desarrollado por Horizon-Labs y construido sobre jhu-clsp/mmBERT-base, la variante multilingüe de la familia ModernBERT. Está diseñado para recibir una consulta y un conjunto de pasajes candidatos —por ejemplo, los 20 o 100 primeros resultados de una búsqueda vectorial o léxica— y puntuar cada par (consulta, pasaje) con un logit único, de modo que el sistema pueda reordenar los candidatos y conservar solo los más relevantes antes de entregárselos a un modelo generativo.

Su relevancia actual radica en que resuelve el problema del reordenamiento multilingüe en pipelines de búsqueda y RAG con un coste computacional muy reducido: es un modelo destilado a partir de Qwen3-Reranker-4B, es decir, unas trece veces más pequeño que su profesor. Soporta más de 40 idiomas, permite consultas y pasajes en idiomas distintos (recuperación cross-lingual) y admite contextos de hasta 8.192 tokens, lo que permite reordenar documentos largos sin trocearlos.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y ONNX (incluida una versión cuantizada en int8 de 641 MB para CPU y navegador) lo convierten en una opción práctica para equipos que necesitan desplegar reordenamiento multilingüe en producción sin depender de grandes modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (mmBERT-base), clasificación de secuencias con un logit de salida |
| Parametros totales | 307.531.009 (308M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens; 512 tokens para pasajes cortos |
| Tipos de cuantizacion | int8 (`onnx/model_quantized.onnx`, 641 MB), q8 para transformers.js, fp32 en safetensors |
| Idiomas soportados | Multilingüe, más de 40: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, sk, ro, bg, hr, sr, sl, sv, da, no, fi, et, lv, lt, hu, el, tr, ar, he, fa, ur, hi, mr, bn, ta, te, zh, ja, ko, vi, th, id, ms, tl, sw, yo, ca |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: procesa conjuntamente la consulta y el pasaje como una única secuencia y emite un logit por par, donde un valor mayor indica mayor relevancia. Aplicando `sigmoid(logit)` se obtiene una puntuación de relevancia entre 0 y 1. Se apoya en jhu-clsp/mmBERT-base, la variante multilingüe de ModernBERT, una arquitectura transformer con mejoras de eficiencia (atención optimizada para contextos largos) respecto a los BERT clásicos. Al ser un cross-encoder, es computacionalmente más costoso que un bi-encoder por par evaluado, pero mucho más preciso, ya que la atención se calcula conjuntamente sobre consulta y documento.

El entrenamiento se basa en destilación de conocimiento de Qwen3-Reranker-4B a un modelo trece veces más pequeño, con datos procedentes de HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb, el conjunto de destilación Horizon-Labs/multilingual-rerank-distill, miracl/miracl y PaDaS-Lab/webfaq. Desde la versión 1.1 los datos incluyen el split de entrenamiento de MIRACL; desde la versión 1.2 el modelo se entrena también con documentos completos, lo que habilita el reordenamiento de páginas largas hasta 8.192 tokens. La model card indica además que el modelo se ha entrenado con texto web de licencia abierta, coherente con la licencia Apache-2.0.

## Capacidades

- Reordenamiento multilingüe de pasajes para búsqueda y RAG: puntúa pares (consulta, pasaje) con un logit por par.
- Recuperación cross-lingual: consulta y pasaje pueden estar en idiomas distintos.
- Reordenamiento de documentos largos: soporta hasta 8.192 tokens, entrenado con documentos completos desde la versión 1.2.
- Integración con sentence-transformers (`CrossEncoder`), con `transformers` (`AutoModelForSequenceClassification`) y con `transformers.js` en el navegador.
- Integración con frameworks RAG: LangChain (HuggingFaceCrossEncoder + CrossEncoderReranker), LlamaIndex (SentenceTransformerRerank) y Haystack 3 (SentenceTransformersSimilarityRanker).
- Inferencia en CPU mediante ONNX cuantizado en int8 (641 MB), con una desviación media de 0,001 en la escala de sigmoid respecto a fp32 sobre 1.240 pares de benchmark.
- Compatible con Text Embeddings Inference (según los metadatos de tags del Hub).
- La etiqueta de salida es un logit por par, no una generación de texto: no es un modelo generativo ni soporta tool calling ni agentes por sí mismo.

## Casos de uso

- Reordenamiento de la primera etapa de un sistema RAG: se toman los 20-100 resultados de una búsqueda vectorial (por ejemplo con un bi-encoder) y el cross-encoder los reordena para quedarse con los 3-10 pasajes más relevantes. La precisión del cross-encoder reduce la entrada de ruido al LLM y mejora la calidad de la respuesta.
- Búsqueda empresarial multilingüe: en un buscador interno con documentos en español, alemán, francés, portugués o inglés, el reordenador puntúa resultados recuperados por consultas en cualquiera de esos idiomas, incluidas consultas en un idioma sobre documentos en otro (cross-lingual).
- Atención al cliente con base de conocimiento: se recuperan artículos candidatos y el modelo reordena los fragmentos para entregar al chatbot solo los pasajes relevantes, aprovechando la ventana de hasta 8.192 tokens para artículos largos sin partir.
- Reordenamiento en navegador o en el borde (edge): la versión ONNX int8 de 641 MB y la variante para transformers.js permiten ejecutar el reordenamiento en el cliente, lo que reduce coste de servidor y ayuda a cumplir requisitos de privacidad en búsquedas sobre contenido local.
- Sistemas de búsqueda de bajo coste en CPU: dado el tamaño cuantizado y la disponibilidad de ONNX, se puede desplegar como servicio de reordenamiento en servidores sin GPU, relevante para cargas moderadas donde un reranker de 4B resulta prohibitivo.
- Filtrado de candidatos en pipelines de RAG existentes: con las integraciones de LangChain, LlamaIndex y Haystack 3 comprobadas en noviembre de 2026, se puede sustituir un reordenador monolingüe como ms-marco-MiniLM-L6-v2 en un retriever existente (`ContextualCompressionRetriever`, `node_postprocessors`, componentes de ranker) sin rediseñar el pipeline.
- Evaluación y anotación de relevancia: la puntuación `sigmoid(logit)` entre 0 y 1 se puede usar para priorizar pares (consulta, pasaje) en revisiones de calidad de conjuntos de datos o para filtrar resultados irrelevantes antes de una revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card: nDCG@10 al reordenar listas candidatas de benchmarks públicos de reranking (versiones MTEB). MIRACL: 60 consultas por idioma con 100 candidatos cada una. Wikipedia (WikipediaRerankingMultilingual): 60 consultas por idioma con 9 candidatos. "Otros" incluye ESCI (es, jp, us), RuBQ, T2Reranking, mMARCO-ja y AskUbuntu. La columna MIRACL es in-domain para este modelo y para bge-reranker-v2-m3, porque sus datos de entrenamiento incluyen el split de entrenamiento de MIRACL; el resto de conjuntos se usaron solo para evaluación.

| Modelo | Licencia | MIRACL (18 idiomas) | Wikipedia (16 idiomas) | Otros (6 conjuntos) | Media | Nota |
|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-reranker-base (308M) | Apache-2.0 | 0.795 | 0.968 | 0.796 | 0.853 | Multilingüe |
| Horizon-Labs/multilingual-reranker-small (141M) | Apache-2.0 | 0.775 | 0.967 | 0.787 | 0.843 | Multilingüe |
| cross-encoder/ms-marco-MiniLM-L6-v2 (22M) | Apache-2.0 | 0.322 | 0.842 | 0.648 | 0.604 | Inglés |
| BAAI/bge-reranker-base | No disponible (la tabla de la model card está truncada en la información proporcionada) | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card continúa la tabla con BAAI/bge-reranker-base, pero el contenido disponible se corta en esa fila, por lo que sus valores no se recogen. Tampoco se han proporcionado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación de pares.

## Requisitos de hardware

- Inferencia en fp32: unos 1,2 GB de pesos (308M parámetros a 4 bytes), más el pico de activaciones; cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM.
- Inferencia en int8: ONNX cuantizado de 641 MB; ejecutable en CPU, con GPU opcional. La desviación media respecto a fp32 es de 0,001 en escala de sigmoid sobre 1.240 pares.
- GPU recomendadas: no se especifican en la documentación disponible. Por tamaño del modelo, cualquier GPU consumer moderna (por ejemplo RTX 4090, RTX 3090 o inferiores con al menos 4 GB) es suficiente; para lotes grandes de reordenamiento se pueden usar A100 o H100. No hay datos oficiales de VRAM ni de throughput en la información proporcionada.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU mediante ONNX int8.
- Opciones de despliegue: sentence-transformers (`CrossEncoder`), `transformers`, `transformers.js` en navegador, ONNX Runtime, Text Embeddings Inference (según los tags del Hub) e integraciones con LangChain, LlamaIndex y Haystack 3.
- Latencia y throughput estimados: no disponibles; dependen del número de candidatos, la longitud de los pasajes, el hardware y si se usa fp32 o int8. Nótese que el coste escala de forma lineal con el número de pares (consulta, pasaje) evaluados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado medio (nDCG@10) | Licencia | Multilingüe |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-reranker-base | 308M | 8.192 tokens | 0.853 | Apache-2.0 | Sí (40+ idiomas) |
| Horizon-Labs/multilingual-reranker-small | 141M | No disponible en la información proporcionada | 0.843 | Apache-2.0 | Sí (40+ idiomas) |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22M | No disponible en la información proporcionada | 0.604 | Apache-2.0 | No (inglés) |
| Qwen3-Reranker-4B (profesor de la destilación) | 4B | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | No disponible |
| BAAI/bge-reranker-base | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparación muestra una diferencia de 0,249 puntos de nDCG@10 medio a favor del modelo de 308M frente al MiniLM inglés de 22M, a cambio de un tamaño catorce veces mayor. Frente a su propio hermano pequeño (141M), la ganancia es de 0,010 puntos, lo que sugiere evaluar la versión small si el coste por par es el factor limitante.

## Limitaciones y advertencias

- Sesgos: entrenado sobre texto web abierto (FineWeb y FineWeb-2), por lo que puede heredar sesgos de representación de esos corpus, incluidas diferencias de calidad entre idiomas con menos presencia web. La documentación no detalla análisis de sesgos.
- Alucinación: al ser un modelo de clasificación de relevancia y no generativo, no produce texto; el riesgo principal es de calibración de la puntuación, no de contenido inventado.
- Contexto e idiomas: aunque declara más de 40 idiomas, los benchmarks publicados cubren solo un subconjunto (MIRACL en 18 idiomas, Wikipedia en 16). Para idiomas fuera de esos conjuntos no hay evidencia pública de rendimiento.
- Resultados in-domain: la columna MIRACL es in-domain para este modelo (incluye el split de entrenamiento de MIRACL), de modo que el 0.795 puede ser optimista frente a consultas reales fuera de la distribución de MIRACL.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el aviso de licencia de los pesos y de los datos derivados del profesor destilado (Qwen3-Reranker-4B); la model card no detalla si la destilación impone condiciones adicionales.
- Producción: el coste computacional del cross-encoder crece linealmente con el número de candidatos; con ventanas de 8.192 tokens y lotes grandes, el consumo puede ser notable, por ello la práctica recomendada es reordenar solo los primeros 20-100 candidatos de una etapa previa.
- No es un modelo generativo: no admite tool calling, agentes ni generación de texto; debe encadenarse a un retriever y a un LLM.
- El repositorio ocupa 9,4 GB por incluir múltiples formatos (safetensors, ONNX, varias cuantizaciones), lo que puede afectar al despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-reranker-base
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-reranker-small
- Demo en navegador (Space): https://huggingface.co/spaces/Horizon-Labs/multilingual-reranker
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Profesor de la destilación: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Comparativa citada: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Conjuntos de datos mencionados: HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb, Horizon-Labs/multilingual-rerank-distill, miracl/miracl, PaDaS-Lab/webfaq
- Otros enlaces (papers, blogs, repositorios) adicionales: no disponible en la información proporcionada.
