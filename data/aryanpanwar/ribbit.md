# aryanpanwar/ribbit

## Resumen

Ribbit es un modelo de síntesis de voz (text-to-speech) en inglés de 8,9 millones de parámetros y 9,4 MB de tamaño, desarrollado por aryanpanwar para ejecutarse íntegramente en dispositivos móviles Android. Surge como destilación de Qwen3-TTS (1.700 millones de parámetros), un modelo maestro que requiere GPU, del que hereda dos voces (masculina y femenina) diseñadas a partir de descripciones textuales, no clonadas de personas reales.

El modelo se distribuye junto a un motor propio en C++ de menos de 800 líneas, con pesos de 8 bits y kernels ARM seleccionados en tiempo de arranque (i8mm, sdot o NEON), sin dependencias de ONNX Runtime ni de espeak. Está pensado para aplicaciones de lectura en voz alta en Android, como la app Audio Read, donde sustituye a Kokoro-7M con una mejora notable de calidad y velocidad.

Su relevancia radica en demostrar que una destilación agresiva (unas 190 veces menos parámetros que el maestro) puede conservar una naturalidad cercana a la del modelo original (UTMOS 4,39–4,48 frente a 4,46–4,51) manteniendo una huella de memoria de unos 40 MB y una velocidad de 24–52 veces tiempo real en un OnePlus 11R.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de cuatro etapas: encoder (1,8 M), planner (0,7 M), decoder (1,9 M, flow matching) y vocoder (4,4 M) |
| Parametros totales | 8,9 M (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS por frase, no de contexto textual) |
| Tipos de cuantizacion | Pesos de 8 bits (int8) en el archivo `ribbit.bin`; el motor incluye una ruta de precisión completa que coincide con PyTorch a 53–64 dB |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propio (`ribbit.bin`, 9,4 MB); archivos auxiliares `g2p.bin` (2,7 MB), `oov_table.tsv` (0,1 MB), `tokens.txt` (1 KB) |

## Arquitectura y entrenamiento

Ribbit es un sistema de TTS neuronal compuesto por cuatro módulos ejecutados en secuencia. El encoder (1,8 M de parámetros) convierte la frase en unidades de sonido del habla. El planner (0,7 M) predice duración, tono y volumen de cada sonido mediante muestreo estocástico, lo que aporta expresividad. El decoder (1,9 M) genera el espectrograma mel en unos pocos pasos de flow matching. El vocoder (4,4 M, aproximadamente la mitad del modelo) transforma el espectrograma en audio: primero extrae el tono, construye un tren de pulsos a esa frecuencia y luego lo modela. Esta última etapa corrige un problema de una versión anterior que arrastraba las voces masculinas graves a 93,75 Hz (la tasa de tramas del modelo); con el diseño actual, las notas sostenidas se mantienen dentro de 0,2 semitonos hasta 75 Hz.

El entrenamiento consistió en destilar Qwen3-TTS (1.700 M de parámetros), que leyó 99.500 frases en dos voces, equivalentes a 125 horas de audio. Las frases provienen de Tatoeba (lenguaje cotidiano), Project Gutenberg (libros) y un conjunto diseñado específicamente con abundancia de números. La conversión de texto a fonemas usa los diccionarios de misaki y, para palabras desconocidas, un predictor propio de 2,7 MB (`g2p.bin`) en lugar de espeak; además incluye una regla para nombres japoneses romanizados (`japanese_names.py`). El motor C++ (`ribbit.cpp`, menos de 800 líneas) selecciona en tiempo de arranque kernels ARM (i8mm, sdot o NEON) con salida idéntica entre ellos.

## Capacidades

- Síntesis de voz en inglés con dos voces: masculina (`m`) y femenina (`f`).
- Control de velocidad de habla (`--speed`), número de hilos (`--threads`) y salida en WAV mono a 24 kHz.
- Entrada de texto desde cadena o desde archivo (`@book.txt`).
- Conversión de texto a fonemas con diccionarios misaki y predictor propio para palabras fuera de vocabulario.
- Ejecución en dispositivo (on-device) en Android mediante JNI (`android/ribbit_jni.cpp`) y en Linux/macOS mediante CLI en C++.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo de texto a voz.
- Soporte multilingüe limitado al inglés; el predictor de pronunciación funciona mal en otros idiomas (el ejemplo documentado es la lectura errónea de "Kaede" como "keed", corregida con una regla específica para nombres japoneses).

## Casos de uso

- Lectura en voz alta de libros y artículos en Android: la app Audio Read integra Ribbit con el motor C++ y el port en Kotlin de la conversión texto a fonemas; el modelo cabe en unos 40 MB de memoria y funciona sin conexión, lo que lo hace adecuado para lectura de textos largos en móviles de gama media.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en dispositivo y a 24–52 veces tiempo real, puede narrar notificaciones, correos o pantallas completas con baja latencia y sin depender de servicios en la nube.
- Asistentes de voz sin conexión: integrado mediante JNI en una app Android, permite responder en inglés con dos voces distintas y controlar la velocidad de habla, útil en entornos sin conectividad o con requisitos de privacidad.
- Aplicaciones educativas de idiomas: la salida WAV a 24 kHz y el control de velocidad permiten reproducir frases de práctica a distintas velocidades; el vocabulario de Tatoeba cubre lenguaje cotidiano.
- Prototipado de interfaces de voz en Linux/macOS: el CLI `speak.py` y el motor `ribbit-cli` permiten generar audios por lotes desde archivos de texto (`@book.txt`) para probar guiones o contenidos antes de portarlos a Android.
- Sistemas embebidos con recursos limitados: al no depender de ONNX Runtime ni de bibliotecas ML generales, el motor de menos de 800 líneas en C++ se puede portar a otras plataformas ARM con kernels NEON, siempre que se acepte la licencia Apache-2.0.
- Generación de audiolibros de bajo coste: la huella de 9,4 MB y la velocidad de inferencia permiten procesar grandes volúmenes de texto en hardware modesto, aunque la calidad es inferior a la de modelos TTS de mayor tamaño.

