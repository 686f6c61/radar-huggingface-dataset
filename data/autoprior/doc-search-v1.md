# Autoprior/doc-search-v1

## Resumen

Autoprior/doc-search-v1 es un modelo encoder compacto de clasificación documental y extracción de evidencia, construido sobre el backbone `answerdotai/ModernBERT-large` (28 capas, dimensión oculta 1024, 16 cabezas de atención, contexto de 2048 tokens). Lo desarrolla la organización Autoprior y está diseñado para realizar triaje estructurado de documentos sobre corpus legislativos federales, informes de asignaciones presupuestarias del Congreso, avisos de contratación de SAM.gov, entradas del Federal Register y convocatorias de financiación de NSF/NIH.

El modelo resuelve el problema de filtrar miles de secciones legislativas o administrativas sin recurrir a APIs de LLM frontera, ejecutando una pasada única del encoder que produce simultáneamente cinco clasificaciones estructuradas (acción primaria de triaje, mecanismo, urgencia, entidad y carril) y una selección de frases evidenciales a nivel de oración. Según la model card, mejora la puntuación compuesta de selección un +68,4 % en Frozen Test (2,0870 frente a 1,2390) y un +69,3 % en Frozen Gold (2,6410 frente a 1,5600) respecto a la línea base inicial.

