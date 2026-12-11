# Carlovsc/medir-rag-milestone1-ribt

## Resumen

MedIR-RAG Milestone 1 es un artefacto de recuperación de información (IR) publicado en Hugging Face por Carlos Vitor da Silva Correa y Filipe Cavaleiro en el marco de la asignatura de Recuperación de Información en Bases de Texto del Máster en Ingeniería Informática de la Universidade de Évora (curso 2026/2027). No se trata de un modelo de lenguaje neuronal, sino de una *baseline* léxica y dispersa construida sobre el modelo probabilístico Okapi BM25, implementada con PyTerrier sobre Apache Lucene y evaluada con `pytrec_eval`.

El objetivo del trabajo es establecer un punto de referencia reproducible para la recuperación sobre la colección biomédica PubMedQA (split `pqa_labeled`), incluyendo un proceso de ajuste de hiperparámetros mediante búsqueda en rejilla sobre los parámetros `k1` y `b` de BM25. El repositorio contiene el pipeline ejecutable, los resultados del grid search y el fichero de *run* con los 100 documentos recuperados por configuración.

El interés del artefacto es metodológico y docente: documenta de forma cuantitativa el rendimiento de una baseline clásica antes de abordar aproximaciones neuronales o híbridas en fases posteriores del proyecto MedIR-RAG. No incluye pesos de modelo, tokenizador ni arquitectura transformer alguna, por lo que las especificaciones habituales de un modelo generativo no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo probabilistico de recuperacion Okapi BM25 sobre indice invertido (Apache Lucene via PyTerrier) |
| Parametros totales | No disponible (no es un modelo neuronal; no hay pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un sistema de recuperacion) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles de forma explicita; el corpus PubMedQA es en ingles |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene scripts Python, CSV de resultados y fichero de run) |

## Arquitectura y entrenamiento

El sistema no emplea aprendizaje profundo. Se compone de un pipeline de recuperación léxica con cuatro etapas: ingesta del corpus PubMedQA estructurado en formato de evaluación IR (corpus, queries y qrels), preprocesado léxico con tokenización, conversión a minúsculas, eliminación de *stop-words* biomédicas y normalización mediante Porter Stemmer (`termpipelines = "Stopwords,PorterStemmer"`), indexación dispersa del campo de contexto textual mediante índice invertido, y recuperación con Okapi BM25.

El ajuste de hiperparámetros se realizó mediante grid search sobre `k1` en el rango [0.6, 1.8] y `b` en [0.3, 0.9], optimizando NDCG@10. La configuración óptima resultó `k1 = 0.9` y `b = 0.50`. La evaluación formal se llevó a cabo con `pytrec_eval`. Todo el entorno se desarrolló y validó en Google Colab para garantizar portabilidad y soporte nativo de la JVM requerida por PyTerrier. No hay entrenamiento neuronal, RLHF ni DPO implicados.

## Capacidades

- Recuperación léxica de documentos biomédicos mediante BM25 con índice invertido Lucene.
- Preprocesado específico de dominio biomédico: eliminación de *stop-words* del dominio y stemming Porter.
- Ajuste reproducible de hiperparámetros BM25 (`k1`, `b`) mediante grid search.
- Evaluación cuantitativa con métricas estándar de IR: NDCG@5, NDCG@10, MRR@10, MAP y Recall@100.
- Generación de ficheros de *run* en formato TREC para los 100 primeros documentos recuperados.
- Portabilidad a Google Colab mediante PyTerrier sobre JVM.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un sistema de recuperación, no un modelo generativo.

## Casos de uso

