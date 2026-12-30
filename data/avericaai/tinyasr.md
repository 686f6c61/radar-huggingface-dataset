# avericaai/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) de tipo Zipformer/Zapformer, desarrollada por avericaai (con referencias en la model card al repositorio de dkaraush), pensada para inferencia en dispositivo con un consumo de memoria muy reducido. Los modelos se distribuyen en 38 paquetes de idiomas cuantizados en INT4 (aproximadamente 30-38 MiB comprimidos cada uno) y cubren 75 idiomas y variantes de escritura, con checkpoints en float32 en formato `.safetensors` para reentrenamiento y ajuste fino.

La propuesta resuelve el problema de desplegar ASR multilingüe de calidad en móvil, escritorio y navegador (WebAssembly) sin depender de servicios en la nube, con una huella en RAM de unos 100 MiB. Incluye soporte de streaming con segunda pasada de contexto completo, puntuación, mayúsculas, marcas de tiempo por palabra, detección de actividad de voz (Silero VAD), segmentación de párrafos y un detector de idioma hablado (`tinylid`, 78 idiomas).

Su relevancia actual radica en el rendimiento por tamaño: según la model card, alcanza aproximadamente 39× tiempo real en un Samsung Galaxy Z Fold7, 120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60× tiempo real en Chrome con WebAssembly, con una WER competitiva frente a MLKit y Apple Speech en FLEURS y Common Voice 17.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador de reconocimiento del habla) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (soporta streaming y segunda pasada de contexto completo) |
| Tipos de cuantización | INT4 (modelos de ejecución `.tzf.gz`), float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh); detector de idioma hablado `tinylid` con 78 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | `.safetensors` (float32) y `.tzf.gz` (INT4 de ejecución) |

## Arquitectura y entrenamiento

Los modelos emplean una arquitectura Zipformer (denominada Zapformer en la documentación del proyecto), orientada a ASR eficiente en dispositivo. La librería de inferencia está escrita en Rust, es multihilo y utiliza kernels SIMD específicos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), sin dependencias externas. El repositorio incluye scripts de preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino, promediado de checkpoints, cuantización con conciencia de cuantización (QAT) y exportación a `.tzf.gz`.

