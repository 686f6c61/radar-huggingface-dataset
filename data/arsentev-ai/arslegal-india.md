# arsentev-ai/arslegal-india

## Resumen

ArsLegal India es un modelo de embeddings legales para el sistema jurídico de la India, desarrollado por Evgenii Arsentev (arsentev-ai). Su funcion es recibir una sentencia de un tribunal indio o una consulta legal en lenguaje natural y recuperar las sentencias del Tribunal Supremo de la India relevantes como precedente. Esta construido sobre una arquitectura ModernBERT con 149.014.272 parametros y se distribuye como modelo de oraciones para la libreria sentence-transformers.

El modelo resuelve un problema concreto: la recuperacion de precedentes jurisprudenciales en el corpus legal indio, donde los modelos de embeddings generalistas rinden muy por debajo de lo necesario. El autor lo entreno desde cero sobre sentencias de tribunales indios, en una sola GPU, y lo presenta como alternativa a InLegalBERT para busqueda de precedentes.

Su relevancia actual radica en que es un modelo de dominio muy especifico con resultados declarados por el autor frente a alternativas conocidas (BM25, Qwen3-Embedding-0.6B, bge-m3, multilingual-e5-large, nyaya-embed-v1, InLegalBERT) en la tarea de recuperacion de citas. La licencia es propia (ArsLegal India Community License), con uso gratuito para empresas por debajo de 1 millon de USD de ingresos y financiacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, sentence-transformers) |
| Parametros totales | 149.014.272 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | arslegal-india-community-license (licencia propia; gratuita para empresas con ingresos y financiacion inferiores a 1 millon de USD) |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, un encoder transformer de la familia de los modelos de oraciones, orientado a similitud entre frases y extraccion de caracteristicas. Se usa a traves de la libreria sentence-transformers y la model card lo etiqueta como alternativa a InLegalBERT para tareas de recuperacion legal.

