# Jibay-Ai/jibay-embedding-1-medium

## Resumen

Jibay Embedding 1 Medium es un modelo de embeddings de texto multilingue desarrollado por JibayAI, un equipo independiente de investigacion en IA. Transforma texto en vectores semanticos densos de 256 dimensiones, pensados para similitud entre frases, busqueda semantica y recuperacion de informacion. Soporta ingles y persa (farsi), lo que lo hace relevante para aplicaciones de recuperacion cross-lingue en un par de idiomas poco cubierto por los modelos comerciales habituales.

Arquitectura Transformer encoder bidireccional propia ("Jibay Transformer Encoder") con 8.404.224 parametros, 4 capas, 4 cabezas de atencion, hidden size de 256, vocabulario Byte-Level BPE de 16.384 tokens y longitud maxima de secuencia de 512 tokens. Usa RoPE, RMSNorm, SwiGLU, masked mean pooling y normalizacion L2 de la salida. Es la version intermedia de la familia Jibay Embedding 1, entre Mini (31.200 parametros) y Large (en desarrollo).

Su relevancia actual es limitada pero clara: se trata de un modelo muy pequeno (8,4 M de parametros) con licencia Apache-2.0, disenado para ejecutarse en CPU o GPU de gama baja, y con soporte explicito de persa, un idioma con escasa oferta de embeddings open source de calidad. La model card indica que las evaluaciones publicadas son pruebas funcionales preliminares, no benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jibay Transformer Encoder (encoder bidireccional) |
| Parametros totales | 8.404.224 (8,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | Ingles (en), persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |
| Dimension de embedding | 256 |
| Vocabulario | 16.384 tokens (Byte-Level BPE) |
| Capas Transformer | 4 |
| Cabezas de atencion | 4 (dimensión por cabeza: 64) |
| Dimension feed-forward | 1.024 |
| Pooling | Masked mean pooling |
| Normalizacion de salida | L2 |
| Codificacion posicional | RoPE |
| Normalizacion interna | RMSNorm |
| Activacion | SwiGLU |
| Framework | PyTorch / Hugging Face Transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea un encoder Transformer bidireccional disenado a medida por JibayAI. La pila consta de 4 capas con atencion multi-cabeza de 4 cabezas y 64 dimensiones por cabeza, red feed-forward SwiGLU de 1.024 dimensiones, RMSNorm y RoPE como codificacion posicional. El tokenizador es un Byte-Level BPE con 16.384 tokens, lo que permite cubrir caracteres persas y latinos sin tokens desconocidos. La representacion de frase se obtiene mediante masked mean pooling sobre la secuencia y se normaliza a L2, de modo que la similitud coseno entre vectores es directamente interpretable.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones por idioma), la funcion de perdida (por ejemplo, contrastive learning tipo InfoNCE), ni si hubo tecnicas de ajuste como hard negative mining o destilacion. Tampoco se documenta el proceso de entrenamiento ni la infraestructura utilizada. La model card solo indica que la arquitectura es de desarrollo propio y que existe una hoja de ruta con una version Large en desarrollo.

## Capacidades

- Generacion de embeddings de texto normalizados de 256 dimensiones para frases y documentos.
- Similitud semantica entre frases, tanto dentro de un mismo idioma como cross-lingue entre ingles y persa.
- Busqueda semantica y recuperacion de informacion sobre bases de conocimiento.
- Agrupamiento (clustering) de textos y deteccion de duplicados.
- Soporte para pipelines de Retrieval-Augmented Generation (RAG) como modelo de embedding.
- Multilingue limitado a ingles y persa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no un modelo generativo.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Busqueda semantica en persa: indexar un corpus de documentos en farsi y recuperar los mas relevantes ante consultas en el mismo idioma, aprovechando que el tokenizador BPE cubre caracteres persas y que el modelo esta entrenado para representar ese idioma.
- Recuperacion cross-lingue ingles-persa: construir un indice en persa y consultarlo en ingles (o viceversa). La model card reporta similitudes coseno de 0,8474 en pares de programacion, 0,7419 en meteorologia y 0,7288 en automocion, frente a 0,2795 en frases persas no relacionadas.
- RAG en aplicaciones de bajo coste: servir como modelo de embedding en un pipeline RAG que se ejecute en CPU o en una GPU de consumo, gracias a sus 8,4 M de parametros y a la salida de 256 dimensiones que reduce el tamano del indice vectorial.
- Deteccion de duplicados y deduplicacion de contenidos: comparar embeddings de articulos o registros para identificar textos casi identicos en un corpus multilingue.
- Clustering de tickets o feedback de usuarios: agrupar quejas o comentarios en persa e ingles por tematica sin necesidad de etiquetas previas.
- Clasificacion y enrutamiento de documentos: usar los embeddings como entrada de un clasificador ligero (regresion logistica o un MLP pequeno) para enrutar documentos a departamentos o categorias.
- Prototipado academico y experimentation: modelo pequeno y con licencia permisiva para ensayar tecnicas de recuperacion o de evaluacion de embeddings en un par de idiomas poco representado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card solo incluye pruebas funcionales preliminares de similitud coseno:

