# ChengyouXin/cacheverifier-searchqueries

## Resumen

CacheVerifier SearchQueries es un cross-encoder de tipo BERT (BertForSequenceClassification) afinado por ChengyouXin a partir de `cross-encoder/ms-marco-MiniLM-L6-v2`. Su tarea es puntuar pares `(consulta nueva, respuesta cacheada)` para decidir si una respuesta almacenada en una caché semántica puede reutilizarse sin riesgo. Devuelve una única puntuación continua por par; la decisión de reutilizar se toma fijando un umbral sobre datos propios de validación.

El checkpoint forma parte de la investigación "Synchronous Online Verification Gating in Semantic Caches", que sostiene el servicio CacheVerifier. Se entrenó sobre la zona gris del conjunto SearchQueries de `vCache/SemBenchmarkSearchQueries`, es decir, pares cuya similitud de embeddings cae entre τ_low = 0,80 y τ_high = 0,97, donde un umbral de similitud por sí solo no basta para decidir. El reparto se hizo por posición de flujo (70 % inicial para entrenamiento, 30 % final reservado), con 60.398 pares de entrenamiento y 25.886 de test.

Es relevante porque cuantifica una mejora concreta sobre el modelo base sin afinar: AUC de 0,7120 frente a 0,5984 en el conjunto reservado. No obstante, es un checkpoint de investigación con licencia restrictiva y no es el modelo que emplea el servicio comercial CacheVerifier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (BertForSequenceClassification), 1 etiqueta de salida |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | inglés |
| Licencia | all-rights-reserved (otros términos); el modelo base se entrenó con MS MARCO, solo para investigación no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en MiniLM-L6 de 6 capas con cabecera de clasificación de secuencia. El modelo recibe el par de textos concatenado y produce un logit único que se interpreta como probabilidad de que la respuesta cacheada sea reutilizable para la consulta nueva. La longitud máxima de entrada es de 512 tokens.

El ajuste fino se realizó con la librería `sentence-transformers` y función de pérdida BinaryCrossEntropyLoss sobre 60.398 pares de entrenamiento del conjunto SemCacheSearchQueries (consultas cortas de búsqueda por palabras clave), con 25.886 pares reservados para evaluación. El split es por posición de flujo, no aleatorio, lo que evita fuga de información entre entrenamiento y test. El checkpoint publicado corresponde al conjunto de datos corregido tras una errata de agosto de 2026 y sustituye a una subida anterior entrenada antes de corregir el defecto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Puntuación de relevancia de pares `(consulta, respuesta)` mediante cross-encoder, con salida de una puntuación escalar.
- Verificación de reutilización en cachés semánticas: decide si una respuesta almacenada sigue siendo válida para una consulta nueva.
- Reranking de textos y búsqueda semántica de pares, uso estándar de los cross-encoder de sentence-transformers.
- Entrada en inglés, con consultas cortas de búsqueda por palabras clave.
- Integración con `sentence-transformers` (clase `CrossEncoder`) y con text-embeddings-inference; etiqueta `endpoints_compatible` en el Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Verificación de caché semántica en producción: antes de servir una respuesta cacheada, se puntúa el par `(consulta nueva, respuesta cacheada)` y se reutiliza solo si la puntuación supera un umbral calibrado con datos propios. Es el caso para el que se entrenó el modelo.
- Reproducción de resultados de investigación: permite replicar la sección 5.6 del paper sobre la zona gris de SearchQueries con el mismo checkpoint y el mismo reparto por posición de flujo.
- Filtrado de falsos positivos de similitud en sistemas RAG: cuando la similitud de embeddings entre consultas está entre 0,80 y 0,97, el cross-encoder aporta una segunda señal para descartar reutilizaciones incorrectas.
- Reranking de candidatos en búsqueda documental: al devolver una puntuación por par, puede reordenar un conjunto reducido de documentos o respuestas candidatas antes de la respuesta final.
- Evaluación comparativa de verificadores: sirve como línea base afinada frente al modelo base sin ajustar (AUC 0,7120 frente a 0,5984) en experimentos de gating de caché.
- Análisis de deriva de tráfico: midiendo la AUC en datos etiquetados propios se puede detectar cuándo el tráfico real se aleja del dominio de entrenamiento y el verificador deja de ser fiable.

