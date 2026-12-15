# axiomorph-research/Axiomorph-Harrier-250M-v1

## Resumen

Axiomorph-Harrier-250M-v1 es un modelo de embeddings de texto en ingles desarrollado por axiomorph-research, obtenido mediante ajuste fino del modelo base microsoft/harrier-oss-v1-270m (MIT). Con 249.850.496 parametros, produce representaciones densas de 640 dimensiones con una ventana de contexto de 32.768 tokens, lo que lo situa en la categoria de modelos compactos de menos de 250 millones de parametros orientados a recuperacion de informacion y similitud semantica.

El modelo resuelve el problema de generar embeddings de alta calidad para tareas de recuperacion, clasificacion, agrupamiento y similitud semantica en ingles, manteniendo un tamano reducido que permite desplegarlo en hardware modesto. Su relevancia radica en que, segun la model card, conserva el 99,0 % del rendimiento medio por tarea y el 100,0 % del rendimiento medio por tipo respecto al modelo base de 268,1 millones de parametros, superandolo ademas en recuperacion, clasificacion de pares y sumarizacion, todo ello dentro del umbral de <250M parametros.

La arquitectura subyacente es Gemma3TextModel (transformer), con pooling de ultimo token y normalizacion L2, empaquetado en safetensors en bfloat16 y compatible con sentence-transformers y text-embeddings-inference sin necesidad de codigo remoto ni kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3TextModel (transformer) |
| Parametros totales | 249.850.496 (249,85M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |
| Dimension del embedding | 640 |
| Pooling | ultimo token + normalizacion L2 |
| Libreria | sentence-transformers |
| Modelo base | microsoft/harrier-oss-v1-270m |
| Tamano del repositorio | 0,5 GB |
| Trust remote code | No (trust_remote_code=False) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Gemma3TextModel, heredada del checkpoint base microsoft/harrier-oss-v1-270m. La extraccion de caracteristicas se realiza mediante pooling de ultimo token seguido de normalizacion L2, generando vectores de 640 dimensiones adecuados para similitud coseno. El modelo esta disenado para seguir instrucciones de tarea (instruction-following embedding), de modo que las consultas pueden prefijarse con una instruccion tipo "Instruct: ..." antes del texto a codificar.

Segun la model card, la calibracion del modelo utilizo exclusivamente corpus publicos de dominio general en ingles (WikiText-2, MultiNLI train, AI2-ARC train y BoolQ train), con un 0 % de solapamiento con las tareas, consultas, corpus o particiones de evaluacion de MTEB(eng, v2). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature-extraction) con vectores de 640 dimensiones normalizados L2.
- Seguimiento de instrucciones de tarea mediante prefijos "Instruct:" en las consultas.
- Procesamiento de secuencias largas de hasta 32.768 tokens.
- Compatibilidad directa con sentence-transformers y text-embeddings-inference.
- Evaluado en las 41 tareas oficiales de MTEB(eng, v2) con el runner InstructSentenceTransformerModel.
- No se documentan capacidades de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica y recuperacion aumentada (RAG): el modelo codifica consultas y pasajes en un espacio de 640 dimensiones con contexto de 32.768 tokens, lo que permite indexar documentos largos sin truncamiento agresivo y recuperar fragmentos relevantes mediante similitud coseno.
- Clasificacion de texto por similitud: en tareas de clasificacion cero-shot o few-shot, se comparan embeddings de documentos con embeddings de etiquetas o prototipos, aprovechando el rendimiento de 83,40 en la categoria Classification de MTEB(eng, v2).
- Deduplicacion y agrupamiento de documentos: el modelo obtiene 52,19 en Clustering, adecuado para agrupar noticias, tickets o registros similares sin etiquetas previas.
- Clasificacion de pares y deteccion de parafrasis: con 83,79 en PairClassification, puede usarse para verificar si dos frases son equivalentes o contradictorias en sistemas de moderacion o control de calidad.
- Reranking de resultados de busqueda: con 45,59 en Reranking, sirve como etapa de reordenacion sobre candidatos recuperados por un buscador lexico o vectorial previo.
- Sistemas de recomendacion basados en contenido: los embeddings de descripciones de productos o articulos permiten calcular similitud entre items y generar recomendaciones sin entrenamiento supervisado adicional.
- Analisis de similitud semantica en pipelines de evaluacion: con 83,18 en STS, es util para medir equivalencia entre respuestas generadas y referencias en evaluacion automatica de sistemas.

## Benchmarks y rendimiento

Resultados oficiales en MTEB(eng, v2), 41 tareas (segun la model card):

| Modelo | Parametros | Mean (Task) | Mean (Type) | Retrieval (10) | STS (9) | PairCls (3) |
|---|---|---|---|---|---|---|
| microsoft/harrier-oss-v1-270m (base) | 268,1M | 67,77 | 62,09 | 53,90 | 83,53 | 83,44 |
| Axiomorph-Harrier-250M-v1 | 249,85M | 67,09 | 62,09 | 54,27 | 83,18 | 83,79 |
| codefuse-ai/F2LLM-v2-160M | 159,2M | 65,97 | 60,85 | 49,33 | 80,76 | 82,08 |

Desglose por categoria (MTEB(eng, v2)):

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

La model card indica una retencion del 99,0 % en Mean(Task) y del 100,0 % en Mean(Type) respecto al modelo base, con mejoras en Retrieval, PairClassification y Summarization.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en bfloat16 para los pesos (249,85M parametros); con overhead de activaciones y contexto de 32.768 tokens, el consumo real sera mayor, aunque no se proporcionan cifras exactas en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, asi como en A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, dado el tamano de 0,5 GB en bfloat16.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean (Task) MTEB(eng, v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Harrier-250M-v1 | 249,85M | 32.768 | 67,09 | MIT | Hugging Face (sentence-transformers) |
| microsoft/harrier-oss-v1-270m | 268,1M | no disponible | 67,77 | MIT | Hugging Face |
| codefuse-ai/F2LLM-v2-160M | 159,2M | no disponible | 65,97 | no disponible en la informacion | Hugging Face |

El modelo de Axiomorph se situa dentro del umbral de <250M parametros, con rendimiento cercano al base de 268,1M y superior a F2LLM-v2-160M en Mean(Task) y Mean(Type), destacando especialmente en Retrieval (54,27 frente a 49,33 de F2LLM) y Summarization (32,19 frente a 28,63).

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento multilingue.
- El rendimiento en Classification (83,40) y Clustering (52,19) es inferior al del modelo base y al de F2LLM-v2-160M en clasificacion, por lo que conviene validar en la tarea concreta antes de sustituir el base.
- Riesgo de alucinacion no aplica directamente por ser un modelo de embeddings, pero la calidad de recuperacion depende de la instruccion de tarea empleada y del dominio; el modelo fue calibrado con corpus de dominio general.
- La ventana de 32.768 tokens puede degradar la calidad de representacion en documentos muy largos si la informacion relevante queda diluida en el pooling de ultimo token.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de copyright y la licencia.
- Requiere prefijos de instruccion ("Instruct: ...") para obtener el rendimiento reportado en tareas de recuperacion; su omision puede reducir la calidad.
- No se documentan cuantizaciones oficiales ni resultados de latencia/throughput; en produccion habra que medir el rendimiento real en el hardware objetivo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Harrier-250M-v1
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Benchmark hub: https://github.com/axiomorph-research/benchmarks/tree/main/embeddings
- Contacto: evals@axiomorph-research.org
- MTEB: https://github.com/embeddings-benchmark/mteb
- Modelo comparable: https://huggingface.co/codefuse-ai/F2LLM-v2-160M (referenciado en la model card)