- Baseline para experimentación en IR biomédica: sirve como referencia inferior contra la que medir mejoras de sistemas neuronales o híbridos en PubMedQA, gracias a que el pipeline es reproducible y los resultados están documentados.
- Docencia y evaluación de asignaturas de recuperación de información: el repositorio incluye scripts, grid search y run, lo que permite a estudiantes replicar el experimento completo en Colab con `pip install python-terrier pytrec_eval datasets pandas numpy huggingface_hub`.
- Selección de hiperparámetros BM25 en dominios especializados: el CSV `bm25_grid_search_results.csv` documenta el comportamiento de NDCG@10 en función de `k1` y `b`, útil para calibrar BM25 en otros corpus con vocabulario técnico.
- Recuperación de evidencia en pipelines de question answering biomédico: el run top-100 puede alimentar un lector posterior (extractivo o generativo) en un sistema RAG de dominio médico, actuando como primera etapa de *retrieval*.
- Comparación de estrategias de preprocesado: el uso de stop-words biomédicas y Porter Stemmer permite evaluar el impacto de estas decisiones frente a alternativas como lematización o stop-words genéricas.
- Construcción de conjuntos de evaluación IR: el formato de corpus, queries y qrels derivado de PubMedQA `pqa_labeled` puede reutilizarse para entrenar y evaluar *rerankers* o modelos densos de recuperación.
- Auditoría de reproducibilidad: el artefacto permite verificar métricas publicadas (NDCG@10 = 0.9759, MAP = 0.9715) y detectar posibles fugas de información en la construcción del split.

## Benchmarks y rendimiento

Resultados de la baseline BM25 optimizada (`k1 = 0.9`, `b = 0.50`) sobre PubMedQA `pqa_labeled`, según la model card:

| Metrica | Valor |
|---|---|
| NDCG@5 | 0.9745 |
| NDCG@10 | 0.9759 |
| MRR@10 | 0.9715 |
| MAP | 0.9715 |
| Recall@100 | 0.9960 |

No se han publicado comparaciones con otros sistemas en la información disponible. Los valores son inusualmente altos para una baseline léxica, lo que sugiere que conviene revisar la construcción del split y la definición de los qrels antes de tomar estas cifras como referencia absoluta.

## Requisitos de hardware

- No requiere GPU: el sistema se ejecuta íntegramente en CPU.
- Entorno validado en Google Colab; requiere JVM para PyTerrier.
- Memoria RAM dependiente del tamaño del índice Lucene generado sobre PubMedQA `pqa_labeled`; no se especifica en la model card.
- Dependencias: `python-terrier`, `pytrec_eval`, `datasets`, `pandas`, `numpy`, `huggingface_hub`.
- Despliegue habitual mediante scripts Python o cuadernos Jupyter en Colab; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Corpus | Metrica principal | Licencia |
|---|---|---|---|---|
| MedIR-RAG Milestone 1 (BM25) | Recuperacion lexica dispersa | PubMedQA `pqa_labeled` | NDCG@10 = 0.9759 | MIT |
| BM25 estandar (sin ajuste) | Recuperacion lexica dispersa | Variable | No disponible | Apache 2.0 (Lucene) |
| Recuperadores densos tipo DPR / Contriever | Recuperacion neuronal | Variable | No disponible | Variable |
| Recuperacion hibrida BM25 + denso | Hibrida | Variable | No disponible | Variable |

No se dispone de resultados comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo recupera documentos léxicamente; no captura similitud semántica ni paráfrasis, lo que limita su generalización fuera del vocabulario del corpus.
- Los resultados reportados (NDCG@10 = 0.9759, MAP = 0.9715) son anómalamente altos para BM25 y deben interpretarse con cautela; conviene auditar los qrels y el split antes de usarlos como referencia.
- El corpus es en inglés; no hay evidencia de soporte multilingüe.
- El repositorio ocupa 0.0 GB y no contiene pesos ni artefactos binarios de modelo; las descargas y likes son cero, lo que indica ausencia de validación por parte de la comunidad.
- La licencia MIT cubre el código, pero el uso del corpus PubMedQA queda sujeto a las condiciones de la fuente original.
- No hay información sobre sesgos, alucinación ni robustez en dominios distintos del biomédico.
- El proyecto está en fase Milestone 1; los resultados no deben considerarse un sistema de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Carlovsc/medir-rag-milestone1-ribt
- PyTerrier: https://github.com/terrier-org/pyterrier
- pytrec_eval: https://github.com/cvangysel/pytrec_eval
- PubMedQA: https://pubmedqa.github.io/
- Dataset PubMedQA en Hugging Face: https://huggingface.co/datasets/qiaojin/PubMedQA
- Apache Lucene: https://lucene.apache.org/
- Universidade de Évora, Mestrado em Engenharia Informática: https://www.uevora.pt/