## Benchmarks y rendimiento

| Modelo | AUC en conjunto reservado (SearchQueries) |
|---|---|
| Base sin afinar (`cross-encoder/ms-marco-MiniLM-L6-v2`) | 0,5984 |
| Este checkpoint | 0,7120 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; el modelo es un verificador de pares y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 100 MB en fp32 para los 22,7 M de parámetros, más el espacio de activaciones para secuencias de hasta 512 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU para cargas pequeñas.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o inferiores.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), text-embeddings-inference, y exportación a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CacheVerifier SearchQueries (este) | 22,7 M | 512 tokens | Verificación de reutilización de respuestas cacheadas | all-rights-reserved; base con datos MS MARCO solo para investigación no comercial | Hugging Face, 31 descargas |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | ~22,7 M | 512 tokens | Reranking de pasajes | Apache-2.0 (según el Hub) | Hugging Face, ampliamente usado |
| `cross-encoder/nli-MiniLM2-L6-H768` | ~22,7 M | 512 tokens | Inferencia de lenguaje natural (SNLI/MultiNLI) | Apache-2.0 | Hugging Face; base del verificador comercial de CacheVerifier |

El modelo base sin afinar obtiene AUC 0,5984 en el mismo conjunto reservado, frente a 0,7120 de este checkpoint. El verificador comercial de CacheVerifier se afina por cliente desde `cross-encoder/nli-MiniLM2-L6-H768` y no usa estos checkpoints.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial del checkpoint; además, el modelo base se entrenó con MS MARCO, cuyos términos restringen el uso a investigación no comercial.
- Solo inglés; no se ha evaluado en otros idiomas.
- Entrenado en la zona gris de un único conjunto (SearchQueries); en otro dominio hay que medir la AUC con datos etiquetados propios antes de confiar en él. En el paper, un verificador no ajustado al tráfico resultó perjudicial en SearchQueries (§5.4) y uno afinado dejó de ser útil con deriva de tráfico real (§5.8).
- Las etiquetas de los conjuntos de benchmark son ruidosas, especialmente en casi duplicados (similitud ≥ 0,97); las tasas de error absolutas del paper son cifras de etiqueta de benchmark (errata del 27-09-2026).
- Fácil de engañar de forma deliberada: en pares manipulados (negación, números, entidades o acciones intercambiadas), el checkpoint de LmArena afinado de la misma forma aceptó erróneamente el 87,6 % (Paper C, DOI 10.5281/zenodo.22661311); este checkpoint no se probó en ese escenario. No debe usarse como filtro de seguridad frente a entradas adversariales.
- Riesgo de alucinación no aplica como modelo generativo, pero sí el riesgo de aceptar reutilizaciones incorrectas si el umbral no está calibrado.
- Es un checkpoint de investigación para reproducir el paper, no el modelo del servicio comercial CacheVerifier.

## Enlaces

- Hugging Face: https://huggingface.co/ChengyouXin/cacheverifier-searchqueries
- Repositorio de investigación CacheVerifier: https://github.com/imxinchengyou/CacheVerifier
- Términos de modelos preentrenados: https://github.com/imxinchengyou/CacheVerifier/blob/main/results/PRETRAINED_MODELS.md
- Servicio CacheVerifier: https://www.cacheverifier.com
- Página de transparencia: https://www.cacheverifier.com/transparency
- FAQ: https://www.cacheverifier.com/faq
- Paper (DOI): https://doi.org/10.5281/zenodo.22660440
- Paper C (DOI): https://doi.org/10.5281/zenodo.22661311
- Conjunto de datos: https://huggingface.co/vCache/SemBenchmarkSearchQueries
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentación de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio sentence-transformers: https://github.com/huggingface/sentence-transformers
