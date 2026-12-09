# gitmodelmujtaba/sapbert-snomed-loinc-rxnorm

## Resumen

Clinical SapBERT Tri-Linker es un modelo de representación biomédica publicado por Mujtaba Hussain (`gitmodelmujtaba`) en Hugging Face. Se trata de un encoder BERT de 109,48 millones de parámetros, afinado con aprendizaje métrico contrastivo para resolver entidades clínicas contra tres ontologías estandarizadas: SNOMED CT (638.238 conceptos), RxNorm (316.330 conceptos) y LOINC (287.811 conceptos), sumando un vocabulario unificado de más de 1,24 millones de conceptos.

El modelo resuelve el problema del *entity linking* clínico: mapear menciones libres de historiales electrónicos ("heart attack", "lap chole", "sugar in urine") a identificadores canónicos de ontologías médicas. Genera embeddings de 768 dimensiones a partir del token CLS y se compara por similitud coseno, lo que permite búsquedas por vecino más cercano sobre índices de conceptos estandarizados.

Su relevancia actual reside en la combinación de tres piezas: un adaptador contrastivo entrenado con 31.505 tripletas de negativos duros extraídas de anotaciones oro de EHR, un diccionario de 1.843 anotaciones clínicas curadas (abreviaturas y errores ortográficos) y un grafo de conocimiento clínico de 2.248.500 relaciones dirigidas que habilita consultas Graph-RAG de uno y varios saltos. El modelo es monolingüe en inglés y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base), con adaptador de proyección métrica contrastiva |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (tokenizador BERT; truncamiento por defecto en los ejemplos de la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es un encoder BERT de 12 capas y dimensión oculta 768, del que se extrae la representación del token CLS normalizada en L2 para obtener un embedding de 768 dimensiones. Sobre esta base se aplica un adaptador de proyección métrica contrastiva entrenado con triplet margin loss, orientado a separar vecinos semánticos confusos en el espacio de representación. Los embeddings de menciones y de conceptos se comparan mediante producto escalar (similitud coseno), lo que permite usar el modelo como bi-encoder para recuperación y como componente de un cross-encoder reranker supervisado.

El entrenamiento se apoya en 31.505 tripletas de negativos duros minadas a partir de anotaciones oro de historiales electrónicos; según la model card, la pérdida de margen de tripleta descendió de 0,1352 a 0,1109. El modelo incorpora además 1.843 anotaciones de conceptos curadas manualmente que mapean abreviaturas de alta agudeza, siglas y errores ortográficos a identificadores SNOMED CT y RxNorm. La model card no detalla el número total de tokens de entrenamiento ni la composición completa del corpus más allá de las tripletas y las anotaciones oro de EHR.

## Capacidades

- Generación de embeddings clínicos de 768 dimensiones para *entity linking* y resolución de entidades.
- Mapeo de menciones libres a conceptos de SNOMED CT, RxNorm y LOINC sobre un vocabulario unificado de más de 1,24 millones de conceptos.
- Manejo de abreviaturas clínicas, siglas y errores ortográficos mediante el diccionario de 1.843 anotaciones curadas.
- Recuperación por similitud coseno y reranking supervisado con arquitectura cross-encoder.
- Integración con un grafo de conocimiento clínico de 2.248.500 relaciones dirigidas (`treats`, `caused_by`, `indicated_for`, `evaluates`, `anatomical_site`) para consultas Graph-RAG de uno y varios saltos.
- Descubrimiento de rutas clínicas multi-hop (por ejemplo, procedimiento → indicación → síntoma → diagnóstico).
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling, agentes autónomos, visión, audio ni modo de razonamiento explícito; es un modelo de representación, no generativo.

## Casos de uso

- Normalización de historiales electrónicos: extraer menciones clínicas con un NER (el autor publica GLiNER-BioMed como socio) y mapearlas a códigos SNOMED CT, RxNorm o LOINC para poblar un modelo de datos OMOP.
- Codificación de diagnósticos y procedimientos: dado un texto libre de alta hospitalaria, recuperar el concepto estandarizado más probable para facturación y auditoría clínica.
- Deduplicación de catálogos farmacéuticos: resolver nombres comerciales, principios activos y dosis de RxNorm contra el vocabulario unificado para consolidar inventarios.
- Búsqueda semántica sobre terminología médica: construir un índice vectorial de conceptos y ofrecer búsqueda por lenguaje natural sobre SNOMED CT y LOINC.
- Graph-RAG clínico: enlazar entidades de una consulta a nodos del grafo de 2,24 millones de relaciones y recuperar rutas de uno a tres saltos para fundamentar respuestas de un asistente médico.
- Enriquecimiento de pipelines de investigación: anonimizar y codificar cohortes de pacientes para análisis retrospectivos y estudios observacionales.
- Soporte a sistemas de ayuda a la decisión: vincular hallazgos de laboratorio (LOINC) con diagnósticos (SNOMED CT) y tratamientos (RxNorm) dentro de una misma representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de evaluación (recall, MRR, accuracy, macro-IoU) y se autodenomina "Gold Challenge SOTA" en la etiqueta de versión, pero no incluye tablas con valores numéricos ni conjuntos de evaluación comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (109,48 M de parámetros), unos 0,22 GB en fp16 y alrededor de 0,11 GB en int8; el coste real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y L4 son adecuadas para indexación a gran escala, mientras que una RTX 4090 o RTX 3060 bastan para inferencia interactiva.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), vLLM no aplica por ser encoder, y llama.cpp/Ollama no son la vía natural al no haber GGUF publicado.
- Latencia y throughput: no disponibles. La model card menciona búsquedas de un salto en el grafo en el orden de submilisegundos, pero no aporta cifras de inferencia del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ontologias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical SapBERT Tri-Linker (este) | 109,48 M | no disponible | SNOMED CT, RxNorm, LOINC | Apache 2.0 | Hugging Face |
| SapBERT original (cambridgeltl/SapBERT-from-PubMedBERT-fulltext) | ~110 M | 512 tokens | UMLS | MIT | Hugging Face |
| BioLinkBERT (michiyasunaga/BioLinkBERT-base) | ~110 M | 512 tokens | genérico biomédico | Apache 2.0 | Hugging Face |
| MedCPT (ncbi/MedCPT-Query-Encoder) | ~110 M | 512 tokens | PubMed, sin ontologías clínicas | Apache 2.0 | Hugging Face |

