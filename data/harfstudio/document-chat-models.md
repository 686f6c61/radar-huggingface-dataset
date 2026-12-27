# HarfStudio/document-chat-models

## Resumen

HarfStudio/document-chat-models es un repositorio de archivos GGUF publicado por HarfStudio, desarrollador de la aplicación HarfStudio (OCR y editor de PDF sin conexión para macOS y Windows), que agrupa los pesos cuantizados que su función de chat sobre documentos utiliza en local. El repositorio no contiene un modelo único, sino tres ficheros: un modelo de lenguaje generativo derivado de Qwen/Qwen3.5-9B en cuantización Q4_K_M, un modelo de embeddings de texto derivado de Google EmbeddingGemma 2 en Q8_0 y un codificador de visión de EmbeddingGemma 2 en Q8_0 para localizar imágenes, gráficos y escaneos.

El propósito es la recuperación aumentada sobre documentos (RAG) completamente offline: el embedding de texto y el de visión localizan el fragmento o la página relevante y el modelo de lenguaje redacta la respuesta citando la página. Los archivos se publican para que cualquiera pueda verificar qué ejecuta la aplicación, que comprueba tamaño y SHA-256 antes de usarlos. Todo corre con llama.cpp en el equipo del usuario, sin llamadas a servicios externos.

El interés práctico radica en que es un ejemplo reproducible de una arquitectura RAG documental empaquetada en GGUF con licencias permisivas (Apache 2.0 en los tres ficheros, con las restricciones de uso de Google para los derivados de EmbeddingGemma 2) y con pesos Y cuantizaciones verificables por hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita en la model card; los ficheros derivan de Qwen3.5-9B (modelo de lenguaje transformer) y de EmbeddingGemma 2 (codificador de embeddings de texto y de visión) |
| Parametros totales | No disponible (la model card no indica el recuento; los ficheros pesan 6,3 GB en conjunto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (embeddings de texto y de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta a la Gemma Prohibited Use Policy para los dos ficheros derivados de EmbeddingGemma 2) |
| Formato de pesos | GGUF compatible con llama.cpp (commit `5f490d7bfe78844e6390c869454c149fd7e003a8`) |

Desglose de ficheros del repositorio (6,3 GB en total):

| Fichero | Funcion | Tamano | Cuantizacion | SHA-256 |
|---|---|---|---|---|
| `qwen3.5-9b-q4_k_m.gguf` | Redaccion de la respuesta | 5.780.090.816 bytes | Q4_K_M | `b0db479b...2117324a4` |
| `embeddinggemma-2-q8_0.gguf` | Recuperacion de texto | 309.855.520 bytes | Q8_0 | `6f1bd4ac...143aed8bc` |
| `embeddinggemma-2-vision-q8_0.gguf` | Recuperacion de imagenes, graficos y escaneos | 226.342.592 bytes | Q8_0 | `8010bd21...4b8efb50` |

## Arquitectura y entrenamiento

No se dispone de detalles de preentrenamiento ni de ajuste en la model card: HarfStudio declara explícitamente que elaboró estos ficheros a partir de los pesos oficiales de los editores originales y que solo cambió el formato de archivo y la precisión, sin modificaciones en los pesos. El modelo de lenguaje se obtiene convirtiendo la parte textual de Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, del equipo Qwen de Alibaba Cloud) a GGUF, cuantizando primero a Q8_0 y desde ahí a Q4_K_M, y descartando la parte de visión.

Los dos ficheros de EmbeddingGemma 2 (Google DeepMind, revisión `f9972ac22e696a105c482202646979e33e4b5a1e`) se generan convirtiendo a GGUF la parte de texto (en BF16) y cuantizando a Q8_0, y por separado la parte de visión sola (sin la parte de audio), también a GGUF en Q8_0. El comportamiento de recuperación se apoya en similitud semántica entre la consulta y los fragmentos del documento indexados previamente.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre documentos abiertos en la aplicacion HarfStudio.
- Recuperacion semantica de texto mediante embeddings (pipeline sentence-similarity, tag feature-extraction).
- Localizacion de contenido visual no extraible por OCR: fotografias, graficos y escaneos sin texto reconocible, mediante el encoder de vision de EmbeddingGemma 2.
- Modo document-question-answering, con respuestas que citan la pagina de origen.
- Ejecucion completamente offline: no requiere conexion tras la descarga de los ficheros.
- Verificacion de integridad: la aplicacion comprueba tamano y SHA-256 antes de cargar cada GGUF.
- No consta soporte de tool calling, modo razonamiento explicito, capacidades de audio ni de agentes multi-paso.

