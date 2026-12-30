# litert-community/TinyASR

## Resumen

TinyASR for LiteRT es la conversión al formato LiteRT (.tflite) del modelo de reconocimiento automático del habla TinyASR, desarrollado originalmente por Telegram (repositorio base `TelegramMessenger/TinyASR`). La versión publicada por `litert-community` empaqueta el modelo en 38 paquetes (packs) independientes, cada uno cubriendo un idioma o un grupo reducido de ellos, con el objetivo de ejecutar transcripción de voz a texto en dispositivos Android, tanto en GPU como en CPU, y en ordenadores de escritorio.

El modelo cubre 75 idiomas y variantes de escritura (entre ellos español, inglés, francés, alemán, árabe con múltiples dialectos, chino simplificado y tradicional, hindi, japonés y coreano), y soporta transcripción en streaming: según la model card, el texto se actualiza tres veces por segundo con un coste por actualización de entre 0,02 y 0,11 segundos en GPU (mediana 0,05 segundos). En un Snapdragon Galaxy S26, 110 segundos de audio en japonés se transcribieron en 1,0 segundo con el encoder en GPU y 2,1 segundos con cuatro hilos de CPU.

Es relevante porque demuestra un caso de uso de ASR totalmente local y sin red en telefonía de gama alta Android, con un peso por pack de entre 50 y 70 MB (unos 140 MB para la app completa), licencia Apache 2.0 y una precisión documentada equivalente a la del modelo original en FLEURS (11,3 % de tasa de error léxico o de caracteres en ambos casos, en 68 idiomas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; no se detalla en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (audio de longitud arbitraria en transcripción de ficheros; en streaming, actualización cada 1/3 de segundo) |
| Tipos de cuantización | no disponible explícitamente; los packs ocupan 50-70 MB en CPU, lo que sugiere cuantización pero no se especifica el esquema |
| Idiomas soportados | 75 idiomas y variantes (af, am, ar con 12 dialectos, as, az, ba, be, bg, bn, bs, ckb, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kmr, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (.tflite) para GPU Android y CPU; modelo base `TelegramMessenger/TinyASR` |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención, etc.), ni datos sobre el entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). La información indica únicamente que se trata de un modelo de reconocimiento automático del habla de Telegram (TinyASR) del que esta publicación es una conversión cuantizada (`base_model_relation: quantized`) al formato LiteRT.

La innovación técnica destacable de esta versión es la conversión a LiteRT con dos backends (GPU de teléfono Android y CPU de teléfono u ordenador), junto con el diseño en 38 packs por idioma o familia de idiomas que reduce el tamaño de la descarga por idioma. Respecto al runtime, se documenta una separación clara entre el encoder (que puede ejecutarse en GPU) y la actualización incremental de la hipótesis en streaming tres veces por segundo. Las pruebas de precisión reproducen exactamente la del modelo original: 11,3 % de error en FLEURS tanto con la librería original como con los ficheros CPU de esta publicación, sobre 68 idiomas y hasta 50 grabaciones por idioma.

## Capacidades

- Transcripción de voz a texto en 75 idiomas y variantes de escritura, con soporte específico de dialectos árabes (Egipto, Levante, Golfo, Irak, Marruecos, Algeria, Túnez, Libia, Sudán, Yemen, Mauritania), serbio en cirílico y latino, urdu y maratí, japonés en hiragana y katakana, kurdo Sorani y Kurmanji, uzbeco en latín y cirílico y chino en simplificado y tradicional.
- Reconocimiento en streaming: el texto se actualiza mientras se habla, tres veces por segundo.
- Transcripción de ficheros de audio de longitud arbitraria (procesamiento offline en ordenador o móvil).
- Salida con marcas temporales por frase (inicio y fin) en la API de Python.
- Ejecución 100 % en el dispositivo, sin red tras la descarga del pack.
- Integración en Android mediante APK (requiere ARM de 64 bits y Android 8 o superior).
- API de Python (`ai-edge-litert` 2.5.0, Python 3.11 a 3.14, `ffmpeg` para la conversión de audio a WAV mono a 16 kHz).
- No se mencionan capacidades de traducción, segmentación de hablantes, detección de idioma automática ni vision.

## Casos de uso

- **Dictado en aplicaciones Android**: integración del pack del idioma del usuario en un teclado o app de notas; el modelo actualiza el texto en tiempo real tres veces por segundo con un coste de 0,02-0,11 segundos por actualización en GPU.
- **Transcripción de reuniones y vídeos en local**: conversión de grabaciones de duración arbitraria (la API acepta cualquier longitud) a texto con marcas temporales por frase, sin enviar audio a servicios en la nube; en un Galaxy S26, 110 segundos de audio japonés se procesaron en 1,0 segundo en GPU.
- **Subtitulado de archivos multimedia**: el script publicado convierte MP3 u otros formatos a WAV mono 16 kHz con `ffmpeg` y genera la transcripción con tiempos por frase, apto para generar subtítulos offline en un portátil.
- **Procesamiento en lote en escritorio**: ejecución con CPU en Linux o Mac con chip de Apple, ideal para corpus de investigación en idiomas con pocos recursos (amárico, kurdo, tayiko, turcomano, mongol), dado que el modelo cubre 75 idiomas con packs de 50-70 MB.
- **Asistentes de voz sin conexión**: en dispositivos Android, tras la descarga del pack de idioma, el reconocimiento funciona sin red y sin salida de audio del dispositivo, lo que permite dictado en entornos sin cobertura o con requisitos de privacidad.
- **Aplicaciones de accesibilidad**: transcripción en vivo para personas con dificultades de audición mediante el APK oficial, que muestra el texto mientras se habla con las palabras de la frase en curso en gris.
- **Telefonía y mensajería de voz**: conversión de notas de voz a texto en el propio dispositivo, con un pack por idioma de unos 140 MB descargado una sola vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (WER global, MMLU, HumanEval, etc.) en la información disponible, salvo el experimento sobre FLEURS descrito en la model card:

