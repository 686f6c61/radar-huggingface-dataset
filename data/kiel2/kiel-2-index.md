# kiel2/Kiel-2-Index

## Resumen

Kiel-2-Index es un modelo de embeddings densos para recuperacion y similitud semantica, publicado en Hugging Face por el usuario kiel2. Se presenta como un fine-tuning de BAAI/bge-large-en-v1.5, un backbone BERT de tipo encoder, y se distribuye con la libreria sentence-transformers. Su proposito es mapear frases y parrafos a un espacio vectorial denso de 1024 dimensiones, optimizado para tareas de recuperacion empresarial y similitud semantica entre dominios.

El modelo cuenta con 335.141.888 parametros y una longitud maxima de secuencia de 512 tokens. La arquitectura declarada en la model card es un pipeline SentenceTransformer compuesto por un BertModel para extraccion de caracteristicas, una capa de pooling en modo CLS y una normalizacion final, con similitud coseno como funcion de comparacion. El repositorio ocupa 2,7 GB y se actualizo por ultima vez en diciembre de 2026.

Su relevancia es limitada en el ecosistema actual: acumula 8 descargas y 0 likes, no declara licencia ni idiomas soportados, y la model card no aporta informacion sobre datos de entrenamiento ni resultados de evaluacion. Debe tratarse como un modelo experimental o de nicho, no como una alternativa consolidada a los embedders de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) dentro de pipeline SentenceTransformer: BertModel + Pooling CLS + Normalize |
| Parametros totales | 335.141.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base es en ingles) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Dimension de salida | 1024 |
| Funcion de similitud | Similitud coseno |
| Modelo base | BAAI/bge-large-en-v1.5 |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

La arquitectura es la de un encoder BERT clasico adaptado a generacion de embeddings. El pipeline declarado en la model card consta de tres modulos: un Transformer con tarea de feature-extraction sobre BertModel que devuelve last_hidden_state, una capa de Pooling con dimension de embedding 1024 en modo CLS (include_prompt activado) y una capa Normalize. El resultado es un vector normalizado de 1024 dimensiones por texto de entrada, comparable mediante producto escalar o similitud coseno.

El modelo es un fine-tuning de BAAI/bge-large-en-v1.5, segun los metadatos del Hub. No se ha publicado informacion sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de aprendizaje contrastivo, RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica referencia metodologica es la cita a Sentence-BERT (Reimers y Gurevych, EMNLP 2019, arXiv:1908.10084).

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para frases y parrafos de hasta 512 tokens.
- Similitud semantica entre textos mediante similitud coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre corpus de documentos.
- Extraccion de caracteristicas (feature-extraction) a nivel de secuencia.
- Compatibilidad con la libreria sentence-transformers y con text-embeddings-inference.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es exclusivamente un modelo de embeddings.
- No se documenta soporte multilingue; el modelo base es en ingles.

## Casos de uso

- Busqueda semantica en bases documentales: el modelo indexa documentos como vectores de 1024 dimensiones y permite recuperar los mas similares a una consulta mediante similitud coseno, adecuado para corpus en ingles de hasta 512 tokens por fragmento.
- Sistemas de preguntas y respuestas extractivas (RAG): genera embeddings de los fragmentos de un corpus para alimentar un recuperador denso que selecciona contexto relevante antes de pasarlo a un modelo generativo.
- Deduplicacion y agrupacion de documentos: permite detectar textos casi identicos o agrupar documentos por tematica comparando sus embeddings, util en limpieza de datasets y gestion documental.
- Clasificacion de texto por similitud a prototipos: se calculan embeddings de frases etiquetadas y se asigna a cada nuevo texto la clase cuyo prototipo tenga mayor similitud coseno, sin necesidad de reentrenar un clasificador.
- Sistemas de recomendacion basados en contenido: se vectorizan descripciones de articulos o contenidos y se recomiendan los mas proximos al perfil del usuario.
- Filtrado de spam o moderacion por similitud: comparar mensajes entrantes con un conjunto de ejemplos etiquetados de spam o contenido no deseado para priorizar revision.
- Evaluacion de similitud entre pares de frases: util en tareas de parafraseo, deteccion de duplicados en bases de conocimiento o validacion de traducciones en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, BEIR, MMLU ni de ninguna otra evaluacion, y tampoco se aportan comparaciones con el modelo base BAAI/bge-large-en-v1.5.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,3 GB solo para pesos (335M parametros x 4 bytes), mas memoria para activaciones; en la practica, entre 2 y 3 GB para lotes pequenos con secuencias de 512 tokens.
- En fp16/bf16: aproximadamente 0,7 GB de pesos, con un total practico de 1,5 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A10, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo esta sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (etiqueta presente en el Hub), endpoints de Hugging Face; no se documenta soporte de GGUF ni de llama.cpp/Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Index | 335M | 512 tokens | 1024 | No disponible | Hugging Face (kiel2/Kiel-2-Index) |
| BAAI/bge-large-en-v1.5 | 335M | 512 tokens | 1024 | MIT (segun el modelo base) | Hugging Face (BAAI/bge-large-en-v1.5) |
| BAAI/bge-base-en-v1.5 | 109M | 512 tokens | 768 | MIT (segun el modelo base) | Hugging Face (BAAI/bge-base-en-v1.5) |
| intfloat/e5-large-v2 | 335M | 512 tokens | 1024 | MIT (segun el modelo base) | Hugging Face (intfloat/e5-large-v2) |

Kiel-2-Index comparte arquitectura, tamano y dimension de salida con su modelo base BAAI/bge-large-en-v1.5, del que es un fine-tuning. No se han publicado metricas que permitan afirmar que mejore al modelo base; la ausencia de licencia declarada y de evaluaciones publicas lo situa en desventaja frente a alternativas consolidadas como bge-large-en-v1.5 o e5-large-v2, que cuentan con licencias permisivas y resultados publicados en MTEB.

## Limitaciones y advertencias

- Licencia no disponible: no se puede verificar si el uso comercial esta permitido; en produccion habria que contactar con el autor o asumir el riesgo legal.
- Idiomas no declarados: el modelo base es en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Ventana de contexto limitada a 512 tokens: los documentos largos deben fragmentarse, lo que puede perder contexto entre fragmentos.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir similitudes erroneas en dominios muy alejados del corpus de entrenamiento del modelo base.
- Sesgos: al derivar de BAAI/bge-large-en-v1.5, hereda los sesgos de los datos de entrenamiento de dicho modelo, no documentados en esta ficha.
- Sin resultados de benchmarks publicados: no hay evidencia objetiva de que el fine-tuning mejore al modelo base; conviene evaluarlo en el dominio concreto antes de adoptarlo.
- Popularidad minima (8 descargas, 0 likes): no hay comunidad ni soporte que permita validar su calidad o resolver problemas.
- Model card con afirmaciones de marketing ("flagship, high-performance") sin datos que las respalden; no debe tomarse como indicador de rendimiento.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni razonamiento; solo para embeddings y similitud.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Index
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
