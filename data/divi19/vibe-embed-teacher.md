# Divi19/vibe-embed-teacher

## Resumen

vibe-embed-teacher es un sistema de embeddings conjunto texto-audio orientado a la recuperacion de musica por descripcion semantica. Lo desarrolla el usuario Divi19 y esta publicado en Hugging Face bajo licencia Apache-2.0 (con las licencias de sus modelos base). Resuelve el problema de buscar canciones por como suenan y se sienten ("un cafe un domingo lluvioso", "animado pero melancolico, sin voces") en lugar de por metadatos o coincidencia de palabras clave, proyectando canciones y descripciones en un mismo espacio vectorial de 512 dimensiones.

Tecnicamente no es un modelo unico, sino un ensamblaje de dos modelos de 7B construidos sobre Qwen2.5-Omni-7B: LCO-Embedding-Omni-7B (Apache-2.0), afinado con un LoRA de rango 16 y alpha 32 en las capas de atencion de su modelo de lenguaje y su codificador de audio, y e5-omni-7B (MIT) sin modificar. Cada uno produce un vector de 3.584 dimensiones; ambos se normalizan, se ponderan al 40 % y 60 %, se concatenan y se reducen a 512 dimensiones mediante PCA.

Es relevante porque actua como "teacher" de un estudiante pequeno, vibe-embed, que reproduce sus vectores y se ejecuta en CPU. El propio autor reporta que el teacher supera a los modelos comparados en IncompeBench (79,2 lenient y 71,2 strict) y en VibeBench (nDCG@10 de 0,7939), a costa de requerir dos modelos de 7B y una GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de dos modelos transformer multimodales (texto y audio) derivados de Qwen2.5-Omni-7B, con proyeccion PCA a 512 dimensiones |
| Parametros totales | 2 x 7B (dos modelos de 7.000 millones de parametros cada uno) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (ventanas de audio de 30 s en inferencia) |
| Tipos de cuantizacion | No disponible (el repositorio distribuye LoRA y pesos de combinacion; las bases se descargan en sus revisiones fijadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (LoRA y codigo de combinacion); modelos base con Apache-2.0 y MIT |
| Formato de pesos | safetensors (`lora_adapter/`, `combine.safetensors`) |

## Arquitectura y entrenamiento

El modelo combina dos embeddings independientes. Por un lado, LCO-Embedding-Omni-7B con un adaptador LoRA (rango 16, alpha 32) aplicado sobre las capas de atencion del modelo de lenguaje y del codificador de audio. Por otro, e5-omni-7B sin cambios. Ambos derivan de Qwen2.5-Omni-7B, arquitectura multimodal de texto y audio. Cada modelo genera un vector de 3.584 numeros que se normaliza; despues se aplica una ponderacion del 40 % al primero y del 60 % al segundo, se concatenan y se reducen mediante PCA a 512 dimensiones, paso almacenado en `combine.safetensors`.

En inferencia, el audio se carga a 16 kHz mono, se trocea en ventanas de 30 segundos (se conserva una ultima ventana de al menos 2 s), se calculan los vectores por ventana, se normalizan y se promedian, y por ultimo se combinan los dos modelos. Las busquedas de texto no requieren instruccion explicita, ya que el cargador anade el prompt propio de cada modelo. El repositorio incluye el adaptador LoRA, el paso de combinacion y el cargador `vibe_teacher.py`; las dos bases se descargan de sus repositorios en las revisiones exactas fijadas en `config.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO. El dataset asociado es Divi19/vibebench.

## Capacidades

- Generacion de embeddings conjuntos de texto y audio musical en un espacio comun de 512 dimensiones.
- Recuperacion texto-a-audio: busqueda de canciones a partir de descripciones semanticas y de "vibe" (mood, ambiente, instrumentacion, ausencia de voces).
- Procesamiento de audio largo mediante ventanas de 30 segundos con agregacion por promedio de vectores normalizados.
- Similitud por producto escalar de vectores normalizados (similitud coseno).
- Funciona como teacher para destilacion de modelos ligeros (vibe-embed).
- No se documentan capacidades de generacion de texto, vision, tool calling ni agentes; la tarea declarada es feature-extraction.

## Casos de uso

- Busqueda musical por descripcion natural: un motor de recomendacion puede incrustar el catalogo una sola vez y responder consultas como "algo para un viaje nocturno largo" mediante similitud coseno directa entre el vector de la consulta y los de las canciones.
- Generacion de playlists por estado de animo: agrupando canciones por proximidad en el espacio de 512 dimensiones se obtienen listas tematicas coherentes sin etiquetas manuales.
- Etiquetado y descubrimiento en catalogos sin metadatos: las canciones con descripciones pobres o ausentes pueden indexarse por su contenido acustico y recuperarse despues con consultas textuales.
- Destilacion de un modelo de produccion en CPU: los vectores del teacher sirven de objetivo de entrenamiento para vibe-embed, permitiendo desplegar busqueda en entornos sin GPU con una perdida controlada de calidad (72,1 frente a 79,2 en IncompeBench lenient).
- Evaluacion y benchmarking de sistemas de recuperacion musical: sirve como referencia fuerte para medir la calidad de pipelines propios sobre IncompeBench o VibeBench.
- Sincronizacion de bibliotecas musicales con descripciones editoriales: verificar que un texto promocional o una resena corresponde al audio real comparando embeddings.
- Moderacion o filtrado por contenido acustico descriptivo: deteccion de fragmentos sin voces, o de registros y atmosferas concretas, mediante consultas de texto.

## Benchmarks y rendimiento

Mediciones del autor con el mismo codigo para todos los modelos. IncompeBench: 500 busquedas escritas sobre 1.574 canciones con licencias permisivas, nDCG@10 x 100. Song Describer: un caption por grabacion, recall@10.

| Modelo | Tamano | Licencia | IncompeBench lenient | IncompeBench strict | Song Describer R@10 |
|---|---|---:|---:|---:|---:|
| vibe-embed-teacher (este repo) | 2 x 7B (GPU) | Apache-2.0 (LoRA); bases segun tabla | 79,2 | 71,2 | 58,8 |
| vibe-embed v1.3 (estudiante, CPU) | 35 MB audio + 664 MB busqueda | Apache-2.0 | 72,1 | 62,4 | 47,5 |
| DCLAP (AudioMuse-AI) | no disponible | AGPL-3.0 | 56,2 | 46,5 | 30,8 |
| LAION-CLAP music + speech | no disponible | Apache-2.0 | 53,3 | 44,0 | 31,7 |
| PE-AV large | no disponible | Apache-2.0 | 55,9 | 47,8 | 48,6 |
| PE-AV base | no disponible | Apache-2.0 | 50,7 | 42,6 | 46,4 |
| PE-AV small | no disponible | Apache-2.0 | 52,8 | 44,6 | 47,8 |
| LCO-Embedding-Omni-7B | no disponible | Apache-2.0 | 76,9 | 68,2 | 41,9 |
| e5-omni-7B | no disponible | MIT | 74,4 | 65,3 | 53,0 |

Mitades de test nunca usadas para elegir configuracion: IncompeBench 80,2 (lenient) y 72,3 (strict), Song Describer R@10 de 56,5.

Resultados publicados en la pagina de IncompeBench de Mixedbread (probados en marzo de 2026, no remedidos por el autor):

| Modelo | IncompeBench lenient | IncompeBench strict |
|---|---:|---:|
| Mixedbread (Wholembed V3, solo API) | 77,3 | 65,1 |
| Gemini Embedding 2 (solo API) | 72,5 | 64,0 |
| CLaMP 3 | 70,4 | 57,9 |
| ColQwen-Omni | 65,4 | 51,4 |
| TTMR++ | 64,5 | 50,2 |
| CLAP | 59,4 | 46,0 |

VibeBench: clasifica 1.831 canciones CC reservadas para 500 peticiones musicales reales; el top 10 de cada sistema lo califica un LLM (Phi-4). La concordancia con calificaciones validadas por humanos es kappa aprox. 0,47, por debajo del umbral habitual de 0,6, por lo que debe tratarse como senal secundaria. nDCG@10 sobre notas reescaladas:

| Sistema | nDCG@10 all | nDCG@10 test |
|---|---:|---:|
| vibe-embed-teacher (este repo) | 0,7939 | 0,7866 |
| LCO-Embedding-Omni-7B tal cual | 0,7494 | 0,7415 |
| e5-omni-7B tal cual | 0,7309 | 0,7214 |
| vibe-embed v1.2 (estudiante) | 0,7329 | 0,7191 |
| DCLAP (AudioMuse-AI) | 0,6371 | 0,6312 |
| LAION CLAP music + speech | 0,574 | 0,5683 |
| BM25 sobre fichas de canciones | 0,5307 | 0,5245 |

La model card menciona tambien MusicCaps (Google, CC BY-SA 4.0) como conjunto de prueba estandar, pero los datos de esa seccion aparecen truncados en la informacion disponible, por lo que no se incluyen.

## Requisitos de hardware

- GPU CUDA obligatoria; no se ha disenado para inferencia en CPU.
- Memoria GPU maxima medida: 20 GB en una NVIDIA L4, cargando un modelo cada vez (comportamiento por defecto en GPU de menos de 60 GB). Con `low_memory=False` se mantienen ambos modelos cargados, lo que exige mas memoria.
- Cabe en GPU de consumo de alta gama (por ejemplo, 24 GB) unicamente si se admite el modo de carga secuencial de un modelo a la vez; no hay datos medidos para esas tarjetas.
- GPU de centros de datos recomendadas: NVIDIA L4, A100, H100; el requisito practico es disponer de al menos ~20 GB de VRAM en el modo por defecto.
- Entorno probado: transformers 5.24.1, peft 0.22.0, torch 2.14.1, safetensors, numpy y ffmpeg para `load_audio`.
- Latencia y throughput no disponibles.
- El repositorio descarga las dos bases de 7B desde sus propios repositorios al primer uso; el espacio en disco debe contemplar ambos pesos ademas del snapshot del adaptador (0,1 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IncompeBench lenient / strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vibe-embed-teacher | 2 x 7B | no disponible | 79,2 / 71,2 | Apache-2.0 (LoRA) + bases | Hugging Face, pesos abiertos |
| LCO-Embedding-Omni-7B | 7B | no disponible | 76,9 / 68,2 | Apache-2.0 | Hugging Face |
| e5-omni-7B | 7B | no disponible | 74,4 / 65,3 | MIT | Hugging Face |
| vibe-embed v1.3 | 35 MB audio + 664 MB busqueda | no disponible | 72,1 / 62,4 | Apache-2.0 | Hugging Face, ejecutable en CPU |
| PE-AV large | no disponible | no disponible | 55,9 / 47,8 | Apache-2.0 | no disponible |
| LAION-CLAP music + speech | no disponible | no disponible | 53,3 / 44,0 | Apache-2.0 | no disponible |
| DCLAP | no disponible | no disponible | 56,2 / 46,5 | AGPL-3.0 | no disponible |
| Mixedbread Wholembed V3 | no disponible | no disponible | 77,3 / 65,1 | no disponible | solo API |
| Gemini Embedding 2 | no disponible | no disponible | 72,5 / 64,0 | no disponible | solo API |

## Limitaciones y advertencias

- Requiere GPU CUDA y dos modelos de 7B; no es viable para despliegue en entornos sin aceleracion o con presupuesto de memoria ajustado.
- Al combinar dos modelos con ponderacion fija (40 %/60 %) y PCA, la calidad depende de esas decisiones de diseno, que no se acompanan de un analisis de sensibilidad.
- El audio se procesa en ventanas de 30 s con promedio de vectores; fragmentos muy cortos (menos de 2 s) se descartan y la estructura temporal larga de una cancion se pierde.
- VibeBench se califica con un LLM (Phi-4) y su acuerdo con humanos es kappa aprox. 0,47, por debajo del umbral de 0,6; sus cifras deben tomarse como senal secundaria.
- Riesgo de alucinacion de similitud: el espacio vectorial puede ordenar mal canciones con descripciones ambiguas o fuera de la distribucion de entrenamiento; no se documentan analisis de sesgo.
- No se especifican idiomas soportados; la documentacion esta en ingles y no hay evidencia de rendimiento en castellano u otras lenguas.
- Las licencias dependen de terceros: Apache-2.0 para el LoRA y el codigo, con LCO-Embedding-Omni-7B (Apache-2.0) y e5-omni-7B (MIT) como bases; cualquier uso comercial debe verificar ambas.
- La model card indica que la tabla de VibeBench de la ficha de vibe-embed incluye al teacher LCO por separado, antes de la union con e5-omni-7B; esas cifras no corresponden a este modelo.
- El modelo no genera texto ni toma decisiones; es un extractor de features y debe integrarse en un pipeline de busqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Divi19/vibe-embed-teacher
- Estudiante vibe-embed: https://huggingface.co/Divi19/vibe-embed
- Demo vibe-search: https://huggingface.co/spaces/Divi19/vibe-search
- Dataset y benchmark: https://huggingface.co/datasets/Divi19/vibebench
- Modelo base LCO-Embedding-Omni-7B: https://huggingface.co/LCO-Embedding/LCO-Embedding-Omni-7B
- Modelo base e5-omni-7B: https://huggingface.co/Haon-Chen/e5-omni-7B
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Pagina de IncompeBench de Mixedbread: https://www.mixedbread.com/evals/incompebench
- Dataset MusicCaps: https://huggingface.co/datasets/google/MusicCaps
- Paper referenciado (arXiv:2502.10362): https://arxiv.org/abs/2502.10362
