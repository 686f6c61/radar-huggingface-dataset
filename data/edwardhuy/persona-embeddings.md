# EdwardHuy/persona-embeddings

## Resumen

Fishstick Belgian Persona Embeddings es un modelo de embeddings de frases (sentence-similarity) desarrollado por Ward Huybrechts y Raphael Hermans (repositorio EdwardHuy) para la asignatura Advanced Natural Language Processing. Parte de Qwen/Qwen3-Embedding-0.6B, al que se le aplica un ajuste fino con LoRA sobre consultas sinteticas del tipo "Iemand die..." / "Someone who..." generadas para el conjunto de datos NVIDIA Nemotron-Personas-Belgium. Los adaptadores LoRA se fusionan en los pesos, de modo que cada carpeta resultante es un modelo Sentence Transformers convencional.

El modelo resuelve un problema concreto: recuperar personas a partir de descripciones breves de sus intereses, trabajo o trayectoria, tanto buscando el perfil completo de una persona (query-to-profile) como buscando otras descripciones de la misma persona (query-to-query). Se distribuye en dos carpetas separadas, `nl/` para neerlandes y `en/` para ingles, entrenadas y evaluadas de forma independiente, sin mezcla entre idiomas.

Con 0,6 mil millones de parametros, 1024 dimensiones de embedding, pooling del ultimo token y normalizacion L2, es un modelo ligero y desplegable en hardware modesto. Su relevancia actual radica en que cubre un nicho poco atendido: busqueda semantica de personas en neerlandes, un idioma con escasa cobertura en modelos de embeddings especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-Embedding-0.6B con LoRA fusionado) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2304 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl), ingles (en) |
| Licencia | cc-by-4.0 y apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Pooling | ultimo token, normalizacion L2 |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2,4 GB |
| Datasets de entrenamiento | EdwardHuy/persona-queries, nvidia/Nemotron-Personas-Belgium |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-Embedding-0.6B, un transformer encoder de 0,6 mil millones de parametros que produce embeddings de 1024 dimensiones mediante pooling del ultimo token y normalizacion L2. Sobre esta base se aplica un ajuste fino con LoRA (Low-Rank Adaptation) que posteriormente se fusiona en los pesos, por lo que el resultado final es un modelo estandar de Sentence Transformers sin adaptadores separados en tiempo de inferencia.

El entrenamiento utiliza el dataset EdwardHuy/persona-queries, que contiene, por cada persona y por idioma, tres consultas cortas y un perfil completo de persona. Las personas se dividen por hash de su UUID, con la misma particion para neerlandes e ingles, de modo que ninguna persona ni su traduccion cruza entre conjuntos. La funcion objetivo combina una perdida contrastiva query-to-query con una perdida contrastiva query-to-profile, sumadas. Los dos idiomas se entrenaron y evaluaron por separado, cada uno solo con las consultas y perfiles de su propio idioma. Se definen dos prompts de instruccion (query y same_person) que se anteponen al texto de entrada segun el caso de uso. Un detalle tecnico relevante: durante el entrenamiento las entradas terminaban en `<|endoftext|><|im_end|>` y el embedding corresponde al estado oculto de ese token final; los tokenizers del repositorio anaden ambos tokens para reproducir el setup, y usar el tokenizer original de Qwen3-Embedding produciria embeddings distintos.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (retrieval).
- Busqueda query-to-profile: dada una descripcion breve de una persona, recupera su perfil completo.
- Busqueda query-to-query: dada una descripcion breve, recupera otras descripciones de la misma persona.
- Soporte bilingue separado: neerlandes (`nl/`) e ingles (`en/`), cada uno con su propio modelo entrenado.
- Instrucciones especificas mediante prompt_name (`query` y `same_person`) para alinear la entrada con el objetivo de recuperacion.
- Compatible con la libreria sentence-transformers y con la API de transformers (uso manual con AutoModel y AutoTokenizer).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es exclusivamente un modelo de extraccion de caracteristicas y similitud de frases.

## Casos de uso

- Busqueda de personas en directorios internos: dado un texto como "Iemand die geniet van melancholieke romans en solitaire wandelingen in de polders", el modelo recupera perfiles completos de personas cuyos intereses coinciden, gracias a la recuperacion query-to-profile entrenada con la perdida contrastiva correspondiente.
- Deduplicacion de registros de personas: para detectar si dos descripciones breves corresponden a la misma persona, se usa el prompt `same_person` en ambos lados y se compara la similitud coseno de los embeddings de 1024 dimensiones.
- Sistemas de recomendacion social o de networking: indexar perfiles de personas en una base vectorial y consultar con descripciones libres en neerlandes o ingles para sugerir contactos afines.
- Enriquecimiento de bases de datos de RRHH o CRM: normalizar y agrupar descripciones heterogeneas de candidatos o clientes mediante similitud semantica sobre embeddings normalizados L2.
- Recuperacion aumentada (RAG) sobre documentos con descripciones de personas: usar el modelo como retriever en pipelines de busqueda semantica cuando los documentos son perfiles o biografias en neerlandes o ingles.
- Evaluacion de calidad de datos sinteticos: comparar consultas sinteticas generadas contra perfiles de referencia del dataset Nemotron-Personas-Belgium para medir cobertura y coherencia de las descripciones.
- Clasificacion y clustering de perfiles: agrupar personas por afinidad de intereses o trayectoria profesional calculando distancias entre embeddings, util para segmentacion de audiencias.

