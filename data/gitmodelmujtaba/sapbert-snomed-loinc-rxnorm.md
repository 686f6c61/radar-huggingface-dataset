# gitmodelmujtaba/sapbert-snomed-loinc-rxnorm

## Resumen

Clinical SapBERT Tri-Linker es un modelo de recuperación semántica (feature-extraction) basado en BERT que resuelve menciones en texto libre de historiales clínicos hacia conceptos estandarizados de tres terminologías biomédicas: SNOMED CT, RxNorm y LOINC. Lo desarrolla el autor gitmodelmujtaba y se publica en Hugging Face bajo licencia Apache 2.0. El modelo actúa como bi-encoder que proyecta menciones y sinónimos de ontologías a un espacio denso L2-normalizado de 768 dimensiones para recuperación por similitud coseno sobre un índice unificado de 1.242.379 conceptos.

El sistema emplea una arquitectura de dos etapas: un bi-encoder (el modelo principal, 109.482.240 parámetros) para recuperación top-K rápida y un cross-encoder de reordenamiento para desambiguar vecinos semánticamente próximos. Se complementa con una capa de anulación determinista para 1.843 abreviaturas clínicas y con la integración en un grafo clínico de 2.248.500 aristas dirigidas para Graph-RAG. Es relevante para pipelines de normalización de conceptos clínicos, entity linking biomédico y prototipado de sistemas de razonamiento sobre conocimiento médico estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bi-encoder transformer) con etapa adicional cross-encoder de reordenamiento |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo principal es un transformer BERT que produce embeddings de 768 dimensiones mediante CLS pooling, normalizados en L2 para recuperación por coseno. La etapa de recuperación opera sobre un índice unificado de 1.242.379 conceptos (638.238 de SNOMED CT, 316.330 de RxNorm y 287.811 de LOINC). Una segunda etapa basada en cross-encoder codifica conjuntamente la mención con su contexto clínico local y el término preferido del candidato para resolver ambigüedades como "cesárea electiva" frente a "cesárea de urgencia" o "pancreatitis aguda" frente a "crónica".

El entrenamiento incluye una adaptación métrica contrastiva con negativos duros: se entrenó un adaptador de proyección ligero sobre 31.505 tripletes de negativos duros extraídos de anotaciones de referencia de clínicos, reduciendo la pérdida de margen de tripletes de 0,1352 a 0,1109. Además, se incorpora una capa de anulación de alta agudeza con 1.843 términos curados que resuelve abreviaturas y taquigrafía de informes de alta ("lap chole", "SBP", "Hgb", "CA-125", "VBAC") de forma determinista y con 0 ms de sobrecarga neuronal antes de recurrir a la recuperación semántica. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de embeddings densos de 768 dimensiones para menciones clínicas y sinónimos de ontologías.
- Entity linking y normalización de conceptos clínicos hacia SNOMED CT, RxNorm y LOINC.
- Recuperación semántica por similitud coseno sobre un índice de 1.242.379 conceptos.
- Desambiguación contextual mediante cross-encoder de reordenamiento.
- Resolución determinista de abreviaturas y taquigrafía clínica mediante capa de anulación curada.
- Integración con grafo clínico de 2.248.500 relaciones dirigidas (treats, caused_by, indicated_for, evaluates, anatomical_site) para Graph-RAG multi-salto.
- Soporte monolingüe en inglés.
- No dispone de generación de texto, tool calling ni capacidades multimodales: es un modelo de extracción de características.

## Casos de uso

- Normalización de menciones en historiales clínicos electrónicos: el modelo convierte texto libre de notas clínicas en identificadores estandarizados de SNOMED CT, RxNorm o LOINC, facilitando la interoperabilidad entre sistemas y el análisis agregado de datos.
- Codificación automática de diagnósticos y procedimientos: en pipelines de facturación o auditoría clínica, se usa para mapear descripciones de alta hospitalaria a códigos normalizados, con el cross-encoder resolviendo casos ambiguos.
- Construcción de índices de conocimiento clínico para Graph-RAG: los identificadores normalizados enlazan directamente con las 2.248.500 aristas del grafo, permitiendo consultas multi-salto sobre relaciones como "trata", "causado por" o "indicado para".
- Búsqueda semántica en repositorios de guías clínicas: dado que el modelo indexa conceptos de tres ontologías simultáneamente, permite recuperar entidades de guías y protocolos y conectarlas con el grafo de conocimiento.
- Desambiguación de abreviaturas en informes de alta: la capa determinista de 1.843 términos resuelve siglas como "SBP" o "VBAC" sin coste de inferencia, útil en sistemas de extracción de información en tiempo real.
- Prototipado de asistentes de razonamiento clínico: combinado con el modelo NER asociado (GLiNER-BioMed) y el grafo, sirve para construir pipelines de extracción y vinculación de entidades en investigación biomédica.
- Armonización de datos para investigación: permite mapear vocabularios heterogéneos de distintos centros sanitarios a terminologías comunes para estudios multicéntricos.

## Benchmarks y rendimiento

La model card declara métricas de evaluación (recall, mrr, accuracy, macro-iou) en los metadatos, pero no publica resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109.482.240 parámetros; en precisión completa (fp32) requiere aproximadamente 440 MB de pesos, y en fp16/bf16 unos 220 MB. No se especifican requisitos de memoria para el índice de 1.242.379 conceptos ni para el cross-encoder.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (unos 220 MB en fp16), aunque no se detallan GPUs concretas validadas.
- Opciones de despliegue: transformers (biblioteca declarada), text-embeddings-inference y endpoints compatibles (según tags del Hub). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible. La capa de anulación de abreviaturas se declara con 0 ms de sobrecarga neuronal.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a la familia SapBERT (bi-encoder biomédico para entity linking), pero no se incluyen cifras de comparación con SapBERT original ni con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de recuperación y no generativo, el riesgo principal es la vinculación errónea a conceptos cercanos; el cross-encoder mitiga la ambigüedad, pero no se reportan tasas de error.
- Limitaciones de idioma: solo inglés ("en"); no se declara soporte multilingüe.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que no es un dispositivo médico certificado y que las salidas deben ser validadas por clínicos cualificados antes de cualquier uso clínico.
- Caveat de producción: el sistema depende de un índice de 1.242.379 conceptos y de un grafo de 2.248.500 aristas que no se detalla cómo se distribuyen en el repositorio (2,2 GB); la reproducibilidad del pipeline completo no está documentada en la información disponible.
- El modelo está orientado a investigación biomédica, normalización de conceptos y prototipado de Graph-RAG, no a diagnóstico autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/sapbert-snomed-loinc-rxnorm
- Demo interactiva (Space): https://huggingface.co/spaces/gitmodelmujtaba/clinical-gliner-relec-rag
- Modelo NER asociado (GLiNER-BioMed): https://huggingface.co/gitmodelmujtaba/gliner-snomed-biomed
- Space de grafo de guías médicas: https://huggingface.co/spaces/gitmodelmujtaba/medical-guidelines-kg
- Dataset de guías médicas: https://huggingface.co/datasets/gitmodelmujtaba/medical-guidelines-raw
- Space de conformidad SaMD: https://huggingface.co/spaces/gitmodelmujtaba/bioreguai-samd-mcp
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
