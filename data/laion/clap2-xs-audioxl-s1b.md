# laion/clap2-xs-audioxl-s1B

## Resumen

CLAP2-XS es un modelo contrastivo audio-texto desarrollado por LAION dentro de la familia CLAP2, compuesta por cinco variantes (de 27M a 340M de parametros). Este repositorio concreto corresponde a la variante extra-small, con 48,3 millones de parametros repartidos entre una torre de audio y una torre de texto. Ambas torres proyectan clips de audio y descripciones en ingles a un espacio de embeddings compartido, lo que permite tareas de recuperacion audio-texto, clasificacion zero-shot de audio y extraccion de caracteristicas para clasificadores posteriores.

El modelo se entrena desde cero sobre LAION-Audio-XL, un corpus de 366 millones de pares audio-texto, y se distribuye en formato OpenCLIP y Transformers bajo licencia Apache 2.0. La torre de audio emplea un vision transformer NaFlex sobre parches de log-mel, lo que le permite aceptar audio de cualquier duracion sin recorte ni padding a una longitud fija, generando un unico embedding por clip.

Su relevancia actual radica en que ofrece una alternativa ligera (0,6 GB de repositorio, 48M de parametros) para tareas de audio que hasta ahora requerian modelos mucho mayores, con resultados competitivos en los benchmarks MAEB-30, HEAR-17 y MSEB. Es adecuado para entornos con recursos limitados y para curación de datos a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contrastiva de dos torres: vision transformer NaFlex sobre parches de log-mel (audio) + transformer de texto (GPT-2 style BPE) |
| Parametros totales | 48.307.584 (ambas torres) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio: sin limite fijo de duracion (entrenado con clips de hasta 30 s); texto: 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32 en el repositorio) |
| Idiomas soportados | Ingles (texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (OpenCLIP) |

## Arquitectura y entrenamiento

CLAP2-XS sigue una arquitectura contrastiva de dos torres. La torre de audio es un vision transformer NaFlex que opera sobre un front-end de espectrograma log-mel de 128 bins (50 Hz a 16 kHz, hop de 320 muestras), cortado en parches no solapados de 16x16. Esto produce 50 tokens por segundo de audio. La torre de texto es un transformer con tokenizador BPE estilo GPT-2 de 256 tokens de contexto. Ambas torres se entrenan conjuntamente con un objetivo contrastivo para alinear audio y texto en un espacio comun.

El entrenamiento se realizo desde cero sobre LAION-Audio-XL (366 millones de pares audio-texto) durante 1.024 millones de muestras vistas, con un schedule de learning rate WSD y el ultimo checkpoint. Los clips de entrenamiento se organizaron en buckets de longitud de 6,9, 9,0, 13,0, 22,6 y 30,1 segundos. El entrenamiento uso autocast en bf16, aunque la inferencia se distribuye en float32. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de embeddings de audio y de texto en un espacio compartido, con normalizacion opcional.
- Clasificacion zero-shot de audio mediante comparacion de embeddings de audio con prompts de texto.
- Recuperacion audio-texto (audio-to-text y text-to-audio).
- Extraccion de caracteristicas para clasificadores downstream.
- Procesamiento de audio de cualquier duracion y cualquier numero de canales (se convierte a mono y se remuestrea a 32 kHz).
- Procesamiento por lotes de varios clips con padding y mascara `patch_valid`.
- Soporte de curación de datos: filtrado y ranking de audio por consultas de texto.
- Capacidades multilingues: solo ingles en la torre de texto.

## Casos de uso

- Etiquetado zero-shot de audio: clasificar clips en categorias definidas por captions en lenguaje natural sin entrenamiento adicional, usando la similitud entre embeddings de audio y texto.
- Recuperacion audio-texto en buscadores: indexar una biblioteca de audio por embeddings y recuperar clips relevantes a partir de consultas textuales.
- Curación de datasets de audio: filtrar y rankear grandes colecciones de audio por consultas de texto para construir corpus de entrenamiento o evaluacion.
- Clasificacion de eventos sonoros en entornos con recursos limitados: usar el modelo como extractor de caracteristicas y entrenar un clasificador ligero encima, gracias a sus 48M de parametros y 0,6 GB de repositorio.
- Monitorizacion de entornos acusticos: segmentar grabaciones largas en tramos de hasta 30 s, obtener embeddings por segmento y comparar con prompts de referencia para detectar eventos.
- Investigacion en representaciones audio-texto: usar el modelo como baseline ligero en experimentos de alineamiento multimodal o en la evaluacion de tecnicas de prompting.
- Sistemas de recomendacion de audio: generar embeddings de clips y de descripciones textuales para calcular similitudes y sugerir contenido.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Modelo | Parametros | MAEB-30 | HEAR-17 | MSEB |
|---|---|---|---|---|
| CLAP2-L | 340,1M | 53,6 | 81,9 | 30,3 |
| CLAP2-M | 152,8M | 52,3 | 81,4 | 29,4 |
| CLAP2-S | 103,9M | 51,8 | 81,8 | 29,8 |
| CLAP2-XS (este) | 48,3M | 49,1 | 80,6 | 27,6 |
| CLAP2-XXS | 27,3M | 46,2 | 79,1 | 28,0 |

MAEB-30 es la media sobre 30 tareas del Massive Audio Embedding Benchmark (habla, musica y sonido; clasificacion, zero-shot, pair classification, clustering y retrieval). HEAR-17 es la media sobre 17 tareas HEAR. MSEB es la media sobre 62 puntuaciones MSEB en ingles. Los resultados usan solo los primeros 30 s de cada clip.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para los 48,3M de parametros; el repositorio ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: OpenCLIP (`open_clip_torch>=4.2.1`) y Transformers; no se mencionan integraciones con vLLM, llama.cpp o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste crece cuadraticamente con la longitud del audio debido a la atencion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | MAEB-30 | HEAR-17 | Licencia |
|---|---|---|---|---|---|
| CLAP2-XS (este) | 48,3M | sin limite fijo (entrenado hasta 30 s) | 49,1 | 80,6 | Apache 2.0 |
| CLAP2-XXS | 27,3M | sin limite fijo (entrenado hasta 30 s) | 46,2 | 79,1 | Apache 2.0 |
| CLAP2-S | 103,9M | sin limite fijo (entrenado hasta 30 s) | 51,8 | 81,8 | Apache 2.0 |
| CLAP2-M | 152,8M | sin limite fijo (entrenado hasta 30 s) | 52,3 | 81,4 | Apache 2.0 |

La comparativa con modelos de otras familias (por ejemplo, CLAP original de LAION o modelos audio-texto de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de texto solo procesa ingles; no hay soporte multilingue.
- El tokenizador es sensible a mayusculas: los textos escritos integramente en mayusculas se tokenizan en piezas raras y obtienen peores puntuaciones. Se recomienda escribir captions en minusculas o en sentence case.
- El modelo se entreno con clips de hasta 30 s; aunque acepta audio mas largo, este caso no esta evaluado y el coste crece cuadraticamente con la longitud.
- Para clasificacion zero-shot se recomienda usar captions en frases completas y evitar etiquetas sueltas y negaciones; ademas, conviene restar la puntuacion media de cada clase antes de tomar la clase top.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse sobre LAION-Audio-XL puede heredar sesgos de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones del corpus de entrenamiento.
- Los pesos se distribuyen en float32; no se documentan cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/laion/clap2-xs-audioxl-s1B
- Paper: https://arxiv.org/abs/2611.11592
- Codigo: https://github.com/LAION-AI/clap2
- Pagina del proyecto: https://projects.laion.ai/clap2/
- Demo: https://huggingface.co/spaces/Spatenfe/LAION-Audio-XL_Demo
- Modelo CLAP2-L: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Modelo CLAP2-M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Modelo CLAP2-S: https://huggingface.co/laion/clap2-small-audioxl-s1B
- Modelo CLAP2-XXS: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