## Benchmarks y rendimiento

Los resultados publicados en la model card son metricas de recuperacion MRR@10 sobre los conjuntos de evaluacion propios:

| Carpeta | Idioma | Ejecucion de entrenamiento | Objetivo | q2d MRR@10 | q2q MRR@10 |
|---|---|---|---|---:|---:|
| `nl/` | Neerlandes | qwen-lora-mixed-nl-seed42 | contrastiva query-to-query + query-to-profile | 0,811 | 0,031 |
| `en/` | Ingles | qwen-lora-mixed-en-seed42 | contrastiva query-to-query + query-to-profile | 0,858 | 0,052 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible. Los valores q2q MRR@10 son notablemente bajos en ambos idiomas, lo que indica que la tarea query-to-query es considerablemente mas dificil que la query-to-profile.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6 mil millones de parametros, la inferencia en bfloat16 requiere aproximadamente 1,2-1,5 GB de VRAM; en fp32, alrededor de 2,4 GB. El repositorio completo ocupa 2,4 GB porque incluye las dos carpetas de idioma.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4070, RTX 4090 o incluso GPUs con 4-6 GB de VRAM pueden ejecutar el modelo. En entornos de servidor, A100 o H100 son innecesarias pero compatibles.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM, y tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: sentence-transformers (recomendado, con soporte de prompt_name), transformers (AutoModel + AutoTokenizer con pooling manual del ultimo token), y despliegue como endpoint compatible de Hugging Face. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer estandar de 0,6B podria adaptarse.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota de despliegue: usar `snapshot_download` con `allow_patterns` para descargar solo la carpeta del idioma deseado y reducir el almacenamiento a la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EdwardHuy/persona-embeddings (`nl/`) | 0,6B | 2304 tokens | nl | cc-by-4.0 / apache-2.0 | Ajuste LoRA especifico para personas en neerlandes; q2d MRR@10 0,811 |
| EdwardHuy/persona-embeddings (`en/`) | 0,6B | 2304 tokens | en | cc-by-4.0 / apache-2.0 | Ajuste LoRA especifico para personas en ingles; q2d MRR@10 0,858 |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible en la informacion proporcionada | multilingue | no disponible en la informacion proporcionada | Modelo base sin ajuste para personas; no se han publicado metricas comparativas en esta ficha |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos de embeddings de ~0,6B para recuperacion) no esta disponible en la informacion proporcionada, salvo la referencia al modelo base Qwen3-Embedding-0.6B.

## Limitaciones y advertencias

- Los dos modelos estan entrenados y evaluados solo en su propio idioma: `nl/` no fue entrenado ni evaluado en ingles y viceversa. Usar la carpeta equivocada degradara la recuperacion.
- El rendimiento query-to-query es bajo (MRR@10 de 0,031 en neerlandes y 0,052 en ingles), por lo que la busqueda entre descripciones breves de la misma persona no es fiable para produccion sin validacion adicional.
- El modelo esta especializado en personas belgas y en el dominio del dataset Nemotron-Personas-Belgium; su generalizacion a otras poblaciones, dominios o estilos de descripcion no esta documentada.
- Riesgo de sesgos: los datos de entrenamiento son sinteticos y derivados de un dataset de personas de Belgica, lo que puede introducir sesgos demograficos o culturales propios del dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver coincidencias semanticas espurias cuando las descripciones son ambiguas.
- Restricciones de licencia: el modelo declara dos licencias (cc-by-4.0 y apache-2.0); conviene verificar que licencia aplica a cada componente (pesos base frente a adaptadores) antes de uso comercial.
- Caveat tecnico critico: si se combinan estos pesos con el tokenizer original de Qwen3-Embedding en lugar de los tokenizers del repositorio, los embeddings no coinciden con el setup de entrenamiento porque falta el token `<|im_end|>` final.
- Los prompts `query` y `same_person` son parte del setup de entrenamiento y evaluacion; omitirlos o cambiarlos altera el comportamiento del modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EdwardHuy/persona-embeddings
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de consultas: https://huggingface.co/datasets/EdwardHuy/persona-queries
- Dataset de personas: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Belgium
- Repositorio GitHub: https://github.com/schwaartz/persona-embeddings
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Schwaartz/persona-sea
