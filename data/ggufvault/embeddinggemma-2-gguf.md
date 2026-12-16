# ggufvault/embeddinggemma-2-GGUF

## Resumen

`ggufvault/embeddinggemma-2-GGUF` es la version cuantizada en formato GGUF del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario ggufvault. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para generar representaciones vectoriales densas de texto, imagenes, audio y video, lo que lo hace apto para pipelines de RAG (Retrieval-Augmented Generation), busqueda semantica y clasificacion zero-shot. No es un modelo generativo: su salida son embeddings, no texto.

El modelo base tiene 744 millones de parametros segun la model card (271.002.648 parametros reportados en los metadatos del Hub, discrepancia que conviene verificar antes de dimensionar infraestructura). La arquitectura declarada es `EmbeddingGemma2Model` (`embedding_gemma2`), una variante de la familia Gemma adaptada a tareas de representacion, con soporte multimodal (vision, audio y video mediante placeholders `<|image|>`, `<|video|>` y `<|audio|>` en la plantilla de chat) y cobertura multilingue.

Su relevancia actual radica en que permite desplegar un modelo de embeddings multimodal de forma local en hardware de consumo, gracias a las cuantizaciones K-quant (de F16 a Q4_K_M), con pesos que van de 0,25 GB a 0,43 GB. La licencia Apache 2.0 facilita el uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (`embedding_gemma2`), familia Gemma adaptada a embeddings |
| Parametros totales | 744M segun model card; 271.002.648 segun metadatos del Hub (dato discrepante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Multilingue (sin listado de idiomas concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura es `EmbeddingGemma2Model`, una variante de la familia Gemma de Google orientada a la extraccion de embeddings en lugar de a la generacion autoregresiva. El modelo procesa entradas multimodales: la plantilla Jinja2 incrustada en el GGUF inserta los tokens especiales `<|image|>`, `<|video|>` y `<|audio|>` cuando el mensaje contiene elementos de esos tipos, lo que confirma soporte para representaciones de modalidades distintas del texto. La plantilla de chat emplea el formato Gemma con `<start_of_turn>` y `<end_of_turn>` como token de parada.

Esta publicacion concreta es una cuantizacion estatica en GGUF generada con llama.cpp a partir del modelo base `google/embeddinggemma-2`. Segun la model card, las cuantizaciones F16, Q8_0 y Q6_K se han ajustado especificamente para preservar la similitud coseno en tareas de RAG. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion; estos datos no estan disponibles en la informacion proporcionada. Tampoco se detalla si el pooling recomendado (mean pooling, segun el ejemplo de `llama-server`) es el que uso el modelo durante su entrenamiento o una eleccion por defecto del cuantizador.

## Capacidades

- Generacion de embeddings densos para texto, orientados a similitud semantica y recuperacion de informacion.
- Soporte multimodal: embeddings de imagen, audio y video mediante tokens especiales en la plantilla de chat.
- Multilingue: la model card declara cobertura multilingue sin especificar el conjunto de idiomas.
- Compatible con `sentence-transformers` y con la pipeline `feature-extraction` de Transformers.
- Integracion con llama.cpp mediante `llama-server --embeddings --pooling mean`.
- Compatible con Ollama, LM Studio, Jan y Open WebUI como runtimes de despliegue.
- Plantilla de chat Gemma con soporte de system prompt y multiples turnos.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- RAG sobre documentacion tecnica: el modelo genera embeddings de fragmentos de texto para indexar en una base vectorial (Qdrant, Milvus, pgvector) y recuperar los pasajes mas relevantes ante una consulta. Su tamano reducido (0,25 GB en Q4_K_M) permite ejecutarlo en la misma maquina que el servidor de inferencia del LLM generativo.
- Busqueda semantica multilingue: al declarar soporte multilingue, puede indexar documentos en varios idiomas y recuperar resultados independientemente del idioma de la consulta, util en bases de conocimiento corporativas con contenido mixto.
- Recuperacion multimodal en archivos de video: gracias a los placeholders `<|video|>` y `<|audio|>`, puede generar embeddings de fragmentos audiovisuales para busqueda por similitud sobre archivos de video, por ejemplo localizar escenas o declaraciones concretas en un archivo de grabaciones.
- Clasificacion y deduplicacion de contenido: los embeddings permiten agrupar documentos o detectar duplicados cercanos mediante distancia coseno, sin necesidad de un modelo generativo. Aplicable a moderacion de contenido o curacion de datasets.
- Recomendacion de contenido: embeddings de articulos, productos o publicaciones para calcular vecinos mas cercanos y construir sistemas de recomendacion basados en contenido, con inferencia local sin coste por token.
- Deteccion de similitud en soporte al cliente: indexar tickets y respuestas historicas para sugerir soluciones previas ante nuevas incidencias, ejecutando el modelo en CPU o en una GPU de gama media.
- Filtrado previo en pipelines de agentes: usar el modelo como primera etapa de recuperacion para seleccionar contexto antes de pasarlo a un LLM generativo, reduciendo el coste y la latencia del pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, MIRACL ni de ninguna otra evaluacion de embeddings, ni tampoco comparativas con modelos similares. La unica afirmacion cualitativa es que las cuantizaciones F16, Q8_0 y Q6_K estan ajustadas para preservar la similitud coseno en RAG, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,8 GB (Q4_K_M) y 1,0 GB (F16), segun la tabla de la model card. Son cifras de minimo; conviene anadir margen para el contexto y los buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere hardware de datacenter. Una RTX 3060, RTX 4060 o incluso una iGPU moderna pueden ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos anos, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama, LM Studio, Jan, Open WebUI. La model card no menciona vLLM ni TGI para esta publicacion GGUF.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 744M (o 271M segun metadatos) en cuantizacion de 4 bits, se espera inferencia en decenas de milisegundos por lote en GPU consumer, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/embeddinggemma-2-GGUF | 744M (card) / 271M (Hub) | no disponible | Si (texto, imagen, audio, video) | Apache 2.0 | GGUF |
| google/embeddinggemma-2 | 744M (card) | no disponible | Si | Apache 2.0 | safetensors (modelo base) |
| Alternativas de embeddings de ~500M-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida que puede establecerse con la informacion disponible es frente al modelo base `google/embeddinggemma-2`: esta publicacion es una cuantizacion GGUF del mismo, con pesos entre 0,25 GB y 0,43 GB, pensada para despliegue local en llama.cpp y derivados. No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: la model card declara 744M y los metadatos del Hub 271.002.648. Es necesario verificar el dato real antes de dimensionar infraestructura o estimar costes.
- No es un modelo generativo: no debe usarse para generar texto, responder preguntas ni ejecutar tool calling. Su unica salida son vectores.
- No hay benchmarks publicados: no es posible validar la calidad de los embeddings frente a alternativas sin ejecutar evaluaciones propias (por ejemplo, MTEB) antes de llevarlo a produccion.
- Longitud de contexto no disponible: se desconoce el maximo de tokens por fragmento, lo que impide planificar la estrategia de chunking sin probar el modelo.
- Cobertura multilingue declarada pero no detallada: no se especifica la lista de idiomas ni su nivel de rendimiento relativo.
- El pooling recomendado en el ejemplo (`--pooling mean`) puede no coincidir con el pooling usado durante el entrenamiento del modelo base; conviene verificar la configuracion de `sentence-transformers` del modelo original.
- Las cuantizaciones de 4 y 5 bits pueden degradar la similitud coseno en tareas de recuperacion fina; la propia model card recomienda Q6_K o superior para maximizar calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/embeddinggemma-2` por si anaden restricciones adicionales (Gemma suele tener terminos propios; la model card de esta cuantizacion declara Apache 2.0, dato a confirmar contra el modelo base).
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si riesgo de recuperacion erronea si los embeddings no discriminan bien dominios especializados.
- Publicacion de terceros: `ggufvault` no es el autor del modelo base; la calidad de la cuantizacion no esta avalada por Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-Q4_K_M.gguf
- Fichero F16: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-F16.gguf
