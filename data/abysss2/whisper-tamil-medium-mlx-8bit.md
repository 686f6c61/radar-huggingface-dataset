# abysss2/whisper-tamil-medium-mlx-8bit

## Resumen

`abysss2/whisper-tamil-medium-mlx-8bit` es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla (ASR) `vasista22/whisper-tamil-medium`, un fine-tuning de OpenAI Whisper medium para tamil (codigo de idioma `ta`). Lo publica el usuario abysss2 en Hugging Face y su objetivo es ofrecer una copia mas compacta utilizable en Apple Silicon mediante el runtime MLX, reduciendo el peso del repositorio de 1,53 GB (float16) a 0,82 GB.

El modelo deriva de Whisper medium, un transformer encoder-decoder con unos 769 millones de parametros, adaptado al tamil por Vasista Sai Lodagala. La cuantizacion es de tipo int8 con group size 64, aplicada a todas las capas `Linear` y `Embedding` mediante `nn.quantize` de MLX, dejando la tabla posicional del encoder en float16. Se ejecuta con la libreria `mlx-whisper` (probado con 0.4.3 y MLX 0.33.0).

Es relevante porque demuestra que la cuantizacion a 8 bits conserva practicamente la precision del original float16 en una lengua de bajos recursos como el tamil, con un WER de 59,35 frente a 59,38 del modelo sin cuantizar, y con menor consumo de memoria (1,53 GB frente a 2,24 GB) y un factor de tiempo real ligeramente mejor (0,162 frente a 0,197).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (transformer encoder-decoder) cuantizado a 8 bits |
| Parametros totales | Alrededor de 769 millones (correspondientes a Whisper medium; no se indica el recuento exacto en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de tokens; en audio, clips probados de hasta 30 segundos y `sample_len` limitado a 445 |
| Tipos de cuantizacion | Int8 (8 bits), group size 64, en capas `Linear` y `Embedding`; tabla posicional del encoder en float16 |
| Idiomas soportados | Tamil (`ta`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos propios del runtime MLX; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es OpenAI Whisper medium, un transformer encoder-decoder de tipo seq2seq para tareas de reconocimiento de voz que toma espectrogramas mel como entrada y genera transcripciones autorregresivamente. Sobre esa base, `vasista22/whisper-tamil-medium` es un fine-tuning especifico para tamil, realizado por Vasista Sai Lodagala. No se detalla en la informacion disponible el conjunto de datos exacto ni la metodologia de entrenamiento del fine-tuning original.

La aportacion de este repositorio es unicamente la conversion y cuantizacion: se parte de la conversion float16 (`abysss2/whisper-tamil-medium-mlx`) y se aplica `nn.quantize` de MLX con 8 bits y group size 64 a todas las capas lineales y de embedding, manteniendo la tabla posicional del encoder en float16. No hay entrenamiento adicional, RLHF ni DPO en esta version. Las etiquetas tipo think no aparecen en la documentacion.

## Capacidades

- Reconocimiento automatico del habla en tamil, con transcripcion de audio en formato que ffmpeg pueda leer (probado con clips de hasta 30 segundos).
- Entrada de audio a 16 kHz mono float32, cargada con `load_audio` de `mlx_whisper.audio`.
- Transcripcion condicionada al idioma (`language="ta"`), con control de temperatura y de `condition_on_previous_text`.
- Ejecucion local en equipos Apple Silicon mediante `mlx-whisper`, sin necesidad de GPU dedicada.
- Capacidades de traduccion, diarizacion, tool calling o agentes: no disponibles en la informacion proporcionada (es un modelo ASR monoidioma).

## Casos de uso

- Transcripcion de reuniones y notas de voz en tamil en equipos Mac: el modelo procesa clips de hasta 30 segundos con un factor de tiempo real de 0,162, por lo que transcribe en unos 0,16 segundos de cómputo por segundo de audio, adecuado para procesar grabaciones largas troceadas en fragmentos.
- Subtitulado de contenido audiovisual en tamil: con un CER de 26,02 y transcripcion estable en entorno local, se puede generar texto auxiliar para video cuya revision humana posterior corrija los errores.
- Prototipado de aplicaciones de voz en Apple Silicon: al necesitar unos 1,5 GB de memoria y ejecutarse con `mlx-whisper`, permite iterar rapidamente en un portatil Mac sin dependencias de nube ni GPU externa.
- Investigacion en lenguas de bajos recursos: sirve como referencia cuantizada reproducible para comparar el impacto de int8 frente a float16 en tamil, con metricas declaradas sobre el split de validacion de IndicVoices.
- Pipelines de analisis de llamadas o entrevistas en tamil: integrado en un script local que corta el audio en bloques de 30 segundos y concatena transcripciones, aprovechando la baja huella de memoria para ejecutar en segundo plano.
- Base para fine-tuning o evaluacion posterior en tamil: al mantener licencia Apache-2.0 y pesos MLX, se puede usar como punto de partida para experimentos de adaptacion o como linea base de comparacion frente a otros modelos ASR en tamil.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de tamil de IndicVoices (5.276 clips, 8,26 horas), medidos en un Apple M5 con 24 GB:

| Modelo | WER | CER | WER (verbatim) | Loops | Hangs | Real-time factor | Mediana s por clip | Memoria pico MLX |
|---|---|---|---|---|---|---|---|---|
| float16 | 59,38 | 26,07 | 56,08 | 19 | 0 | 0,197 | 0,93 | 2,24 GB |
| **8-bit (este modelo)** | **59,35** | **26,02** | 56,04 | 18 | 0 | 0,162 | 0,78 | 1,53 GB |

La diferencia de WER frente a float16 es de -0,04 puntos, con un intervalo de confianza del 95 % de -0,08 a +0,00, obtenido con bootstrap emparejado por hablante. No se han publicado en la informacion disponible benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Memoria estimada en inferencia: unos 1,5 GB de pico segun la model card (medido en M5 con 24 GB); el repo ocupa 0,82 GB en disco.
- Hardware probado: Mac con Apple Silicon, en concreto un M5 con 24 GB de RAM.
- No se indica compatibilidad con GPU NVIDIA ni con GPU de consumo tipo RTX 4090; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx-whisper` (probado con 0.4.3 y MLX 0.33.0); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: factor de tiempo real de 0,162 y mediana de 0,78 segundos por clip en el benchmark declarado.
- Dependencias: ffmpeg instalado para leer variedad de formatos de audio (`brew install ffmpeg` en Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento (IndicVoices tamil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abysss2/whisper-tamil-medium-mlx-8bit (este modelo) | ~769 M (Whisper medium), int8 | Clips probados de hasta 30 s | WER 59,35 / CER 26,02 | Apache-2.0 | Hugging Face, formato MLX |
| abysss2/whisper-tamil-medium-mlx (float16) | ~769 M (Whisper medium), float16 | Clips probados de hasta 30 s | WER 59,38 / CER 26,07 | Apache-2.0 | Hugging Face, formato MLX |
| vasista22/whisper-tamil-medium | ~769 M (Whisper medium) | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |

No hay datos en la informacion proporcionada sobre otros modelos ASR en tamil para una comparativa mas amplia.

## Limitaciones y advertencias

- El WER declarado es alto (59,35), aunque procede de una evaluacion con referencia normalizada y ajustes concretos indicados en la model card; conviene revisar esa configuracion antes de comparar con otras cifras.
- El modelo solo cubre tamil; no se ha validado su comportamiento en otros idiomas.
- Los resultados se han medido en un Apple M5 con 24 GB y clips de hasta 30 segundos; el rendimiento en otros equipos, en clip mas largos o sin trocear no esta documentado.
- La cuantizacion int8 puede introducir pequenas diferencias en la salida; el autor declara un intervalo de -0,08 a +0,00 puntos de WER frente a float16.
- La model card indica `verified: false` para las metricas declaradas en el model-index, es decir, no estan verificadas por un tercero.
- Al ser una copia derivada, la precision y el entrenamiento dependen del modelo original de Vasista Sai Lodagala; el autor del repo cuantizado no los ha generado.
- Para uso comercial, la licencia Apache-2.0 del modelo es permisiva, pero conviene revisar tambien la licencia del modelo base OpenAI Whisper (MIT) y los derechos de las grabaciones procesadas; los datos de IndicVoices estan bajo CC BY 4.0 y exigen atribucion.
- No se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-medium
- Conversion float16 asociada: https://huggingface.co/abysss2/whisper-tamil-medium-mlx
- Libreria `mlx-whisper`: https://pypi.org/project/mlx-whisper/
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
