# alphaedge-ai/multilingual-e5-large-instruct-bul-32768

## Resumen

multilingual-e5-large-instruct-bul-32768 es una version "trimmed" (podada) del modelo de embeddings intfloat/multilingual-e5-large-instruct, publicada por el usuario alphaedge-ai. El proceso de trimming reduce el vocabulario del tokenizador de 250.037 a 32.768 tokens, conservando unicamente los tokens mas frecuentes en bulgaro, idioma para el que se ha optimizado el modelo. El resultado es un modelo un 39,73% mas pequeno en parametros (de 559,9 M a 337,4 M) y con una huella de memoria notablemente inferior, manteniendo el pipeline de similitud semantica (sentence-similarity).

El modelo se apoya en la arquitectura XLM-RoBERTa del E5 original, un encoder transformer disenado para generar embeddings de frases y documentos. Su proposito es la recuperacion semantica y la busqueda por similitud en bulgaro: dado un query y un conjunto de documentos, produce vectores normalizados que permiten ordenar por relevancia. Es relevante para despliegues en produccion con recursos limitados o para entornos donde solo se necesita un idioma concreto y no el multilingue completo.

La poda del vocabulario implica que el modelo pierde competencia en el resto de idiomas del E5 original (originalmente 100 idiomas). Por tanto, es una eleccion especializada: gana en eficiencia y tamano para bulgaro, pero no debe emplearse como sustituto generalista del modelo base. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 337.442.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 32.768, pero la model card no lo confirma como contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (reduccion del 86,89% frente al original) |
| Dimension de embedding | no disponible |
| Tamano del repo | 0,7 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del E5 multilingue, un encoder XLM-RoBERTa entrenado con objetivos de contrastive learning para producir embeddings de frases y pasajes. El modelo base intfloat/multilingual-e5-large-instruct incorpora instrucciones en el prefijo del query, lo que permite adaptar el embedding a la tarea de recuperacion sin reentrenamiento. La innovacion de esta version no esta en el entrenamiento sino en la compresion del vocabulario: se eliminan los tokens poco frecuentes en bulgaro, conservando 32.768 entradas.

El proceso de trimming se documento con 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar. No se especifica en la informacion disponible si hubo reentrenamiento posterior a la poda, fine-tuning adicional, RLHF o DPO. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion del dataset original del E5, mas alla de la referencia al paper arXiv:2402.05672. La reduccion de parametros (39,73%) proviene casi integramente de la capa de embeddings, que es la que depende del tamano del vocabulario.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Recuperacion de informacion (retrieval) en bulgaro mediante encode_query y encode_document.
- Busqueda semantica y ranking por similitud coseno.
- Soporte de instrucciones en el prefijo del query (heredado del E5 instruct).
- Integracion con sentence-transformers y con text-embeddings-inference.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad multilingue reducida: solo bulgaro de forma fiable; el resto de idiomas del E5 original pueden degradarse.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en bulgaro: indexar un corpus de documentos en bulgaro y recuperar los mas relevantes ante una consulta en lenguaje natural, usando encode_document para el indice y encode_query para la consulta.
- RAG (retrieval-augmented generation) para asistentes en bulgaro: generar embeddings de fragmentos de conocimiento y recuperar contexto relevante antes de pasarlo a un LLM generador, con menor huella de memoria que el E5 completo.
- Deduplicacion y clustering de textos: agrupar noticias, tickets o resenas en bulgaro por similitud de embeddings para detectar duplicados o temas recurrentes.
- Moderacion y clasificacion semantica: comparar mensajes de usuarios con patrones de referencia para tareas de filtrado o categorizacion en bulgaro.
- Sistemas de recomendacion basados en contenido: representar itemos y preferencias como vectores para sugerir articulos similares en un catalogo en bulgaro.
- Motor de busqueda interno para empresas búlgaras: desplegar un servicio de similitud ligero (0,7 GB) en infraestructura modesta sin necesidad de GPUs de gran capacidad.
- Evaluacion de similitud entre pares de frases: tareas de paraphrase mining o evaluacion de traducciones en bulgaro comparando embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, retrieval ni similitud para el modelo podado, ni comparaciones numericas con el original mas alla de las estadisticas de vocabulario y parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 337 M de parametros en fp32, requiere aproximadamente 1,3-1,4 GB de VRAM; en fp16, unos 0,7 GB; en int8, unos 0,35 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag oficial), y por compatibilidad con el ecosistema Hugging Face, tambien servidores de embeddings basados en Transformers. No se confirma soporte de llama.cpp ni Ollama (no aplica a encoders de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-bul-32768 | 337,4 M | no disponible | bulgaro | MIT | Version podada del E5 large instruct |
| intfloat/multilingual-e5-large-instruct | 559,9 M | no disponible | multilingue (~100 idiomas) | MIT | Modelo base original, mayor vocabulario |
| intfloat/multilingual-e5-large | 559,9 M | no disponible | multilingue | MIT | Variante sin instrucciones del E5 large |
| intfloat/multilingual-e5-base | ~278 M | no disponible | multilingue | MIT | Alternativa mas pequena pero multilingue |

La comparativa con modelos especificos para bulgaro (por ejemplo, encoders BERT búlgaros) no esta disponible en la informacion proporcionada. La ventaja principal del modelo podado es la reduccion de tamano (39,73%) manteniendo el rendimiento esperado en bulgaro; la desventaja es la perdida de cobertura multilingue.

## Limitaciones y advertencias

- Solo optimizado para bulgaro: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento en lenguas distintas al bulgaro puede degradarse significativamente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El nombre del modelo incluye "32768", que corresponde al tamano de vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de contexto.
- No se han publicado benchmarks que confirmen que el rendimiento en bulgaro iguala al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de sesgos heredados del corpus fineweb-2 y del entrenamiento original del E5, no documentados en la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir similitudes poco fiables en dominios muy especializados o con vocabulario tecnico fuera del vocabulario podado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas (34) y ningun "like", lo que sugiere poca validacion por parte de la comunidad; conviene evaluarlo en el dominio concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-bul-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