## Benchmarks y rendimiento

Evaluación sobre 30 frases reservadas por voz, las mismas para todos los modelos. UTMOS es una puntuación automática de naturalidad (mayor es mejor); los errores de palabra se miden con un reconocedor de voz (menor es mejor).

| Modelo | Naturalidad (UTMOS) | Errores de palabra |
|---|---|---|
| Qwen3-TTS 1.7B (maestro), masculino / femenino | 4,46 / 4,51 | 1,3% / 0,7% |
| Ribbit, masculino / femenino | 4,39 / 4,47–4,48 | 1,1–1,5% / 0,9–1,4% |
| Kokoro-7M (voz anterior en Audio Read) | 4,26 | 3,0% |

Los rangos de Ribbit cubren sus ajustes más calmados y más expresivos. En un OnePlus 11R, Ribbit habla entre 24 y 52 veces más rápido que el tiempo real en unos 40 MB de memoria, aproximadamente 3 veces más rápido que Kokoro-7M en un solo núcleo. En una prueba ciega con un único oyente y cinco frases por voz, la voz masculina de Ribbit fue preferida sobre la de Qwen en 3 de 5 casos, y la femenina de Qwen sobre la de Ribbit en 3 de 5; el autor la describe como una comprobación de cordura, no como prueba de equivalencia.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: unos 40 MB en dispositivo (OnePlus 11R), incluyendo el modelo y el motor; el archivo de pesos ocupa 9,4 MB y el predictor de pronunciación 2,7 MB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU ARM en Android (arm64) y para CPU en Linux/macOS.
- Cabe en cualquier GPU de consumo, aunque no es su objetivo: el modelo está pensado para ejecutarse en CPU.
- Opciones de despliegue: motor C++ propio (`engine/ribbit-cli`, `engine/ribbit-g2p`), CLI de Python (`speak.py` con `misaki[en]`), integración Android vía JNI (`libribbit.so` compilado con `aarch64-linux-android24-clang++`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24–52 veces tiempo real en un OnePlus 11R; aproximadamente 3 veces más rápido que Kokoro-7M en un solo núcleo. No se proporcionan cifras de latencia absoluta ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturalidad (UTMOS) | Errores de palabra | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ribbit | 8,9 M | No disponible (TTS por frase) | 4,39 / 4,47–4,48 | 1,1–1,5% / 0,9–1,4% | Apache-2.0 | Hugging Face y GitHub |
| Qwen3-TTS 1.7B (maestro) | 1.700 M | No disponible | 4,46 / 4,51 | 1,3% / 0,7% | No disponible en la información | No disponible en la información |
| Kokoro-7M | 7 M | No disponible | 4,26 | 3,0% | No disponible en la información | No disponible en la información |

Ribbit ofrece una naturalidad cercana a la de su maestro Qwen3-TTS con unas 190 veces menos parámetros, y supera a Kokoro-7M en naturalidad y tasa de errores de palabra, con una velocidad aproximadamente triple en un solo núcleo.

## Limitaciones y advertencias

- Solo soporta inglés; el predictor de pronunciación para palabras desconocidas es bueno en inglés y malo en otros idiomas (documentado el caso de "Kaede" leído como "keed", corregido con una regla específica para nombres japoneses).
- La voz femenina es ligeramente áspera y hace pausas demasiado breves; el autor indica que la versión 2 se centrará en corregirlo.
- En PC, la pronunciación proviene del paquete Python misaki; en Android se usa un port en Kotlin, por lo que algunas palabras cortas pueden recibir un acento ligeramente distinto que en el móvil.
- La prueba ciega de preferencia se hizo con un único oyente y cinco frases por voz, por lo que no constituye evidencia robusta de equivalencia con Qwen3-TTS.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta en palabras fuera de vocabulario o nombres propios.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de las dependencias (misaki y sus diccionarios) y de los datos de entrenamiento (Tatoeba, Project Gutenberg) antes de un despliegue en producción.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, por lo que la disponibilidad de los archivos debe verificarse.
- No se han publicado datos sobre sesgos de género o acento en las voces, ni sobre el comportamiento con texto fuera de dominio (jerga técnica, siglas, idiomas mezclados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryanpanwar/ribbit
- Repositorio del motor y código: https://github.com/aryannpanwarr/ribbit
- App Android Audio Read: https://github.com/aryannpanwarr/audio-read
- Muestras de audio masculinas: https://huggingface.co/aryanpanwar/ribbit/resolve/main/samples/m-1.mp3 y https://huggingface.co/aryanpanwar/ribbit/resolve/main/samples/m-2.mp3
- Muestras de audio femeninas: https://huggingface.co/aryanpanwar/ribbit/resolve/main/samples/f-1.mp3 y https://huggingface.co/aryanpanwar/ribbit/resolve/main/samples/f-2.mp3
- Gráfica comparativa Ribbit vs Kokoro en OnePlus 11R: docs/bench.png (dentro del repositorio de Hugging Face)
