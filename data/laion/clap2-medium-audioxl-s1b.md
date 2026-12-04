# laion/clap2-medium-audioxl-s1B

## Resumen

CLAP2-M es un modelo contrastivo audio-texto desarrollado por LAION que proyecta clips de audio y descripciones en ingles a un espacio de embeddings compartido. Forma parte de la familia CLAP2, compuesta por cinco tamanos (27M a 340M parametros), y se distribuye tanto en formato OpenCLIP como en Transformers. Resuelve tareas de recuperacion audio-texto, clasificacion zero-shot de audio y extraccion de embeddings de audio para clasificadores posteriores.

El modelo consta de dos torres: una torre de audio basada en un vision transformer NaFlex que opera sobre parches de log-mel, y una torre de texto con tokenizador BPE estilo GPT-2. La torre de audio acepta clips de cualquier duracion sin recorte ni padding a una longitud fija, generando un unico embedding por clip. Se entreno desde cero sobre LAION-Audio-XL, un corpus de 366 millones de pares audio-texto.

Con 152,8 millones de parametros totales, CLAP2-M ocupa una posicion intermedia en la familia y resulta relevante por su equilibrio entre coste computacional y rendimiento en benchmarks de audio (52,3% en MAEB-30, 81,4% en HEAR-17), ademas de su licencia Apache 2.0, que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres: vision transformer NaFlex sobre parches de log-mel (audio) + transformer de texto (BPE estilo GPT-2) |
| Parametros totales | 152.766.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Audio: clips de hasta 30 s en entrenamiento (acepta mas, no evaluado); texto: 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (torre de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria open_clip) |

## Arquitectura y entrenamiento

La torre de audio es un vision transformer NaFlex que procesa un espectrograma log-mel de 128 bins (50 Hz a 16 kHz, hop de 320 muestras) dividido en parches no solapados de 16x16, lo que produce 50 tokens por segundo de audio. El front-end promedia canales a mono y remuestrea a 32 kHz. La torre de texto emplea un tokenizador BPE estilo GPT-2 con contexto de 256 tokens. Ambas torres se proyectan a un espacio de embeddings compartido mediante aprendizaje contrastivo.

El entrenamiento se realizo desde cero sobre LAION-Audio-XL (366 millones de pares audio-texto), con 1.024 millones de muestras vistas y un schedule de learning rate WSD (warmup-stable-decay), usando el ultimo checkpoint. Los clips de entrenamiento se organizaron en buckets de longitud de 6,9, 9,0, 13,0, 22,6 y 30,1 segundos. El entrenamiento uso autocast en bf16, aunque la inferencia publicada se ejecuta en float32. No se menciona RLHF ni DPO, al tratarse de un modelo contrastivo y no generativo.

## Capacidades

- Extraccion de embeddings de audio y de texto en un espacio compartido, con normalizacion opcional.
- Clasificacion zero-shot de audio mediante comparacion de embeddings de audio con prompts de texto.
- Recuperacion audio-texto (audio-text retrieval) en ambas direcciones.
- Procesamiento de audio de cualquier duracion, frecuencia de muestreo y numero de canales (remuestreo y mezcla a mono automaticos).
- Procesamiento por lotes de varios clips con padding enmascarado mediante `patch_valid`, preservando la equivalencia con la codificacion individual.
- Soporte para tareas de clasificacion, clasificacion zero-shot, pair classification, clustering y retrieval (cubiertas en MAEB-30).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo de representacion, no generativo.
- Capacidad multilingue limitada al ingles en la torre de texto.

## Casos de uso

- Etiquetado automatico de archivos de audio: el modelo permite asignar etiquetas zero-shot describiendo cada clase con varias frases en ingles y comparando embeddings, util para organizar bibliotecas de sonido o archivos de podcasts.
- Curacion de datasets de audio: filtrado y ranking de clips por consultas de texto, aprovechando la recuperacion audio-texto para seleccionar muestras relevantes de grandes corpus.
- Clasificacion de eventos sonoros en produccion: usar los embeddings de audio como entrada de un clasificador ligero entrenado con datos propios, reduciendo la necesidad de ingenieria de caracteristicas.
- Moderacion de contenido audiovisual: detectar mediante zero-shot categorias como discurso de odio, musica o ruido de fondo en fragmentos de hasta 30 segundos segmentados.
- Busqueda semantica en archivos multimedia: indexar embeddings de audio y recuperar clips por descripcion textual en sistemas de gestion documental o plataformas de video.
- Analisis de escenas acusticas para investigacion: extraer representaciones para clustering de grabaciones ambientales o estudios de ecologia acustica, beneficiandose de la ventana de 30 segundos y del bajo coste del modelo medio.
- Anotacion asistida en pipelines de datos: preetiquetar clips con las clases mas probables y derivar la revision manual, acelerando la construccion de datasets etiquetados.

