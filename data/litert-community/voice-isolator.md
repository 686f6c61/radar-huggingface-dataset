# litert-community/voice-isolator

## Resumen

Voice Isolator para LiteRT es una conversión del modelo `inworld/voice-isolator` de Inworld a formato LiteRT (`.tflite`), publicada por la comunidad `litert-community` para ejecución local en dispositivos Android y macOS. Su tarea es la separación de voz en primer plano: a partir de una grabación a 48 kHz, conserva la voz principal y elimina ruido, música y voces más débiles, siempre que no estén al mismo nivel que la voz objetivo. Es un modelo de audio a audio orientado a grabaciones, no a llamadas en tiempo real.

La relevancia de esta publicación radica en que permite ejecutar un modelo de mejora de voz de aproximadamente 272 MB en FP32 (o 145 MB en FP16) completamente offline en hardware móvil, sin depender de servicios en la nube. Se distribuyen tres variantes: dos para CPU (`voice_isolator_8s_fp32.tflite` y `voice_isolator_8s_fp16w.tflite`) y una reconstruida para GPU (`voice_isolator_8s_rank_aligned_fp32.tflite`). El grafo procesa ventanas de hasta 8 segundos que contienen el STFT de la señal, y el resto del pipeline (resampleo, ventaneo, corrección e ISTFT) corre a cargo del código de la aplicación o del paquete Python del editor original.

