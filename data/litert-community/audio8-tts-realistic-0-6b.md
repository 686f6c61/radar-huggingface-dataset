# litert-community/Audio8-TTS-Realistic-0.6b

## Resumen

Audio8-TTS-Realistic-0.6b es la conversion a LiteRT del modelo de texto a voz Edge0/Audio8-TTS-Realistic-Air (antes Edge0/Audio8-TTS-Realistic-0.6b), desarrollado por Edge0 y empaquetado por la comunidad litert-community. Resuelve la sintesis de voz y la clonacion de voz zero-shot directamente en dispositivo, sin depender de la nube, con soporte para 23 idiomas, incluidos espanol, chino, ingles, japones, coreano, arabe y cantonés.

El modelo tiene aproximadamente 0,6 mil millones de parametros y emplea un diseno DualAR inspirado en Fish Audio S2 Pro: un transformer lento de 24 capas que predice un token semantico por trama de audio (2.048 muestras, 46 ms a 44,1 kHz), un transformer rapido de 4 capas que predice los 10 libros de codigo del codec uno a uno, y un codec neuronal que convierte las tramas en audio. La relevancia actual radica en su despliegue real en moviles: en un Galaxy S26 sintetiza una frase de 18 tokens en ingles con un factor de tiempo real de 0,797 (6,36 s de audio, mediana de 6 ejecuciones medidas el 2026-11-03), lo que permite sintesis mas rapida que el tiempo real en el propio telefono.