Segun la model card, el modelo fue entrenado desde cero sobre sentencias de tribunales indios, en una sola GPU, y el autor menciona un archivo de 19,5 millones de sentencias de tribunales indios. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se informa de innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings densos para similitud entre frases y extraccion de caracteristicas (pipeline sentence-similarity).
- Recuperacion de precedentes jurisprudenciales: dada una sentencia o una consulta legal, devuelve las sentencias del Tribunal Supremo de la India mas relevantes.
- Recuperacion de precedentes sobre el corpus IL-PCR e IL-PCSR (tareas de referencia del benchmark IL-TUR de Exploration-Lab).
- Recuperacion de estatutos (statute retrieval) evaluada en IL-PCSR.
- Busqueda semantica en ingles sobre texto legal indio.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda de precedentes para un despacho: el abogado introduce el texto de una sentencia o de una consulta y el modelo devuelve las sentencias del Tribunal Supremo candidatas a ser citadas, reduciendo el trabajo manual de busqueda en bases jurisprudenciales.
- Investigacion legal en casa para fundadores extranjeros: tal como describe el autor, permite comprobar que dice la jurisprudencia antes de firmar o pagar asesoramiento, manteniendo la decision final en manos de un abogado.
- Construccion de un indice vectorial de jurisprudencia: los embeddings permiten indexar un corpus de sentencias y servir busquedas por similitud con latencia baja en un motor vectorial.
- Asistencia a la redaccion de escritos: recuperar las sentencias que respaldan una tesis antes de redactar, para citar jurisprudencia aplicable.
- Recuperacion de estatutos en flujos de compliance: localizar las disposiciones legales relevantes para una consulta regulatoria concreta.
- Sistemas RAG legales: usar el modelo como recuperador en un pipeline de generacion aumentada, alimentando a un LLM con los precedentes recuperados.
- Clasificacion y agrupacion de sentencias: agrupar decisiones por similitud tematica para analisis de tendencias jurisprudenciales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`). La tabla de la model card compara R@10, R@100 y MRR@10 en la tarea de recuperacion de citas sobre un conjunto de evaluacion propio de 2.000 sentencias retenidas y 38.383 candidatas del Tribunal Supremo:

| Modelo | R@10 | R@100 | MRR@10 |
|---|---|---|---|
| ArsLegal India (este modelo) | 0,647 | 0,788 | 0,638 |
| BM25 | 0,178 | 0,386 | 0,117 |
| Qwen3-Embedding-0.6B | 0,162 | 0,414 | 0,125 |
| bge-m3 | 0,124 | 0,293 | 0,094 |
| multilingual-e5-large | 0,074 | 0,193 | 0,064 |
| nyaya-embed-v1 | 0,054 | no disponible | no disponible |
| InLegalBERT | 0,013 | no disponible | no disponible |

Resultados en benchmarks publicos (IL-TUR / Exploration-Lab), declarados por el autor:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Recuperacion de precedentes | IL-PCR (test) | R@10 | 0,3501 |
| Recuperacion de precedentes | IL-PCR (test) | MAP | 0,2865 |
| Recuperacion de precedentes | IL-PCSR precedents (test) | R@10 | 0,2951 |
| Recuperacion de precedentes | IL-PCSR precedents (test) | MAP | 0,1516 |
| Recuperacion de estatutos | IL-PCSR statutes (test) | R@10 | 0,2345 |
| Recuperacion de estatutos | IL-PCSR statutes (test) | MAP | 0,1592 |

El autor advierte que la comparativa frente a los demas modelos se realizo con estos tal como se publicaron, por lo que la diferencia debe leerse como lo que aporta un entrenamiento especifico de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 149 millones de parametros en precision completa (fp32) serian aproximadamente 0,6 GB de pesos, y menos en fp16/bf16.
- GPU recomendadas: no especificadas. Un modelo de este tamano es viable en GPU de consumo; no se indican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no se detalla en la documentacion.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@10 (recuperacion de citas, eval. del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArsLegal India | 149M | no disponible | 0,647 | ArsLegal India Community License | Hugging Face |
| Qwen3-Embedding-0.6B | no disponible | no disponible | 0,162 | no disponible | Hugging Face |
| bge-m3 | no disponible | no disponible | 0,124 | no disponible | Hugging Face |
| multilingual-e5-large | no disponible | no disponible | 0,074 | no disponible | Hugging Face |
| nyaya-embed-v1 | no disponible | no disponible | 0,054 | no disponible | Hugging Face |
| InLegalBERT | no disponible | no disponible | 0,013 | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados.
- La evaluacion principal se realiza sobre un conjunto propio del autor, lo que limita la comparabilidad con terceros.
- El modelo solo soporta ingles; no cubre otros idiomas oficiales de la India.
- La longitud de contexto no esta documentada, lo que dificulta planificar el truncado de sentencias largas.
- La licencia es propia y no es abierta en sentido estricto: el uso es gratuito solo para empresas por debajo de 1 millon de USD de ingresos y financiacion; por encima se requiere licencia comercial.
- Es un modelo de embeddings: no genera texto ni razona, por lo que no debe usarse como sustituto de un LLM en tareas generativas.
- Riesgo de alucinacion no aplica directamente al ser un modelo de recuperacion, pero los resultados recuperados deben validarse por un profesional legal.
- No se han publicado datos sobre sesgos, robustez ante consultas fuera de dominio ni comportamiento con textos legales de otras jurisdicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/arslegal-india
- Repositorio de codigo y evaluacion: https://github.com/arsentev-ai/arslegal-india
- DOI: https://doi.org/10.5281/zenodo.25567509
- Web del autor: https://arsentev.ai
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- bge-m3: https://huggingface.co/BAAI/bge-m3
- multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
- nyaya-embed-v1: https://huggingface.co/NyayaLabs98/nyaya-embed-v1
