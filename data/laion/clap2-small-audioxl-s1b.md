# laion/clap2-small-audioxl-s1B

## Resumen

CLAP2-S es un modelo contrastivo audio-texto desarrollado por LAION que proyecta clips de audio y descripciones en ingles a un espacio de embeddings compartido. Forma parte de la familia CLAP2, compuesta por cinco tamanos (27M a 340M parametros), y se distribuye en formatos OpenCLIP y Transformers. Resuelve tareas de clasificacion zero-shot de audio, retrieval audio-texto y extraccion de embeddings de audio para clasificadores posteriores.

La arquitectura combina una torre de audio basada en un vision transformer NaFlex que opera sobre parches de espectrograma log-mel, y una torre de texto con tokenizador BPE estilo GPT-2. La torre de audio acepta clips de cualquier duracion sin recorte ni padding a una longitud fija, produciendo un embedding por clip. El modelo se entrena desde cero sobre LAION-Audio-XL, un corpus de 366 millones de pares audio-texto.

Con 103,9 millones de parametros, esta variante S ocupa el punto medio de la familia y ofrece un equilibrio entre coste computacional y rendimiento: obtiene 51,8 en MAEB-30 y 81,8 en HEAR-17, muy cerca del modelo large (53,6 y 81,9) con menos de un tercio de los parametros. Es relevante para pipelines de curacion de datos, etiquetado automatico de audio y busqueda semantica sobre archivos sonoros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contrastiva audio-texto de dos torres; torre de audio NaFlex vision transformer sobre parches log-mel, torre de texto transformer |
| Parametros totales | 103.896.960 (ambas torres) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio: sin limite fijo, entrenado con clips de hasta 30 s; texto: 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32 en el repositorio) |
| Idiomas soportados | Ingles (texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria open_clip) |

## Arquitectura y entrenamiento

El modelo sigue un esquema contrastivo de dos torres. La torre de audio es un vision transformer NaFlex que procesa parches no solapados de 16x16 sobre un espectrograma log-mel de 128 bins (50 Hz a 16 kHz, hop de 320 muestras), lo que produce 50 tokens por segundo de audio. El front-end remuestrea la entrada a 32 kHz y promedia los canales a mono. La torre de texto emplea un tokenizador BPE estilo GPT-2 con contexto de 256 tokens, sensible a mayusculas.

El entrenamiento se realizo desde cero sobre LAION-Audio-XL (366 millones de pares audio-texto) durante 1.024 millones de muestras vistas, con schedule de learning rate WSD y autocast en bf16. Los clips de entrenamiento se organizaron en buckets de longitud de 6,9, 9,0, 13,0, 22,6 y 30,1 segundos. La innovacion principal es la capacidad de procesar audio de longitud variable sin recorte ni padding a una longitud fija, con una mascara `patch_valid` que permite el batching de clips de distinta duracion sin alterar los embeddings individuales.

## Capacidades

- Clasificacion zero-shot de audio mediante comparacion de embeddings de audio con embeddings de texto.
- Retrieval audio-texto en ambas direcciones (buscar audio por descripcion y viceversa).
- Extraccion de embeddings de audio normalizados para clasificadores downstream.
- Procesamiento de audio de cualquier sample rate y numero de canales (remuestreo y mezcla a mono automaticos).
- Procesamiento de clips de longitud variable sin recorte ni padding fijo.
- Batching de clips de distinta duracion con embeddings equivalentes a la codificacion individual.
- Curacion de datos: filtrado y ranking de audio por consultas textuales.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles en la torre de texto.
- Capacidades especiales: ninguna adicional (no es modelo generativo, no tiene modo thinking, vision ni audio generativo).

## Casos de uso

