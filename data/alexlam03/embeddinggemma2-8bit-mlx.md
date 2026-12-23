# alexLam03/EmbeddingGemma2-8bit-mlx

## Resumen

EmbeddingGemma2-8bit-mlx es una redistribucion del modelo de embeddings multimodal EmbeddingGemma 2 de Google, convertido a 8 bits para MLX y dividido en tres ficheros de pesos independientes (texto, audio y vision) para reducir el consumo de memoria en Apple Silicon. El autor de esta variante es alexLam03, y el trabajo se limita a reorganizar los tensores del checkpoint `mlx-community/embeddinggemma-2-8bit` sin modificar los pesos: cada tensor es una copia byte a byte del original.

El modelo transforma texto, imagenes y audio en vectores de 768 dimensiones para tareas de busqueda semantica, similitud de frases y clustering. La aportacion practica de este repositorio es que el fichero de texto ocupa 288 MB en lugar de los 1234 MB del checkpoint 8-bit empaquetado, con vectores identicos (coseno 0.99993 frente a la version en Python, y metricas de recuperacion identicas en SciFact y XQuAD).

Es relevante porque permite ejecutar busqueda semantica multilingue en portatiles y equipos Apple Silicon con poca memoria, cargando solo la modalidad que se necesita, y porque el formato MLX se integra con `mlx-vlm` en Python y con `mlx-swift-lm` en aplicaciones nativas de macOS e iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings multimodal (texto, audio, vision) con torres separadas; no disponible el detalle interno de capas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las mediciones se hicieron con textos truncados a 512 tokens |
| Tipos de cuantizacion | 8-bit afina (affine, group size 64) para el encoder de texto y la proyeccion de audio; torres de audio y vision en BF16 |
| Idiomas soportados | Multilingue (sin lista cerrada de idiomas en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (`model.safetensors`, `model-audio.safetensors`, `model-vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base, EmbeddingGemma 2 de Google, es un modelo de embeddings multimodal que produce vectores de 768 dimensiones a partir de texto, imagenes y audio. La arquitectura combina un encoder de texto con torres de audio y vision, y una proyeccion que alinea las modalidades en un espacio vectorial comun para tareas de recuperacion y similitud semantica. El pipeline declarado es `feature-extraction` y la libreria de ejecucion es MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si documenta la model card es el proceso de cuantizacion: el encoder de texto y la proyeccion de audio se cuantizan a 8 bits con cuantizacion afina y tamano de grupo 64, mientras que las torres de audio y vision permanecen en BF16. El modelo fue entrenado con prefijos de tarea especificos (`task: search result | query: ...` y `title: none | text: ...`), que deben mantenerse en inferencia; los prompts para otras tareas estan en `config_sentence_transformers.json`.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para busqueda semantica, similitud de frases y clustering.
- Embeddings multimodales: soporta entrada de audio e imagen/video mediante los ficheros `model-audio.safetensors` y `model-vision.safetensors` (el autor verifico que cargan, pero no ejecuto entradas de audio ni de imagen).
- Recuperacion multilingue: medido en XQuAD en ingles (93,19% top-1) y ruso (90,59% top-1).
- Prefijos de tarea entrenados para consulta y documento, con prompts adicionales en `config_sentence_transformers.json`.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Busqueda semantica local en portatiles Apple Silicon: cargando solo `model.safetensors` (288 MB), se puede indexar y consultar un corpus de documentos en memoria reducida, con unos 8 ms por consulta en un M4 Pro de 24 GB.
- Recuperacion aumentada (RAG) en aplicaciones de escritorio: el modelo genera embeddings de consulta y de fragmentos de documento para alimentar un pipeline RAG sin depender de APIs externas, manteniendo los datos en el dispositivo.
- Busqueda multilingue: con soporte medido en ingles y ruso, permite consultar en un idioma y recuperar pasajes en otro dentro de la misma coleccion indexada.
- Clustering y deduplicacion de textos: los vectores normalizados de 768 dimensiones sirven para agrupar articulos, tickets o resenas por similitud coseno.
- Procesamiento por lotes de articulos cientificos: el autor reporta unos 42 abstracts por segundo en lotes de 32, adecuado para indexar corpus de tamanos medios en una sola maquina.
- Aplicaciones nativas de macOS e iOS: mediante `mlx-swift-lm` se puede integrar el embedder en apps Swift excluyendo las componentes de vision y audio que no se usen.
- Busqueda multimodal en dispositivos con memoria suficiente: cargando los tres ficheros se pueden generar embeddings de imagen y audio junto a texto, aunque el autor no valido la calidad de esas modalidades.

## Benchmarks y rendimiento

| Build | Pesos en memoria | SciFact, nDCG@10 | XQuAD ingles, top-1 | XQuAD ruso, top-1 |
|---|---:|---:|---:|---:|
| Este repositorio, solo fichero de texto | 288 MB | 85,27 | 93,19% | 90,59% |
| Original 8-bit (`mlx-community/embeddinggemma-2-8bit`) | 1234 MB | 85,27 | 93,19% | 90,59% |
| BF16 (`mlx-community/embeddinggemma-2-bf16`), todas las entradas | 1489 MB | 85,28 | 93,36% | 90,84% |

Condiciones de medida: mlx-vlm 0.8.6, MLX 0.33.0, textos truncados a 512 tokens, prompts de recuperacion propios del modelo. SciFact: 300 consultas de test sobre 5183 abstracts. XQuAD: 1190 preguntas por idioma, cada una buscada entre los 240 parrafos de ese idioma; top-1 es la frecuencia con la que el parrafo correcto queda primero. La memoria indicada es la de los pesos cargados antes de la primera peticion.

Rendimiento en Apple M4 Pro (24 GB): aproximadamente 8 ms por consulta de busqueda y unos 42 abstracts cientificos por segundo en lotes de 32.

## Requisitos de hardware

- Memoria para pesos: 288 MB en modo solo texto; 924 MB con texto y vision; 1235 MB con texto y audio; 1235 MB con las tres partes (288 + 611 + 336 MB). La descarga solo de texto con tokenizer son 320 MB.
- GPU recomendadas: Apple Silicon con MLX (medido en M4 Pro de 24 GB). No hay datos de ejecucion en GPU NVIDIA, AMD ni CPU x86.
- Cabe en cualquier Mac con Apple Silicon; el modo solo texto es apto incluso para equipos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (Python) y `mlx-swift-lm` (Swift). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 8 ms por consulta y unos 42 abstracts por segundo en lotes de 32 en M4 Pro de 24 GB.
- Para modo solo texto en Python hay que descargar `*.json`, `*.jinja` y `model.safetensors`, y poner `vision_config` y `audio_config` a `null` en `config.json`; en Swift se usa `excludedComponents = [.vision, .audio]`.

## Comparativa con modelos similares

| Modelo | Formato | Pesos en memoria | SciFact nDCG@10 | XQuAD ingles top-1 | Licencia |
|---|---|---:|---:|---:|---|
| alexLam03/EmbeddingGemma2-8bit-mlx (solo texto) | MLX safetensors 8-bit | 288 MB | 85,27 | 93,19% | Apache-2.0 |
| mlx-community/embeddinggemma-2-8bit | MLX safetensors 8-bit | 1234 MB | 85,27 | 93,19% | Apache-2.0 |
| mlx-community/embeddinggemma-2-bf16 | MLX safetensors BF16 | 1489 MB | 85,28 | 93,36% | Apache-2.0 |
| google/embeddinggemma-2 | No disponible en la informacion | No disponible | No disponible | No disponible | Apache-2.0 |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no hay datos de otros modelos de embeddings de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, codigo ni respuestas, solo vectores.
- Las entradas de audio y de imagen no fueron probadas por el autor: solo se verifico que los ficheros cargan, no la calidad de sus embeddings.
- Las metricas publicadas corresponden a textos truncados a 512 tokens; no hay datos sobre el comportamiento con secuencias mas largas.
- Los prefijos de tarea (`task: search result | query: ` y `title: none | text: `) son obligatorios para el rendimiento esperado; omitirlos degrada la recuperacion.
- La evaluacion multilingue documentada cubre solo ingles y ruso; el resto de idiomas del modelo no tiene metricas publicadas.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El repositorio tiene 77 descargas y 0 likes, y no hay validacion independiente aparte de las comprobaciones del autor.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Google por si impone requisitos adicionales no recogidos en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexLam03/EmbeddingGemma2-8bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/google/embeddinggemma-2
- Checkpoint 8-bit original: https://huggingface.co/mlx-community/embeddinggemma-2-8bit
- Checkpoint BF16: https://huggingface.co/mlx-community/embeddinggemma-2-bf16
