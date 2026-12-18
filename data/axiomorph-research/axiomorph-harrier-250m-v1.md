# axiomorph-research/Axiomorph-Harrier-250M-v1

## Resumen

Axiomorph-Harrier-250M-v1 es un modelo de embeddings de texto en ingles desarrollado por axiomorph-research, derivado mediante ajuste fino del checkpoint abierto microsoft/harrier-oss-v1-270m (MIT). Con 249.850.496 parametros, se situa deliberadamente por debajo del umbral de 250M, una franja que en la practica permite desplegarlo en hardware modesto y en servicios de embeddings con requisitos de latencia estrictos. Su proposito es la extraccion de caracteristicas (feature-extraction) y la similitud semantica entre frases, con soporte de instrucciones en el prefijo de la consulta.

El modelo conserva la arquitectura Gemma3TextModel del checkpoint base, emplea pooling por ultimo token con normalizacion L2, produce vectores de 640 dimensiones y admite un contexto de 32.768 tokens. Se distribuye en safetensors en bfloat16 con trust_remote_code=False y sin kernels personalizados, por lo que es un reemplazo directo en SentenceTransformer >= 6.0.0.

Su relevancia actual radica en que ha sido verificado sobre las 41 tareas oficiales de MTEB(eng, v2) con mteb 2.28.6, manteniendo un 99,0% del Mean(Task) y un 100,0% del Mean(Type) respecto al modelo base de 268,1M, y superandolo en Retrieval, PairClassification y Summarization. Es, por tanto, una opcion competitiva dentro de la categoria sub-250M, donde el referente previo era codefuse-ai/F2LLM-v2-160M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3TextModel (transformer, encoder de texto) |
| Parametros totales | 249.850.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16), tamano de repo 0,5 GB |
| Dimension de embedding | 640 |
| Pooling | ultimo token + normalizacion L2 |
| Libreria | sentence-transformers >= 6.0.0 |
| trust_remote_code | False |
| Modelo base | microsoft/harrier-oss-v1-270m |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia Gemma3TextModel, heredado del checkpoint microsoft/harrier-oss-v1-270m (268,1M de parametros) y reducido/ajustado hasta 249,85M. La salida se obtiene mediante pooling por ultimo token seguido de normalizacion L2, lo que produce embeddings de 640 dimensiones listos para similitud coseno. No utiliza kernels personalizados ni requiere codigo remoto, lo que simplifica su integracion en pipelines estandar de Hugging Face y en text-embeddings-inference.

La calibracion del ajuste fino se realizo con corpus publicos de dominio general en ingles: WikiText-2, el split de entrenamiento de MultiNLI, el split de entrenamiento de AI2-ARC y el split de entrenamiento de BoolQ. La model card declara una separacion estricta respecto al benchmark (0% de solapamiento con cualquier tarea, consulta, corpus o split de evaluacion de MTEB(eng, v2)). El modelo admite instrucciones en la consulta mediante el prefijo "Instruct: ...\nQuery: ...", mecanismo verificado con el runner InstructSentenceTransformerModel de mteb. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature-extraction) con vectores de 640 dimensiones y normalizacion L2.
- Seguimiento de instrucciones en la consulta (formato "Instruct: ... Query: ...") para orientar la tarea de recuperacion.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para documentos extensos en indexacion.
- Evaluado en las 41 tareas de MTEB(eng, v2): clasificacion, clustering, pair classification, reranking, retrieval, STS y summarization.
- Compatible con text-embeddings-inference y con endpoints compatibles (tag endpoints_compatible).
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni vision, ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos de hasta 32.768 tokens por fragmento y recuperar pasajes relevantes mediante similitud coseno con el prefijo instructivo de consulta; el modelo obtiene 54,27 en Retrieval en MTEB(eng, v2), por encima del base.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de chunks de conocimiento para alimentar un LLM generativo, aprovechando el contexto de 32K para reducir la fragmentacion excesiva.
- Deduplicacion y clustering de contenidos: agrupar noticias, tickets o resenas por similitud semantica; el modelo puntua 52,19 en Clustering y 83,40 en Classification.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas para enrutar tickets de soporte o moderar contenido, sin entrenar un clasificador adicional.
- Reranking de resultados de busqueda: reordenar candidatos recuperados por un motor lexico combinando similitud de query y documento; el modelo obtiene 45,59 en Reranking.
- Deteccion de similitud entre pares de frases: sistemas de comparacion de preguntas duplicadas, matching de CV con ofertas o verificacion de equivalencia semantica; puntua 83,79 en PairClassification.
- Resumen extractivo basado en similitud: seleccionar oraciones mas cercanas al documento de referencia; el modelo obtiene 32,19 en Summarization, el mejor de su comparativa.
- Despliegue en entornos con recursos limitados: al estar por debajo de 250M de parametros y pesar 0,5 GB en bfloat16, puede servirse en CPU o en GPU de gama media para cargas de embeddings de alto volumen.

