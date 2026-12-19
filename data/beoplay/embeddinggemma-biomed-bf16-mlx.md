# beoplay/embeddinggemma-biomed-bf16-mlx

## Resumen

`beoplay/embeddinggemma-biomed-bf16-mlx` es una conversion a formato MLX en precision BF16 del modelo de embeddings `google/embeddinggemma-biomed`, un encoder de la familia EmbeddingGemma especializado en texto biomedico. Lo publica el usuario `beoplay` en Hugging Face y esta pensado para ejecutarse en hardware de Apple (chips M-series) mediante la libreria MLX, lo que permite generar embeddings en local sin depender de GPU NVIDIA.

El modelo cuenta con 744.371.512 parametros (aproximadamente 744 M) y un repositorio de 1,5 GB, coherente con pesos en BF16. Su proposito es transformar texto biomedico en vectores densos utilizables para busqueda semantica, recuperacion aumentada (RAG), agrupamiento y clasificacion en dominios clinicos y cientificos.

La relevancia de esta ficha es acotada: se trata de una conversion de terceros con 0 descargas y 0 likes en el momento de la consulta, sin model card tecnica detallada y con licencia heredada de los terminos HAI-DEF de Google. Es util como referencia para quienes necesiten ejecutar el encoder biomedico de Google en macOS con MLX, pero no aporta informacion nueva sobre arquitectura o entrenamiento respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder tipo transformer de la familia EmbeddingGemma (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos del Hub; la model card indica que la obra derivada se rige por los Health AI Developer Foundations (HAI-DEF) Terms of Use de Google |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: solo se indica que pertenece a la familia `embedding_gemma2` y que es un encoder de embeddings. No se especifican numero de capas, dimension de embedding, mecanismo de atencion, funcion de pooling ni longitud maxima de secuencia.

Tampoco se documentan los datos de entrenamiento del modelo original `google/embeddinggemma-biomed`: no hay numero de tokens, composicion del corpus biomedico, ni si se aplicaron tecnicas de ajuste como contrastive learning, RLHF o DPO. La unica informacion tecnica concreta del repositorio es que la conversion se realizo con `mlx-vlm` a partir de los pesos de Google en precision BF16. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), lo cual es esperable en un modelo de embeddings y no de generacion.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion.
- Especializacion declarada en dominio biomedico (etiqueta `biomedical`), orientada a vocabulario clinico y cientifico.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos en BF16.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un encoder de embeddings).
- No se documenta soporte multilingue explicito ni capacidades de vision o audio.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Busqueda semantica en literatura biomedica: indexar articulos, guias clinicas o notas de historia clinica y recuperar los fragmentos mas similares a una consulta en lenguaje natural, aprovechando que el encoder esta ajustado al dominio biomedico.
- RAG sobre documentacion clinica en local: generar embeddings de chunks de protocolos y fichas tecnicas para alimentar un sistema de recuperacion aumentada que corra integramente en un Mac con Apple Silicon, sin enviar datos sensibles a la nube.
- Deduplicacion y agrupamiento de registros clinicos: calcular similitud coseno entre notas, diagnosticos o descripciones de casos para detectar duplicados o agrupar pacientes por patrones similares.
- Clasificacion de textos biomedicos: usar los embeddings como caracteristicas de entrada para un clasificador ligero (regresion logistica, SVM) que etiquete documentos por especialidad, tipo de estudio o nivel de urgencia.
- Motor de recomendacion de articulos cientificos: comparar el embedding de un resumen con el de un corpus de papers para sugerir lecturas relacionadas en un repositorio interno.
- Filtrado previo en pipelines de anotacion: reducir el volumen de textos candidatos antes de pasarlos a un LLM generativo, seleccionando solo los fragmentos mas relevantes para una consulta dada.
- Prototipado en investigacion: evaluar rapidamente la calidad de recuperacion de un encoder biomedico en un entorno macOS sin configurar CUDA ni infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16 para los pesos; el consumo real de memoria unificada sera algo mayor por el estado de ejecucion y los tensores intermedios (del orden de 2-3 GB en funcion de la longitud de secuencia y el tamano de lote).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPUs NVIDIA no aplica directamente este formato.
- Opciones de despliegue: libreria MLX (`mlx`, `mlx-vlm`) en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| beoplay/embeddinggemma-biomed-bf16-mlx | 744 M | no disponible | biomedico | HAI-DEF Terms of Use (segun model card) | MLX safetensors BF16 |
| google/embeddinggemma-biomed | no disponible en esta ficha | no disponible | biomedico | HAI-DEF Terms of Use | safetensors (original) |
| Otros encoders biomedicos (p. ej. BioBERT, PubMedBERT) | no disponible en esta ficha | no disponible | biomedico | no disponible | no disponible |

La comparativa se limita al modelo original de Google, del que este repositorio es una conversion directa en precision y formato. No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de terceros con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de pruebas de calidad de la conversion.
- La model card es minima: no documenta arquitectura, contexto, idiomas ni procedimiento de evaluacion.
- Licencia no declarada en los metadatos del Hub; la model card remite a los HAI-DEF Terms of Use de Google, que deben revisarse antes de cualquier uso comercial o clinico.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas.
- Riesgo de sesgo y de alucinacion no evaluado en la informacion disponible; en un dominio biomedico esto es especialmente critico si los embeddings alimentan sistemas de decision clinica.
- La especializacion biomedica puede degradar el rendimiento en textos generales fuera de dominio.
- El formato MLX limita el despliegue a entornos Apple; para servidores Linux con GPU NVIDIA habria que usar el modelo original de Google.
- No se especifica la longitud maxima de secuencia, por lo que no se puede garantizar el comportamiento con documentos largos sin truncado.
- Uso clinico: cualquier aplicacion en entorno sanitario requiere validacion regulatoria y clinica independiente; este repositorio no la proporciona.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beoplay/embeddinggemma-biomed-bf16-mlx
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Terminos HAI-DEF de Google: https://google.com (enlace generico incluido en la model card; se recomienda localizar la URL especifica de los Health AI Developer Foundations Terms of Use en el sitio de Google)
- Libreria MLX: no disponible en la informacion proporcionada
- Libreria mlx-vlm: no disponible en la informacion proporcionada