La model card indica que hay 40 modelos en total: 30 checkpoints originales de entrenamiento o maestros y 10 checkpoints de ejecución de-cuantizados, todos en `.safetensors`, con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados en `checkpoints/manifest.json`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; el repositorio de entrenamiento incluye recetas de QAT. Los modelos se organizan en 38 paquetes de idiomas, entre los que se menciona explícitamente `en-ru-uk`.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones en vivo de la frase abierta y segunda pasada de mayor precisión sobre grabaciones completas.
- Puntuación, mayúsculas y marcas de tiempo por palabra en la salida.
- Segmentación automática de párrafos para textos largos (más de 300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz integrada (Silero VAD) y detección de fin de turno.
- Identificación del idioma hablado mediante `tinylid` (78 idiomas, codificador Whisper-tiny de 4 bits, aproximadamente 4 MiB), con API C propia (`include/tinylid.h`) que solo procesa el habla detectada por el VAD.
- Ejecución portátil sin dependencias: API C y Rust, y compilación a WebAssembly.
- Ajuste fino y entrenamiento desde cero a partir de los checkpoints float32.

## Casos de uso

- Dictado en directo en aplicaciones móviles: el modelo de streaming actualiza la frase abierta en tiempo real y la segunda pasada mejora la transcripción al cerrar la grabación, con un consumo aproximado de 100 MiB de RAM en un dispositivo de gama alta.
- Transcripción en navegador sin servidor: la compilación a WebAssembly con SIMD128 permite ASR local en Chrome a aproximadamente 60× tiempo real (M5 Pro, 4 hilos), útil para formularios web o herramientas de accesibilidad.
- Subtitulado y captioning de vídeo y audio: las marcas de tiempo por palabra y la segmentación de párrafos facilitan la generación de subtítulos sincronizados; la model card cita Telegram-Android como referencia de integración de captioning.
- Asistente de voz con detección de fin de turno: la combinación de Silero VAD y detección de fin de turno permite activar la escucha solo cuando hay habla y cerrar el turno de forma automática en asistentes conversacionales.
- Atención al cliente multilingüe en el borde: el detector `tinylid` identifica el idioma hablado entre 78 opciones y selecciona el paquete ASR correspondiente, lo que permite enrutar llamadas o transcribir conversaciones sin enviar audio a la nube.
- Ajuste fino para dominios específicos: los checkpoints float32 en `.safetensors` y los scripts de `train/` permiten adaptar un modelo a vocabulario técnico o acentos concretos y exportarlo de nuevo a `.tzf.gz` cuantizado en INT4.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial en FLEURS y Common Voice 17 (WER / CER) frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada son:

| Tamaño | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | 5.1 / 1.4 | 11.6 / 3.4 | no disponible | 10.8 / 3.0 | no disponible | no disponible | no disponible | no disponible |

El resto de la tabla (otros idiomas y columnas) no está disponible en la información proporcionada. El benchmark completo se publica en https://dkaraush.github.io/tinyasr/benchmark.html.

Rendimiento de inferencia según la model card: aproximadamente 39× tiempo real en Samsung Galaxy Z Fold7, 120× tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60× tiempo real en Chrome (M5 Pro, 4 hilos), en modo de segunda pasada de contexto completo con `beam=4`.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 100 MiB de RAM por modelo en ejecución; cada paquete INT4 ocupa unos 30-38 MiB comprimidos.
- GPU recomendadas: no se especifican GPU; el diseño está orientado a CPU con aceleración SIMD (ARM `i8mm`, `dotprod`, NEON; x86_64 AVX-512 VNNI, AVX-VNNI, AVX2, AVX; WebAssembly SIMD128).
- Compatibilidad con hardware de consumo: sí, cabe en móviles y ordenadores de consumo; la model card cita Samsung Galaxy Z Fold7, Apple Silicon M5 Pro y navegador Chrome.
- Opciones de despliegue: librería nativa Rust con API C (`libtinyasr.a`, cabeceras `include/tinyasr.h` e `include/tinylid.h`), compilación a WebAssembly y descarga directa de paquetes con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de tiempo real citados (39×, 120× y 60×) con `beam=4` en segunda pasada; no hay datos de latencia absoluta en milisegundos.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | FLEURS English (WER/CER) | CV17 English (WER/CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinyasr | ~31.9 MiB (INT4) | 75 | 7.8 / 3.4 | 13.5 / 6.6 | apache-2.0 | Hugging Face y GitHub |
| MLKit | no disponible | no disponible | 11.6 / 5.6 | 22.3 / 12.9 | propietaria | SDK de Google |
| Apple Speech | no disponible | no disponible | 7.4 / 3.2 | 11.7 / 5.8 | propietaria | APIs de Apple |
| Apple Dict | no disponible | no disponible | 12.1 / 5.6 | 20.4 / 11.7 | propietaria | APIs de Apple |

Los datos de tamaño, idiomas y licencia de MLKit y las soluciones de Apple no están disponibles en la información proporcionada; solo se dispone de sus resultados de WER/CER en inglés.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos por acento, género o variedad dialectal.
- Riesgo de alucinación: no cuantificado en la información disponible; como en todo ASR, cabe esperar errores de sustitución e inserción en audio ruidoso o con solapamiento de hablantes.
- Cobertura de idiomas: 75 idiomas en los paquetes ASR y 78 en `tinylid`; la disponibilidad por idioma depende de los 38 paquetes distribuidos, y la tabla de benchmarks solo muestra inglés y ruso en la información disponible.
- Licencia: apache-2.0, lo que permite uso comercial y modificación con atribución y aviso de licencia; conviene revisar las obligaciones de la licencia en despliegues de producto.
- Caveats de producción: el proyecto tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación 2026-12-30; el ecosistema `tinyasr` es específico (no hay soporte documentado en vLLM, llama.cpp u Ollama), lo que implica integrar la librería Rust/C o WebAssembly directamente. Las referencias de descarga de la model card apuntan a `TelegramMessenger/TinyASR`, distinto del ID `avericaai/TinyASR` de la ficha, por lo que debe verificarse el origen de los artefactos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/avericaai/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: checkpoints/README.md dentro del repositorio del modelo
- Recetas de entrenamiento: train/README.md dentro del repositorio del modelo
