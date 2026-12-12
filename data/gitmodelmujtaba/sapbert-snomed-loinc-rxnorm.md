# gitmodelmujtaba/sapbert-snomed-loinc-rxnorm

## Resumen

Clinical SapBERT Tri-Linker es un modelo de representación biomédica derivado de la familia SapBERT (BERT base, 109,48 millones de parámetros) especializado en la resolución de entidades clínicas contra tres ontologías estandarizadas: SNOMED CT, RxNorm y LOINC. Lo desarrolla Mujtaba Hussain (usuario `gitmodelmujtaba`) y se publica bajo licencia Apache 2.0. Su función no es generar texto, sino producir embeddings de 768 dimensiones (vector CLS normalizado) que permiten mapear menciones libres de historiales clínicos —abreviaturas, jerga, errores ortográficos— a conceptos canónicos de dichas ontologías.

El modelo se presenta como parte de un ecosistema neuro-simbólico más amplio: un modelo NER asociado (GLiNER-BioMed), un grafo de conocimiento clínico con 2.248.500 relaciones dirigidas y una demo interactiva de Graph-RAG. La propuesta técnica combina un codificador tipo cross-encoder para el reranking, un adaptador de proyección métrica contrastiva entrenado con 31.505 tripletas de negativos duros, y un diccionario de 1.843 anulaciones de conceptos para abreviaturas de alta acuidad.

Es relevante para equipos que construyen pipelines de normalización clínica, entity linking sobre OMOP o sistemas de recuperación aumentada con grafos en dominio sanitario, donde los embeddings genéricos fallan al distinguir vecinos semánticos próximos (por ejemplo, "infarto agudo de miocardio" frente a "angina inestable"). El vocabulario unificado declarado supera los 1.242.379 conceptos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), derivado de SapBERT; incluye cross-encoder reranker y adaptador de proyección contrastiva |
| Parametros totales | 109.482.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 (vector CLS normalizado L2) |
| Conceptos indexados | 1.242.379 (SNOMED CT 638.238; RxNorm 316.330; LOINC 287.811) |
| Relaciones del grafo | 2.248.500 relaciones dirigidas |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El núcleo es un encoder BERT base de 12 capas y 768 dimensiones de estado oculto, heredado del linaje SapBERT, que aplica aprendizaje métrico supervisado para acercar menciones clínicas y conceptos ontológicos en el espacio de embeddings. Sobre esa base, el autor añade un adaptador de proyección métrica contrastiva entrenado con 31.505 tripletas de negativos duros minadas de anotaciones gold de historia clínica electrónica (EHR), lo que redujo la pérdida de margen de tripletas de 0,1352 a 0,1109. Este ajuste busca separar agresivamente vecinos semánticos confusos que un SapBERT estándar tiende a colapsar.

El entrenamiento incorpora además 1.843 anulaciones de conceptos curadas manualmente: un diccionario embebido que mapea abreviaturas médicas de alta acuidad, siglas y errores ortográficos directamente a identificadores SNOMED CT y RxNorm. La model card no detalla el volumen total de tokens de entrenamiento ni la composición completa del corpus, ni especifica si hubo RLHF o DPO (no aplicable en un modelo de embeddings). El componente de grafo (2,24 millones de aristas con relaciones `treats`, `caused_by`, `indicated_for`, `evaluates`, `anatomical_site`) actúa como capa simbólica externa para consultas multi-hop con lookups de un salto en latencia sub-milisegundo.

## Capacidades

- Generación de embeddings de 768 dimensiones para texto clínico y conceptos ontológicos.
- Entity linking y normalización contra SNOMED CT, RxNorm y LOINC en un espacio vectorial unificado.
- Reranking supervisado mediante cross-encoder para desambiguar candidatos próximos.
- Recuperación y descubrimiento de rutas multi-hop sobre un grafo clínico de 2,24 millones de relaciones.
- Manejo de abreviaturas, jerga clínica y errores ortográficos mediante el diccionario de anulaciones.
- Soporte de búsqueda por similitud coseno entre menciones y conceptos (recall, MRR, accuracy, macro-IoU como métricas declaradas).
- Integración con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes autónomos, visión, audio ni modo de razonamiento explícito; es un modelo puramente de representación.

## Casos de uso

