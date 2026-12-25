# ditord/whisper-large-v3-turbo-armenian-mlx-4bit

## Resumen

`ditord/whisper-large-v3-turbo-armenian-mlx-4bit` es una conversión a 4 bits en formato MLX del modelo de reconocimiento automático del habla Whisper Large v3 Turbo ajustado para armenio. Lo publica el usuario `ditord` a partir del ajuste de Movses Movsesyan (`Chillarmo/whisper-large-v3-turbo-armenian`), que a su vez parte de `openai/whisper-large-v3-turbo`. El repositorio no añade entrenamiento nuevo: solo cambia el formato de almacenamiento y la precisión de los pesos para ejecutarse en Apple Silicon mediante la librería `mlx-whisper`.

El modelo resuelve la transcripción de voz en armenio (código de idioma `hy`) en equipos con memoria unificada limitada. Con 442 MB de pesos, es la variante más pequeña de la familia y la que menos memoria ocupa, a cambio de una ligera pérdida de precisión frente a la versión de 8 bits (824 MB) y a la de float16 (1,5 GB). En la comprobación publicada por el autor sobre 20 frases del test de Common Voice 20 en armenio, la versión 4 bits obtiene un 4,5 % de CER y un 25,0 % de WER, frente al 3,3 % de CER y 22,0 % de WER del modelo original en float32.