Su relevancia práctica radica en que está optimizado para inferencia local en Apple Silicon: mantiene paridad exacta de decisiones en FP16 sobre MPS (0 decisiones cambiadas, delta de puntuación 0,0000), con una aceleración de 1,53× y 452 ms por sección. La ficha se redacta a partir de la información disponible en la model card; no se publican datos sobre el volumen o composición del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large): 28 capas, hidden_size 1024, intermediate_size 2624, 16 cabezas, atención local de 128, atención global cada 3 capas, global_rope_theta 160000 |
| Parametros totales | no disponible (hereda el tamaño de ModernBERT-large; la model card no lo explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (la model card solo documenta FP16 en Apple MPS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large y añade una cabeza de clasificación multi-tarea en cascada condicionada por acción. La etapa 1 predice la acción primaria de triaje (5 clases) mediante un MLP `2048 -> 512 -> GELU -> 5`. La etapa 2 concatena esos logits de acción al vector de documento normalizado (`2048 + 5 = 2053` dimensiones) para condicionar las cuatro cabezas restantes (mecanismo, urgencia, entidad y carril), lo que evita combinaciones contradictorias entre acción y metadatos. El pooling de documento es un `cls_mean` de 2048 dimensiones calculado con una reducción `torch.bmm(mask, hidden) / count` sin copia intermedia, seguido de LayerNorm y Dropout 0.1.

La extracción de evidencia usa un puntero de frases con prefix-sum en FP32 (`hidden.cumsum(dim=1)`) que permite calcular medias de cualquier span de oración en O(1) sin materializar máscaras por oración. Cada oración se puntúa con características de interacción `[sentence_mean, cls, sentence_mean ⊙ cls]` (`3072 -> 1024 -> GELU -> 1`). El calibrado incluye temperature scaling post-hoc (`T = 1.5`) y offsets de log-prior por clase ajustados solo en dev (`n=1258`, `best_epoch=3`, `dev_selection_score=2.4620`), además de umbrales calibrados por etiqueta y un umbral de puntero de 0,30. No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación documental de 5 vías (acción primaria de triaje) en una sola pasada del encoder.
- Clasificación multi-etiqueta de mecanismo, urgencia, entidad y carril, condicionada por la acción predicha.
- Extracción de evidencia a nivel de oración mediante puntero de spans verbatim.
- Procesamiento de contexto largo de hasta 2048 tokens, adecuado para secciones legislativas y avisos administrativos.
- Inferencia local offline en Apple Silicon con paridad exacta FP16 sobre MPS.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Triaje de secciones legislativas: el modelo clasifica cada sección de un proyecto de ley federal en una de cinco acciones de triaje y extrae la frase exacta que justifica la decisión, lo que permite a un equipo legal priorizar revisión sin enviar miles de secciones a una API externa.
- Filtrado de avisos de contratación de SAM.gov: dado el volumen diario de publicaciones, el modelo etiqueta urgencia y entidad responsable en una pasada y señala el párrafo relevante para el equipo de procurement.
- Seguimiento de convocatorias NSF/NIH: clasifica cada entrada de financiación por mecanismo y carril, y apunta la oración con los requisitos clave, facilitando alertas internas de oportunidades.
- Revisión de informes de asignaciones del Congreso: detecta secciones con mandato u obligación presupuestaria y extrae la evidencia textual, reduciendo el trabajo manual de analistas políticos.
- Indexación del Federal Register: genera metadatos estructurados (acción, mecanismo, urgencia, entidad, carril) más evidencia verbatim para alimentar un motor de búsqueda o un pipeline RAG documental.
- Despliegue en portátil para análisis sensible: al ejecutarse offline en Apple Silicon con 452 ms por sección, permite procesar corpus confidenciales sin salida de datos a servicios cloud.
- Pre-filtrado antes de un LLM: selecciona las secciones y frases candidatas, de modo que un modelo generativo posterior solo procese el subconjunto relevante y se reduzca el coste de inferencia.

## Benchmarks y rendimiento

La model card reporta puntuaciones compuestas de selección (no benchmarks estándar como MMLU o HumanEval) sobre divisiones bloqueadas:

| Division | n | Baseline inicial | Iteracion previa | Release v1.0 | Ganancia relativa |
|---|---|---|---|---|---|
| Holdout | 374 | no disponible | 1,2447 | 1,8486 | +48,5 % vs. previa |
| Frozen Test | 453 | 1,2390 | 1,6760 | 2,0870 | +68,4 % vs. baseline |
| Frozen Gold | 100 | 1,5600 | 2,1490 | 2,6410 | +69,3 % vs. baseline |

Desglose por cabeza en Frozen Gold (n=100): macro 0,6040; Outreach 0,8750; Mandate 0,8205; Pitch 0,6154; el resto de valores por cabeza no aparece completo en la información disponible.

Rendimiento de serving en Apple MPS FP16: 452 ms por sección, aceleración de 1,53× y paridad exacta de decisiones (0 flips, delta de puntuación 0,0000). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al derivar de ModernBERT-large (28 capas, d=1024) y ejecutarse en FP16, el peso del modelo debería caber holgadamente en GPUs de consumo, pero la model card no publica cifras.
- GPU recomendadas: la model card valida Apple Silicon (MPS) en FP16; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probable por tamaño de backbone, aunque no confirmado en la información disponible.
- Opciones de despliegue: inferencia local en Apple Silicon vía MPS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 452 ms por sección en Apple MPS FP16; no se publican cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autoprior/doc-search-v1 | no disponible (ModernBERT-large, 28 capas) | 2048 | Clasificación multi-cabeza + extracción de spans | Apache 2.0 | Hugging Face (repo vacío en la consulta) |
| answerdotai/ModernBERT-large | no disponible en la información | 8192 (según el modelo base original) | Encoder de propósito general | Apache 2.0 | Hugging Face |
| Alternativas de clasificación documental | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de clasificación documental en la información proporcionada.

## Limitaciones y advertencias

- El repo aparece con tamaño 0.0 GB y 0 descargas en el momento de la consulta, por lo que la disponibilidad real de pesos no está confirmada.
- El modelo está especializado en dominios concretos (legislación federal, SAM.gov, Federal Register, NSF/NIH); su rendimiento fuera de esos dominios no está documentado.
- El contexto máximo es de 2048 tokens, inferior al de encoders de propósito general más recientes; secciones más largas requieren truncado o segmentación.
- No se documentan idiomas soportados; se desconoce si funciona fuera del inglés.
- No se detalla la composición del dataset de entrenamiento, lo que impide evaluar sesgos de dominio o de etiquetado.
- Riesgo de alucinación en el puntero de evidencia: aunque extrae spans verbatim, la selección de oración puede fallar en secciones ambiguas; el umbral de 0,30 está calibrado sobre dev.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base ModernBERT-large.
- Las métricas publicadas son puntuaciones compuestas internas, no benchmarks estándar, lo que dificulta la comparación externa.
- No hay información sobre cuantizaciones ni formatos de pesos alternativos, lo que limita el despliegue en entornos no Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Autoprior/doc-search-v1
- Organización Autoprior: https://huggingface.co/Autoprior
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
