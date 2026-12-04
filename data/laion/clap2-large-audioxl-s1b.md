# laion/clap2-large-audioxl-s1B

## Resumen

CLAP2-L es un modelo contrastivo audio-texto desarrollado por LAION que proyecta clips de audio y descripciones en ingles a un espacio de embeddings compartido. Forma parte de la familia CLAP2, compuesta por cinco variantes de entre 27M y 340M parametros, y esta disenado para tareas de recuperacion audio-texto, clasificacion zero-shot de audio y extraccion de caracteristicas para clasificadores posteriores. Su relevancia actual radica en que se entrena desde cero sobre LAION-Audio-XL, un corpus de 366 millones de pares audio-texto, y en que su torre de audio acepta clips de longitud arbitraria sin recorte ni padding fijo.

La arquitectura combina una torre de audio basada en un vision transformer NaFlex que opera sobre parches de espectrograma log-mel, con una torre de texto de estilo GPT-2. El modelo completo suma 340 millones de parametros y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con OpenCLIP. Con 8.023 descargas y una ventana de contexto de texto de 256 tokens, esta pensado tanto para investigacion como para integracion en pipelines de curacion de datos y clasificacion de audio a escala.

Frente a otros modelos audio-texto, CLAP2-L destaca por su rendimiento en los benchmarks MAEB-30 (53,6 %), HEAR-17 (81,9 %) y MSEB (30,3 %), y por ofrecer variantes mas ligeras que permiten ajustar el coste computacional a cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres: vision transformer NaFlex sobre parches log-mel (audio) + transformer de texto estilo GPT-2 |
| Parametros totales | 340.073.856 (ambas torres) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Texto: 256 tokens. Audio: clips de hasta 30 s evaluados (acepta mas, sin evaluar) |
| Tipos de cuantizacion | no disponible (pesos en float32; entrenamiento con autocast bf16) |
| Idiomas soportados | Ingles (texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con open_clip_torch) |

## Arquitectura y entrenamiento

El modelo sigue un esquema contrastivo de dos torres. La torre de audio es un vision transformer NaFlex que procesa parches de 16x16 sobre un espectrograma log-mel de 128 bins (50 Hz a 16 kHz, hop de 320 muestras), lo que produce 50 tokens por segundo de audio. Al no exigir recorte ni padding a una longitud fija, puede procesar clips de cualquier duracion y generar un unico embedding por clip. La torre de texto es un transformer estilo GPT-2 con tokenizador BPE sensible a mayusculas y contexto de 256 tokens. Ambas torres se proyectan a un espacio de embeddings compartido mediante aprendizaje contrastivo.

El entrenamiento se realizo desde cero sobre LAION-Audio-XL, con 366 millones de pares audio-texto, durante 1.024 millones de muestras vistas con un schedule de learning rate WSD (warmup-stable-decay). Los clips de entrenamiento se organizaron en buckets de longitud de 6,9, 9,0, 13,0, 22,6 y 30,1 segundos. No se menciona en la informacion disponible el uso de RLHF ni DPO, algo coherente con un modelo puramente contrastivo de embeddings.

## Capacidades

- Extraccion de embeddings de audio y de texto en un espacio compartido, con normalizacion opcional.
- Recuperacion audio-texto (audio-text retrieval) en ambas direcciones.
- Clasificacion zero-shot de audio mediante prompts de texto en lenguaje natural.
- Clasificacion supervisada y clustering sobre embeddings de audio.
- Procesamiento de audio de cualquier frecuencia de muestreo y numero de canales (se remuestrea a 32 kHz y se convierte a mono).
- Procesamiento por lotes de varios clips con enmascaramiento de padding mediante `patch_valid`.
- Curacion y filtrado de datos de audio por consultas de texto.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio-audio.

## Casos de uso