La comparación se limita a arquitectura y licencia: no hay datos de benchmarks del modelo evaluado que permitan contrastar rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: no cubre menciones en castellano ni en otras lenguas sin un paso previo de traducción.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-step; su función es exclusivamente de representación y enlazado.
- Riesgo de alucinación en sentido estricto bajo, pero sí riesgo de enlace incorrecto cuando la mención es ambigua, muy abreviada o no está en el diccionario de 1.843 anotaciones curadas.
- La model card no documenta sesgos demográficos ni evaluación de equidad; en dominio clínico esto exige validación local antes de producción.
- El grafo de conocimiento de 2,24 millones de relaciones se describe en la model card, pero no se detalla su procedencia ni su método de validación, lo que limita la auditabilidad de las rutas Graph-RAG.
- La etiqueta "Gold Challenge SOTA" no está respaldada por cifras públicas de benchmark; debe tratarse como afirmación del autor, no como resultado verificado.
- Uso clínico directo: no debe emplearse como dispositivo médico ni para decisiones diagnósticas sin supervisión facultativa y validación regulatoria.
- Licencia Apache 2.0 permite uso comercial, pero las ontologías SNOMED CT, RxNorm y LOINC tienen sus propias licencias y condiciones de uso que el integrador debe respetar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/sapbert-snomed-loinc-rxnorm
- Perfil del autor: https://huggingface.co/gitmodelmujtaba
- Demo interactiva (Space): https://huggingface.co/spaces/gitmodelmujtaba/clinical-gliner-relec-rag
- Modelo NER asociado (GLiNER-BioMed): https://huggingface.co/gitmodelmujtaba/gliner-snomed-biomed
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