El modelo está publicado bajo licencia Apache 2.0 y hereda la licencia y el NOTICE del modelo base de Inworld. La precisión en CPU es muy cercana a la del modelo original (SI-SDR de al menos 111 dB en FP32 y 78,9 dB en FP16 frente a la salida del editor), aunque el rendimiento en CPU es aún lento: 19,0 s para una ventana de 8 s en un Snapdragon Galaxy S26 con 8 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de audio a audio (grafo LiteRT/TFLite) que opera sobre el STFT; arquitectura interna no detallada |
| Parametros totales | No disponible (tamaños de fichero: 272.390.120 bytes en FP32; 144.698.560 bytes en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de hasta 8 s (384.000 muestras) |
| Tipos de cuantizacion | Float32 y float16 (pesos mayoritariamente FP16 con 236 operadores DEQUANTIZE) |
| Idiomas soportados | No disponible (modelo independiente del idioma; opera sobre audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (grafo con firma `serving_default`) |

## Arquitectura y entrenamiento

El modelo es una red de predicción sobre el espectrograma de la señal. El pipeline de inferencia es el siguiente: la grabación se mezcla a mono y se remuestrea a 48 kHz; se corta en ventanas de hasta 8 s (384.000 muestras) con solapamiento de 2 s (cada ventana empieza 6 s después de la anterior, salvo la última); cada ventana se transforma con un STFT de 2.048 puntos, hop de 480 (10 ms), ventana Hann periódica y padding reflectante; el grafo TFLite recibe el espectro como tensor `spectrum` de forma [1, 801, 1025, 2] (partes real e imaginaria) junto con `valid_frames` de forma [1, 801, 1, 1]; su salida se corrige y se lleva de vuelta al dominio temporal mediante ISTFT, sumándose al audio de la ventana y aplicándose un crossfade lineal de 2 s entre ventanas consecutivas.

No se han publicado detalles sobre la arquitectura interna de la red (número de capas, tipo de atención o modelos de estado), el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF. La publicidad del repositorio indica que el modelo fue creado por el editor para audio grabado, no para llamadas en directo, y que el rendimiento en velocidad sigue en proceso de ajuste.

## Capacidades

- Aislamiento de voz en primer plano en grabaciones de audio a 48 kHz.
- Supresión de ruido ambiental, música y voces más bajas que la voz objetivo.
- Conservación de múltiples voces cuando dos hablantes tienen niveles similares (limitación conocida del modelo).
- Ejecución offline completa en dispositivo mediante LiteRT, sin necesidad de conexión a red.
- Procesamiento de ventanas de hasta 8 s con solapamiento y crossfade para señales de mayor duración.
- Inferencia en CPU con 8 hilos y en GPU (Adreno en Snapdragon Galaxy S26, PowerVR en Pixel 11 Pro) con la variante `rank_aligned`.
- No dispone de soporte nativo de tool calling, agentes, visión ni audio generativo.
- No se documentan capacidades multilingües específicas (el modelo es independiente del idioma).

## Casos de uso

- Limpieza de entrevistas y podcasts grabados en entornos ruidosos: el modelo separa la voz principal de música y ruido de fondo antes de la publicación, aprovechando el pipeline de ventaneo con crossfade para grabaciones de minutos sin artefactos en las uniones entre ventanas de 8 s.
- Transcripción previa para sistemas ASR embebidos: aplicar el aislamiento de voz antes de pasar el audio a un motor de reconocimiento de habla mejora la relación señal-ruido y reduce errores de transcripción en dispositivos sin conexión.
- Edición de contenido en dispositivos Android: aplicaciones de grabación o edición de vídeo pueden incorporar esta variante LiteRT para limpiar la pista de voz localmente, sin subir el audio a un servidor.
- Procesamiento por lotes en macOS: el script Python incluido (`isolate.py`) permite limpiar colecciones de grabaciones en un Mac con CPU, generando ficheros WAV con la voz aislada.
- Preprocesado en pipelines de anonimización de audio: aislar la voz antes de extraer características o aplicar modelos de identificación de hablante simplifica el tratamiento posterior.
- Prototipado de aplicaciones de voz en entornos con privacidad estricta: al ejecutarse íntegramente offline (169 descargas, licencia Apache 2.0), encaja en escenarios donde no se puede enviar audio a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de audio y no de texto. Los datos de rendimiento publicados son los siguientes:

| Métrica | Variante | Plataforma | Resultado |
|---|---|---|---|
| SI-SDR frente a salida del editor | `voice_isolator_8s_fp32.tflite` | CPU, tres teléfonos y Mac | ≥ 111 dB en 17 clips |
| SI-SDR frente a salida del editor | `voice_isolator_8s_fp16w.tflite` | CPU, tres teléfonos y Mac | ≥ 78,9 dB en 17 clips |
| SI-SDR frente a salida del editor | `voice_isolator_8s_rank_aligned_fp32.tflite` | GPU Snapdragon Galaxy S26 | ≥ 37,3 dB |
| SI-SDR frente a salida del editor | `voice_isolator_8s_rank_aligned_fp32.tflite` | GPU Pixel 11 Pro | ≥ 31,8 dB |
| Tiempo para ventana de 8 s | `voice_isolator_8s_rank_aligned_fp32.tflite` | GPU Snapdragon Galaxy S26 | 3,66 s (menos de la mitad de la duración del audio) |
| Tiempo para ventana de 8 s | `voice_isolator_8s_rank_aligned_fp32.tflite` | GPU Pixel 11 Pro | Más tiempo que la duración del audio |
| Tiempo para ventana de 8 s | `voice_isolator_8s_fp32.tflite` | CPU 8 hilos Snapdragon Galaxy S26 | 19,0 s (2,4 veces la duración del audio) |

La variante `rank_aligned` en GPU resultó 5,2 veces más rápida que `voice_isolator_8s_fp32.tflite` con 8 hilos de CPU en el Galaxy S26.

## Requisitos de hardware

- Memoria: en ejecuciones de CPU en el Galaxy S26, el proceso que ejecuta el grafo alcanzó un pico de 3,66–3,79 GB de memoria; en una ejecución con 8 hilos, el sistema operativo cerró 10 procesos en segundo plano por presión de memoria. En el GPU run del Galaxy S26, la memoria disponible cayó 3,46 GB.
- GPU compatibles: GPU Adreno del Snapdragon Galaxy S26 (ejecución de 3,66 s por ventana de 8 s) y GPU PowerVR del Pixel 11 Pro (más lento que tiempo real). La variante `rank_aligned` no se ha probado en la GPU del Mac ni en la GPU del Pixel 8a.
- CPU compatibles: Snapdragon Galaxy S26, Pixel 11 Pro, Pixel 8a y Mac. En CPU, el tiempo por ventana en el Galaxy S26 es de 19,0 s con 8 hilos.
- Aviso importante: los dos ficheros de CPU produjeron NaN o salida incorrecta en todas las GPU probadas (Metal en Mac, Adreno en Snapdragon Galaxy S26, PowerVR en Pixel 11 Pro).
- No cabe en GPUs de consumo convencionales sin adaptación; el objetivo son dispositivos móviles con suficiente RAM (≥ 4 GB disponibles recomendable) y GPUs integradas compatibles.
- Despliegue: LiteRT (librería oficial), ejecución mediante Python en Mac con el script `isolate.py` y uso embebido en Android pasando cada ventana al grafo desde la aplicación (no se incluye código Android en esta versión).
- Latencia estimada: 3,66 s por ventana de 8 s en GPU Galaxy S26; 19,0 s por ventana en CPU Galaxy S26; en Pixel 11 Pro, más tiempo que el audio en GPU. No se reportan cifras de throughput más allá de estos tiempos por ventana.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `inworld/voice-isolator` es la referencia directa de comparación: esta versión LiteRT reproduce su salida con SI-SDR ≥ 111 dB en FP32 y ≥ 78,9 dB en FP16, pero no se han encontrado comparativas con otros modelos de separación de voz (como DEMUCS, Resemble Enhance o similares) en el material disponible.

## Limitaciones y advertencias

- El modelo está diseñado para audio grabado, no para llamadas en directo; cada fotograma de salida utiliza la ventana completa de 8 s, lo que impide uso en streaming de baja latencia.
- Dos voces de nivel similar normalmente se conservan ambas: no es un separador de hablantes, sino un aislador de voz en primer plano.
- Los ficheros de CPU producen NaN o resultados incorrectos en todas las GPU probadas (Metal, Adreno, PowerVR).
- El high uso de memoria (3,66–3,79 GB en CPU; caída de 3,46 GB en GPU) puede provocar el cierre de procesos en segundo plano en Android.
- No se ha probado la variante GPU en la GPU del Mac ni en la GPU del Pixel 8a.
- La velocidad está aún en proceso de ajuste según el autor; el rendimiento en Pixel 11 Pro en GPU es más lento que la duración del audio.
- Licencia Apache 2.0 heredada del modelo base de Inworld: se debe conservar el fichero `LICENSE` y `NOTICE` originales (revisión 9b0285b).
- No hay código Android incluido; la integración en aplicaciones requiere implementar manualmente el pipeline de STFT, ventaneo, crossfade e ISTFT siguiendo el código de referencia del editor.
- Riesgo de artefactos o sesgos no documentados; el autor no publica información sobre composición de datos de entrenamiento ni sesgos conocidos.
- No se dispone de información sobre idiomas soportados ni limitaciones específicas por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/voice-isolator
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Repositorio GitHub del modelo base (código de referencia): https://github.com/inworld-ai/voice-isolator/tree/c73b3fab81a870410cbac50d2f05f25edc4d10aa/src/inworld/voice_isolation
