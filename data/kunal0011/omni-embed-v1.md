# kunal0011/omni-embed-v1

## Resumen

OmniEmbed v1 es un modelo de embeddings multimodal de cuatro modalidades (texto, imagen, vídeo y audio) desarrollado por el usuario de Hugging Face kunal0011. Proyecta las cuatro modalidades a un único espacio vectorial L2-normalizado de 1024 dimensiones, entrenado con aprendizaje de representación Matryoshka (dimensiones 1024, 512, 256 y 128) y con soporte de cuantización float32, int8 y binaria de 1 bit. El modelo cuenta con unos 420 millones de parámetros y un tamaño de repositorio de 3,8 GB.

Su relevancia radica en unificar la búsqueda y recuperación entre modalidades en un solo modelo con licencia Apache 2.0, lo que simplifica arquitecturas que tradicionalmente requieren pipelines separados (por ejemplo, SigLIP para imagen-texto y CLAP para audio-texto). La cuantización binaria reduce el almacenamiento de vectores hasta 32 veces respecto a float32 (128 bytes por vector a 1024 dimensiones), lo que facilita despliegues a gran escala en bases de datos vectoriales.

El modelo se publica con artefactos ONNX Runtime para los cuatro codificadores (texto, imagen, vídeo y audio), verificados con una paridad numérica inferior a 1e-4 frente a PyTorch, y con código de entrenamiento y evaluación, además de un artículo técnico en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-torre anclada en lenguaje (Language-Anchored Multi-Tower): SigLIP 2 base (texto y visión), CLAP HTSAT (audio) y adaptador temporal sobre SigLIP 2 para vídeo |
| Parametros totales | ~420M (424.852.506 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; audio hasta 10 s, vídeo con T = 8 fotogramas muestreados uniformemente) |
| Tipos de cuantizacion | float32, int8 (afín por dimensión, calibrada con percentiles [p0.5, p99.5]) y binaria de 1 bit empaquetada (np.packbits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (text_encoder.onnx, image_encoder.onnx, video_encoder.onnx, audio_encoder.onnx) |

Dimensiones Matryoshka disponibles: 1024, 512, 256 y 128 (corte y renormalización). Huella de almacenamiento por vector:

| Dimension | float32 | int8 (4x menor) | binary (32x menor) |
|---|---:|---:|---:|
| 1024 | 4.096 B | 1.024 B | 128 B |
| 512 | 2.048 B | 512 B | 64 B |
| 256 | 1.024 B | 256 B | 32 B |
| 128 | 512 B | 128 B | 16 B |

## Arquitectura y entrenamiento

La arquitectura combina cuatro torres que convergen en cabezas de proyección independientes (MLP de 2 capas con GELU, LayerNorm y conexión residual lineal, de 768 a 1024 dimensiones). El backbone de texto e imagen es `google/siglip2-base-patch16-224` con codificadores de texto y visión ViT-B/16 de 768 dimensiones. El backbone de audio es `laion/clap-htsat-unfused`, con codificador HTSAT de 768 dimensiones que procesa audio mono a 48 kHz de hasta 10 segundos. El codificador de vídeo reutiliza el codificador visual de SigLIP 2 sobre 8 fotogramas muestreados uniformemente y añade un `TemporalVideoAdapter` de 2 capas con puerta cero, con fusión tardía opcional de audio (`fuse_audio=True`, `audio_weight=0.3`).

El entrenamiento sigue un currículo de dos etapas con GradCache (tamaño de lote virtual 256, lote de vídeo 128, bf16) y pérdida contrastiva sigmoide SigLIP Matryoshka protegida en FP32. La etapa 1 (3.000 pasos) congela los backbones de texto y visión de SigLIP 2 y entrena cabezas de proyección, adaptador temporal y codificador CLAP con pares de imagen, vídeo, audio y texto. La etapa 2 (1.500 pasos) aplica LoRA (r = 16, alpha = 32) a los codificadores de texto y visión, ajuste completo de CLAP, cabezas y adaptador temporal, pérdida binaria STE con annealing de `tanh(β·x)` hacia `sign(x)` (`binary_weight = 0.5`) y destilación de ancla de texto (`distill_weight = 0.2`) frente al ancla congelada de la etapa 1. Los adaptadores LoRA se fusionan en los pesos finales publicados.

## Capacidades

- Generación de embeddings unificados para texto, imagen, vídeo y audio en un único espacio vectorial de 1024 dimensiones.
- Recuperación entre modalidades: texto a imagen, imagen a texto, texto a vídeo, vídeo a texto, texto a audio y audio a texto.
- Representaciones Matryoshka: vectores truncables a 512, 256 y 128 dimensiones sin reentrenar.
- Cuantización flexible: float32, int8 calibrada por dimensión y binaria de 1 bit con re-puntuación opcional (rescore) sobre los candidatos recuperados.
- Inferencia con ONNX Runtime mediante codificadores separados por modalidad, con paridad numérica inferior a 1e-4 frente a PyTorch.
- Integración con la librería sentence-transformers (pipeline feature-extraction).
- Fusión tardía de audio en el codificador de vídeo mediante el parámetro `fuse_audio`.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos de producto: el modelo indexa imágenes y descripciones textuales en el mismo espacio de 1024 dimensiones, permitiendo consultas en lenguaje natural sobre un corpus de imágenes sin pipeline separado.
- Recuperación de vídeo por descripción textual: el codificador de vídeo procesa 8 fotogramas uniformemente muestreados y el adaptador temporal captura dinámica, útil para búsqueda en archivos audiovisuales o plataformas de vídeo.
- Búsqueda de audio por texto en archivos sonoros: con pares audio-texto evaluados en AudioCaps y CloTHO, adecuado para indexar podcasts, grabaciones ambientales o librerías de efectos de sonido.
- Sistemas de recomendación multimodal: al compartir un espacio vectorial entre modalidades, se pueden calcular similitudes cruzdas (audio de una canción frente a reseñas textuales, o vídeos frente a descripciones de usuarios) sin modelos específicos por tarea.
- Deduplicación y clústeres de contenido multimedia: la cuantización binaria de 128 bytes por vector a 1024 dimensiones permite almacenar millones de embeddings en memoria y realizar búsquedas aproximadas con re-puntuación posterior.
- Moderación de contenido y clasificación de activos digitales: vectores de imagen, vídeo y audio comparados contra prototipos textuales de políticas permiten filtrar contenido sin entrenar clasificadores específicos.
- RAG multimodal: el modelo puede actuar como codificador de recuperación para un sistema de generación aumentada que combine documentos textuales, capturas de pantalla y clips de audio en un único índice.

## Benchmarks y rendimiento

Evaluación sobre N = 500 pares de test retenidos por conjunto de datos, con recuperación 1:1 texto-medio y desempate conservador. Como referencia, el modelo original `google/siglip2-base-patch16-224` obtiene R@1 = 0.8700 en los mismos 500 pares de Flickr30k.

### image_text (Flickr30k)

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.7440 | 0.9180 | 0.9480 | 0.8235 |
| 1024_int8 | 0.7420 | 0.9180 | 0.9460 | 0.8226 |
| 1024_binary | 0.7100 | 0.9080 | 0.9520 | 0.7996 |
| 1024_binary_rescore | 0.7440 | 0.9180 | 0.9480 | 0.8234 |
| 512_float32 | 0.7580 | 0.9200 | 0.9460 | 0.8309 |
| 512_int8 | 0.7600 | 0.9200 | 0.9460 | 0.8320 |
| 512_binary | 0.6980 | 0.9120 | 0.9460 | 0.7911 |
| 256_float32 | 0.7440 | 0.9260 | 0.9520 | 0.8223 |
| 256_int8 | 0.7440 | 0.9260 | 0.9520 | 0.8223 |
| 256_binary | 0.6520 | 0.8920 | 0.9360 | 0.7517 |
| 128_float32 | 0.7480 | 0.9220 | 0.9480 | 0.8219 |
| 128_int8 | 0.7500 | 0.9220 | 0.9480 | 0.8230 |
| 128_binary | 0.5660 | 0.8640 | 0.9200 | 0.6937 |

### video_text

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.3320 | 0.5780 | 0.7000 | 0.4497 |
| 1024_int8 | 0.3300 | 0.5800 | 0.7000 | 0.4481 |
| 1024_binary | 0.3180 | 0.5640 | 0.6660 | 0.4324 |
| 1024_binary_rescore | 0.3320 | 0.5780 | 0.7000 | 0.4493 |
| 512_float32 | 0.3280 | 0.5740 | 0.6920 | 0.4494 |
| 512_int8 | 0.3220 | 0.5740 | 0.6920 | 0.4461 |
| 512_binary | 0.3040 | 0.5500 | 0.6720 | 0.4191 |
| 256_float32 | 0.3320 | 0.5660 | 0.6900 | 0.4500 |
| 256_int8 | 0.3300 | 0.5640 | 0.6920 | 0.4484 |
| 256_binary | 0.2740 | 0.5060 | 0.6220 | 0.3879 |
| 128_float32 | 0.3260 | 0.5780 | 0.7000 | 0.4473 |
| 128_int8 | 0.3240 | 0.5720 | 0.6980 | 0.4465 |
| 128_binary | 0.2300 | 0.4640 | 0.5820 | 0.3461 |

### audio_text_audiocaps_test

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.1960 | 0.6660 | 0.8240 | 0.4039 |
| 1024_int8 | 0.1980 | 0.6660 | 0.8240 | 0.4046 |
| 1024_binary | 0.2020 | 0.6640 | 0.8220 | 0.4058 |
| 1024_binary_rescore | 0.1960 | 0.6660 | 0.8240 | 0.4039 |
| 512_float32 | 0.1940 | 0.6680 | 0.8320 | 0.4026 |
| 512_int8 | 0.1960 | 0.6680 | 0.8320 | 0.4035 |
| 512_binary | 0.1980 | 0.6620 | 0.8180 | 0.4024 |
| 256_float32 | 0.1960 | 0.6760 | 0.8340 | 0.4070 |
| 256_int8 | 0.1940 | 0.6740 | 0.8340 | 0.4058 |
| 256_binary | 0.1820 | 0.6480 | 0.8000 | 0.3858 |
| 128_float32 | 0.1980 | 0.6660 | 0.8340 | 0.4038 |
| 128_int8 | 0.1980 | 0.6660 | 0.8340 | 0.4037 |
| 128_binary | 0.1620 | 0.6380 | 0.7780 | 0.3641 |

### audio_text_clotho_eval (datos parciales en la información disponible)

| Config | R@1 | R@5 | R@10 | MRR |
|---|---:|---:|---:|---:|
| 1024_float32 | 0.2260 | 0.5100 | 0.6520 | 0.3620 |
| 1024_int8 | 0.2260 | 0.5120 | 0.6520 | 0.3621 |
| 1024_binary | 0.2020 | 0.4860 | no disponible | no disponible |

## Requisitos de hardware

- Modelo de ~420M parámetros con pesos en safetensors de aproximadamente 1,7 GB (repositorio completo de 3,8 GB, incluyendo ONNX y artefactos adicionales).
- VRAM estimada en float32: alrededor de 1,7 GB de pesos más overhead de activaciones; en bf16 unos 0,9 GB. Al ser un modelo de embeddings (sin generación autorregresiva), las necesidades de memoria son moderadas.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores sin problemas. También puede ejecutarse en CPU mediante ONNX Runtime, aunque con mayor latencia.
- Para audio (CLAP HTSAT) y vídeo (8 fotogramas ViT-B/16), el coste de activaciones es notablemente mayor que el de texto o imagen; el procesamiento por lotes debe ajustarse según la memoria disponible.
- Opciones de despliegue: ONNX Runtime (artefactos oficiales incluidos), PyTorch con sentence-transformers, y potencialmente vLLM o TEI en caso de envolver el modelo; no se detallan recetas oficiales para estos dos últimos en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kunal0011/omni-embed-v1 | ~420M | texto, imagen, vídeo, audio | audio 10 s; vídeo 8 fotogramas | Apache 2.0 | Hugging Face (65 descargas, 1 like) |
| google/siglip2-base-patch16-224 | no disponible en la información | texto e imagen | imagen 224x224 | Apache 2.0 (según conocimiento general) | Hugging Face |
| laion/clap-htsat-unfused | no disponible en la información | solo audio | audio hasta 10 s | Licencia del modelo original (no verificada en la información) | Hugging Face |

En Flickr30k (500 pares), omni-embed v1 obtiene R@1 = 0.7440 en float32 a 1024 dimensiones, mientras que raw siglip2-base-patch16-224 alcanza 0.8700 en los mismos pares. La comparativa con otros modelos multimodales de embeddings unificados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en audio es sensiblemente inferior al de imagen: R@1 en AudioCaps es 0.1960 en float32 (a 1024 dimensiones) y R@1 en CloTHO es 0.2260, lo que refleja la dificultad del preentrenamiento multimodal de audio.
- El rendimiento en vídeo-texto es bajo (R@1 = 0.3320 en float32), probablemente por el muestreo fijo de 8 fotogramas y el adaptador temporal ligero; no es adecuado para tareas de vídeo de alta precisión.
- La cuantización binaria degrada notablemente la recuperación a dimensiones pequeñas: por ejemplo, R@1 = 0.5660 en image_text con 128 dimensiones binarias frente a 0.7480 en float32. Requiere re-puntuación (rescore) para conservar precisión a bajo coste.
- El modelo ha sido creado por un autor individual (kunal0011) con pocas descargas (65) y escasa validación comunitaria; conviene evaluar antes de adoptarlo en producción.
- El idioma de entrenamiento y los idiomas soportados no están documentados; la model card no declara cobertura multilingüe.
- No hay detalles públicos sobre el tamaño y composición del dataset de entrenamiento, ni sobre sesgos conocidos.
- El campo de longitud de contexto no aplica a un modelo de embeddings, pero la longitud máxima de texto procesable por SigLIP 2 no se especifica en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero los modelos subyacentes (SigLIP 2, CLAP) tienen sus propias condiciones que deberían verificarse.
- Los resultados de benchmarks provienen de 500 pares retenidos por dataset; pueden no ser representativos a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunal0011/omni-embed-v1
- Repositorio de código (entrenamiento y evaluación): https://github.com/kunal0011/omni-embed
- Artículo técnico: `paper/omni_embed_v1.pdf` (en el repositorio de GitHub; enlace directo no disponible)
- Backbone de texto e imagen: https://huggingface.co/google/siglip2-base-patch16-224
- Backbone de audio: https://huggingface.co/laion/clap-htsat-unfused