- Etiquetado automatico de archivos de audio: el modelo permite clasificar clips en categorias definidas por captions de texto sin entrenamiento adicional, util para organizar librerias de efectos de sonido o archivos de radio.
- Curacion de datasets de audio a gran escala: filtrar o rankear millones de clips por consultas textuales, aprovechando los embeddings para descartar muestras irrelevantes antes de un entrenamiento posterior.
- Busqueda semantica de audio: indexar los embeddings de audio de un catalogo y recuperar clips a partir de descripciones en lenguaje natural, por ejemplo "un coche arrancando en una calle lluviosa".
- Clasificacion de eventos sonoros en entornos urbanos: usar los embeddings como caracteristicas de entrada a un clasificador ligero para detectar sirenas, trafico o voces en grabaciones continuas segmentadas en ventanas de hasta 30 s.
- Moderacion de contenido audiovisual: puntuar clips frente a captions de categorias prohibidas y priorizar la revision humana de los que obtengan mayor similitud.
- Investigacion en representaciones audio-texto: servir como baseline reproducible para comparar tecnicas contrastivas, dado que la familia CLAP2 cubre cinco tamanos con el mismo protocolo de evaluacion.
- Analisis de musica y sonido ambiental: separar o agrupar segmentos por similitud de embeddings para tareas de segmentacion y descubrimiento de estructura.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Modelo | Parametros | MAEB-30 | HEAR-17 | MSEB |
|---|---|---|---|---|
| CLAP2-L (este modelo) | 340,1M | 53,6 | 81,9 | 30,3 |
| CLAP2-M | 152,8M | 52,3 | 81,4 | 29,4 |
| CLAP2-S | 103,9M | 51,8 | 81,8 | 29,8 |
| CLAP2-XS | 48,3M | 49,1 | 80,6 | 27,6 |
| CLAP2-XXS | 27,3M | 46,2 | 79,1 | 28,0 |

MAEB-30 es la media sobre 30 tareas del Massive Audio Embedding Benchmark (clasificacion, clasificacion zero-shot, clasificacion de pares, clustering y recuperacion, en dominios de habla, musica y sonido). HEAR-17 es la media sobre 17 tareas HEAR (todas excepto Beehive y Maestro 5h). MSEB es la media sobre 62 puntuaciones MSEB en ingles. No se han publicado en la informacion disponible comparaciones numericas con modelos de otros autores.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 340M de parametros ocupan aproximadamente 1,4 GB; el coste real depende de la longitud del audio, ya que la atencion es cuadratica con el numero de parches.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para clips cortos; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, siempre que se limite el tamano de lote y la duracion de los clips.
- Opciones de despliegue: `open_clip_torch` (>= 4.2.1) es la via oficial documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El coste crece de forma cuadratica con la longitud del audio por el uso de atencion completa, por lo que se recomienda segmentar grabaciones largas en tramos de hasta 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| CLAP2-L | 340,1M | Hasta 30 s evaluados, acepta mas | Apache 2.0 | Hugging Face, OpenCLIP |
| CLAP2-M | 152,8M | Igual que L | Apache 2.0 | Hugging Face, OpenCLIP |
| CLAP2-S | 103,9M | Igual que L | Apache 2.0 | Hugging Face, OpenCLIP |

Dentro de la propia familia CLAP2, la variante L obtiene las mejores puntuaciones en MAEB-30 y MSEB, mientras que S iguala practicamente a M en HEAR-17 (81,8 frente a 81,4) con un 32 % menos de parametros. No se dispone en la informacion proporcionada de datos de modelos comparables de otros autores (por ejemplo, CLAP original de LAION o modelos audio-texto de otros laboratorios) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo procesa texto en ingles; las captions en otros idiomas no estan soportadas.
- El tokenizador es sensible a mayusculas: los textos escritos integramente en mayusculas se tokenizan en piezas raras y obtienen peores puntuaciones. Conviene normalizar a minusculas o escribir en caja normal.
- Los benchmarks se calcularon solo con los primeros 30 s de cada clip; el comportamiento con clips mas largos no esta evaluado y el coste crece de forma cuadratica.
- Riesgo de sesgo heredado de LAION-Audio-XL: la composicion del corpus puede infrarepresentar ciertos dominios, acentos o tipos de sonido.
- Riesgo de alucinacion en el sentido de asignar alta similitud a captions incorrectas, especialmente con etiquetas escuetas o negaciones; la model card recomienda usar frases completas y evitar negaciones.
- Para clasificacion zero-shot se recomienda promediar varios captions por clase y restar la puntuacion media de cada clase antes de tomar la decision, lo que anade complejidad al pipeline.
- Los pesos se distribuyen en float32; no se documentan versiones cuantizadas oficiales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento y citar el paper y el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Paper: https://arxiv.org/abs/2611.11592
- Codigo: https://github.com/LAION-AI/clap2
- Pagina del proyecto: https://projects.laion.ai/clap2/
- Demo: https://huggingface.co/spaces/Spatenfe/LAION-Audio-XL_Demo
- Variante M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Variante S: https://huggingface.co/laion/clap2-small-audioxl-s1B
- Variante XS: https://huggingface.co/laion/clap2-xs-audioxl-s1B
- Variante XXS: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
