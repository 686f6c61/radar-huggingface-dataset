# brevitech/Mistral-Multimodal-Embed-1B

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Con 1.241.620.225 parametros totales, resuelve el problema de la busqueda y clasificacion cross-modal con un solo modelo: texto a imagen, texto a video, imagen o video como consulta, y clasificacion zero-shot sobre ambas modalidades.

El modelo destaca por procesar imagenes a su resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px, y por incorporar un codificador espacio-temporal ligero de 4 capas para video (16 fotogramas por clip). La torre de texto usa un tokenizador multilingue de 131k entradas sin limite fijo de contexto. Su tamano compacto permite indexar colecciones grandes de imagenes y video en una sola NVIDIA H100.

Esta ficha cubre la copia espejo sin modificar publicada por brevitech del repositorio original de Mistral AI, bajo licencia Apache 2.0. El interes actual radica en que ofrece recuperacion y clasificacion multimodal de calidad competitiva con modelos de hasta 4B parametros, con un coste de inferencia notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con vision transformer por fotograma, codificador espacio-temporal de 4 capas para video y torre de texto transformer |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite fijo declarado en la torre de texto; tokenizador de 131k entradas; video evaluado con 16 fotogramas por clip |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (sin listado de idiomas concreto en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB); incluye codigo de modelado y procesador personalizados |

## Arquitectura y entrenamiento

Clipstral es un codificador dual que alinea tres modalidades en un espacio comun de 1.024 dimensiones. La rama visual procesa cada imagen a resolucion y relacion de aspecto nativas mediante un vision transformer por fotograma; para video, un codificador espacio-temporal de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas en entrenamiento y evaluacion). La rama de texto emplea un tokenizador multilingue de 131k entradas y no impone un limite fijo de contexto.

El modelo se entrena con un objetivo contrastivo (etiqueta `mistral_contrastive` en el repositorio) que acerca textos y visuales correspondientes en el espacio compartido. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos deben consultarse en el paper. La innovacion principal es la resolucion nativa con precision estable de 224 a 1036 px y el bajo coste del componente de video, que anade solo 4 capas sobre el vision transformer por fotograma.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto a imagen y texto a video, y en sentido inverso (imagen o video a texto).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y de video.
- Procesamiento de texto multilingue de formato largo gracias al tokenizador de 131k entradas y a la ausencia de limite fijo de contexto.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas (224 a 1036 px).
- Procesamiento de video con 16 fotogramas por clip mediante codificador espacio-temporal.
- Curacion de datasets: deduplicacion y filtrado de pares texto-visual mal emparejados.
- Extraccion de caracteristicas para pipelines de `sentence-transformers`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explicito; el modelo es un extractor de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo de producto: se indexan las imagenes con el modelo y se consulta en lenguaje natural; el espacio compartido de 1.024 dimensiones permite recuperar visualmente relevante sin etiquetas manuales.
- Busqueda de video en archivos audiovisuales: el codificador de 16 fotogramas por clip permite indexar y recuperar fragmentos por descripcion textual, util en mediatecas y plataformas de contenido.
- Clasificacion zero-shot de imagenes y video: se definen categorias como prompts de texto y se clasifican visuales sin entrenamiento adicional, adecuado para triaje de contenido o moderacion asistida.
- Deduplicacion y curacion de datasets multimodales: se calculan embeddings y se detectan pares texto-imagen o texto-video mal emparejados o duplicados antes de entrenar otros modelos.
- Busqueda visual inversa (imagen o video como consulta): localizar productos, escenas o clips similares a partir de un ejemplo visual, por ejemplo en comercio electronico o investigacion de medios.
- Recuperacion multilingue: consultar un corpus visual con texto en distintos idiomas gracias al tokenizador multilingue de 131k entradas.
- Indexacion a gran escala en una sola GPU: con 1,24B parametros y un coste de video reducido, se pueden indexar colecciones grandes en una NVIDIA H100.

## Benchmarks y rendimiento