- Etiquetado automatico de archivos de audio: dado un catalogo de clases descritas con frases completas, el modelo asigna la clase mas probable a cada clip mediante similitud de embeddings, sin necesidad de entrenamiento supervisado por clase.
- Busqueda semantica sobre archivos sonoros: indexar los embeddings de audio de una fonoteca y recuperar clips mediante consultas textuales en ingles, util para productoras y archivos de sonido.
- Curacion de datasets de audio: filtrar o rankear millones de clips por consultas textuales antes de entrenar otros modelos, aprovechando el bajo coste de los 103,9M de parametros.
- Deteccion de eventos sonoros en entornos urbanos o industriales: clasificar segmentos de 30 s o menos en categorias como trafico, maquinaria o voces para sistemas de monitorizacion.
- Clasificacion de generos y contenido musical: describir clases musicales con frases y comparar embeddings para etiquetar bibliotecas musicales sin anotaciones manuales.
- Extraccion de features para modelos downstream: usar `encode_audio` como extractor congelado y entrenar una cabeza ligera de clasificacion sobre los embeddings para tareas especificas con pocos datos.
- Analisis de grabaciones largas: dividir audio en segmentos de hasta 30 s, codificar cada uno y promediar o comparar embeddings para resumir o detectar cambios de contenido.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Modelo | Parametros | MAEB-30 | HEAR-17 | MSEB |
|---|---|---|---|---|
| CLAP2-L | 340,1M | 53,6 | 81,9 | 30,3 |
| CLAP2-M | 152,8M | 52,3 | 81,4 | 29,4 |
| CLAP2-S (este modelo) | 103,9M | 51,8 | 81,8 | 29,8 |
| CLAP2-XS | 48,3M | 49,1 | 80,6 | 27,6 |
| CLAP2-XXS | 27,3M | 46,2 | 79,1 | 28,0 |

MAEB-30 es la media sobre 30 tareas del Massive Audio Embedding Benchmark (habla, musica y sonido; clasificacion, zero-shot, pair classification, clustering y retrieval). HEAR-17 es la media sobre 17 tareas HEAR (todas excepto Beehive y Maestro 5h). MSEB es la media sobre 62 puntuaciones MSEB en ingles. Los resultados se calculan usando solo los primeros 30 s de cada clip.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los 103,9M de parametros (unos 416 MB de pesos mas activaciones); margen amplio en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: open_clip_torch (>=4.2.1) como via principal; el modelo tambien se distribuye en formato Transformers segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional crece de forma cuadratica con la longitud del audio por el uso de atencion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | MAEB-30 | HEAR-17 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CLAP2-S | 103,9M | hasta 30 s (entrenado), longitud variable | 51,8 | 81,8 | Apache 2.0 | Hugging Face, open_clip |
| CLAP2-L | 340,1M | hasta 30 s (entrenado), longitud variable | 53,6 | 81,9 | Apache 2.0 | Hugging Face, open_clip |
| CLAP2-XS | 48,3M | hasta 30 s (entrenado), longitud variable | 49,1 | 80,6 | Apache 2.0 | Hugging Face, open_clip |
| CLAP original (LAION) | no disponible | 10 s fijos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, el CLAP original de LAION o modelos audio-texto de otros autores) no esta disponible en la informacion proporcionada con cifras verificables.

## Limitaciones y advertencias

- Solo soporta texto en ingles; las consultas en otros idiomas no funcionan correctamente.
- El tokenizador es sensible a mayusculas: textos completamente en mayusculas se tokenizan en piezas raras y empeoran las puntuaciones. La evaluacion del paper pasa a minusculas textos en mayusculas con al menos tres palabras.
- Los benchmarks se calculan solo con los primeros 30 s de cada clip; el modelo acepta clips mas largos pero no se ha evaluado ese comportamiento.
- El coste crece de forma cuadratica con la longitud del audio por la atencion completa, lo que limita el procesamiento de grabaciones muy largas sin segmentar.
- Para clasificacion zero-shot se recomienda describir cada clase con varias frases completas, evitar etiquetas sueltas y negaciones, promediar embeddings de prompts y restar la media por clase antes de tomar el argmax; ignorar estas practicas degrada el rendimiento.
- Los pesos se distribuyen en float32; no se documentan cuantizaciones oficiales.
- Riesgo de alucinacion: al no ser un modelo generativo, no produce texto libre, pero puede asignar etiquetas incorrectas en audio fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre datos web (LAION-Audio-XL) puede heredar sesgos de esa fuente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/clap2-small-audioxl-s1B
- Paper: https://arxiv.org/abs/2611.11592
- Codigo: https://github.com/LAION-AI/clap2
- Pagina del proyecto: https://projects.laion.ai/clap2/
- Demo: https://huggingface.co/spaces/Spatenfe/LAION-Audio-XL_Demo
- Modelo large: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Modelo medium: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Modelo xs: https://huggingface.co/laion/clap2-xs-audioxl-s1B
- Modelo xxs: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
