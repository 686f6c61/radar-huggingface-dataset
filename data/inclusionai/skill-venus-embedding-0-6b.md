# inclusionAI/Skill-Venus-Embedding-0.6B

## Resumen

Skill-Venus-Embedding-0.6B es un modelo de embeddings densos desarrollado por inclusionAI (Venus Team) para la búsqueda de habilidades (skills) orientada a agentes. Se trata de un fine-tuning de Qwen3-Embedding-0.6B que genera vectores de 1.024 dimensiones y está diseñado para recuperar la skill adecuada tanto a partir de las consultas que un agente emite durante la ejecución de una tarea como de peticiones completas del usuario.

El problema que resuelve es concreto: en sistemas agénticos con catálogos amplios de herramientas o skills, el agente necesita localizar la habilidad correcta en mitad de un flujo multi-paso. Los embeddings de propósito general no capturan bien esa semántica operativa. Skill-Venus se entrena con trazas reales de ejecución de agentes, combinando señales de relevancia, uso efectivo en la siguiente acción y progreso observable en la tarea.

Con 595.776.512 parámetros reales (según safetensors) y licencia Apache 2.0, es un modelo compacto y desplegable en hardware modesto. Frente a Qwen3-Embedding-0.6B, el autor reporta mejoras absolutas de Recall@5 de 9,94% en SkillBench-Venus-S y 25,28% en SkillRet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card referencia `content_max_length` en `retrieval_config.json`, sin valor publicado) |
| Dimension de embedding | 1.024 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia documentada en float32 y bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (>=5.3 segun la model card) |
| Pipeline | feature-extraction |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un transformer denso de tipo encoder para extraccion de features, y se afina para recuperacion densa de skills. La salida se obtiene tomando el ultimo estado oculto del ultimo token, aplicando normalizacion L2, lo que produce un vector de 1.024 dimensiones apto para similitud coseno.

El entrenamiento combina dos fuentes: por un lado, pares consulta-skill extraidos de trazas de ejecucion de agentes, donde la utilidad de una skill se identifica mediante tres senales (relevancia respecto a la consulta, uso en las acciones siguientes del agente y progreso observable en la tarea); por otro, el conjunto de entrenamiento de SkillRet. Se emplea perdida contrastiva con enmascaramiento de positivos conocidos, de modo que estos nunca se traten como negativos. Las skills se serializan con el formato `name | description | body`, eliminando el front matter YAML del cuerpo, y las consultas se prefijan con una instruccion definida en `retrieval_config.json`.

## Capacidades

- Generacion de embeddings de texto de 1.024 dimensiones para recuperacion densa.
- Busqueda de skills a partir de consultas emitidas por un agente durante la ejecucion de una tarea.
- Busqueda de skills a partir de peticiones completas del usuario.
- Recuperacion semantica sobre catalogos de habilidades serializadas como `name | description | body`.
- Puntuacion por similitud coseno tras normalizacion L2.
- Compatible con text-embeddings-inference y endpoints compatibles (segun tags del repositorio).
- Soporte de inferencia en CPU y GPU (float32 en CPU, autocast bfloat16 en CUDA segun el ejemplo oficial).
- No dispone de tool calling, generacion de texto, razonamiento generativo ni capacidades multimodales: es exclusivamente un modelo de embeddings.

## Casos de uso

- Enrutamiento de skills en agentes autonomos: durante un flujo multi-paso, el agente emite una consulta intermedia y el modelo recupera las skills candidatas del catalogo; su entrenamiento con trazas de ejecucion lo hace adecuado para este escenario frente a embeddings genericos.
- Seleccion de herramientas en asistentes de codigo: dado un catalogo de utilidades (perfilado, indexacion SQL, linting), el modelo empareja la necesidad expresada en lenguaje natural con la skill correcta, como muestra el ejemplo oficial sobre depuracion de fugas de memoria en Python.
- Recuperacion sobre documentacion operativa: indexar runbooks, playbooks y procedimientos internos serializados como skills y recuperar el mas relevante para una incidencia descrita por el usuario.
- Construccion de indices de skills a gran escala: al ser un modelo de 0,6B, permite precalcular embeddings de catalogos extensos con coste de computo contenido y almacenarlos en un indice vectorial.
- Filtrado previo en pipelines RAG agenticos: usar el modelo como primera etapa de recuperacion para reducir el numero de skills que se inyectan en el prompt del LLM, ahorrando contexto.
- Sistemas de recomendacion de automatizaciones: sugerir al usuario que skill o integracion encaja con la tarea que esta describiendo, a partir de la peticion completa.
- Evaluacion y benchmarking interno de catalogos de herramientas: comparar la calidad de recuperacion de distintas representaciones de skills (descripcion, cuerpo, formato) usando el modelo como recuperador de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (medias macro en porcentaje):

