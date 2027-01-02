# litert-community/TinyASR

## Resumen

TinyASR es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Telegram y redistribuido por la comunidad litert-community en formato LiteRT/TFLite para su ejecución en dispositivos. Convierte voz en texto en 75 idiomas y variantes de escritura, y está diseñado específicamente para inferencia en el dispositivo: GPU de Android o CPU de teléfono u ordenador, sin conexión a la red.

El modelo se distribuye en 38 "packs" por idioma o grupo de idiomas, cada uno de aproximadamente 50-70 MB en el script de escritorio y unos 140 MB para la app Android. El formato principal es LiteRT (.tflite), derivado del modelo base TelegramMessenger/TinyASR mediante cuantización. Su tamaño es muy reducido frente a los modelos ASR convencionales de servidor, lo que permite ejecución en tiempo real en hardware móvil.

La relevancia de esta ficha radica en que proporciona transcripción en streaming con latencia muy baja: en un Snapdragon Galaxy S26, la app actualiza el texto tres veces por segundo y cada actualización cuesta entre 0,02 y 0,11 segundos de trabajo en GPU (mediana 0,05 s). Procesa 10 grabaciones de japonés (110 segundos de audio) en 1,0 segundo con el encoder en GPU y 2,1 segundos con cuatro hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR con encoder ejecutable en GPU (detalle completo de capas no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (grabaciones de cualquier longitud; streaming en tiempo real) |
| Tipos de cuantizacion | Cuantizado (base_model_relation: quantized respecto a TelegramMessenger/TinyASR); esquema concreto no disponible |
| Idiomas soportados | 75 codigos/variantes en 38 packs (af, am, ar + 11 variantes, as, az, ba, be, bg, bn, bs, ckb, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja + variantes Hira/Kana, ka, kk, km, kmr, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh-Hans/Hant) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT (.tflite) / TensorFlow Lite |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura de reconocimiento automático del habla con encoder y decoder, optimizada para ejecución en el dispositivo mediante LiteRT. El encoder puede ejecutarse en la GPU de un teléfono Android o en CPU; la model card menciona ambos modos con datos de rendimiento diferenciados. El modelo base es TelegramMessenger/TinyASR, y la versión de litert-community es una conversión cuantizada para LiteRT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona la librería original de Telegram como referencia para evaluar la precisión, pero no detalla el proceso de entrenamiento. La innovación principal destacable es la capacidad de transcripción en streaming con actualización incremental del texto tres veces por segundo mientras el usuario habla.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 75 idiomas y variantes de escritura.
- Transcripción en streaming: actualiza el texto mientras el usuario habla, con tres refrescos por segundo.
- Transmisión de audio en cualquier longitud (la model card indica que las grabaciones pueden tener longitud arbitraria).
- Convierte archivos de audio o vídeo a texto (la app Android permite abrir archivos y reproducirlos con resaltado de palabra).
- Funciona completamente sin conexión tras descargar el pack del idioma.
- La app Android permite compartir mensajes de voz o vídeo desde otras aplicaciones.
- No dispone de tool calling, function calling, capacidades de agentes ni visión (no mencionadas en la información disponible).
- No dispone de modo de razonamiento ni etiquetas think (no mencionadas).

## Casos de uso

- **Transcripción offline en móvil para mensajería de voz**: integrar TinyASR en una app de mensajería para convertir notas de voz en texto sin salida de red ni datos en la nube, descargando el pack de idioma (~140 MB) una sola vez. Adecuado por su ejecución en dispositivo y su licencia permisiva.
- **Subtitulado en tiempo real en apps de vídeo**: la actualización incremental del texto tres veces por segundo con 0,02-0,11 segundos de GPU por refresco permite mostrar subtítulos mientras el usuario habla o reproducir un vídeo abierto.
- **Dicado y entrada de texto por voz en aplicaciones Android**: la app de referencia demuestra el flujo de pulsar "Listen" y ver aparecer el texto; los desarrolladores pueden reutilizar el mismo script de inferencia en sus propias apps.
- **Transcripción de archivos de audio en scripts de escritorio**: el script `tinyasr.py` acepta imágenes de cualquier duración y devuelve marcas de tiempo por oración, útil en pipelines de indexación de audio o actas de reuniones.
- **Accesibilidad para personas con discapacidad auditiva**: conversión de audio a texto en el dispositivo, sin conexión, en entornos con conectividad limitada o por privacidad.
- **Privacidad para contenido sensible**: al no salir el audio del dispositivo (la model card lo destaca), es adecuado para sectores como salud, legal o educación donde no se permite enviar grabaciones a servidores externos.
- **Procesamiento por lotes de documentos audiovisuales**: la API Python `TinyAsr("en-es-it-pt").transcribe(...)` permite procesar ficheros en lotes en ordenador con Apple chip o Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible. La model card menciona que se evaluó la precisión con grabaciones de FLEURS, pero el texto proporcionado se interrumpe antes de detallar los resultados.

Datos de rendimiento de la model card (Snapdragon Galaxy S26, LiteRT 2.5.0, 2026-12-30):

| Escenario | Tiempo |
|---|---|
| 10 grabaciones de japonés, 110 s de audio, encoder en GPU | 1,0 s |
| 10 grabaciones de japonés, 110 s de audio, 4 hilos CPU | 2,1 s |
| 107 s de inglés, encoder en GPU | 0,7 s |
| 107 s de inglés, 4 hilos CPU | 1,7 s |
| Actualización de texto en streaming (GPU) | 0,02-0,11 s por refresco (mediana 0,05 s) |
| Apertura del modelo (GPU) | ~1 s (primer uso ~3 s) |

## Requisitos de hardware

- VRAM estimada: no disponible, porque el modelo está diseñado para ejecución en dispositivo (GPU o CPU móvil) y el sistema no es de clase GPU de datacenter.
- GPU recomendadas: GPU de un smartphone Android (probado en Snapdragon Galaxy S26). Para escritorio con Apple chip, la model card indica que funciona en Mac con Apple chip y Linux. No se indican GPUs NVIDIA de datacenter.
- Cabe en consumo: sí, en teléfonos Android 8 o superior con procesador ARM de 64 bits; la app `tinyasr-1.2.apk` es la referencia.
- Opciones de despliegue: LiteRT / ai-edge-litert 2.5.0, script Python `tinyasr.py`, app Android de referencia en `LiteRT-Models/tinyasr`. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican al formato TFLite).
- Latencia y throughput: ~10x tiempo real en GPU para japonés e inglés en el hardware probado; streaming con 0,02-0,11 s por refresco en GPU.

