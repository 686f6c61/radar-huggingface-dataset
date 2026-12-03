# mrkingstone/Mistral-Multimodal-Embed-1B

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Con 1.241.620.225 parametros, resuelve el problema de la busqueda y clasificacion multimodal unificada: un mismo vector sirve para recuperacion texto-imagen, texto-video, imagen-imagen y video-video, ademas de clasificacion zero-shot y curaduria de datasets.

El modelo destaca por procesar imagenes a su resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px, y por incorporar un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente los tokens de 16 fotogramas por clip. La torre de texto emplea un tokenizador multilingue de 131.000 entradas sin limite de contexto fijo.

Es relevante ahora porque, segun la model card, entre los modelos de hasta 4B parametros es el mejor recuperador de imagen y video y el segundo en clasificacion, superando a alternativas de mayor tamano en varias tareas. Su licencia Apache 2.0 y su empaquetado autocontenido lo hacen apto para indexar grandes colecciones en una sola NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) contrastivo; vision transformer por fotograma + codificador espacio-temporal de 4 capas para video; torre de texto con tokenizador multilingue |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite de contexto fijo en la torre de texto (segun model card); video: 16 fotogramas por clip |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (tokenizador de 131.000 entradas); evaluado en 36 idiomas via XM3600 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 2,5 GB, libreria transformers con custom_code) |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo que alinea texto, imagen y video en un espacio comun de 1.024 dimensiones. La torre de vision procesa cada imagen a resolucion y relacion de aspecto nativas, manteniendo la precision entre 224 y 1036 px. Para video, un codificador espacio-temporal ligero de 4 capas atiende de forma conjunta a los tokens de parche de todos los fotogramas del clip (16 fotogramas en entrenamiento y evaluacion). La torre de texto usa un tokenizador multilingue de 131.000 entradas y no impone un limite de contexto fijo.

El entrenamiento es de tipo contrastivo (tag `mistral_contrastive`), orientado a acercar pares texto-visual correspondientes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La evaluacion se realizo bajo un protocolo zero-shot unico de 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video y 8 de clasificacion de video), a cuatro resoluciones y con tres transformaciones de entrada.

## Capacidades

- Recuperacion texto-imagen y texto-video (y las direcciones inversas).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curaduria de datasets: deduplicacion y filtrado de pares mal emparejados.
- Embeddings multilingues de texto (36 idiomas evaluados en XM3600).
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas.
- Manejo de leyendas largas (evaluado en DOCCI, ActivityNet Captions, PVD y DiDeMo).
- Extraccion de caracteristicas (`feature-extraction`) e integracion con sentence-transformers.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Busqueda de productos por imagen o texto: indexar el catalogo con los embeddings de imagen y consultar con descripciones en lenguaje natural o con una foto de referencia; el espacio compartido de 1.024 dimensiones permite ambas direcciones sin modelos separados.
- Moderacion y clasificacion de contenido audiovisual: usar clasificacion zero-shot sobre fotogramas y clips para etiquetar categorias sin entrenamiento especifico.
- Deduplicacion de datasets multimodales: comparar embeddings para detectar imagenes o videos repetidos y filtrar pares texto-imagen mal emparejados antes de entrenar otros modelos.
- Busqueda dentro de archivos de video: indexar clips de 16 fotogramas y recuperar momentos concretos mediante consultas de texto, aprovechando el codificador espacio-temporal.
- Accesibilidad y descripcion automatica: recuperar la imagen o el clip que mejor corresponde a una descripcion textual en sistemas de asistencia.
- Sistemas de recomendacion visual: calcular similitud entre el contenido consumido y nuevos items usando un unico espacio vectorial, con indexacion viable en una sola H100.
- Busqueda multilingue transfronteriza: consultar un catalogo visual con texto en cualquiera de los 36 idiomas evaluados, con rendimiento similar en ingles y en otros idiomas.

## Benchmarks y rendimiento

Resultados del protocolo zero-shot descrito en la model card (recuperacion: R@1 promediado en ambas direcciones; clasificacion: top-1):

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

Evaluaciones especificas adicionales:

| Prueba | Clipstral | Referencia |
|---|---:|---|
| Leyendas largas (media R@1, DOCCI/ActivityNet/PVD/DiDeMo) | 71,2 | 69,8 (Qwen3-VL-Embedding-2B); 69,7 (EmbeddingGemma 2) |
| Recuperacion multilingue XM3600 (36 idiomas, R@1) | 59,7 | 59,7 en los 35 idiomas no ingleses frente a 57,8 en ingles |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,5 GB en safetensors; en precision completa (fp16/bf16) el modelo de 1,24B requiere en torno a 2,5-3 GB de VRAM, mas memoria para activaciones y procesamiento de imagenes a alta resolucion.
- GPU recomendadas: NVIDIA H100 para indexacion de grandes colecciones de imagen y video (la model card indica que permite indexar colecciones grandes en una sola H100); A100 valida como alternativa.
- GPU de consumo: por el tamano de pesos, es plausible en GPUs consumer con 8-12 GB o mas, aunque el rendimiento con imagenes a 1036 px y clips de video no esta cuantificado en la informacion disponible.
- Opciones de despliegue: transformers (libreria nativa del repo, con `custom_code`), sentence-transformers para extraccion de caracteristicas; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card remite a las mediciones de throughput del paper; los valores concretos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Hugging Face, GitHub, paper |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | No disponible en la informacion | Hugging Face |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | No disponible en la informacion | Hugging Face |
| EmbeddingGemma 2 | 0,44B | 75,8 | 61,0 | No disponible en la informacion | Hugging Face |

Clipstral ofrece la mejor recuperacion de imagen y video entre los modelos de hasta 4B parametros del protocolo de evaluacion, con un tamano intermedio y licencia Apache 2.0 explicita. Qwen3-VL-Embedding-2B queda por detras en recuperacion pero lidera la clasificacion de video (57,8 frente a 57,0). PE-Core-G supera a Clipstral en clasificacion de imagen (81,6 frente a 79,2) con el doble de parametros.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado con datos web multimodales, es previsible que herede sesgos culturales y de representacion, aunque no se cuantifican en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo (es un modelo de embeddings), pero la similitud coseno puede producir recuperaciones erroneas en dominios alejados de los datos de entrenamiento.
- La evaluacion multilingue se limita a 36 idiomas (XM3600); el rendimiento en idiomas no cubiertos no esta documentado.
- El video se procesa en clips de 16 fotogramas; videos largos requieren segmentacion previa, lo que puede perder dependencias temporales de largo alcance.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de evaluacion citados si se reutilizan.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion identicas (2026-12-01); es un artefacto reciente con poca validacion comunitaria independiente.
- El modelo requiere `custom_code` de transformers; versiones antiguas de la libreria pueden no cargarlo sin ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/mrkingstone/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog post: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
