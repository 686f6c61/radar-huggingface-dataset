# mlboydaisuke/Voice-Isolator-v1.5-LiteRT

## Resumen

Voice Isolator v1.5 LiteRT es una conversión a LiteRT/TFLite del modelo de separación de voz de Inworld AI (`inworld/voice-isolator-v1.5`), publicada por el usuario `mlboydaisuke`. Toma una grabación de audio y la divide en dos ficheros WAV: uno con la voz y otro con el fondo. El objetivo es ejecutar la separación de fuentes en la CPU de un ordenador o un teléfono, sin GPU y sin conexión a Internet.

La particularidad de esta versión es que reorganiza los pesos en una carpeta `optimized/` para reducir el trabajo de LiteRT en CPU. Incluye dos cuantizaciones: `fp32` (32 bits) y `fp16` (16 bits, más ligera). El repositorio ocupa 1,6 GB, pero la descarga mínima para separación de voz es de 257 MB (28 ficheros `.tflite` en `fp32`).

Es relevante porque demuestra que un modelo de separación de voz de calidad puede desplegarse íntegramente on-device, con licencia Apache 2.0 y una API Python y Kotlin documentadas. No obstante, los tiempos medidos por el autor indican que está pensado para grabaciones terminadas, no para audio en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos del modelo base `inworld/voice-isolator-v1.5` convertidos a LiteRT/TFLite) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa en fragmentos de 8 s con 2 s de solape en Android) |
| Tipos de cuantizacion | `fp32` y `fp16` |
| Idiomas soportados | no disponible (independiente del idioma; separa voz de fondo) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), LiteRT 2.5.0 |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base `inworld/voice-isolator-v1.5` ni sobre su entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La model card solo describe el proceso de conversión y empaquetado.

Lo que sí se documenta es la organización de la inferencia: el flujo se reparte en 28 ficheros `.tflite` para separación de voz (`encode`, `denoise`, ficheros `time*`, `band*`, `scan*` y `join*`), y 32 ficheros adicionales para el modo `vocals` (separación de voz cantada y acompañamiento), con 11 de ellos específicos de estéreo. La salida es siempre 32-bit float a 48 kHz. En la app Android, las grabaciones largas se procesan en bloques de 8 segundos con 2 segundos de solape.

## Capacidades

- Separación de voz y fondo a partir de un WAV de entrada, con dos salidas: voz y background.
- Tres políticas de separación: `main`/`foreground` (voz principal), `all`/`both` (todas las voces) y `vocals` (voz cantada, con acompañamiento en el fichero de fondo).
- Procesado en CPU, sin GPU y sin permiso de Internet en la app Android.
- API Python (`Runner`, `load`, `save`, `separate`) y API Kotlin (`VoiceIsolator`) para integración en aplicaciones Android.
- Control del número de hilos de CPU (`--threads`, por defecto 4) y selección de cuantización (`--model fp16`).
- Entrada en WAV con muestras enteras o en coma flotante; salida a 48 kHz (configurable para conservar la tasa de muestreo original).
- Modo estéreo para canciones (los modos de voz mezclan a mono).
- No incluye el modelo de audio en directo del autor original.

## Casos de uso

- Limpieza de grabaciones de podcast o entrevistas: se pasa el WAV bruto y se obtiene una pista de voz limpia y otra con ruido de fondo, útil para postproducción sin depender de servicios en la nube.
- Notas de voz en móvil: la app Android integrada graba y separa la voz en el propio dispositivo, sin permiso de Internet, lo que encaja con escenarios de privacidad.
- Karaoke y extracción de acompañamiento: con `--keep vocals` se separa la voz cantada del acompañamiento, también en estéreo.
- Transcripción previa a ASR: eliminar ruido y música de una grabación mejora la entrada para motores de reconocimiento de voz que se ejecutan en el mismo dispositivo.
- Edición de vídeo en movilidad: separar diálogo y ambiente permite remezclar o sustituir el fondo de una grabación sin herramientas de escritorio.
- Filtrado de audio para telemetría o vigilancia acústica offline: extraer la voz principal en entornos ruidosos antes de aplicar análisis posteriores.
- Prototipado de pipelines de audio en Python: la API `Runner.separate` permite integrar la separación en scripts de procesamiento por lotes con control del número de hilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan mediciones de tiempo de inferencia del autor:

