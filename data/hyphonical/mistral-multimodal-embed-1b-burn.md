# Hyphonical/Mistral-Multimodal-Embed-1B-Burn

## Resumen

Mistral Multimodal Embed (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Con 1.24B parametros, resuelve el problema de la busqueda y clasificacion multimodal unificada: un mismo vector sirve para recuperacion texto-imagen, texto-video, busqueda visual inversa, clasificacion zero-shot y curacion de datasets como deduplicacion o filtrado de pares mal emparejados.

El repositorio concreto que nos ocupa (Hyphonical/Mistral-Multimodal-Embed-1B-Burn) no es el modelo original, sino una conversion de los pesos identicos al modelo upstream al formato nativo `.bpk` de Burn, dividida por modalidad (Text, Image, Video) para su uso con el runtime Bise. Es, por tanto, una distribucion de inferencia alternativa, no una variante reentrenada.

Su relevancia actual radica en que, entre los modelos de hasta 4B parametros, Clipstral se posiciona como el mejor recuperador de imagen y video del conjunto evaluado, con un tamano compacto que permite indexar colecciones grandes en una sola GPU NVIDIA H100. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con torre de vision, torre de texto y encoder espacio-temporal de video |
| Parametros totales | 1.24B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite fijo en la torre de texto (tokenizer multilingue de 131k entradas); video: 16 frames por clip en entrenamiento y evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (evaluado en XM3600, 36 idiomas); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bpk` (formato nativo de Burn); pesos originales del upstream en el repo de Mistral |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable de 224 a 1036 px |
| Tamano del repo | 5.0 GB |

## Arquitectura y entrenamiento

Clipstral es un codificador dual: una torre de texto y una torre de vision que se entrenan de forma contrastiva para alinear sus representaciones en un espacio comun de 1.024 dimensiones. La torre de vision procesa cada imagen a su resolucion y relacion de aspecto nativas, lo que mantiene la precision estable en el rango de 224 a 1036 px sin necesidad de redimensionados agresivos. Para video, se anade un encoder espacio-temporal ligero de 4 capas sobre el transformer de vision por frame que atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 frames).

La torre de texto emplea un tokenizer multilingue de 131.000 entradas y no impone un limite fijo de contexto. El entrenamiento es contrastivo (el tag `mistral_contrastive` lo confirma), con datos multilingues que cubren al menos 36 idiomas segun la evaluacion en XM3600. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de embeddings, estas tecnicas de alineacion no serian el mecanismo habitual.

La innovacion destacable es la combinacion de resolucion nativa variable, encoder de video ligero y un unico espacio de embeddings que sirve simultaneamente para retrieval y clasificacion zero-shot en tres modalidades.

## Capacidades

- Generacion de embeddings multimodales unificados para texto, imagen y video en un espacio compartido de 1.024 dimensiones.
- Recuperacion texto-imagen y texto-video (y las direcciones inversas).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion, filtrado de pares texto-imagen mal emparejados.
- Procesamiento de texto multilingue de longitud variable sin limite fijo de contexto.
- Manejo de resoluciones de imagen nativas y relaciones de aspecto arbitrarias.
- Soporte de captions largos (evaluado en DOCCI, ActivityNet Captions, PVD y DiDeMo).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son vectores.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Busqueda semantica de imagenes en una biblioteca corporativa: se indexan los embeddings de todas las imagenes una sola vez y se consulta con texto en lenguaje natural; el modelo es adecuado porque un unico espacio de 1.024 dimensiones evita mantener indices separados por modalidad.
- Recuperacion de fragmentos de video por descripcion: dado un clip de 16 frames, el encoder espacio-temporal permite localizar escenas descritas textualmente en archivos de video, util para archivos audiovisuales y produccion.
- Clasificacion zero-shot de catalogos visuales: sin entrenar un clasificador especifico, se comparan los embeddings de las imagenes contra los de las etiquetas textuales de categoria, lo que agilita el etiquetado de inventarios nuevos.
- Deduplicacion y limpieza de datasets multimodales: se calculan embeddings de todo el corpus y se eliminan pares duplicados o mal alineados comparando distancias, reduciendo el ruido antes de entrenar otros modelos.
- Moderacion y filtrado de contenido visual: comparar embeddings de imagenes entrantes contra un conjunto de referencia de contenido no deseado para un primer cribado automatizado.
- Busqueda visual inversa en aplicaciones de comercio: el usuario sube una foto y el sistema devuelve productos similares consultando el indice de embeddings de imagen.
- Sistemas de recomendacion multimodal: combinar embeddings de texto de resenas con embeddings de imagen de producto para calcular similitud entre items.
- Indexacion a gran escala en una sola GPU: los 1.24B parametros y el encoder de video ligero permiten indexar colecciones grandes en una NVIDIA H100, lo que encaja en pipelines de datos por lotes.

## Benchmarks y rendimiento

Resultados del protocolo zero-shot del autor: 37 benchmarks (6 de retrieval de imagen, 18 de clasificacion de imagen, 5 de retrieval de video, 8 de clasificacion de video), cada modelo evaluado a 224, 336, 672 y 1036 px con tres transformaciones de entrada, conservando la mejor puntuacion por dataset. Retrieval es R@1 promediado en ambas direcciones; clasificacion es top-1.

| Modelo | Parametros | Retrieval imagen | Clasificacion imagen | Retrieval video | Clasificacion video |
|---|---|---|---|---|---|
| **Clipstral** | 1.24B | **80.2** | 79.2 | **64.0** | 57.0 |
| PE-Core-L | 0.67B | 67.9 | 78.8 | 55.4 | 52.5 |
| PE-Core-G | 2.42B | 71.0 | **81.6** | 60.9 | 55.1 |
| MetaCLIP 2-H | 1.86B | 74.0 | 76.2 | 46.0 | 48.1 |
| MetaCLIP 2-bigG | 3.63B | 75.5 | 79.1 | 46.6 | 49.7 |
| SigLIP2-So400m | 1.14B | 73.1 | 77.9 | 46.7 | 49.3 |
| SigLIP2-g | 1.87B | 73.4 | 78.4 | 47.4 | 50.0 |
| TIPSv2-L | 0.49B | 60.1 | 67.4 | 43.6 | 39.2 |
| TIPSv2-g | 1.53B | 62.3 | 69.7 | 47.4 | 41.2 |
| VideoPrism-LvT-L | 0.58B | – | – | 58.5 | 51.5 |
| EmbeddingGemma 2 | 0.44B | 75.8 | 69.0 | 61.0 | 49.9 |
| C-RADIOv4-So400m | 1.15B | 75.1 | 76.1 | 46.4 | 46.8 |
| C-RADIOv4-H | 1.37B | 75.6 | 77.3 | 47.5 | 47.6 |
| Qwen3-VL-Embedding-2B | 2.13B | 77.5 | 69.5 | 61.9 | **57.8** |
| Qwen3-VL-Embedding-8B (referencia) | 8.14B | 82.7 | 72.9 | 66.2 | 61.7 |

En negrita el mejor de los modelos de hasta 4B; subrayado el segundo. Qwen3-VL-Embedding y EmbeddingGemma 2 usan instrucciones ajustadas a tarea.

Evaluaciones focalizadas:

- Captions largos (DOCCI, ActivityNet Captions, PVD, DiDeMo): R@1 medio de 71.2 para Clipstral, frente a 69.8 de Qwen3-VL-Embedding-2B y 69.7 de EmbeddingGemma 2.
- Retrieval multilingue (XM3600, 36 idiomas): 59.7 R@1 global, segundo mejor resultado del conjunto segun el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 1.24B parametros y pesos en precision completa, el modelo ronda los 2,5 GB; el repo en formato `.bpk` ocupa 5,0 GB.
- GPU recomendadas: el autor indica que colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano, seria plausible en tarjetas con 8-12 GB, pero no hay datos oficiales.
- Opciones de despliegue: runtime Burn con el formato `.bpk` y la herramienta Bise; el paquete incluye tokenizer, procesador de imagen y codigo de inferencia propio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las mediciones de throughput estan en el paper, pero no se reproducen en la informacion proporcionada.

## Comparativa con modelos similares

| Criterio | Clipstral | SigLIP2-g | Qwen3-VL-Embedding-2B | EmbeddingGemma 2 |
|---|---|---|---|---|
| Parametros | 1.24B | 1.87B | 2.13B | 0.44B |
| Retrieval imagen (R@1) | 80.2 | 73.4 | 77.5 | 75.8 |
| Retrieval video (R@1) | 64.0 | 47.4 | 61.9 | 61.0 |
| Clasificacion imagen (top-1) | 79.2 | 78.4 | 69.5 | 69.0 |
| Modalidades | texto, imagen, video | texto, imagen | texto, imagen, video | texto, imagen |
| Licencia | Apache 2.0 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| Formato de pesos | `.bpk` (Burn) | safetensors (habitual) | safetensors (habitual) | safetensors (habitual) |

Clipstral lidera el retrieval en ambas modalidades entre los modelos de hasta 4B y queda segundo en clasificacion, solo por detras de PE-Core-G (2.42B) en imagen y de Qwen3-VL-Embedding-2B en video. Frente a SigLIP2-g, gana con menos parametros y anade video nativo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Este repositorio concreto es una conversion de pesos al formato Burn (`.bpk`), no el modelo upstream; requiere el runtime Bise y no es directamente compatible con transformers estandar pese al tag `transformers`.
- El tag `custom_code` implica que la carga requiere codigo de inferencia propio incluido en el repo, lo que complica la integracion con pipelines convencionales.
- Riesgo de sesgo: los datos de entrenamiento no se detallan, por lo que no se puede auditar la representacion de grupos, culturas o idiomas minoritarios; los resultados en XM3600 son un promedio y pueden ocultar diferencias por idioma.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en retrieval y clasificacion con umbrales mal calibrados.
- El rendimiento de video se evalua con clips de 16 frames; secuencias mas largas requieren segmentacion y agregacion externa.
- La lista completa de idiomas soportados no esta disponible; solo se confirma la evaluacion en 36 idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo upstream para cumplimiento.
- El repositorio tiene muy pocas descargas (56) y cero likes, lo que sugiere escasa validacion por parte de la comunidad; conviene probarlo en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hyphonical/Mistral-Multimodal-Embed-1B-Burn
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo upstream: https://github.com/mistralai/mistral-multimodal-embed
- Runtime Bise: https://github.com/Hyphonical/Bise
