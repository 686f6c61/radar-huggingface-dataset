# KovaML/Cohere-Transcribe-2-Nano-4bit-MLX

## Resumen

Cohere-Transcribe-2-Nano-4bit-MLX es una cuantizacion de 4 bits del modelo de reconocimiento automatico del habla Cohere Transcribe 2 Nano (450 millones de parametros), publicada por el usuario KovaML para ejecucion local en Macs con Apple Silicon mediante la libreria MLX. El checkpoint original procede de CohereLabs y este build lo adapta al ecosistema `mlx-audio`, manteniendo las capacidades del modelo base: transcripcion en 14 idiomas, seleccion automatica del idioma, transcripcion literal o limpia y marcas de tiempo a nivel de palabra.

La relevancia de este build es su reduccion de huella de memoria. Segun la model card, con cuantizacion affine de 4 bits y grupo de 64, el archivo de pesos pasa de 912 MB (BF16) a 365 MB, y el pico de memoria del proceso baja de 1.079 MB a 555 MB en una prueba con 200 clips en ingles, sin degradar la tasa de error de palabra (WER 7,27% frente a 7,47% del BF16). Esto permite ejecutar un modelo ASR multilingue en portatiles Apple Silicon sin depender de servicios en la nube.

El modelo esta orientado a desarrolladores que necesitan transcripciones privadas y offline en macOS, con soporte para ingles, espanol, frances, aleman, italiano, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla de Cohere (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 450 millones (modelo base Cohere Transcribe 2 Nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica division de audio mayor de 20 s en puntos silenciosos; no especifica contexto en tokens) |
| Tipos de cuantizacion | 4 bits, affine, group size 64 (tambien se comparan builds de 8, 6 y 4 bits con grupo 32 en la model card) |
| Idiomas soportados | 14: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Cohere Transcribe 2 Nano en la model card proporcionada. Se sabe que el modelo consume audio y genera texto con marcas de tiempo opcionales a nivel de palabra, lo que implica un componente de alineacion (el repositorio incluye el directorio `alignment_tokenizer/`). El modelo base tiene 450 millones de parametros y soporta transcripcion literal o limpia.

La cuantizacion de este build se realizo con `mlx_audio.convert` (mlx-audio 0.6.11, MLX 0.32.5), aplicando cuantizacion affine de 4 bits con grupo de 64 al checkpoint BF16 original sin otras modificaciones. La model card reporta que el proceso de cuantizacion mantuvo las funciones del original: 14 idiomas, seleccion automatica de idioma, modos de transcripcion literal y limpia, y marcas de tiempo. No se detallan datos de entrenamiento ni tecnicas como RLHF o DPO en la informacion disponible.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas.
- Seleccion automatica del idioma o especificacion manual (`language="en"`).
- Modos de transcripcion literal (`verbatim`) y limpia (`clean`).
- Marcas de tiempo a nivel de palabra mediante el `alignment_tokenizer` incluido.
- Segmentacion automatica de audio largo (divide audios de mas de 20 s en puntos silenciosos).
- Ejecucion local en Apple Silicon mediante MLX y `mlx-audio`.
- Carga con la API estandar `mlx_audio.stt.load` y generacion con `model.generate(...)`.
- Inferencia offline sin conexion a servicios externos.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa reuniones grabadas en cualquiera de los 14 idiomas soportados y genera actas con marcas de tiempo, sin enviar audio a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico de video: con el `alignment_tokenizer` incluido, se pueden generar subtitulos sincronizados por palabra para videos en ingles, espanol u otros idiomas europeos y asiaticos.
- Notas de voz a texto en aplicaciones macOS: al ocupar unos 555 MB de pico de memoria y 365 MB en disco, puede integrarse en apps de escritorio para Apple Silicon sin agotar la memoria unificada del portatil.
- Investigacion en ASR comparativa: la model card documenta WER por conjunto de datos (AMI, Earnings-22, LibriSpeech test-clean/test-other, GigaSpeech), lo que facilita reproducir experimentos de cuantizacion y medir el impacto de 4 bits frente a BF16.
- Transcripcion de grabaciones de atencion al cliente: el modelo admite modo `clean`, que elimina muletillas y normaliza la salida, util para generar registros legibles de llamadas.
- Procesamiento por lotes de audio corto: con 113x de velocidad en tiempo real (medido en un MacBook Pro M5 Pro), se pueden transcribir horas de audio en minutos en una sola maquina.
- Internacionalizacion de contenido: al soportar 14 idiomas con deteccion automatica, puede usarse en pipelines que reciben audios de distintas regiones sin configurar un idioma fijo por peticion.

## Benchmarks y rendimiento

La model card incluye resultados propios medidos sobre 200 clips en ingles (40 filas consecutivas de cinco conjuntos del Open ASR Leaderboard, 11,5 minutos, 2.049 palabras de referencia), con normalizacion simple y sin expansion de numeros, por lo que los valores absolutos no son comparables al leaderboard oficial. La comparativa es entre builds del mismo modelo:

| Build | Pesos | WER global | WER media de 5 conjuntos | RAM pico | RAM en reposo | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | 912 MB | 7,47% | 9,58% | 1.079 MB | 1.064 MB | 88x |
| 8 bits, grupo 64 | 565 MB | 7,47% | 9,58% | 746 MB | 733 MB | 104x |
| 6 bits, grupo 64 | 465 MB | 7,27% | 9,20% | 660 MB | 638 MB | 108x |
| 4 bits, grupo 64 (este repo) | 365 MB | 7,27% | 9,29% | 555 MB | 543 MB | 113x |
| 4 bits, grupo 32 | 390 MB | 7,47% | 9,57% | 580 MB | 567 MB | 111x |

WER desglosado, BF16 frente a 4 bits: AMI 8,00% -> 7,06%, Earnings-22 19,42% -> 18,71%, LibriSpeech test-clean 1,25% -> 1,25%, test-other 3,43% -> 3,64%, GigaSpeech 15,81% -> 15,81%.

La diferencia entre builds es de 4 palabras (153 frente a 149 errores), dentro del ruido del conjunto. Las mediciones se realizaron en un MacBook Pro M5 Pro (64 GB de memoria unificada, macOS 27.3), una ejecucion por build, bajo carga variable. La velocidad se expresa como segundos de audio por segundo de computo. No se han publicado comparaciones frente a modelos ASR de terceros en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 365 MB (archivo de pesos del build 4 bits). Tamano del repo en Hugging Face: 0,4 GB.
- RAM pico medida: 555 MB (RAM en reposo: 543 MB) con `mx.set_cache_limit(256 MB)`, `mx.clear_cache()` tras cada peticion y segmentacion de audio mayor de 20 s. Sin estas optimizaciones, una serie de diez grabaciones de 10 a 120 s alcanzo 650 MB de pico con el build 4 bits.
- Compatibilidad: requiere Apple Silicon y MLX 0.32.5 con `mlx-audio` 0.6.11. No se indica soporte para GPU CUDA, CPU x86 u otros backends.
- GPU recomendadas: cae holgadamente en cualquier Mac con chip de la serie M (la prueba fue con M5 Pro de 64 GB). No se especifican otros chips.
- Latencia y throughput: 113x tiempo real (segundos de audio procesados por segundo de computo) en M5 Pro, segun la model card.
- Opciones de despliegue: linea de comandos `python -m mlx_audio.stt.generate` y API Python `mlx_audio.stt.load` / `model.generate`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Aspecto | Cohere-Transcribe-2-Nano-4bit-MLX | Cohere-Transcribe-2-Nano BF16 | Cohere-Transcribe-2-Nano 8bit |
|---|---|---|---|
| Parametros | 450M | 450M | 450M |
| Pesos | 365 MB | 912 MB | 565 MB |
| WER global (200 clips EN) | 7,27% | 7,47% | 7,47% |
| RAM pico | 555 MB | 1.079 MB | 746 MB |
| Velocidad | 113x | 88x | 104x |
| Idiomas | 14 | 14 | 14 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato | MLX safetensors 4 bits | BF16 | MLX safetensors 8 bits |

No hay en la informacion disponible comparaciones con modelos ASR de otros fabricantes (por ejemplo Whisper o variantes, o modelos de terceros) que permitan una tabla externa con datos verificados.

## Limitaciones y advertencias

- La evaluacion se limita a 200 clips en ingles (2.049 palabras), por lo que el WER medido en otros idiomas no esta cuantificado en la model card.
- La comparativa de WER entre builds se realizo con una normalizacion simple (minusculas, puntuacion y muletillas eliminadas, numeros sin expandir); los valores absolutos no son comparables con el Open ASR Leaderboard.
- La mejora aparente de WER del build 4 bits frente al BF16 (4 palabras de diferencia) esta dentro del ruido del conjunto; no debe interpretarse como una mejora real de precision.
- El build solo es ejecutable en Apple Silicon con MLX; no es compatible con CUDA, CPU x86 ni con runtimes como llama.cpp o vLLM.
- La model card advierte que sin `mx.set_cache_limit`, `mx.clear_cache()` y segmentacion de audio largo, la memoria crece con la duracion de las grabaciones.
- No se detalla la arquitectura interna ni el contexto en tokens del modelo base; para audios muy largos se depende de la segmentacion por puntos silenciosos.
- No hay informacion sobre sesgos, tasas de alucinacion o comportamiento en audio con ruido extremo o acentos fuera de los idiomas listados.
- El recuento de parametros no ha sido verificado por la plataforma; el tamano de 450M procede de la model card.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base CohereLabs y del directorio `USAGE.md` referenciado por el autor.
- El autor del repo (KovaML) y la model card citan la ruta de descarga `GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX`, distinta del ID publico `KovaML/Cohere-Transcribe-2-Nano-4bit-MLX`; conviene verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/KovaML/Cohere-Transcribe-2-Nano-4bit-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Repositorio de mlx-audio: https://github.com/Neywa-Labs/mlx-audio
- Dataset de evaluacion (Open ASR Leaderboard): https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- USAGE.md del repositorio: https://huggingface.co/KovaML/Cohere-Transcribe-2-Nano-4bit-MLX/blob/main/USAGE.md
- Organizacion GerdaML citada en la model card: https://huggingface.co/GerdaML