| Plataforma | Configuración | Entrada | Tiempo |
|---|---|---|---|
| Mac con M4 Max | CPU, 4 hilos, modelos ya abiertos, `fp32` optimizado | 0,5 s de voz | 0,63 s |
| Mac con M4 Max | CPU, 4 hilos, modelos ya abiertos, ficheros antiguos | 0,5 s de voz | 0,82 s |
| Snapdragon Galaxy S26 | CPU, 4 hilos, primera ejecución | 2,4 s de voz | 3,5 s |
| Snapdragon Galaxy S26 | CPU, 4 hilos, ejecuciones posteriores | 2,4 s de voz | 5,1–6,2 s |
| Snapdragon Galaxy S26 | CPU, 4 hilos, teléfono caliente y CPU limitada a menos de la mitad | 8,05 s de voz | 43–47 s |

## Requisitos de hardware

- Inferencia únicamente en CPU; no se requiere GPU.
- VRAM estimada: no disponible (no hay uso de GPU documentado).
- Descarga mínima para separación de voz: 257 MB (28 ficheros `fp32`). El modo `vocals` añade 32 ficheros (268 MB). El repositorio completo ocupa 1,6 GB.
- Versión `fp16` disponible para reducir tamaño, seleccionable con `--model fp16` o `Runner("fp16")`.
- Cabe en cualquier CPU de escritorio o móvil; se ha probado en Apple M4 Max y Snapdragon Galaxy S26.
- Despliegue: LiteRT (`ai-edge-litert==2.5.0` en Python, `com.google.ai.edge.litert:litert:2.5.0` en Android). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia medida: 0,63 s para 0,5 s de voz en M4 Max con `fp32` optimizado; entre 3,5 y 6,2 s para 2,4 s de voz en Galaxy S26; hasta 43–47 s para 8,05 s en condiciones de CPU limitada.
- Requiere abrir los modelos antes de medir; la apertura de ficheros tarda unos 0,6 s en el dispositivo probado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / procesado | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Voice Isolator v1.5 LiteRT (`mlboydaisuke`) | Separación de voz, TFLite | Bloques de 8 s con 2 s de solape en Android | Apache 2.0 | Hugging Face | Conversión on-device del modelo de Inworld |
| `inworld/voice-isolator-v1.5` | Separación de voz, original | no disponible | no disponible en la información | Hugging Face | Modelo base del que deriva esta conversión |
| Modelo de audio en directo de Inworld | Separación en tiempo real | no disponible | no disponible en la información | No incluido en este repo | El autor indica que no está incluido |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pensado para grabaciones terminadas, no para audio en directo: los tiempos en móvil son superiores a la duración del audio (3,5–6,2 s para 2,4 s de voz; hasta 43–47 s para 8,05 s con CPU limitada).
- La entrada debe ser WAV; para MP3 u otros formatos hay que convertir previamente (por ejemplo, con `ffmpeg`).
- En modo `main`, dos hablantes con el mismo volumen suelen permanecer ambos en el fichero de voz; para separar voces concretas no hay control por hablante.
- Los modos de voz mezclan los canales a mono; solo el modo `vocals` conserva estéreo.
- El modo `vocals` requiere descargar ambos conjuntos de ficheros (más de 500 MB en total) y no funciona solo con la descarga mínima.
- Los ficheros de salida se sobrescriben por defecto; hay que usar `--output` y `--background` para evitar pérdidas.
- La app Android requiere el flag del compilador Kotlin `-Xskip-metadata-version-check` y ejecutar la inferencia en un hilo de trabajo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación (no es un modelo generativo de texto).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `inworld/voice-isolator-v1.5`, no indicada en la información disponible.
- El repositorio tiene 0 likes y 1.575 descargas en el momento de la consulta; es una conversión de terceros, no oficial de Inworld.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Voice-Isolator-v1.5-LiteRT
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
- Script Python incluido en el repo: `voice_isolator_litert.py`
- App de ejemplo Android: `voiceisolator/README.md` (dentro del repositorio)
- Clase Kotlin de integración: `voiceisolator/app/src/main/java/com/voiceisolator/VoiceIsolator.kt`