- Normalización de diagnósticos en pipelines OMOP: convertir menciones libres de notas clínicas en códigos SNOMED CT para poblar tablas `condition_occurrence`, aprovechando el espacio unificado de 638.238 conceptos.
- Codificación de medicación: mapear prescripciones en texto libre (nombres comerciales, dosis, principios activos) a RxNorm para interoperabilidad entre sistemas de farmacia.
- Estandarización de resultados de laboratorio: alinear nombres de pruebas locales con LOINC, facilitando el intercambio de observaciones entre laboratorios y sistemas de historia clínica.
- Graph-RAG clínico: combinar los embeddings con el grafo de 2,24 millones de aristas para responder consultas de rutas terapéuticas o relaciones causa-efecto con recuperación de un salto en latencia sub-milisegundo.
- Desambiguación de entidades en sistemas de codificación automática: usar el cross-encoder para reranking de candidatos cuando varios conceptos comparten superficie léxica similar.
- Enriquecimiento de bases de datos de investigación: normalizar cohortes retrospectivas antes de análisis estadístico, reduciendo la variabilidad de codificación entre centros.
- Preprocesamiento para NER clínico: alimentar el modelo GLiNER-BioMed asociado y resolver las entidades detectadas contra las tres ontologías en un pipeline neuro-simbólico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas declaradas (recall, MRR, accuracy, macro-IoU) y una reducción de la pérdida de margen de tripletas de 0,1352 a 0,1109, pero no presenta tablas con valores numéricos por conjunto de evaluación ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 440 MB solo para pesos (109,48 M de parámetros); en fp16 alrededor de 220 MB. El repositorio ocupa 2,2 GB, probablemente por artefactos adicionales (índices, diccionarios o checkpoints auxiliares).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para despliegue a escala: A100, H100 o L4 para servir embeddings con alto throughput; el cuello de botella real es el índice vectorial de 1,24 millones de conceptos, no el modelo.
- Opciones de despliegue: transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` presente), endpoints compatibles de Hugging Face; no se documenta soporte explícito de vLLM, llama.cpp u Ollama (formatos no listados).
- Latencia y throughput: no disponibles en la información proporcionada; el autor declara lookups de un salto en el grafo con latencia sub-milisegundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ontologias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical SapBERT Tri-Linker | 109,48 M | No disponible | SNOMED CT, RxNorm, LOINC | Apache 2.0 | Hugging Face |
| SapBERT original (cambridgeltl) | ~110 M (BERT base) | 512 tokens (BERT estándar) | UMLS | Apache 2.0 | Hugging Face |
| BioBERT | ~110 M | 512 tokens | No orientado a linking | Apache 2.0 | Hugging Face |
| PubMedBERT | ~110 M | 512 tokens | No orientado a linking | MIT | Hugging Face |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal del Tri-Linker frente a SapBERT original es la cobertura multi-ontología explícita (tres vocabularios frente a UMLS) y la capa de grafo asociada, no un cambio de arquitectura base.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe, lo que limita su uso en notas clínicas en castellano u otros idiomas.
- Es un modelo de representación, no generativo: no produce texto ni responde preguntas directamente.
- Riesgo de alucinación de enlaces: la similitud coseno puede asignar conceptos plausibles pero incorrectos en menciones ambiguas o poco frecuentes; el reranking mitiga pero no elimina este riesgo.
- La model card advierte explícitamente que no es un dispositivo médico certificado y que las salidas clínicas deben ser revisadas por profesionales sanitarios cualificados.
- Los datos de benchmarks publicados son escasos; la afirmación "Gold Challenge SOTA" del badge no viene respaldada por tablas numéricas en la información disponible.
- El repositorio de 2,2 GB incluye artefactos auxiliares cuyo contenido exacto no se detalla; conviene auditar los ficheros antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria (EU MDR, FDA SaMD) recae en el integrador.
- Las ontologías SNOMED CT y LOINC tienen sus propias restricciones de licencia de uso, independientes de la licencia del modelo; verificar los acuerdos de licencia de cada vocabulario antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/sapbert-snomed-loinc-rxnorm
- Demo interactiva (Clinical GLiNER & SapBERT RelEC + Graph-RAG): https://huggingface.co/spaces/gitmodelmujtaba/clinical-gliner-relec-rag
- Modelo NER asociado (GLiNER-BioMed): https://huggingface.co/gitmodelmujtaba/gliner-snomed-biomed
- Leaderboard de evaluación neuro-simbólica: https://huggingface.co/spaces/gitmodelmujtaba/neuro-symbolic-eval-leaderboard
- Auditor BioReguAI-SaMD + MCP: https://huggingface.co/spaces/gitmodelmujtaba/bioreguai-samd-mcp
- Dataset de guías médicas KG: https://huggingface.co/datasets/gitmodelmujtaba/medical-guidelines-raw
- Perfil del autor: https://huggingface.co/gitmodelmujtaba