| Modelo | SkillBench-Venus-S Hit@5 | SkillBench-Venus-S Recall@5 | SkillBench-Venus-S nDCG@5 | SkillRet Hit@5 | SkillRet Recall@5 | SkillRet nDCG@5 |
|---|---:|---:|---:|---:|---:|---:|
| BM25 | 50,90 | 29,45 | 34,98 | 48,70 | 35,96 | 32,53 |
| Qwen3-Embedding-0.6B | 44,20 | 23,11 | 27,48 | 77,89 | 59,76 | 56,99 |
| Qwen3-Embedding-4B | 44,80 | 23,37 | 27,40 | 77,62 | 59,79 | 56,41 |
| Qwen3-Embedding-8B | 46,40 | 24,47 | 28,55 | 79,96 | 61,60 | 59,00 |
| SkillRouter-Embedding-0.6B | 34,90 | 16,63 | 20,36 | 88,87 | 71,65 | 69,51 |
| SkillRep-Embedding-0.6B | 42,10 | 21,95 | 26,18 | 88,30 | 70,98 | 68,38 |
| SkillRet-Embedding-0.6B | 45,00 | 24,49 | 28,76 | 91,69 | 80,38 | 76,98 |
| R3-Embedding-0.6B | 45,00 | 23,84 | 27,97 | 94,19 | 83,43 | 80,38 |
| Skill-Venus-Embedding-0.6B | 55,90 | 33,05 | 38,50 | 93,53 | 85,04 | 80,89 |

Skill-Venus lidera SkillBench-Venus-S en las tres metricas y SkillRet en Recall@5 y nDCG@5, aunque R3-Embedding-0.6B obtiene mejor Hit@5 en SkillRet (94,19 frente a 93,53).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en float16/bfloat16 y unos 2,4 GB en float32 para los pesos; el pico real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100, H100 o L40S para indexacion masiva con alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares; tambien en CPU para cargas ligeras.
- Opciones de despliegue: transformers (referencia oficial), text-embeddings-inference (soportado segun tags), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | SkillBench-Venus-S Recall@5 | SkillRet Recall@5 | Licencia |
|---|---|---:|---:|---:|---|
| Skill-Venus-Embedding-0.6B | 0,6B | 1.024 | 33,05 | 85,04 | Apache 2.0 |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | 23,11 | 59,76 | Apache 2.0 |
| SkillRet-Embedding-0.6B | 0,6B | no disponible | 24,49 | 80,38 | no disponible |
| R3-Embedding-0.6B | 0,6B | no disponible | 23,84 | 83,43 | no disponible |
| Qwen3-Embedding-8B | 8B | no disponible | 24,47 | 61,60 | Apache 2.0 |

Frente a Qwen3-Embedding-8B, Skill-Venus ofrece mejor Recall@5 en ambos benchmarks con un 7,5% de los parametros, si bien esta especializado en recuperacion de skills y no en recuperacion generalista.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado para busqueda de skills; su rendimiento en tareas de recuperacion general (preguntas y respuestas, documentos largos) no esta documentado y podria ser inferior a embeddings generalistas.
- Dependencia del formato: requiere serializar las skills como `name | description | body` sin front matter YAML y prefijar las consultas con la instruccion de `retrieval_config.json`; ignorar esta convencion degrada la calidad de recuperacion.
- Longitud de contexto no publicada: la truncacion se controla con `content_max_length`, pero no se especifica el valor; skills muy largas pueden quedar truncadas.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue no esta verificado en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero puede producir recuperaciones erroneas con alta similitud coseno; conviene validar el ranking con umbrales o reranking.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen3-Embedding-0.6B hereda los sesgos de sus datos de entrenamiento, no detallados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.
- Madurez: repositorio creado en noviembre de 2026 con 1.289 descargas; el ecosistema de herramientas (vLLM, llama.cpp) no esta documentado para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B
- Repositorio de codigo: https://github.com/inclusionAI/Skill-Venus
- Guia de evaluacion de recuperacion: https://github.com/inclusionAI/Skill-Venus/tree/main/evaluation/search
- Paper (arXiv): https://arxiv.org/pdf/2611.38132
- Paper en Hugging Face: https://huggingface.co/papers/2611.38132
- Dataset: https://huggingface.co/datasets/inclusionAI/skill-venus-data
- Benchmarks del dataset: https://huggingface.co/datasets/inclusionAI/skill-venus-data/blob/main/benchmarks/README.md#skillbench-venus-s
- Dataset SkillRet: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/skill-venus
- Coleccion en ModelScope: https://modelscope.cn/collections/inclusionAI/Skill-Venus
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
