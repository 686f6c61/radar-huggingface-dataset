# mlboydaisuke/Voice-Isolator-v1.5-LiteRT

## Resumen

Voice-Isolator-v1.5-LiteRT es una conversion no oficial del modelo Voice Isolator v1.5 de Inworld AI al formato LiteRT (anteriormente TensorFlow Lite), publicada por el usuario mlboydaisuke. El modelo original es un sistema de mejora de voz y separacion de fuentes de audio que recibe una grabacion ruidosa y devuelve dos senales: la voz aislada y el resto del audio (ruido, musica de fondo, otros hablantes). Esta version LiteRT redistribuye la red original en 60 ficheros TFLite independientes y reimplementa en NumPy las etapas de pre y postprocesado que rodean a la red, con el objetivo de ejecutar el modelo en dispositivos locales sin depender de PyTorch.

La relevancia de esta variante radica en su enfoque on-device: los pesos se ofrecen en dos precisiones (fp32 y fp16), el pipeline completo cabe en menos de 1 GB de disco y se ha verificado en un telefono Pixel 11 Pro ejecutando los 28 ficheros empleados para voz en CPU. No obstante, el propio autor advierte de que la velocidad aun se esta optimizando y de que no sirve para audio en tiempo real en CPU de escritorio. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de separacion de fuentes de audio convertida a LiteRT (60 ficheros TFLite); arquitectura interna del modelo original no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp32 (525 MB) y fp16 (264 MB) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (60 ficheros por precision) + script Python `voice_isolator_litert.py` |
| Frecuencia de muestreo | 48 kHz (entrada convertida a 48 kHz si difiere; salida 48 kHz float32) |
| Tamano del repositorio | 0,8 GB |
| Modelo base | inworld/voice-isolator-v1.5 (revision 00f89ea8) |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal original de Inworld AI. Lo que si se documenta es el proceso de conversion: la red del modelo offline de Voice Isolator v1.5 se ha dividido en 60 ficheros LiteRT pequenos, y las operaciones que los rodean (carga de audio, normalizacion, concatenacion de salidas, escritura de WAV) se han reescrito en NumPy dentro del script `voice_isolator_litert.py`. Los pesos se ofrecen en dos variantes: `fp32/` con los 60 ficheros en float32 (525 MB) y `fp16/` con los pesos almacenados en 16 bits (264 MB).

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de ajuste. La model card del autor de la conversion indica que el modelo original incluye un modelo separado en tiempo real que no forma parte de esta conversion. La verificacion realizada por el autor compara siete ejecuciones (con `fp32` y `fp16`) frente a la salida del modelo PyTorch original sobre clips de 2,5 a 10,8 segundos: la diferencia maxima por muestra fue de 0,0000023 en `fp32` y 0,00006 en `fp16` (escala completa 1).

## Capacidades

- Separacion de voz y fondo: recibe una grabacion ruidosa y genera dos ficheros WAV, uno con la voz y otro con el resto del audio.
- Modos de seleccion de voz mediante la opcion `--keep`:
  - `main` (por defecto): conserva el hablante principal; si hay dos personas con volumen similar, normalmente se conservan ambas.
  - `all`: conserva a todos los hablantes de la conversacion.
  - `vocals`: separa la voz cantada de una cancion (en estereo si la entrada es estereo) y deja el acompanamiento en el otro fichero.
- Supresion de ruido: la model card cita pruebas con siseo, musica, trafico, zumbido y un segundo hablante.
- Procesamiento de audio a 48 kHz con salida en float32 de 32 bits.
- Conversion automatica de frecuencias de muestreo distintas de 48 kHz a 48 kHz.
- Ejecucion on-device: los 28 ficheros usados para voz se ejecutaron en CPU de un Pixel 11 Pro con resultado coincidente con la ejecucion en Linux.
- No incluye el modelo en tiempo real del proyecto original; no es un modelo de texto ni soporta tool calling, agentes ni capacidades multilingues en el sentido de LLM.

## Casos de uso

- Limpieza de grabaciones de voz para podcast o videollamadas: el modo `--keep main` permite obtener una pista de voz limpia y una pista de fondo separada a partir de una grabacion con ruido ambiental, siseo o musica, util para editar ambas pistas por separado.
- Extraccion de voz en grabaciones de campo o entrevistas: el modo `--keep all` conserva a todos los interlocutores cuando hay varias personas hablando, lo que facilita la transcripcion posterior con un sistema ASR.
- Separacion de pistas musicales (karaoke o remezcla): el modo `--keep vocals` divide una cancion en voz y acompanamiento, en estereo si la entrada lo es, lo que permite generar versiones instrumentales o aislar la voz para analisis.
- Preprocesado para pipelines de reconocimiento de voz: eliminar ruido de trafico, zumbido o musica antes de pasar el audio a un motor ASR puede mejorar la calidad de la transcripcion en entornos ruidosos.
- Prototipado en dispositivos moviles: al estar en LiteRT y haberse validado en CPU de un Pixel 11 Pro, sirve para experimentar con mejora de voz local sin enviar audio a la nube, aunque el autor advierte de que no es apto para audio en vivo.
- Procesado por lotes de archivos WAV en escritorio Linux: el script acepta un WAV de entrada y genera las dos pistas de salida, por lo que puede integrarse en un flujo de trabajo que procese grabaciones almacenadas (no en tiempo real) en maquinas Linux x86-64 con Python 3.12.
- Evaluacion comparativa de conversiones LiteRT: al incluir verificacion numerica frente al modelo PyTorch original, es util como referencia para validar pipelines de conversion de modelos de audio a LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo de audio) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son mediciones de latencia y memoria en un Intel Core Ultra 9 386H:

