# extraplus/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingüe desarrollada por el autor de Hugging Face `extraplus`, con código en GitHub bajo el repositorio `dkaraush/tinyasr`. Incluye 40 modelos (38 paquetes de idioma para inferencia cuantizada en INT4 y checkpoints en float32) que cubren 75 idiomas y variantes de escritura, con un tamaño de descarga de aproximadamente 30-38 MiB por modelo comprimido y unos 46 MB en RAM.

La propuesta principal es ofrecer ASR competitivo en dispositivo (móvil, escritorio y navegador vía WebAssembly) con un consumo de memoria muy reducido, manteniendo los pesos INT4 cuantizados en memoria. Incluye inferencia en streaming con actualización en tiempo real de la frase abierta, una segunda pasada de mayor precisión sobre grabaciones completas, puntuación y mayúsculas automáticas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD), detección de fin de turno y segmentación de párrafos.

El proyecto se acompaña de `tinylid`, un identificador de idioma hablado de 78 idiomas basado en el encoder de Whisper-tiny cuantizado a 4 bits (~4 MiB), y de una librería Rust con kernels SIMD para ARM, x86_64 y WebAssembly. Es relevante ahora porque demuestra que es posible ejecutar ASR multilingüe de calidad razonable en dispositivos con recursos limitados, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer de reconocimiento del habla) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming + segunda pasada sobre contexto completo) |
| Tipos de cuantización | INT4 (runtime), float32 (checkpoints) |
| Idiomas soportados | 75 idiomas (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf.gz` (runtime INT4), `.safetensors` (float32), `tinylid.bin.gz`, `tinypar.tpar.gz`, `silero_vad.onnx.gz` |

## Arquitectura y entrenamiento

TinyASR utiliza arquitecturas Zipformer y Zapformer, modelos de reconocimiento del habla basados en transformer con atención eficiente y downsampleado jerárquico. El pipeline está pensado para dos modos: streaming con actualizaciones en tiempo real de la frase abierta y una segunda pasada de mayor precisión sobre el contexto completo de la grabación terminada (modo `beam=4`).

Los modelos se distribuyen en dos formatos: paquetes de runtime cuantizados a INT4 (`.tzf.gz`, 38 packs de idioma) y checkpoints en float32 en formato `.safetensors` (30 checkpoints originales de entrenamiento y 10 checkpoints de runtime de-cuantizados), junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. El repositorio de entrenamiento (`train/`) incluye recetas para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, entrenamiento con conciencia de cuantización (QAT) y exportación a `.tzf.gz`.

El funcionamiento técnico está diseñado para portabilidad y cero dependencias: la librería es Rust multihilo con kernels SIMD para ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Modo streaming con actualización en tiempo real de la frase abierta.
- Segunda pasada de mayor precisión sobre el contexto completo de grabaciones terminadas.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder Whisper-tiny a 4 bits, ~4 MiB), que solo procesa el audio detectado por Silero VAD.
- Ejecución en dispositivo en móvil, escritorio y navegador vía WebAssembly.
- API en C (`include/tinyasr.h`, `include/tinylid.h`) y librería Rust.

## Casos de uso

- Dictado en tiempo real en aplicaciones móviles: el modelo mantiene los pesos INT4 en memoria (~46 MB) y actualiza la frase abierta en streaming, lo que permite dictado continuo en dispositivos con RAM limitada sin enviar audio a la nube.
- Transcripción de reuniones y notas de voz: la segunda pasada de mayor precisión sobre el contexto completo, junto con puntuación automática y marcas de tiempo, genera transcripciones listas para consumo tras finalizar la grabación.
- Subtitulado y etiquetado de vídeo/audio: la integración de referencia en Telegram-Android muestra el uso de `tinylid` para identificar el idioma hablado y `tinyasr` para transcribir y subtitular contenido multimedia.
- Transcripción en el navegador con WebAssembly: el modelo se ejecuta en Chrome con SIMD128 (aproximadamente 60× tiempo real en M5 Pro con 4 hilos en modo segunda pasada con `beam=4`), lo que permite ofrecer dictado web sin backend.
- Asistentes de voz con detección de fin de turno: combinando Silero VAD, detección de fin de turno y `tinylid`, se construyen pipelines de voz que segmentan la intervención del usuario y detectan cuándo termina de hablar.
- Procesamiento de audio multilingüe en lote: los 38 paquetes de idioma permiten cubrir 75 idiomas con modelos de 30-38 MiB cada uno, útil para sistemas de transcripción que deben soportar muchas lenguas sin inflar el despliegue.
- Segmentación de transcripciones largas: `tinypar` divide automáticamente textos de más de 300 caracteres en párrafos, adecuado para actas, entrevistas y transcripciones extensas.

## Benchmarks y rendimiento

El autor publica una tabla comparativa parcial con WER y CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict.

| Tamaño | Idioma | FLEURS tinyasr (WER / CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr (WER / CER) | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Inglés | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| — | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | — | — | — | — | — |

La tabla del model card está truncada en la información disponible; el resto de resultados se enlazan en la página de benchmark completa. Las métricas de rendimiento publicadas indican aproximadamente 39× tiempo real en Samsung Galaxy Z Fold7, 120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60× tiempo real en Chrome (M5 Pro, 4 hilos), en modo segunda pasada con `beam=4`.

## Requisitos de hardware

- Modelo de runtime INT4: aproximadamente 30-38 MiB comprimido y unos 46 MB cargados en RAM, con los pesos INT4 mantenidos cuantizados en memoria.
- Checkpoints float32: el repositorio completo ocupa 11.4 GB; un checkpoint individual en float32 requiere más memoria que el modelo INT4, no disponible con precisión.
- GPU: no se indica requisito de GPU; el diseño es para inferencia en CPU en dispositivo.
- Cabe en GPU de consumo, aunque el uso previsto es en CPU móvil y de escritorio; GPU recomendadas no disponibles en la información.
- Opciones de despliegue: librería Rust (`cargo build --release --features c-api`, genera `libtinyasr.a`), API C (`include/tinyasr.h`, `include/tinylid.h`) y WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 39× tiempo real en Samsung Galaxy Z Fold7, 120× tiempo real en Apple Silicon M5 Pro (4 hilos) y 60× tiempo real en Chrome (M5 Pro, 4 hilos), en modo segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | FLEURS inglés (WER / CER) | CV17 inglés (WER / CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyASR (31.9 MiB) | ~30-38 MiB INT4 | 75 | 7.8 / 3.4 | 13.5 / 6.6 | GPL-3.0 | Hugging Face y GitHub |
| MLKit | no disponible | no disponible | 11.6 / 5.6 | 22.3 / 12.9 | propietaria | servicio/Google |
| Apple Speech | no disponible | no disponible | 7.4 / 3.2 | 11.7 / 5.8 | propietaria | Apple |
| Apple Dict | no disponible | no disponible | 12.1 / 5.6 | 20.4 / 11.7 | propietaria | Apple |

En la comparativa publicada por el autor, TinyASR queda por delante de MLKit y Apple Dict en los dos conjuntos de evaluación en inglés y muy cerca de Apple Speech, con tamaños de modelo de 31.9 MiB. No se dispone de datos de parámetros, contexto ni licencia de los modelos propietarios comparados.

## Limitaciones y advertencias

- Licencia GPL-3.0: conlleva obligaciones de copyleft para uso y redistribución; revisar implicaciones antes de integrarlo en productos comerciales cerrados.
- No se han publicado datos detallados de sesgos ni de composición del dataset de entrenamiento en la información disponible.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento del habla, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos fuera de dominio; conviene validar la salida en aplicaciones críticas.
- La cobertura de 75 idiomas no implica calidad uniforme; los benchmarks completos por idioma solo están disponibles en la página externa de benchmark.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la información; la adopción y el mantenimiento a largo plazo no están contrastados.
- El model card cita descargas desde otra ruta (`TelegramMessenger/TinyASR`), lo que puede generar confusión sobre el namespace canónico; verificar la fuente antes de automatizar descargas.
- Al ser cuantizado a INT4, puede haber una degradación de precisión frente a los checkpoints float32; el autor indica que los float32 están disponibles para fine-tuning y referencia.
- La integración y el soporte dependen de la librería Rust y de la API C; no hay soporte mencionado para ecosistemas de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/extraplus/TinyASR
- Repositorio GitHub (Rust / API C / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
