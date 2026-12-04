# ArchiveStudio/Mistral-Multimodal-Embed-1B

## Resumen

Mistral Multimodal Embed (nombre en clave Clipstral) es un modelo de embeddings multimodales de pesos abiertos desarrollado por Mistral AI. Se trata de un codificador dual (dual encoder) de 1.240 millones de parametros que proyecta imagenes, videos y texto multilingue a un unico espacio compartido de 1.024 dimensiones. Los pares texto-imagen y texto-video quedan proximos en ese espacio, de modo que los mismos embeddings sirven para busqueda texto-a-imagen, texto-a-video y las direcciones inversas, clasificacion zero-shot y curacion de datasets.

El modelo resuelve el problema de disponer de un unico codificador compacto que cubra simultaneamente recuperacion visual (imagen y video) y texto multilingue, sin necesidad de mantener torres separadas. Destaca por procesar cada imagen a su resolucion y relacion de aspecto nativas (con precision estable entre 224 y 1036 px), por incorporar un codificador espaciotemporal ligero para video (16 fotogramas por clip) y por un tokenizador multilingue de 131.000 entradas sin limite fijo de contexto en la torre de texto.

Con 1,24B de parametros, es lo bastante pequeno para indexar grandes colecciones de imagenes y video en una sola NVIDIA H100, lo que lo hace relevante para pipelines de retrieval y deduplicacion a escala. La licencia Apache 2.0 y el empaquetado autocontenido (pesos, tokenizador, procesador de imagen y codigo de inferencia) facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con vision transformer por fotograma y codificador espaciotemporal ligero de 4 capas para video; torre de texto con tokenizador multilingue |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite fijo en la torre de texto; video a 16 fotogramas por clip en entrenamiento y evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (tokenizador de 131.000 entradas); evaluado en 36 idiomas via XM3600 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB); incluye codigo de inferencia personalizado |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable de 224 a 1036 px |

## Arquitectura y entrenamiento

Clipstral es un codificador dual que mapea tres modalidades (texto, imagen y video) a un espacio de embedding compartido de 1.024 dimensiones. La torre de vision procesa cada imagen a su resolucion y relacion de aspecto nativas, lo que evita el reescalado forzado y mantiene la precision en un rango amplio de resoluciones (224 a 1036 px). Para video, se anade un codificador espaciotemporal de solo 4 capas sobre el transformer de vision por fotograma, que atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas por clip en entrenamiento y evaluacion). La torre de texto emplea un tokenizador multilingue de 131.000 entradas y no impone un limite fijo de contexto.

El modelo se entrena con un objetivo contrastivo (etiqueta `mistral_contrastive`), alineando texto e imagen/video en el espacio comun. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; esa informacion se remite al paper (arXiv:2611.40240). Tampoco se especifica si hubo fases de RLHF o DPO, algo poco habitual en modelos de embeddings puros. La innovacion principal es la combinacion de resolucion nativa, codificador de video ligero y tokenizador multilingue en un unico modelo compacto.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-a-imagen, imagen-a-texto, texto-a-video y video-a-texto.
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion y filtrado de pares texto-visual mal emparejados.
- Procesamiento de texto multilingue (evaluado en 36 idiomas) con tokenizador de 131.000 entradas.
- Manejo de subtitulos largos (long captions) en recuperacion.
- Procesamiento de video con codificador espaciotemporal sobre 16 fotogramas por clip.
- Robustez a resolucion: precision estable de 224 a 1036 px con resolucion y relacion de aspecto nativas.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda texto-a-imagen en catalogos y bibliotecas digitales: indexar las imagenes con el modelo y recuperar por consulta en lenguaje natural, aprovechando la resolucion nativa para mantener precision en material de distinta calidad.
- Busqueda texto-a-video en archivos audiovisuales: indexar clips de 16 fotogramas y recuperar por descripcion textual, util en medios, broadcast y videotecas.
- Busqueda visual inversa: usar una imagen o un video como consulta para encontrar contenido similar, por ejemplo en deteccion de material duplicado o busqueda de producto.
- Clasificacion zero-shot de imagenes y videos: asignar categorias sin entrenamiento especifico, aprovechando el espacio compartido para definir clases mediante texto.
- Curacion y deduplicacion de datasets multimodales: filtrar pares texto-imagen mal emparejados y eliminar duplicados antes de entrenar otros modelos.
- Recuperacion multilingue: consultas en distintos idiomas sobre un mismo corpus visual, con rendimiento homogeneo entre idiomas (59,7 R@1 en XM3600 sobre 36 idiomas).
- Moderacion y filtrado de contenido visual: clasificar y agrupar imagenes o videos por similitud semantica con descripciones textuales de referencia.