## Benchmarks y rendimiento

Resultados oficiales en MTEB(eng, v2) (41 tareas, mteb 2.28.6):

| Modelo | Parametros | Tier | Mean (Task) | Mean (Type) | Retrieval (10) | STS (9) | PairCls (3) |
|---|---|---|---|---|---|---|---|
| microsoft/harrier-oss-v1-270m (base) | 268,1M | >250M | 67,77 | 62,09 | 53,90 | 83,53 | 83,44 |
| Axiomorph-Harrier-250M-v1 | 249,85M | <250M | 67,09 | 62,09 | 54,27 | 83,18 | 83,79 |
| codefuse-ai/F2LLM-v2-160M | 159,2M | <250M | 65,97 | 60,85 | 49,33 | 80,76 | 82,08 |

Desglose por categoria de MTEB(eng, v2):

| Categoria | Tareas | Axiomorph-Harrier-250M-v1 | harrier-oss-v1-270m | F2LLM-v2-160M |
|---|---|---|---|---|
| Classification | 8 | 83,40 | 86,11 | 87,37 |
| Clustering | 8 | 52,19 | 53,57 | 52,55 |
| PairClassification | 3 | 83,79 | 83,44 | 82,08 |
| Reranking | 2 | 45,59 | 45,73 | 45,26 |
| Retrieval | 10 | 54,27 | 53,90 | 49,33 |
| STS | 9 | 83,18 | 83,53 | 80,76 |
| Summarization | 1 | 32,19 | 28,31 | 28,63 |
| Mean (Task) | 41 | 67,09 | 67,77 | 65,97 |
| Mean (Type) | 7 | 62,09 | 62,09 | 60,85 |

Retencion declarada respecto al base: 99,0% en Mean(Task) y 100,0% en Mean(Type). Mejora al base en Retrieval (+0,37), PairClassification (+0,35) y Summarization (+3,88); empeora en Classification (-2,71), Clustering (-1,38), Reranking (-0,14) y STS (-0,35).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en bfloat16 (pesos) mas el overhead de activaciones y del runtime; en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para cargas por lotes moderadas.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: sentence-transformers >= 6.0.0, text-embeddings-inference (tag endpoints_compatible), transformers con Gemma3TextModel, y servidores de embeddings compatibles con el formato estandar de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean (Task) MTEB(eng, v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Harrier-250M-v1 | 249,85M | 32.768 | 67,09 | MIT | Hugging Face, safetensors, sentence-transformers |
| microsoft/harrier-oss-v1-270m | 268,1M | no disponible en la informacion | 67,77 | MIT | Hugging Face |
| codefuse-ai/F2LLM-v2-160M | 159,2M | no disponible en la informacion | 65,97 | no disponible en la informacion | Hugging Face |

La comparativa muestra que Axiomorph-Harrier-250M-v1 se situa entre el base de Microsoft (mayor puntuacion global pero por encima de 250M) y F2LLM-v2-160M (mas pequeno y con menor rendimiento global), con ventaja especifica en Retrieval y Summarization frente a ambos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue en la informacion disponible.
- Es un modelo de embeddings, no generativo: no debe emplearse para generacion de texto, razonamiento ni tareas de agente.
- Riesgo de alucinacion no aplica en sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion y clasificacion; conviene validar umbrales en el dominio concreto.
- La evaluacion se limita a MTEB(eng, v2); el rendimiento en dominios especializados (legal, medico, codigo) no esta documentado.
- El ajuste se realizo sobre corpus generales (WikiText-2, MultiNLI, AI2-ARC, BoolQ); puede haber sesgos heredados de esos datasets y del modelo base.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datos de calibracion pueden tener sus propias condiciones que conviene revisar.
- El numero de descargas (43) y likes (0) es bajo, por lo que la validacion independiente de la comunidad es escasa.
- No se documentan tasas de error, latencia ni throughput en produccion; deben medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Harrier-250M-v1
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Benchmark hub del autor: https://github.com/axiomorph-research/benchmarks/tree/main/embeddings
- Contacto de evaluacion: evals@axiomorph-research.org
- Suite MTEB: https://github.com/embeddings-benchmark/mteb
