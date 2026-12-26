# evansu/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal de código abierto desarrollado por Google DeepMind que proyecta texto (incluido código), imágenes, vídeo y audio —y combinaciones de ellos— a un único espacio vectorial compartido de 768 dimensiones. El modelo suma 740 millones de parámetros en total: un backbone de texto de 270M (130M de transformer más 140M de embedder) al que se añaden encoders modulares de visión (170M) y audio (300M) que pueden cargarse de forma selectiva según la necesidad.

Está pensado para ejecutarse en hardware de consumo (móviles, portátiles) y ofrecer representaciones semánticas de baja latencia para búsqueda, RAG, clasificación y clustering. Es relevante ahora porque unifica cuatro modalidades en un mismo espacio vectorial, entiende más de 100 idiomas, mejora un 14 % en tareas de código respecto a su predecesor y aplica Matryoshka Representation Learning (MRL) para truncar embeddings a 128d, 256d o 512d con impacto mínimo en calidad.

La versión publicada aquí (`evansu/embeddinggemma-2`) replica el modelo de Google DeepMind bajo licencia apache-2.0, con 744.371.512 parámetros según los metadatos del Hub y un tamaño de repositorio de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con encoders multimodales; 24 capas, dimension de modelo 512, dimension oculta 2048, atencion GQA/MQA, ventana deslizante de 1024 tokens, ratio local:global 5:1, activacion Gated FFN con GELU, mean pooling y capa de proyeccion 512→768 |
| Parametros totales | 740M en la model card (744.371.512 en metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (mas de 100 idiomas, incl. codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Descomposicion de parametros segun la model card: backbone de texto 130M, embedder 140M, encoder de vision 170M, encoder de audio 300M. Dimension nativa de salida 768, con truncados MRL a 128, 256 y 512. Vocabulario de 262.144 tokens. Cabezas: 4 (2 KV locales y 1 KV global).

## Arquitectura y entrenamiento

EmbeddingGemma 2 se construye sobre los avances arquitectonicos de Gemma 4. El backbone de texto es un transformer de 24 capas con dimension de modelo 512, dimension oculta 2048, 4 cabezas de atencion y 2/1 cabezas KV locales/globales (atencion GQA/MQA con ratio 5:1 local:global y ventana deslizante de 1024 tokens). La salida se obtiene con mean pooling y una capa de proyeccion que pasa de 512 a 768 dimensiones. A esto se añaden encoders modulares de vision y audio, cargables de forma selectiva, que comparten el mismo espacio de 768 dimensiones.

El entrenamiento emplea soporte nativo de Matryoshka Representation Learning para representaciones truncables con re-normalizacion, y prefijos de instruccion textual ligeros ("task-steered representations") para adaptar los embeddings a distintas tareas (busqueda, clasificacion, clustering, similitud semantica). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de embeddings unificados para texto, codigo, imagenes, video y audio en un unico espacio vectorial de 768 dimensiones.
- Entradas multimodales combinadas (por ejemplo, texto e imagen conjuntamente).
- Similitud semantica entre frases y recuperacion de informacion.
- Multilinguismo en mas de 100 idiomas.
- Mejora del 14 % en tareas de codigo respecto a EmbeddingGemma 1.
- Truncado Matryoshka de embeddings a 128d, 256d y 512d con impacto minimo en calidad.
- Instrucciones por tarea mediante prefijos de texto para optimizar las representaciones.
- Ventana de contexto de 8K tokens, capaz de procesar minutos de audio o video.
- Soporte de la libreria `sentence-transformers` y de `transformers` (pipeline `feature-extraction`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).

## Casos de uso

- Busqueda semantica multimodal: indexar imagenes, audio y texto en un mismo espacio vectorial y recuperar cualquier modalidad a partir de una consulta en lenguaje natural, aprovechando los 8.192 tokens de contexto para documentos largos.
- RAG en dispositivos: generar embeddings en moviles o portatiles con latencia baja y, gracias a MRL a 256d o 128d, reducir hasta 6 veces el coste de almacenamiento de la base vectorial.
- Clasificacion y clustering de contenido: agrupar articulos, imagenes o clips de audio por similitud semantica sin entrenar un clasificador especifico, usando prefijos de tarea para orientar las representaciones.
- Recuperacion de codigo: buscar funciones o fragmentos en repositorios a partir de descripciones en lenguaje natural, con el 78,68 de MTEB code v1 a 768d.
- Procesamiento de documentos visuales: recuperar paginas de PDF o capturas por contenido, con 67,84 de NDCG@5 en MMEB v2 VisDoc.
- Busqueda en audio y video: recuperar segmentos de audio o video por descripcion textual (por ejemplo, identificar clips por contenido), con 50,67 de Hit@1 en MMEB v2 Video y 69,54 de MRR@10 en MSEB Retrieval.
- Deduplicacion y recomendacion: detectar contenidos casi duplicados o calcular recomendaciones por similitud vectorial combinando varias modalidades.

## Benchmarks y rendimiento

Todos los resultados de la model card corresponden al checkpoint a precision completa y a 768 dimensiones.

| Modalidad | Benchmark | Metrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingual, v2) | Mean(Task), Multiple | 61,36 | 61,15 |
| Texto/codigo | MTEB (code, v1) | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType), Multiple | 65,67 | no disponible |
| Imagen | MMEB v2 (Image) | Mean(Task), Hit@1 | 57,28 | no disponible |
| Documento visual | MMEB v2 (VisDoc) | Mean(Task), NDCG@5 | 67,84 | no disponible |
| Video | MMEB v2 (Video) | Mean(Task), Hit@1 | 50,67 | no disponible |
| Audio | MSEB (Retrieval) | Mean(Task), MRR@10 | 69,54 | no disponible |
| Audio | MAEB (Hugging Face) | Mean(Task), Multiple | 49,87 | no disponible |