## Comparativa con modelos similares

| Modelo | Autor | Formato | Idiomas | Licencia | Ejecución en dispositivo |
|---|---|---|---|---|---|
| TinyASR (LiteRT) | litert-community / Telegram | LiteRT (.tflite) | 75 variantes | Apache-2.0 | Sí (Android GPU/CPU, escritorio) |
| Whisper (variantes LiteRT) | OpenAI / comunidad | TFLite / GGUF | ~99 idiomas (Whisper large) | MIT (original) | Parcialmente en móvil; en GPU de servidor |
| Vosk | Alpha Cephei | Kaldi | ~20 idiomas | Apache-2.0 | Sí |

La model card no proporciona una comparativa directa con otros sistemas; los datos de referencia de esta tabla provienen de conocimiento general y no de la ficha del autor. Comparativamente, TinyASR destaca por su cobertura de 75 variantes idiomáticas en un único ecosistema LiteRT y su ejecución en GPU móvil, mientras que los modelos tipo Whisper priorizan mayor precisión a costa de mayor tamaño.

## Limitaciones y advertencias

- El rendimiento es sensible al hardware: los tiempos de la model card se midieron en un Snapdragon Galaxy S26; otros dispositivos pueden tardar más.
- La precisión no se ha documentado en esta ficha: la model card indica que se evaluó con FLEURS en 68 idiomas, pero el texto disponible está cortado antes de publicar los resultados, por lo que no se pueden citar cifras de WER ni comparativas fiables.
- En modo streaming, las palabras en gris de la oración en curso pueden cambiar; el texto no es definitivo hasta que termina la oración.
- La primera apertura del modelo tarda unos 3 segundos (GPU), y ~1 segundo en usos posteriores; esto debe considerarse en apps de dictado corto.
- Riesgo de error en grabaciones con ruido de fondo, acentos marcados o solapamiento de hablantes: no hay información disponible al respecto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es TelegramMessenger/TinyASR; conviene revisar las condiciones del modelo original.
- Los packs se descargan por separado (~50-70 MB en escritorio, ~140 MB en la app), por lo que no hay un único archivo monolítico para todos los idiomas.
- No incluye capacidades de visión ni de razonamiento; el uso debe limitarse a transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/TinyASR
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- APK de demostración: https://github.com/john-rocky/LiteRT-Models/releases/download/tinyasr-1.2/tinyasr-1.2.apk
- Repositorio de la app Android y fuente: https://github.com/john-rocky/LiteRT-Models/tree/main/tinyasr
- Script de escritorio: https://huggingface.co/litert-community/TinyASR/resolve/main/tinyasr.py
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
