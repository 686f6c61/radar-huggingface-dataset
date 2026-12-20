# HarfStudio/document-chat-models

## Resumen

HarfStudio document-chat-models es un paquete de tres ficheros GGUF cuantizados publicados por HarfStudio para su aplicacion de escritorio HarfStudio (OCR y editor de PDF sin conexion para macOS y Windows). El paquete no contiene un unico modelo entrenado por el autor, sino la conversion a formato llama.cpp de pesos oficiales de terceros: Qwen3.5-9B (Alibaba Cloud) para generar la respuesta y EmbeddingGemma 2 (Google DeepMind) para recuperar fragmentos relevantes del documento abierto.

El conjunto resuelve el caso de uso de preguntas y respuestas sobre un documento local (document-question-answering) combinando un modelo de lenguaje de 9B en cuantizacion Q4_K_M con dos modelos de embeddings en Q8_0: uno de texto para localizar pasajes y otro de vision para localizar imagenes, graficos y escaneos. Todo se ejecuta en el equipo del usuario con llama.cpp, sin llamadas a servicios externos.

Su relevancia es practica: sirve como ejemplo reproducible de un stack RAG completamente offline y empaquetado, publicado con tamanos y hashes SHA-256 verificables para que cualquiera pueda auditar exactamente que ejecuta la aplicacion. El repositorio ocupa 6,3 GB y la model card indica que el chat de documentos esta en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pesos derivados de Qwen3.5-9B y EmbeddingGemma 2; la model card no describe la arquitectura) |
| Parametros totales | No disponible (la model card no indica cifras de parametros; el identificador del modelo base es Qwen3.5-9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (embeddings de texto y de vision), BF16 intermedio en la conversion de EmbeddingGemma 2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con la restriccion adicional de la Gemma Prohibited Use Policy para los ficheros derivados de EmbeddingGemma 2) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