| Prueba | Duracion del audio | Tiempo de ejecucion |
|---|---|---|
| Voz (modo por defecto) | 3 s | 8-9 s |
| Cancion estereo (modo `vocals`) | 3 s | 24 s |
| Voz (modo por defecto) | 11 s | 42 s (incluye carga del modelo) |

El proceso consumio hasta 2,5 GB de memoria en estas ejecuciones; no se midieron grabaciones mas largas, como una cancion completa. En el Pixel 11 Pro se ejecutaron los 28 ficheros `fp32` de voz en CPU sobre un segundo de audio, con coincidencia respecto al resultado en Linux; no se probaron los 32 ficheros restantes (canciones) en telefono.

## Requisitos de hardware

- VRAM/GPU: el autor recomienda usar la CPU. La GPU del Pixel 11 Pro no es utilizable con los ficheros `fp32` (`time0.tflite`, segundo fichero de voz, no cargo y la ejecucion se detuvo). Los ficheros `fp16` no se probaron en GPU y no se probo ninguna otra GPU.
- Memoria: hasta 2,5 GB de RAM observados en las ejecuciones de escritorio; el repositorio ocupa 0,8 GB en disco (525 MB `fp32`, 264 MB `fp16`).
- CPU de escritorio: ejecucion lenta (8-9 s para 3 s de voz en un Intel Core Ultra 9 386H); no apta para audio en tiempo real.
- Movil: validado en CPU de Pixel 11 Pro con los 28 ficheros `fp32` de voz; no probado en iPhone, NPUs, Macs, Windows ni telefonos distintos del Pixel 11 Pro.
- Despliegue: script Python `voice_isolator_litert.py` con `ai-edge-litert==2.5.0`, NumPy y `huggingface_hub`, sobre Linux x86-64 con Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Alternativa con GPU movil: para Voice Isolator v1 (solo hablante principal), el autor remite a `litert-community/voice-isolator`, que incluye un fichero que si funciona en la GPU del Pixel 11 Pro y del Snapdragon Galaxy S26.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Voice-Isolator-v1.5-LiteRT (este) | Separacion de voz/fondo en LiteRT | no disponible | no aplica | Apache 2.0 | Hugging Face, 60 ficheros TFLite por precision | Conversion no oficial; modos `main`, `all`, `vocals`; lento en CPU de escritorio |
| inworld/voice-isolator-v1.5 | Modelo original (PyTorch) | no disponible | no aplica | Apache 2.0 | Hugging Face | Incluye modelo offline y modelo en tiempo real separado; referencia de calidad |
| litert-community/voice-isolator | Voice Isolator v1 en LiteRT | no disponible | no aplica | no disponible | Hugging Face | Solo hablante principal; dispone de fichero con soporte GPU en Pixel 11 Pro y Snapdragon Galaxy S26 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Lento en CPU de escritorio y no apto para audio en tiempo real; el modelo en tiempo real del proyecto original no esta incluido.
- Debe usarse la CPU: los ficheros `fp32` fallaron al cargar en la GPU del Pixel 11 Pro; `fp16` no se probo en GPU.
- Limitaciones heredadas del original: la voz cantada puede perder brillo con bateria fuerte o desaparecer en notas largas o procesadas, y no se reconstruye informacion perdida en la grabacion.
- No incluye codigo de aplicacion Android: una app debe portar las etapas de `voice_isolator_litert.py`.
- No probado en Macs, Windows, iPhone, NPUs, `fp16` en telefono ni telefonos distintos del Pixel 11 Pro.
- La entrada debe ser un WAV con muestras enteras o float; los ficheros de salida con el mismo nombre en la carpeta se sobrescriben.
- Conversion no oficial: no procede de Inworld AI y la velocidad aun se esta optimizando.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con los creditos de los datos de entrenamiento del modelo original.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a un modelo de audio) ni sobre el rendimiento con idiomas concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Voice-Isolator-v1.5-LiteRT
- Modelo original: https://huggingface.co/inworld/voice-isolator-v1.5
- Revision del modelo original usada en la conversion: https://huggingface.co/inworld/voice-isolator-v1.5/tree/00f89ea8f934516d17cb340a32f473811f19a149
- Repositorio GitHub de Inworld AI con grabaciones de demo: https://github.com/inworld-ai/voice-isolator/tree/81e8779bb541a3028679caeaa9008ae086d0cc87/demo/examples
- Alternativa LiteRT con soporte GPU: https://huggingface.co/litert-community/voice-isolator
- Licencia: https://huggingface.co/mlboydaisuke/Voice-Isolator-v1.5-LiteRT/blob/main/LICENSE
- Aviso de creditos: https://huggingface.co/mlboydaisuke/Voice-Isolator-v1.5-LiteRT/blob/main/NOTICE
