# Harsha001/TinyASR-ROCmFPX-Godspeed

## Resumen

TinyASR-ROCmFPX-Godspeed es una redistribución cuantizada y empaquetada para GPU de TinyASR, el modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram. El autor, Harsha001, ha construido un motor de inferencia nativo para Windows sobre DirectML que ejecuta el modelo en FP16 en cualquier GPU con DirectX 12, con el objetivo declarado de transcripción en tiempo real y de baja latencia en hardware AMD (Radeon, Ryzen AI, Strix Halo).

El modelo resuelve el problema de la transcripción local sin depender de la nube: procesa audio del micrófono o del propio equipo en modo "live", con actualizaciones cada 17 ms y unos 0,22 s de retardo típico hasta que aparece una palabra nueva. Para grabaciones completas, segmenta el audio en piezas de hasta 16 segundos y las procesa en lotes de hasta 32 en paralelo, alcanzando velocidades de entre 510x y 1080x tiempo real según el idioma.

Es relevante porque demuestra que un ASR multilingüe (12 idiomas) puede correr íntegramente en un portátil con GPU integrada, sin Python y con un único ejecutable, integrándose además en el servidor de inferencia Lemonade. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR de Telegram; el empaquetado usa inferencia en FP16 sobre DirectML) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (segmentación de audio en piezas de hasta 16 s) |
| Tipos de cuantización | FP16 en GPU; el modelo base de Telegram dispone de motor INT4 en CPU |
| Idiomas soportados | en, es, it, pt, de, fr, hi, mr, ur, zh, ko, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `.bin` propietarios del motor (`tinyasr-*-gpu.bin`); el modelo base se distribuye en ONNX |
| Librería | tinyasr |
| Tamaño del repositorio | 0,9 GB |
| Modelo base | TelegramMessenger/TinyASR (relación: quantized) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base TinyASR (número de capas, dimensiones, mecanismo de atención ni datos de entrenamiento como tokens o composición del dataset). Lo que sí se documenta es el motor de inferencia construido por el autor: un programa nativo de Windows que ejecuta el modelo en FP16 sobre DirectML (DirectX 12), sin dependencias de Python.

La innovación técnica destacable está en el pipeline de procesamiento: las grabaciones largas se cortan por los silencios en piezas de hasta 16 segundos, se envían lotes de hasta 32 piezas simultáneamente a la GPU y la búsqueda de texto asociada se ejecuta en CPU mientras la GPU procesa el siguiente lote. En modo live, el texto provisional se muestra en gris y se fija cuando el hablante hace una pausa. El motor admite además un modo `--pieces 8` que carga solo un tamaño de modelo para reducir el consumo de memoria.

## Capacidades

- Reconocimiento automático del habla multilingüe en 12 idiomas: inglés, español, italiano, portugués, alemán, francés, hindi (Devanagari o con palabras inglesas en latino), marati, urdu, chino simplificado y tradicional, coreano y japonés.
- Transcripción en tiempo real desde micrófono (`--live`) o desde el audio del sistema (`--live-computer`), con texto provisional que se consolida en las pausas.
- Procesamiento por lotes de grabaciones largas con velocidades de 510x a 1080x tiempo real.
- Lectura de múltiples formatos de audio y vídeo: wav, mp3, m4a, mp4, flac, ogg y mkv/webm con audio Vorbis.
- Generación de subtítulos en formatos srt, vtt, text, json y verbose_json.
- Servidor HTTP compatible con la API de whisper.cpp (`POST /inference` y `/v1/audio/transcriptions`).
- Integración con el servidor de inferencia Lemonade como backend de transcripción.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Subtitulado automático de vídeo y audio: el motor exporta directamente en formato srt o vtt, por lo que puede integrarse en un pipeline de postproducción que transcriba un mp4 o mkv y genere los subtítulos sin intervención manual.
- Transcripción de reuniones y llamadas: el modo `--live-computer` captura el audio que reproduce el equipo, permitiendo transcribir en directo una videollamada o un vídeo mientras se reproduce, con todo el procesamiento en local.
- Dictado y accesibilidad en escritorio: el modo `--live` con 0,22 s de latencia típica permite mostrar el texto según se habla, útil para personas con dificultades auditivas o para dictado en aplicaciones de escritorio.
- Servicio de transcripción autoalojado: el servidor HTTP compatible con `/v1/audio/transcriptions` permite sustituir una API en la nube por un endpoint local que responde al mismo contrato que whisper.cpp, integrándose en aplicaciones existentes sin cambiar el cliente.
- Procesamiento masivo de archivos de audio: con velocidades de 740x a 1080x tiempo real, una hora de audio en inglés se transcribe en 3,3 a 4,4 segundos, lo que hace viable indexar horas de grabaciones archivadas en un portátil.
- Integración en Lemonade como backend de voz: configurando `whispercpp.cpu_bin` con la ruta del ejecutable, Lemonade expone el modelo en su API de transcripciones; en las pruebas del autor, un archivo de 8 minutos se procesó en 0,65 s.
- Transcripción multilingüe en dispositivos sin conexión: al soportar 12 idiomas y ejecutarse íntegramente en GPU local, es adecuado para entornos con requisitos de privacidad donde no se puede enviar audio a servicios externos.