## Benchmarks y rendimiento

Resultados del protocolo zero-shot del autor (37 benchmarks: 6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video, 8 de clasificacion de video; mejor puntuacion por dataset sobre resoluciones y transformaciones). Recuperacion es R@1 promediado en ambas direcciones; clasificacion es top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | 81,6 | 60,9 | 55,1 |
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
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 69,5 | 61,9 | 57,8 |
| Qwen3-VL-Embedding-8B (referencia) | 8,14B | 82,7 | 72,9 | 66,2 | 61,7 |

Segun el autor, entre los modelos de hasta 4B de parametros Clipstral es el mejor recuperador de imagen y video y el segundo en clasificacion de imagen y video, por detras de modelos 1,7-2 veces mayores.

Evaluaciones focalizadas:

| Evaluacion | Clipstral | Referencia |
|---|---:|---|
| Recuperacion de subtitulos largos (R@1 medio, DOCCI/ActivityNet/PVD/DiDeMo) | 71,2 | Qwen3-VL-Embedding-2B: 69,8; EmbeddingGemma 2: 69,7 |
| Recuperacion multilingue XM3600 (36 idiomas, R@1) | 59,7 | – |
| XM3600 en 35 idiomas no ingleses | 59,7 | Ingles: 57,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,24B de parametros en precision completa el modelo ocupa aproximadamente 2,5 GB de pesos, y una cuantizacion a 8 bits o 4 bits reduciria el requisito, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: el autor indica que grandes colecciones de imagenes y video pueden indexarse en una sola NVIDIA H100.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano (1,24B) es plausible en GPUs de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: transformers con codigo personalizado incluido en el repo; el paquete es autocontenido (pesos, tokenizador, procesador de imagen y codigo de inferencia). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor remite al paper para las mediciones de throughput; no se incluyen cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Hugging Face (ArchiveStudio) |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | no disponible en la informacion | no disponible en la informacion |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | no disponible en la informacion | no disponible en la informacion |
| PE-Core-G | 2,42B | 71,0 | 60,9 | no disponible en la informacion | no disponible en la informacion |

Clipstral ofrece la mejor recuperacion de imagen y video entre los modelos de hasta 4B del conjunto evaluado, con un tamano intermedio (1,24B) y licencia Apache 2.0. Frente a Qwen3-VL-Embedding-2B, es mas pequeno y supera en recuperacion, aunque este ultimo gana en clasificacion de video (57,8 frente a 57,0). Los datos de licencia y disponibilidad de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, codigo ni razonamiento; no admite tool calling ni agentes.
- No se documentan sesgos conocidos; al entrenarse con datos web multimodales es previsible que herede sesgos de esa fuente, aunque el autor no los cuantifica.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir recuperaciones o clasificaciones erroneas en dominios alejados de los datos de entrenamiento.
- La evaluacion de video se limita a 16 fotogramas por clip; clips mas largos requieren estrategias de agregacion no documentadas.
- El rendimiento multilingue se evalua en 36 idiomas, pero no se detalla la cobertura completa del tokenizador ni el soporte por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- El repo tiene muy pocas descargas (27) y ningun like en el momento de la consulta; la adopcion es aun incipiente.
- No se publican cifras de cuantizacion, latencia ni throughput en la model card; el autor remite al paper.

## Enlaces

- Hugging Face: https://huggingface.co/ArchiveStudio/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog post: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