## Casos de uso

- Consulta sobre un PDF abierto: el editor indexa el documento con `embeddinggemma-2-q8_0.gguf`, recupera los fragmentos mas similares a la pregunta y `qwen3.5-9b-q4_k_m.gguf` redacta la respuesta indicando la pagina.
- Deteccion de informacion en escaneos sin texto: el encoder de vision permite recuperar paginas con tablas, graficos o fotografias que el OCR no pudo extraer.
- Extraccion de datos en entornos sin conexion: en despachos legales, clinicas o administraciones con material sensible, todo el proceso ocurre en el equipo local sin enviar el documento a terceros.
- Busqueda conceptual dentro de un expediente extenso: el modelo de embeddings permite preguntas formuladas con sinonimos distintos a los del texto original.
- Asistencia en revision documental para desarrollo: integrable en scripts con llama.cpp para consultar manuales tecnicos o especificaciones almacenados localmente.
- Auditoria de la propia aplicacion: los hashes y tamanos publicados permiten comprobar que los binarios que carga HarfStudio son los declarados.
- Prototipado de RAG documental: sirve como base reproducible para experimentar con la combinacion de un modelo de lenguaje cuantizado a 4 bits y un codificador de embeddings a 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco de los tres ficheros: aproximadamente 6,3 GB en conjunto; el modelo de lenguaje ocupa 5,78 GB.
- VRAM estimada para el modelo de lenguaje en Q4_K_M: en torno a 6-7 GB incluyendo la ventana de contexto; los dos ficheros de embeddings suman menos de 600 MB.
- Cabe en GPU de consumo con 8 GB de VRAM o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), en funcion de la longitud de contexto configurada.
- GPU de gama profesional (A100, H100) no son necesarias para este tamanio, aunque se puede usar llama.cpp sobre ellas.
- Despliegue: llama.cpp (commit indicado por el autor); no figuran configuraciones para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarfStudio/document-chat-models | no disponible | GGUF (Q4_K_M y Q8_0) | RAG documental completo (LLM + embeddings texto y vision) | Apache 2.0 (con politica Gemma para los embeddings) | Hugging Face, 722 descargas |
| Qwen/Qwen3.5-9B | no disponible en esta ficha | safetensors | LLM generalista de origen | Apache 2.0 | Hugging Face (modelo oficial) |
| google/embeddinggemma-2 | no disponible en esta ficha | safetensors | Embeddings de texto y vision | Gemma (sujeta a Gemma Prohibited Use Policy) | Hugging Face (modelo oficial) |
| Otras combinaciones RAG (LLM + embedder genericos) | variable | GGUF, safetensors | RAG documental | variable | disponible en comunidades de llama.cpp |

La diferencia principal frente a los modelos oficiales es que este repositorio empaqueta en un solo lugar las tres piezas cuantizadas necesarias para RAG documental offline y documenta los hashes; los modelos base no incluyen configuracion ni empaquetado de embeddings.

## Limitaciones y advertencias

- La propia model card advierte de que las respuestas pueden ser incorrectas, especialmente en sumas y numeros extraidos de tablas, y recomienda revisar la pagina citada.
- El modelo de lenguaje es una cuantizacion Q4_K_M de Qwen3.5-9B sin la parte de vision: no puede interpretar imagenes directamente, solo texto recuperado por embedding.
- Los idiomas soportados no se indican; no hay garantia de calidad en castellano ni en otros idiomas.
- Los dos ficheros derivados de EmbeddingGemma 2 estan sujetos a la Gemma Prohibited Use Policy de Google ademas de la licencia Apache 2.0.
- Los parametros totales, la longitud de contexto y el rendimiento no se declaran; deben medirse antes de usarlo en produccion.
- El repositorio esta pensado para HarfStudio y puede cambiar sin aviso: la aplicacion verifica tamanos y SHA-256, por lo que descargas desactualizadas provocaran fallos.
- La cuantizacion a 4 bits introduce degradacion frente a los pesos oficiales en tareas numericas y de razonamiento largo.
- El estado del modelo es base (no afinado para chat): no dispone necesariamente de plantilla de conversacion ni de seguimiento de instrucciones ajustado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarfStudio/document-chat-models
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base de embeddings: https://huggingface.co/google/embeddinggemma-2
- Texto de licencias y avisos del repositorio: https://huggingface.co/HarfStudio/document-chat-models/blob/main/LICENSES.txt
- Sitio de HarfStudio: https://harf.one
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
