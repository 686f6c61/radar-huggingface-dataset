# litert-community/voice-isolator

## Resumen

Voice Isolator para LiteRT es la conversión al formato `.tflite` del modelo `inworld/voice-isolator` de Inworld, publicada por la comunidad litert-community. Se trata de un modelo de audio-a-audio especializado en aislar la voz principal de una grabación a 48 kHz, eliminando ruido, música y voces secundarias más bajas. No es un modelo de lenguaje: es una red neuronal de procesamiento de señal de audio orientada a la mejora de voz (speech enhancement) y supresión de ruido.

El repositorio contiene tres ficheros LiteRT: dos para CPU (`voice_isolator_8s_fp32.tflite` con pesos float32 y `voice_isolator_8s_fp16w.tflite` con pesos float16) y uno para GPU (`voice_isolator_8s_rank_aligned_fp32.tflite` con pesos float32). Cada fichero empaqueta la red como un único grafo que recibe la STFT de una ventana de hasta 8 segundos; las etapas de pre y postprocesado (remuestreo, ventaneo, crossfade) las realiza el paquete Python del editor original.

Su relevancia radica en que permite ejecutar aislamiento de voz offline en dispositivos Android, sin depender de servicios en la nube, con un rendimiento medido de 3,66 s por ventana de 8 s en la GPU de un Snapdragon Galaxy S26. Está pensado para audio grabado, no para llamadas en tiempo real, ya que cada trama de salida utiliza la ventana completa de 8 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de mejora de voz que opera sobre STFT (dominio tiempo-frecuencia); topología interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de hasta 8 s (384.000 muestras a 48 kHz) |
| Tipos de cuantización | float32 (fp32), float16 en pesos (fp16w) |
| Idiomas soportados | no disponible (procesamiento de señal, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (tres variantes: fp32 CPU, fp16w CPU, fp32 rank-aligned GPU) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de bloques, mecanismos de atención o convoluciones). Lo que sí se describe es la interfaz del grafo: la firma `serving_default` recibe un tensor `spectrum` de tipo float32 con forma `[1, 801, 1025, 2]`, correspondiente a la STFT de una ventana de 8 s calculada con 2.048 puntos, hop de 480 (10 ms), ventana Hann periódica, tramas centradas y padding reflectante. La salida es una corrección sobre ese espectro que, tras STFT inversa, se suma al audio original de la ventana.

El modelo base es `inworld/voice-isolator` (revisión 9b0285b), del que esta publicación es una cuantización/conversión a LiteRT. No se dispone de información sobre el dataset de entrenamiento, número de tokens o horas de audio, ni sobre si se aplicaron técnicas de RLHF o ajuste fino. La innovación destacable es la conversión a un grafo único ejecutable en CPU y GPU de dispositivos móviles, con una variante "rank-aligned" reconstruida específicamente para GPU.

## Capacidades

- Aislamiento de voz principal en grabaciones de audio a 48 kHz.
- Eliminación de ruido de fondo, música y voces secundarias de menor nivel.
- Conservación de dos voces cuando están a niveles similares (comportamiento documentado).
- Procesamiento offline en dispositivo, sin conexión a servicios externos.
- Ejecución en CPU (fp32 y fp16w) y en GPU (fp32 rank-aligned).
- Procesamiento por ventanas de hasta 8 s con crossfade de 2 s entre ventanas consecutivas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de capacidades multilingües en el sentido textual; opera sobre señal de audio.

## Casos de uso

- Limpieza de grabaciones de podcast o entrevistas: el modelo recibe ventanas de 8 s de audio a 48 kHz y devuelve la voz del hablante principal sin música ni ruido, adecuado para postproducción offline en un Mac o en un móvil Android.
- Preprocesado de datasets de voz para entrenamiento de ASR: al aislar la voz principal se reduce la variabilidad acústica y se mejora la calidad de las transcripciones de referencia en corpus ruidosos.
- Aplicaciones Android de grabación de voz: integrando el `.tflite` en una app que pase cada ventana al grafo, se puede ofrecer aislamiento de voz local sin enviar audio a la nube, con la variante GPU en dispositivos Snapdragon o Pixel recientes.
- Transcripción de reuniones grabadas: el modelo elimina ruido de sala y voces de fondo antes de pasar el audio a un motor de reconocimiento de voz, mejorando la precisión en entornos domésticos.
- Restauración de archivos de audio antiguos o con ruido de cinta: el procesamiento por ventanas con crossfade permite limpiar grabaciones largas de forma por bloques sin cortes audibles.
- Filtrado de audio para vídeo y contenido para redes: separar la locución de la música de fondo en una grabación permite remezclar o sustituir la banda sonora manteniendo la voz limpia.
- Investigación en separación de fuentes: sirve como referencia cuantizada de un modelo de mejora de voz para comparar métricas SI-SDR frente a otras aproximaciones en dispositivos de recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles son métricas de velocidad y fidelidad respecto a la salida del editor original, no benchmarks estándar de NLP.