| Métrica | Modelo original | Ficheros CPU LiteRT |
|---|---|---|
| Tasa de error (palabras o caracteres) en FLEURS, 68 idiomas, hasta 50 grabaciones por idioma | 11,3 % | 11,3 % |

Datos de rendimiento en dispositivo (Snapdragon Galaxy S26, LiteRT 2.5.0):

| Escenario | GPU | CPU (4 hilos) |
|---|---|---|
| 10 grabaciones en japonés (7-14 s cada una; 110 s en total) | 1,0 s | 2,1 s |
| 107 s de inglés | 0,7 s | 1,7 s |
| Carga del modelo | ~1 s (primera vez ~3 s) | no disponible |
| Actualización en streaming (3 veces por segundo) | 0,02-0,11 s por actualización, mediana 0,05 s | no disponible |

## Requisitos de hardware

- Almacenamiento por pack: 50-70 MB por idioma (en ordenador); la app Android descarga packs de unos 140 MB.
- Tamaño total del repositorio: 7,6 GB (contiene los 38 packs).
- Móvil: Android 8 o superior con procesador ARM de 64 bits; el encoder puede ejecutarse en GPU del teléfono o en CPU.
- Ordenador: Linux o Mac con chip de Apple para la herramienta de transcripción de ficheros en Python; también se ejecuta en CPU en general, pero las instrucciones oficiales citan Linux y Mac con Apple silicon.
- No se especifica VRAM ni modelo concreto de GPU de escritorio; no hay datos de despliegue en A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT (`ai-edge-litert` 2.5.0) en Android, Linux y macOS con Python 3.11-3.14; APK oficial para Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento aproximado: 1,0 s para 110 s de audio en japonés (aproximadamente 110x tiempo real) con encoder en GPU en un Galaxy S26; 2,1 s con CPU (4 hilos).

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la información disponible; la model card no ofrece comparativas frente a otros sistemas de ASR como Whisper, Parakeet o wav2vec 2.0, y no se dispone de datos de sus especificaciones en esta ficha para construir una tabla fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR for LiteRT | no disponible | no disponible | Apache 2.0 | Hugging Face (`litert-community/TinyASR`) y APK Android |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se detalla la arquitectura ni el proceso de entrenamiento en la información disponible, lo que dificulta evaluar sesgos de datos y riesgo de alucinación en dominios acústicos raros.
- La precisión documentada es de un 11,3 % de tasa de error en FLEURS (68 idiomas), lo que implica errores frecuentes en entornos ruidosos o con acento marcado; no se publican métricas por idioma individual.
- El ejemplo de rendimiento está medido únicamente en un Galaxy S26 con Snapdragon; el rendimiento en otros SoC o versiones de Android es no disponible.
- La carga del modelo añade aproximadamente 1 segundo (3 segundos la primera vez) en GPU, no contabilizado en las cifras de transcripción.
- El tamaño total del repositorio (7,6 GB) obliga a descargar solo el pack del idioma necesario; la API de Python espera la carpeta descargada por pack, no un modelo monolítico.
- Requiere ARM de 64 bits y Android 8 o superior en móvil; la conversión de audio requiere `ffmpeg` en escritorio.
- La licencia Apache 2.0 permite uso comercial y modificación, siempre que se respeten las obligaciones de atribución y avisos de la licencia; el modelo deriva de TinyASR de Telegram, cuyo cumplimiento debe verificarse en el repositorio base.
- Los packs agrupan varios idiomas (por ejemplo `en-es-it-pt` o `bg-sr-hr-bs-sl-mk`), por lo que la descarga mínima para español incluye también inglés, italiano y portugués; no se ofrece un pack aislado de español.
- No se mencionan funciones de detección automática de idioma ni de puntuación específica; el script de ejemplo requiere pasar explícitamente el código de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/TinyASR
- Modelo base (Telegram): https://huggingface.co/TelegramMessenger/TinyASR
- APK para Android: https://github.com/john-rocky/LiteRT-Models/releases/download/tinyasr-1.0/tinyasr-1.0.apk
- Código de la app Android: https://github.com/john-rocky/LiteRT-Models/tree/main/tinyasr
- Documento de precisión (ACCURACY.md): https://huggingface.co/litert-community/TinyASR/blob/main/ACCURACY.md
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- ffmpeg: https://ffmpeg.org