Su relevancia práctica es doble: por un lado, demuestra que un Whisper ajustado a un idioma de bajos recursos como el armenio puede ejecutarse en un Mac con un consumo de almacenamiento inferior a medio gigabyte; por otro, documenta un hallazgo importante sobre el ajuste fino, ya que el modelo tiende a transcribir solo la primera frase cuando recibe ventanas de 30 segundos con varias oraciones, por lo que conviene trocear el audio en pausas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, variante Large v3 Turbo |
| Parametros totales | no disponible (el modelo base Whisper Large v3 Turbo tiene unos 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s en la arquitectura Whisper; en la practica se recomiendan fragmentos de 10 s o menos |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 8 bits y float16 |
| Idiomas soportados | armenio (`hy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4 bits), tamano del repositorio 0,5 GB (442 MB de pesos) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Large v3 Turbo de OpenAI: un transformer encoder-decoder con atención estándar, especializado en transcripción de audio con ventanas de 30 segundos y tokens de timestamp. El ajuste para armenio se realizó sobre el dataset `Chillarmo/common_voice_20_armenian` (licencia CC0), compuesto por frases cortas de Common Voice 20 en armenio. No se documenta en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un ajuste supervisado de ASR, lo habitual es que no las haya.

Este repositorio es únicamente una conversión de formato y precisión: según la model card, «solo cambia el formato de almacenamiento y la precisión numérica; no añade entrenamiento nuevo». La conversión se realizó con `tools/convert_model.py` del proyecto `ditord/youtube-transcriber`, y la versión en 4 bits es la más pequeña de la serie, con precisión ligeramente inferior a la de 8 bits. El ajuste fino sobre frases cortas explica el comportamiento documentado con audio largo: cuando una ventana de 30 segundos contiene varias oraciones, el modelo tiende a escribir la primera y detenerse, por lo que el autor recomienda cortar el audio en pausas con un detector de voz (por ejemplo, Silero en `faster-whisper`) y transcribir cada fragmento sin timestamps.

## Capacidades

- Transcripción de voz a texto en armenio (`hy`) para audio de habla, con salida en texto plano.
- Detección y fijación de idioma mediante el parámetro `language="hy"` de `mlx_whisper.transcribe`.
- Procesamiento de audio de cualquier duración si se trocea previamente en pausas; el autor usa fragmentos de 10 segundos o menos.
- Nombre de modelo y ruta de repositorio de Hugging Face como entrada directa en `mlx-whisper`, sin descarga manual de pesos.
- Ejecución en Apple Silicon con inferencia en MLX; no requiere GPU discreta.
- No se documentan capacidades de traducción a otros idiomas, diarización de hablantes, tool calling, agentes ni razonamiento multi-paso, ya que es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de vídeos de YouTube en armenio: el autor mantiene la aplicación `youtube-transcriber`, que usa este modelo dentro de `engines.py` (función `speech_pieces`) para dividir el audio en piezas de habla y transcribirlas con MLX en un Mac.
- Subtitulado de contenido audiovisual en armenio: troceando el audio en pausas y transcribiendo cada fragmento sin timestamps se obtiene texto alineado por fragmentos, útil para generar subtítulos en lotes.
- Archivado y búsqueda de entrevistas o grabaciones en armenio: la transcripción permite indexar audio histórico en un Mac sin GPU dedicada, con 442 MB de pesos y un consumo de memoria mínimo.
- Investigación en ASR para idiomas de bajos recursos: sirve como referencia reproducible de cuantización a 4 bits en MLX, con tablas comparativas de CER y WER frente a float32, float16, 8 bits y CTranslate2 int8.
- Evaluación comparativa de cuantizaciones en un flujo de trabajo local: el autor mide 4,7 % de CER en 3,5 s sobre 55 s de habla en un Apple M5, frente a 8,9 % de CER en 21,8 s del original en transformers sobre MPS, lo que lo hace útil para pruebas rápidas de calidad y rendimiento.
- Asistentes de voz o dictado en armenio integrados en aplicaciones de escritorio para macOS: `mlx-whisper` expone una API de Python simple y los 442 MB permiten cargarlo en equipos con memoria unificada reducida.
- Prototipado de pipelines de ASR con detección de voz: combinando Silero VAD (como en `faster-whisper`) con este modelo se puede construir un pipeline de troceado y transcripción reutilizable en otros idiomas ajustados.

## Benchmarks y rendimiento

Comprobación rápida sobre 20 clips de una frase del test de Common Voice 20 en armenio, comparados con el modelo original en float32 (el autor indica que es una comprobación de integridad tras la conversión, no una evaluación completa):

| Version | Tamano | CER % | WER % |
|---|---|---|---|
| original (float32, transformers) | 3,1 GB | 3,3 | 22,0 |
| MLX float16 | 1,5 GB | 3,9 | 25,0 |
| MLX 8-bit | 824 MB | 3,9 | 26,2 |
| MLX 4-bit | 442 MB | 4,5 | 25,0 |
| CTranslate2 int8 (faster-whisper) | 780 MB | 3,8 | 24,4 |

Prueba con 55 segundos de habla (8 frases del test de Common Voice unidas):

| Configuracion | CER % | Tiempo de transcripcion (Apple M5) |
|---|---|---|
| original, transformers en MPS, trozos de 30 s | 8,9 | 21,8 s |
| MLX 4-bit, troceado en pausas | 4,7 | 3,5 s |
| MLX 8-bit, troceado en pausas | 5,1 | 4,2 s |
| float16, transformers en MPS, troceado en pausas | 4,5 | 12,4 s |
| CTranslate2 int8, CPU, troceado en pausas | 5,5 | 42,7 s (CPU; usar GPU o servidor x86) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks de texto. Los resultados completos del conjunto de test del modelo original están en la tarjeta de `ditord/whisper-large-v3-turbo-armenian`.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 442 MB de pesos en 4 bits; el consumo total de proceso no está detallado en la información disponible.
- GPU recomendadas: Apple Silicon con MLX (el autor mide tiempos en un Apple M5); no aplica CUDA para esta variante concreta.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada (Mac con chip M). Para GPUs NVIDIA se usan las variantes en otros formatos, como CTranslate2 int8 de `faster-whisper` o el modelo original en transformers.
- Opciones de despliegue: `mlx-whisper` (librería oficial de MLX para Whisper); el modelo original y sus variantes pueden ejecutarse con `transformers` y `faster-whisper` (CTranslate2).
- Latencia y throughput estimados: en el Apple M5 del autor, 55 segundos de habla transcritos en 3,5 s con MLX 4-bit y troceado en pausas; con el original en transformers sobre MPS y trozos de 30 s, 21,8 s; con CTranslate2 int8 en CPU, 42,7 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER % (20 clips CV20 hy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ditord/whisper-large-v3-turbo-armenian-mlx-4bit | Whisper Large v3 Turbo (unos 809 M en el base) | ventana de 30 s; recomendado trocear a 10 s | 4,5 | Apache 2.0 | MLX, 4 bits, 442 MB |
| ditord/whisper-large-v3-turbo-armenian-mlx-8bit | Whisper Large v3 Turbo | ventana de 30 s | 3,9 | Apache 2.0 | MLX, 8 bits, 824 MB |
| ditord/whisper-large-v3-turbo-armenian (float16/float32) | Whisper Large v3 Turbo | ventana de 30 s | 3,9 (float16) / 3,3 (float32) | Apache 2.0 | transformers, hasta 3,1 GB |
| CTranslate2 int8 (faster-whisper) del mismo ajuste | Whisper Large v3 Turbo | ventana de 30 s | 3,8 | Apache 2.0 | CTranslate2, 780 MB, CPU/GPU |

En WER, el 4 bits queda en 25,0 %, muy cerca del 26,2 % del 8 bits y del 24,4 % de CTranslate2 int8, con un tamano de pesos la mitad que este ultimo. Frente al original en float32 pierde 1,2 puntos de CER y 3 puntos de WER a cambio de reducir el tamano un 86 % (de 3,1 GB a 442 MB).

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente en frases cortas de Common Voice en armenio; con ventanas de 30 segundos que contienen varias oraciones tiende a transcribir solo la primera y detenerse, lo que pierde texto en transcripción de audio largo si no se trocea en pausas.
- La cuantización a 4 bits introduce una pérdida de precisión medible frente a float32 (CER de 4,5 % frente a 3,3 % en la comprobación de 20 clips); el autor recomienda la versión de 8 bits si la memoria lo permite.
- Solo soporta armenio (`hy`); no se documenta soporte de traducción, diarización ni otros idiomas.
- No se han publicado evaluaciones completas del ajuste en la información disponible; las cifras son de una comprobación de integridad sobre 20 clips y de una prueba de 55 segundos, no de una evaluación exhaustiva.
- Riesgo de alucinación y de errores en nombres propios, cifras o vocabulario fuera del dominio de Common Voice no está cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial; el dataset de entrenamiento Common Voice 20 en armenio es CC0, según la model card.
- La inferencia con esta variante concreta depende de MLX y de Apple Silicon; en equipos x86 o con GPU NVIDIA no se puede usar directamente y hay que recurrir a otras conversiones del mismo ajuste, como CTranslate2 int8 (con 42,7 s de latencia en CPU en la prueba del autor, frente a 3,5 s en MLX).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ditord/whisper-large-v3-turbo-armenian-mlx-4bit
- Modelo base del ajuste (misma copia): https://huggingface.co/ditord/whisper-large-v3-turbo-armenian
- Ajuste original en armenio: https://huggingface.co/Chillarmo/whisper-large-v3-turbo-armenian
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Chillarmo/common_voice_20_armenian
- MLX: https://github.com/ml-explore/mlx
- Aplicación de transcripción del autor: https://github.com/ditord/youtube-transcriber