Efecto del truncado MRL:

| Dimension | Ratio de compresion | MTEB multilingue v2 | MTEB ingles v2 | MTEB code v1 | MIEB lite | MMEB v2 overall | MSEB Retrieval | MAEB |
|---|---|---|---|---|---|---|---|---|
| 768d | 1:1 | 61,36 | 68,46 | 78,68 | 65,67 | 59,01 | 69,54 | 49,87 |
| 512d | 1:1,5 | 61,17 | 68,41 | 77,24 | 65,34 | 58,38 | 69,18 | 49,76 |
| 256d | 1:3 | 60,41 | 67,78 | 76,18 | 64,16 | 56,24 | 66,76 | 49,13 |
| 128d | 1:6 | 57,89 | 65,68 | 71,41 | 59,97 | 45,65 | 56,71 | 47,28 |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en fp16 ocupa aproximadamente 1,5 GB de pesos (alrededor de 1,49 GB para 744M parámetros); el repositorio del Hub ocupa 1,5 GB en total.
- Carga selectiva: si solo se necesita texto, el backbone y el embedder suman 270M parámetros (unos 0,54 GB en fp16); añadir vision supone +170M y audio +300M.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060 en adelante, con 4 GB o más) es suficiente; en servidores, A100, H100 o L40S ofrecen throughput elevado, aunque el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, incluida la gama de portátiles y de sobremesa con 4-8 GB de VRAM; también en dispositivos móviles y portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers`, `sentence-transformers`, servidores de embeddings como Text Embeddings Inference (TGI); la model card solo menciona `sentence-transformers` y `transformers`. Los formatos GGUF y llama.cpp no figuran en la información disponible.
- Latencia y throughput: no disponibles; la model card solo describe "baja latencia" para aplicaciones en dispositivo.
- Cuantizaciones: no disponibles en la model card; la existencia de versiones cuantizadas no está confirmada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Modalidades | MTEB multilingue v2 | MTEB code v1 | Licencia |
|---|---|---|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M (270M texto + 170M vision + 300M audio) | 8.192 | 768 (MRL 128-768) | 100+ | Texto, imagen, video, audio | 61,36 | 78,68 | apache-2.0 |
| EmbeddingGemma 1 | No disponible (modelo de texto) | No disponible | No disponible | Multilingue | Texto | 61,15 | 68,76 | no disponible |
| MIEB / MMEB v2 / MSEB / MAEB | No son modelos, son benchmarks | - | - | - | - | - | - | - |
| Otras alternativas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos proporcionados es frente a EmbeddingGemma 1, del que no se detallan parámetros, contexto ni licencia en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el modelo hereda los posibles sesgos de los datos web empleados en el entrenamiento de Gemma, no especificados.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero las representaciones pueden no capturar matices en dominios muy especializados; no hay datos publicados sobre fiabilidad en dominios de nicho.
- Limitaciones de contexto e idioma: ventana de 8.192 tokens y ventana deslizante de 1024; las entradas más largas se truncan o segmentan. El soporte "multilingüe" no garantiza rendimiento uniforme en todos los más de 100 idiomas.
- Truncado a 128d: la propia model card advierte que 128d está indicado solo para cargas de trabajo de texto; en modalidades visuales el MMEB v2 cae de 59,01 a 45,65.
- Restricciones de licencia: apache-2.0 en la model card y en los metadatos del Hub; no obstante, la model card enlaza a la licencia de Gemma 4 para el modelo original, lo que conviene verificar en el uso comercial.
- Este repositorio (`evansu/embeddinggemma-2`) es una réplica sin descargas ni likes, creada el 26 de diciembre de 2026; para producción conviene contrastar con el repositorio oficial de Google DeepMind.
- No se detallan cuantizaciones ni formatos GGUF, por lo que el despliegue en llama.cpp u Ollama no está respaldado por la información disponible.
- Los benchmarks reportados usan el checkpoint a precisión completa y 768d; los resultados con cuantización o truncado pueden diferir de los aquí tabulados.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/evansu/embeddinggemma-2
- Repositorio oficial de Google: https://huggingface.co/google/embeddinggemma-2
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentación de EmbeddingGemma: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe técnico: https://arxiv.org/abs/2610.37364
- Página de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Banner del modelo: https://ai.google.dev/gemma/images/embeddinggemma2_banner.png