HarfStudio no ha entrenado ningun modelo: la model card indica explicitamente que los ficheros se han hecho a partir de los pesos oficiales de los publicadores y que solo se ha cambiado el formato y la precision. El fichero `qwen3.5-9b-q4_k_m.gguf` procede de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`): la parte de lenguaje se convirtio a GGUF, se cuantizo a Q8_0 y desde ahi a Q4_K_M, descartando la parte de vision.

Los dos ficheros restantes derivan de google/embeddinggemma-2 (revision `f9972ac22e696a105c482202646979e33e4b5a1e`). `embeddinggemma-2-q8_0.gguf` contiene la parte de texto convertida a GGUF en BF16 y cuantizada a Q8_0; `embeddinggemma-2-vision-q8_0.gguf` contiene solo la parte de imagen (sin la parte de audio), tambien en Q8_0. No se publican datos sobre arquitectura interna, volumen de tokens de entrenamiento, composicion del dataset ni si los modelos base usaron RLHF o DPO. La ejecucion se valida con la version de llama.cpp correspondiente al commit `5f490d7bfe78844e6390c869454c149fd7e003a8`.

## Capacidades

- Generacion de texto: el fichero Qwen3.5-9B en Q4_K_M redacta la respuesta a partir del contexto recuperado del documento.
- Recuperacion semantica de texto: `embeddinggemma-2-q8_0.gguf` produce embeddings para localizar el pasaje relevante dentro del documento (pipeline sentence-similarity y feature-extraction).
- Recuperacion visual: `embeddinggemma-2-vision-q8_0.gguf` procesa la parte de imagen para localizar fotos, graficos y escaneos no legibles por OCR.
- Document question answering: el conjunto esta disenado para responder preguntas sobre un documento abierto en la aplicacion.
- Ejecucion totalmente local: inferencia con llama.cpp en macOS y Windows, sin conexion a red.
- Verificacion de integridad: HarfStudio comprueba tamano y SHA-256 antes de usar cada fichero.
- No disponible: soporte de tool calling, function calling, agentes, modo thinking, audio, contexto multimodal completo en un solo fichero (la parte de vision de Qwen se descarto en la conversion) y capacidades multilingues declaradas.

## Casos de uso

- Preguntas y respuestas sobre PDF en escritorio: el usuario abre un PDF en HarfStudio, formula una pregunta y el sistema recupera pasajes con `embeddinggemma-2-q8_0.gguf` y genera la respuesta con Qwen3.5-9B en Q4_K_M; encaja porque todo el pipeline corre offline y los ficheros suman unos 6,3 GB.
- Revision de contratos y documentacion legal: al ser un stack local, permite procesar documentos confidenciales sin enviar texto a servicios externos, requisito habitual en despachos y administraciones publicas.
- Extraccion de informacion de escaneos: `embeddinggemma-2-vision-q8_0.gguf` localiza paginas escaneadas o graficos que el OCR no resuelve bien, y el modelo de lenguaje responde sobre ellos.
- Busqueda semantica dentro de un documento largo: los embeddings de texto permiten construir un indice vectorial local y recuperar los fragmentos mas cercanos a la consulta antes de generar la respuesta.
- Asistente de estudio o investigacion sobre articulos cientificos: un investigador carga un paper con figuras y tablas y consulta secciones concretas sin salir del equipo.
- Auditoria de cadena de suministro de modelos: al publicarse los hashes SHA-256 y las revisiones exactas de los pesos originales, el repositorio sirve para verificar que modelo ejecuta realmente una aplicacion de terceros.
- Prototipado de RAG offline: desarrolladores que necesiten un stack minimo de recuperacion mas generacion con llama.cpp pueden reutilizar la combinacion de un modelo de 9B en Q4_K_M y embeddings en Q8_0 como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo de lenguaje: el fichero Q4_K_M ocupa 5.780.090.816 bytes (unos 5,4 GiB), por lo que la inferencia requiere aproximadamente 5,5-6 GB de memoria si se carga completo en GPU.
- VRAM adicional para los embeddings: 309.855.520 bytes (unos 296 MiB) para el de texto y 226.342.592 bytes (unos 216 MiB) para el de vision en Q8_0.
- Total del conjunto en disco: 6,3 GB segun el tamano del repositorio.
- GPU recomendadas: no disponibles en la model card. Por tamano, el modelo de lenguaje cabe en GPUs consumer con 8 GB o mas de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, en el commit `5f490d7bfe78844e6390c869454c149fd7e003a8`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HarfStudio document-chat-models | No disponible (base Qwen3.5-9B + EmbeddingGemma 2) | No disponible | GGUF (Q4_K_M, Q8_0) | Apache 2.0 + Gemma Prohibited Use Policy | Paquete RAG offline de tres ficheros para una app de escritorio |
| Qwen/Qwen3.5-9B | No disponible en la informacion | No disponible | Pesos originales (no GGUF) | Apache 2.0 | Modelo base del generador; incluye parte de vision que aqui se descarta |
| google/embeddinggemma-2 | No disponible en la informacion | No disponible | Pesos originales | Apache 2.0 con Gemma Prohibited Use Policy | Modelo base de los dos embeddings (texto y vision) |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card advierte de que las respuestas pueden ser erroneas, sobre todo sumas y numeros extraidos de tablas, y recomienda comprobar la pagina citada.
- El chat de documentos de HarfStudio esta en preparacion, por lo que el paquete no debe considerarse una version estable de producto.
- La parte de vision de Qwen3.5-9B se ha eliminado en la conversion: el modelo de lenguaje no procesa imagenes directamente; la vision depende de `embeddinggemma-2-vision-q8_0.gguf` para recuperacion.
- La parte de audio de EmbeddingGemma 2 no esta incluida.
- Los ficheros derivados de EmbeddingGemma 2 estan sujetos a la Gemma Prohibited Use Policy de Google, ademas de la licencia Apache 2.0.
- HarfStudio no esta afiliado ni respaldado por los publicadores de los modelos base.
- No se declaran idiomas soportados ni longitud de contexto; no hay datos publicados de sesgos.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales, relevante en tareas numericas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HarfStudio/document-chat-models
- Texto de licencias: https://huggingface.co/HarfStudio/document-chat-models/blob/main/LICENSES.txt
- Modelo base del generador: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base de los embeddings: https://huggingface.co/google/embeddinggemma-2
- Proyecto HarfStudio: https://github.com/dbugom/harfstudio
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