Resultados del protocolo zero-shot del autor: 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video y 8 de clasificacion de video), evaluados a 224, 336, 672 y 1036 px con tres transformaciones de entrada, conservando la mejor puntuacion por dataset. Recuperacion medida como R@1 promediado en ambas direcciones; clasificacion como top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| **Clipstral** | 1,24B | **80,2** | 79,2 | **64,0** | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | **81,6** | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | 49,3 |
| SigLIP2-g | 1,87B | 73,4 | 78,4 | 47,4 | 50,0 |
| TIPSv2-L | 0,49B | 60,1 | 67,4 | 43,6 | 39,2 |
| TIPSv2-g | 1,53B | 62,3 | 69,7 | 47,4 | 41,2 |
| VideoPrism-LvT-L | 0,58B | – | – | 58,5 | 51,5 |
| EmbeddingGemma 2 | 0,44B | 75,8 | 69,0 | 61,0 | 49,9 |
| C-RADIOv4-So400m | 1,15B | 75,1 | 76,1 | 46,4 | 46,8 |
| C-RADIOv4-H | 1,37B | 75,6 | 77,3 | 47,5 | 47,6 |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 69,5 | 61,9 | **57,8** |
| Qwen3-VL-Embedding-8B (referencia) | 8,14B | 82,7 | 72,9 | 66,2 | 61,7 |

En negrita el mejor resultado y subrayado el segundo mejor entre modelos de hasta 4B parametros. Entre los modelos de hasta 4B, Clipstral es el mejor recuperador de imagen y video y el segundo en clasificacion de imagen y video, por detras de modelos 1,7-2 veces mas grandes.

## Requisitos de hardware

- VRAM estimada: el modelo completo en precision nativa ocupa aproximadamente 2,5 GB de pesos (repo de 2,5 GB); la inferencia requiere margen adicional para activaciones, que escala con la resolucion de imagen (hasta 1036 px) y el numero de fotogramas de video.
- GPU recomendadas: NVIDIA H100 para indexacion a gran escala segun el autor; A100 y GPUs de 24 GB o mas para lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB o mas (por ejemplo RTX 4090, RTX 3090) para imagenes sueltas o lotes pequenos; el video a alta resolucion exige mas memoria.
- Opciones de despliegue: transformers con `sentence-transformers` para extraccion de caracteristicas; el repositorio incluye codigo de modelado y procesador personalizados; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el autor indica que grandes colecciones de imagenes y video pueden indexarse en una sola NVIDIA H100; las mediciones de throughput concretas estan en el paper.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Hugging Face (original y espejo) |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | No disponible en la informacion | Hugging Face |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | No disponible en la informacion | Hugging Face |
| PE-Core-G | 2,42B | 71,0 | 60,9 | No disponible en la informacion | Hugging Face |

Clipstral ofrece la mejor recuperacion de imagen y video entre los modelos de hasta 4B del estudio, con menor numero de parametros que Qwen3-VL-Embedding-2B y PE-Core-G. La licencia Apache 2.0 facilita el uso comercial frente a alternativas cuya licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Es un extractor de embeddings, no un modelo generativo: no produce texto ni respuestas, solo representaciones vectoriales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperaciones erroneas o emparejamientos falsos en dominios alejados de los datos de entrenamiento.
- La informacion disponible no detalla sesgos conocidos, composicion del dataset ni cobertura idiomatica concreta; conviene auditar el comportamiento en los idiomas de interes.
- El video se procesa a 16 fotogramas por clip; clips muy largos o con cambios rapidos pueden perder informacion.
- La precision se mantiene de 224 a 1036 px, pero resoluciones fuera de ese rango no estan garantizadas.
- No se documentan tipos de cuantizacion soportados; el despliegue en hardware limitado puede requerir conversion manual.
- Esta ficha describe una copia espejo de brevitech; para soporte, actualizaciones y erratas debe consultarse el repositorio original de Mistral AI.
- Aunque la licencia es Apache 2.0, conviene revisar el aviso de licencia del repositorio original antes de uso comercial.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/brevitech/Mistral-Multimodal-Embed-1B
- Repositorio original: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