El repositorio contiene cinco grafos LiteRT (slow AR, fast AR, decodificador de codec en dos tamanos de ventana y codificador de codec), el tokenizer del modelo fuente, dos voces de referencia, un bucle host en Python para escritorio y una aplicacion de ejemplo para Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (transformer lento de 24 capas + transformer rapido de 4 capas + codec neuronal de 10 codebooks) |
| Parametros totales | ~0,6b (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tramas de audio como maximo (maximo 49 tokens de texto en la app Android) |
| Tipos de cuantizacion | int8 con activaciones float (dynamic-range quantization) en los grafos autoregresivos |
| Idiomas soportados | 23: zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 (el codigo de la app Android usa licencia MIT) |
| Formato de pesos | TFLite / LiteRT (grafos .tflite) |
| Tamano del repositorio | 2,1 GB |
| Libreria | litert (ai-edge-litert 2.2.0, litert-torch 0.9.4, ai-edge-quantizer 0.9.0) |
| Modelo base | Edge0/Audio8-TTS-Realistic-Air |

## Arquitectura y entrenamiento

El modelo sigue un diseno DualAR en el que dos transformers autoregresivos colaboran con un codec neuronal. El transformer lento, de 24 capas, predice un token semantico por trama de audio de 2.048 muestras (46 ms a 44,1 kHz); el transformer rapido, de 4 capas, predice secuencialmente los 10 libros de codigo del codec para cada trama; y el codec convierte las tramas resultantes en forma de onda de audio. El modelo fuente soporta clonacion de voz zero-shot a partir de una grabacion de referencia y su transcripcion exacta, o sintesis sin voz de referencia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF o DPO. La conversion a LiteRT se realizo con litert-torch 0.9.4 y ai-edge-quantizer 0.9.0 para LiteRT 2.2.0, aplicando cuantizacion de rango dinamico (pesos int8, activaciones float) a los dos grafos autoregresivos, que se ejecutan en CPU. En la aplicacion Android, el decodificador de codec se ejecuta en GPU con un mecanismo de respaldo a CPU: al cargar, se compara la salida de la GPU sobre una ventana de prueba con la salida de CPU incluida en la app, y solo se usa la GPU si la correlacion es de 0,99 o superior. El muestreo por defecto usa temperatura 0,7, top-p 0,9 y top-k 50, con un maximo de 512 tramas, y redibujado consciente de repeticiones.

## Capacidades

- Sintesis de voz (text-to-speech) en 23 idiomas, directamente en dispositivo.
- Clonacion de voz zero-shot a partir de un clip de hasta 10 segundos y su transcripcion exacta.
- Sintesis sin voz de referencia (modo sin referencia).
- Ejecucion el dispositivo movil: grafos int8 sobre CPU (grafos AR) y GPU opcional para el decodificador de codec.
- Bucle host en Python para escritorio con sampler configurable (temperatura, top-p, top-k, max-new-tokens, seed).
- Aplicacion Android de ejemplo (Kotlin, LiteRT 2.2.0 CompiledModel API) con grabacion de voz para clonacion y reproduccion directa.
- Prefill por bloques mediante las firmas prefill_64 y prefill_256, con actualizacion in-place de la KV cache en el slow AR.
- No se mencionan capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso; el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Accesibilidad en moviles: leer en voz alta texto en pantalla sin conexion, aprovechando que el modelo se ejecuta integramente en el dispositivo con grafos int8 de LiteRT y soporta 23 idiomas.
- Asistentes de voz sin conexion: integrar la sintesis en asistentes Android que necesiten respuestas habladas privadas, sin enviar texto a la nube, con latencia inferior al tiempo real (RTF de 0,797 medido en Galaxy S26).
- Clonacion de voz personal en apps de comunicacion: la app Android de ejemplo permite grabar 10 segundos de voz y generar frases en esa misma voz, util para mensajes personalizados o audiolibros caseros.
- Sistema de notificacion para vehiculos o dispositivos integrados: la ejecucion en CPU con 4 hilos y sin dependencia externa encaja en entornos Linux/Android embebidos con recursos de GPU limitados.
- Localizacion de contenido en 23 idiomas: generar locuciones en chino, ingles, japones, espanol o arabe desde una misma app para mercados internacionales, aprovechando que las dos voces de referencia incluidas son `en_librispeech_1272` y `ja_funasr_example`.
- Prototipado y evaluacion en escritorio: el bucle host en Python permite experimentar con parametros de muestreo y comparar salidas antes de desplegar en Android, con requisitos de instalacion minimos (`ai-edge-litert`, `tokenizers`, `soundfile`, `scipy`, `numpy`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay tablas de MMLU, HumanEval, GSM8K ni metricas de calidad de voz como MOS o WER). Si existen mediciones de rendimiento de inferencia:

| Metrica | Valor | Entorno | Fecha |
|---|---|---|---|
| Factor de tiempo real (RTF) | 0,797 (mediana de 6 ejecuciones) | Galaxy S26, frase de 18 tokens en ingles | 2026-11-03 |
| Factores de tiempo real (RTF) | no disponible | Pixel 11 Pro (solo se indica que "habla" la frase) | 2026-11-03 |
| Memoria residente pico (frames de 4 frases de prueba) | 2.074,7 MiB | Apple M4 Max, ai-edge-litert 2.2.0 | 2026-11-03 |
| Memoria residente pico con primera version sin prefill_64 | 1.670,6 MiB | Apple M4 Max, ai-edge-litert 2.2.0 | 2026-11-03 |

## Requisitos de hardware

- VRAM/ejecucion: el modelo se ejecuta en CPU con los grafos autoregresivos en int8; no se indica VRAM concreta pero si memoria residente en escritorio (2.074,7 MiB pico en Apple M4 Max durante la generacion de cuatro frases de prueba). El tamano del repositorio es 2,1 GB.
- GPU recomendadas: no hay recomendaciones publicadas para escritorio o servidores; en Android, el decodificador de codec puede ejecutarse en la GPU del telefono (Pixel 11 Pro, Galaxy S26) con respaldo a CPU.
- En GPU consumer: no se documenta; el pipeline host de Python descrito ejecuta todos los grafos en CPU.
- Opciones de despliegue: ai-edge-litert (Python, `ai-edge-litert 2.2.0`), LiteRT CompiledModel API en Android (Kotlin), y el bucle host `audio8_tts_litert.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,797 en Galaxy S26 (6,36 s de audio para una frase de 18 tokens en ingles); 4 hilos en CPU en Android; los grafos de prefill admiten bloques de 64 o 256 posiciones.
- Cache de pesos: la app Android escribe los pesos empaquetados por XNNPACK una vez en un archivo de cache (`xnnpack/`, 365.205.496 bytes en Pixel 11 Pro y 365.259.896 bytes en Galaxy S26) y lo mapea en cargas posteriores, reduciendo la memoria pico frente a reempaquetar en cada firma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|---|
| litert-community/Audio8-TTS-Realistic-0.6b | ~0,6b | max 512 tramas de audio (49 tokens de texto en app) | 23 | Apache 2.0 | LiteRT, Android, CPU/GPU | RTF 0,797 en Galaxy S26 |
| Edge0/Audio8-TTS-Realistic-Air (modelo base) | ~0,6b | no disponible | 23 | no disponible en la informacion proporcionada | no disponible | no disponible |
| Edge0/Audio8-TTS-Preview-0.6b (base del anterior) | ~0,6b | no disponible | no disponible | no disponible | no disponible | no disponible |
| Fish Audio S2 Pro (diseno inspirador DualAR) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La transcripcion de la grabacion de referencia para la clonacion de voz debe coincidir exactamente con la grabacion; no se documenta tolerancia a errores.
- El comportamiento de una voz clonada que habla un idioma distinto al de su grabacion de referencia se remite a la seccion Limitations del modelo fuente y no se detalla en la informacion disponible.
- Maximo de 49 tokens de texto por sintesis en la aplicacion Android; el bucle host acepta hasta 512 tramas (max-new-tokens), lo que limita la longitud de las frases.
- La cuantizacion int8 con activaciones float puede introducir degradacion de calidad frente al modelo fuente; no hay datos de evaluacion publicados.
- La calidad de sintesis y clonacion en un idioma concreto, el sesgo de voces de referencia concretas y la robustez ante texto ambiguo o con caracteres especiales son riesgos a evaluar antes de produccion; no hay datos de benchmarks de calidad de voz.
- La aplicacion Android ejecuta el decodificador de codec en GPU solo si la correlacion con la salida de CPU es de 0,99 o superior; en caso contrario se usa CPU, con mayor coste de computo.
- El codigo de la app Android tiene licencia MIT, mientras que el modelo y el resto del repositorio usan Apache 2.0; es necesario respetar ambas al distribuir.
- El repositorio se actualiza con frecuencia (ultima actualizacion el 2026-12-24); conviene fijar versiones de `ai-edge-litert` y de los grafos para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- Aplicacion Android: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/tree/main/android
- Instrucciones Android: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/blob/main/android/README.md
- Licencia de la app Android: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/blob/main/android/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web proporcionada.