## Benchmarks y rendimiento

| Modelo | Parametros | MAEB-30 (%) | HEAR-17 (%) | MSEB (%) |
|---|---|---|---|---|
| CLAP2-L | 340,1M | 53,6 | 81,9 | 30,3 |
| CLAP2-M (este modelo) | 152,8M | 52,3 | 81,4 | 29,4 |
| CLAP2-S | 103,9M | 51,8 | 81,8 | 29,8 |
| CLAP2-XS | 48,3M | 49,1 | 80,6 | 27,6 |
| CLAP2-XXS | 27,3M | 46,2 | 79,1 | 28,0 |

MAEB-30 es la media sobre 30 tareas del Massive Audio Embedding Benchmark (habla, musica y sonido; clasificacion, zero-shot, pair classification, clustering y retrieval). HEAR-17 es la media sobre 17 tareas HEAR (excluyendo Beehive y Maestro 5h). MSEB es la media sobre 62 puntuaciones MSEB en ingles. Las puntuaciones se calculan usando solo los primeros 30 segundos de cada clip.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 152,8M de parametros; en float32 ocupa aproximadamente 611 MB de pesos, mas activaciones y buffers del front-end de audio. En la practica cabe holgadamente en GPUs de consumo con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia; A100 o H100 solo necesarias para procesamiento masivo por lotes o entrenamiento de clasificadores posteriores.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: OpenCLIP (`open_clip_torch>=4.2.1`) como via principal; el modelo se distribuye tambien en formato Transformers segun la model card. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste computacional crece de forma cuadratica con la longitud del audio debido a la atencion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| CLAP2-M (este modelo) | 152,8M | Hasta 30 s evaluado (acepta mas) | Apache 2.0 | MAEB-30 52,3 / HEAR-17 81,4 | Hugging Face (laion) |
| CLAP2-L | 340,1M | Hasta 30 s evaluado | Apache 2.0 | MAEB-30 53,6 / HEAR-17 81,9 | Hugging Face (laion) |
| CLAP2-S | 103,9M | Hasta 30 s evaluado | Apache 2.0 | MAEB-30 51,8 / HEAR-17 81,8 | Hugging Face (laion) |
| CLAP2-XS | 48,3M | Hasta 30 s evaluado | Apache 2.0 | MAEB-30 49,1 / HEAR-17 80,6 | Hugging Face (laion) |

No se dispone en la informacion proporcionada de comparaciones con modelos de otras familias (por ejemplo, CLAP original de LAION o modelos audio-texto de otros autores); el paper referenciado incluye comparaciones adicionales.

## Limitaciones y advertencias

- La torre de texto solo procesa ingles; no hay soporte multilingue.
- El tokenizador es sensible a mayusculas: los textos escritos integramente en mayusculas se tokenizan en piezas raras y obtienen peores puntuaciones. Se recomienda normalizar a minusculas si el texto esta todo en mayusculas y tiene al menos tres palabras.
- El modelo se entreno con clips de hasta 30 segundos; aunque acepta audios mas largos, este uso no esta evaluado y el coste crece de forma cuadratica con la longitud. Conviene segmentar grabaciones largas y promediar o comparar embeddings por segmento.
- Para clasificacion zero-shot se recomienda describir cada clase con varias frases completas en ingles, evitar etiquetas sueltas y negaciones, promediar los embeddings de los prompts y restar la puntuacion media de cada clase antes de tomar la clase superior.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir similitudes espurias entre audio y texto fuera de distribucion.
- No se han publicado datos sobre sesgos especificos en la informacion disponible; al entrenarse sobre LAION-Audio-XL, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento y del paper para usos sensibles.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su uso esta limitado a representaciones y recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Paper: https://arxiv.org/abs/2611.11592
- Codigo: https://github.com/LAION-AI/clap2
- Pagina del proyecto: https://projects.laion.ai/clap2/
- Demo: https://huggingface.co/spaces/Spatenfe/LAION-Audio-XL_Demo
- Modelo CLAP2-L: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Modelo CLAP2-S: https://huggingface.co/laion/clap2-small-audioxl-s1B
- Modelo CLAP2-XS: https://huggingface.co/laion/clap2-xs-audioxl-s1B
- Modelo CLAP2-XXS: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