| Métrica | Dispositivo / variante | Resultado |
|---|---|---|
| Tiempo por ventana de 8 s (GPU) | Snapdragon Galaxy S26, `rank_aligned_fp32` | 3,66 s (menos de la mitad de la duración del audio) |
| Tiempo por ventana de 8 s (GPU) | Pixel 11 Pro, `rank_aligned_fp32` | 9,49 s (1,2 veces la duración del audio) |
| Tiempo por ventana de 8 s (CPU, 8 hilos) | Galaxy S26, `fp32` | 19,0 s (2,4 veces la duración del audio) |
| Tiempo por ventana de 8 s (CPU) | Pixel 11 Pro y Pixel 8a, `fp32` | ~67 s |
| SI-SDR vs. salida del editor (CPU) | 17 clips, `fp32` | ≥ 111 dB |
| SI-SDR vs. salida del editor (CPU) | 17 clips, `fp16w` | ≥ 78,9 dB |
| SI-SDR vs. salida del editor (GPU) | Galaxy S26, `rank_aligned_fp32` | ≥ 37,3 dB |
| SI-SDR vs. salida del editor (GPU) | Pixel 11 Pro, `rank_aligned_fp32` | ≥ 31,8 dB |
| Aceleración GPU vs. CPU 8 hilos | Galaxy S26 | 5,2× |
| Aceleración GPU vs. CPU 8 hilos | Pixel 11 Pro | 7,0× |

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/RAM estimada: en ejecuciones CPU el proceso que ejecuta el grafo alcanzó un pico de 3,6–3,8 GB de memoria; en GPU la memoria disponible cayó 3,3–4,2 GB durante cada ejecución.
- Tamaño de los ficheros: `fp32` 272,4 MB, `fp16w` 144,7 MB, `rank_aligned_fp32` 272,9 MB.
- GPU recomendadas: GPU de Snapdragon Galaxy S26 (Adreno) y Pixel 11 Pro (PowerVR) con `voice_isolator_8s_rank_aligned_fp32.tflite`; no probado en GPU de Mac ni en GPU del Pixel 8a.
- CPU: `voice_isolator_8s_fp32.tflite` probado en tres móviles Android y un Mac; `fp16w` como alternativa de menor tamaño.
- Cabe en dispositivos móviles de gama alta, pero el pico de memoria de 3,6–3,8 GB puede provocar que el sistema Android cierre apps en segundo plano (documentado en el Galaxy S26 con 8 hilos).
- Opciones de despliegue: LiteRT (runtime oficial), con script Python de referencia `isolate.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia: ver tabla de benchmarks; en GPU del Galaxy S26 es inferior a la duración del audio, en CPU es 2,4× o más lenta que el audio.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litert-community/voice-isolator | Mejora de voz, LiteRT | 8 s | Apache 2.0 | Hugging Face, 41 descargas | Conversión móvil del modelo de Inworld |
| inworld/voice-isolator | Mejora de voz, PyTorch | 8 s (según referencia) | Apache 2.0 | Hugging Face | Modelo base original, referencia de calidad |
| no disponible | — | — | — | — | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier uso en ese sentido es inadecuado.
- Diseñado para audio grabado, no para llamadas en vivo: cada trama de salida usa la ventana completa de 8 s, lo que impide el procesamiento en tiempo real estricto.
- Las dos variantes CPU (`fp32` y `fp16w`) produjeron NaN o salida incorrecta en todas las GPU probadas (Metal en Mac, Adreno en Galaxy S26, PowerVR en Pixel 11 Pro); solo la variante `rank_aligned_fp32` es apta para GPU.
- `rank_aligned_fp32` no se ha probado en la GPU de un Mac ni en la del Pixel 8a.
- Alto consumo de memoria: pico de 3,6–3,8 GB en CPU, con riesgo de que el sistema operativo cierre apps en segundo plano; en el Pixel 8a la memoria disponible cayó a 0,64–0,76 GB.
- Conserva dos voces si están a niveles similares, por lo que no garantiza separar voces solapadas de igual intensidad.
- No se dispone de información sobre sesgos, idiomas o comportamiento en dominios de audio específicos (música, entornos industriales).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el `NOTICE` y la licencia del modelo base.
- Velocidad aún en optimización según el editor; los tiempos pueden variar entre dispositivos y versiones del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/voice-isolator
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Repositorio GitHub del editor (código de referencia): https://github.com/inworld-ai/voice-isolator/tree/c73f3fab81a870410cbac50d2f05f25edc4d10aa/src/inworld/voice_isolation
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