## Benchmarks y rendimiento

Los datos publicados por el autor son de velocidad y tasa de error, no de benchmarks estándar tipo MMLU o HumanEval (no aplicables a un modelo ASR).

Rendimiento en modo live (audio reproducido como habla en directo, GPU Radeon 8060S):

| Idioma | Errores en live | Errores como archivo | Retardo hasta nueva palabra |
|---|---:|---:|---:|
| Alemán | 9,1 % | 10,7 % | 0,27 s |
| Hindi (`hi-Deva`) | 9,2 % | 9,8 % | 0,23 s |
| Japonés | 13,9 % | 13,3 % | 0,14 s |
| Coreano | 23,0 % | 19,8 % | 0,35 s |

Rendimiento en modo live en inglés (micrófono real, 172 s, Radeon 8060S): 0,22 s típicos hasta nueva palabra (95 % dentro de 0,46 s), 17 ms por actualización (unas 8 por segundo), ~10 % de uso de GPU y ~440 MB de memoria.

Rendimiento en grabaciones (Radeon 8060S, Ryzen AI MAX+ 395):

| Caso | Tiempo | Velocidad |
|---|---:|---:|
| 1 hora, inglés, `--fast` | 3,3 s | ~1080x tiempo real |
| 1 hora, inglés, por defecto | 3,8–4,4 s | 820x–945x |
| 1 hora, alemán, hindi o chino, por defecto | 4,1–4,9 s | 740x–880x |
| 1 hora, coreano o japonés, por defecto | 5,5–7,1 s | 510x–650x |
| Clip de 6 segundos | 0,02 s | 290x |

Como referencia, el motor INT4 de Telegram en CPU (8 minutos de inglés, 4 hilos) tardó 2,7 s (181x tiempo real).

## Requisitos de hardware

- GPU: cualquier GPU con DirectX 12; el autor solo ha probado en Radeon 8060S (Ryzen AI MAX+ 395, Strix Halo). No se han publicado pruebas en NVIDIA ni en GPU de escritorio.
- Memoria: ~440 MB en modo live en inglés según las mediciones del autor; el repositorio completo ocupa 0,9 GB en disco.
- Uso de GPU: ~10 % en modo live según la medición del autor.
- Cabe en GPU de consumo: sí, al menos en la GPU integrada Radeon 8060S del portátil de pruebas; no hay datos para otras GPU de consumo.
- Sistema operativo: Windows (el ejecutable es `windows\tinyasr-amd.exe`); no se menciona soporte Linux o macOS.
- Despliegue: ejecutable nativo sin Python, servidor HTTP compatible con whisper.cpp (`--port 8080`), e integración con Lemonade. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput: 17 ms por actualización en live; 0,22 s de retardo típico hasta nueva palabra; 510x–1080x tiempo real en grabaciones.
- Versión NPU XDNA2: anunciada como "en desarrollo", no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyASR-ROCmFPX-Godspeed | ASR, motor GPU DirectML | 12 | Apache 2.0 | Hugging Face, ejecutable Windows | Empaquetado cuantizado de TinyASR; solo probado en Radeon 8060S |
| TelegramMessenger/TinyASR (base) | ASR, ONNX, motor INT4 CPU | no disponible en esta ficha | Apache 2.0 (según el empaquetado) | Hugging Face | 181x tiempo real en CPU con 4 hilos (8 min en 2,7 s) |
| Whisper (OpenAI) | ASR | multilingüe | MIT | amplia | Referencia de la API que replica el servidor del modelo; no hay datos comparativos en la información disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en una GPU: Radeon 8060S (Ryzen AI MAX+ 395). El resto de GPU con DirectX 12 son compatibles en teoría, pero no están verificadas.
- El ejecutable es exclusivo de Windows; no se documenta soporte para Linux ni macOS.
- El modo live puede perder parte de una frase ocasionalmente; el propio autor recomienda usar grabación cuando cada palabra importa.
- La tasa de error en coreano es notablemente alta (19,8–23,0 %), y en japonés ronda el 13 %; el modo `--fast` pierde más palabras, especialmente en hindi, coreano y japonés.
- Los ficheros de pesos son `.bin` propietarios del motor, no safetensors ni GGUF estándar; la portabilidad a otras herramientas depende del código del autor.
- La integración con Lemonade ocupa el slot "cpu" de whispercpp y bloquea la carga de los modelos Whisper propios de Lemonade mientras esté configurada.
- Lemonade no siempre envía el idioma; hay que fijarlo manualmente con `lemonade config set whispercpp.cpu_args="-l de"`.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento fuera de los idiomas e idiomas de audio documentados.
- La fecha de creación del repositorio (31 de diciembre de 2026) y las actualizaciones del mismo día indican un proyecto muy reciente, con 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base TelegramMessenger/TinyASR antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/TinyASR-ROCmFPX-Godspeed
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Lemonade (servidor de inferencia): https://lemonade-server.ai