| Prueba | Similitud coseno |
|---|---|
| Persa-Ingles, programacion | 0,8474 |
| Persa-Ingles, meteorologia | 0,7419 |
| Persa-Ingles, automocion | 0,7288 |
| Frases persas no relacionadas | 0,2795 |

El propio autor advierte de que estas cifras son pruebas funcionales iniciales y no puntuaciones de benchmarks estandarizados (MTEB, BEIR, etc.). No hay datos de MMLU, HumanEval, GSM8K ni de tareas de recuperacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los 8,4 M de parametros; en la practica, el modelo cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (el repo incluye `modeling_jibay.py` y `configuration_jibay.py`), y sentence-transformers (etiquetado como tal en el Hub). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de extraccion de caracteristicas con codigo personalizado, el soporte en esos motores no esta garantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud maxima de 512 tokens, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. Como referencia estructural, la propia model card compara con la version anterior de la familia:

| Especificacion | Mini | Medium |
|---|---:|---:|
| Capas Transformer | 1 | 4 |
| Hidden size | 32 | 256 |
| Cabezas de atencion | 2 | 4 |
| Tamano feed-forward | 64 | 1.024 |
| Vocabulario | 512 | 16.384 |
| Dimension de embedding | 128 | 256 |
| Longitud maxima | 64 | 512 |
| Parametros totales | 31.200 | 8.404.224 |

Frente a alternativas consolidadas del ecosistema de embeddings multilingues (por ejemplo, modelos de la familia multilingual-e5 o paraphrase-multilingual de sentence-transformers), no hay datos publicados que permitan una comparacion objetiva en MTEB o BEIR. La diferencia principal es que Jibay Embedding 1 Medium es orders of magnitude mas pequeno (8,4 M frente a cientos de millones de parametros) y cubre un par de idiomas concreto (en, fa), mientras que las alternativas suelen cubrir decenas de idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos. Al estar entrenado solo con ingles y persa, el comportamiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calidad de la recuperacion puede degradarse si el corpus contiene dominios o idiomas no representados en el entrenamiento.
- Limitaciones de contexto: la longitud maxima es de 512 tokens; documentos mas largos deben trocearse antes de generar embeddings.
- Limitaciones de idioma: solo ingles y persa. No hay soporte declarado para castellano ni para otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Es una licencia permisiva, sin restricciones de uso comercial.
- Caveats para produccion: el modelo usa codigo personalizado (`trust_remote_code=True`), lo que implica ejecutar codigo del autor al cargarlo; conviene auditar `modeling_jibay.py` antes de desplegarlo. Ademas, no hay benchmarks estandarizados publicados, por lo que la calidad en tareas reales de recuperacion debe validarse internamente. El numero de descargas (72) y likes (2) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.
- El tamano del repo en el Hub aparece como 0.0 GB, lo que puede indicar que los pesos no estan subidos o que el calculo del Hub no los contabiliza; conviene verificar los archivos antes de integrar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibay-Ai/jibay-embedding-1-medium
- Version anterior (Mini): https://huggingface.co/JibayAi/jibay-emmbedding-1-mini
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
