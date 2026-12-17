# jbmkmbrlb/TinyASR

## Resumen

TinyASR es un conjunto de modelos y una biblioteca de reconocimiento automático del habla (ASR) multilingüe publicados por el usuario jbmkmbrlb en Hugging Face, con el repositorio de código asociado alojado en github.com/dkaraush/tinyasr. El proyecto se presenta como una colección de modelos cuantizados en INT4 (con checkpoints float32 correspondientes) que cubren 75 idiomas y variantes de escritura con un tamaño de descarga de entre 30 y 38 MiB por modelo.

La propuesta técnica se basa en arquitecturas Zipformer y Zapformer, con inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly), soporte de streaming con segunda pasada de contexto completo, puntuación, capitalización, timestamps por palabra y detección de actividad de voz (Silero VAD). El proyecto incluye además un identificador de idioma hablado (`tinylid`, 78 idiomas) y un segmentador de párrafos (`tinypar`).

Es relevante ahora porque plantea un ASR multilingüe de huella mínima con rendimiento declarado competitivo frente a soluciones propietarias de Apple y MLKit en los benchmarks publicados, y porque la licencia GPL-3.0 y la disponibilidad de checkpoints float32 permiten inspección, ajuste fino y despliegue local sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (según model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; streaming y segunda pasada sobre grabación completa) |
| Tipos de cuantizacion | INT4 (modelos runtime `.tzf.gz`), float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4), `.safetensors` (float32) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Zipformer y Zapformer, dos familias de redes de reconocimiento de voz de tipo transformer eficiente empleadas habitualmente en ASR de baja latencia. El proyecto distribuye 40 modelos en total: 30 checkpoints originales de entrenamiento/maestro y 10 checkpoints runtime dequantizados, todos en `.safetensors` con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a ASR). Sí se menciona que el repositorio `train/` incluye recetas para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino, promediado de checkpoints, entrenamiento con cuantización (QAT) y exportación a `.tzf.gz`. La cuantización INT4 se mantiene en memoria durante la inferencia, lo que reduce el uso de RAM a aproximadamente 46 MB cargados.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones parciales de la frase abierta y segunda pasada de contexto completo sobre grabaciones finalizadas (modo `beam=4`).
- Puntuación, capitalización y timestamps por palabra en la salida.
- Segmentación automática de párrafos para textos largos (más de 300 caracteres) mediante `tinypar` (aproximadamente 700 KB).
- Detección de actividad de voz integrada con Silero VAD y detección de fin de turno.
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder Whisper-tiny en 4 bits, aproximadamente 4 MiB), con API C propia (`include/tinylid.h`).
- Ejecución portable sin dependencias: biblioteca Rust multihilo con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- No se declaran capacidades de visión, audio generativo, tool calling ni razonamiento multimodal; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming con actualizaciones en tiempo real de la frase abierta y la detección de fin de turno permiten integrar dictado continuo en apps Android o iOS con un consumo de RAM de unos 46 MB.
- Subtitulado y transcripción de reuniones: la segunda pasada de contexto completo sobre grabaciones finalizadas produce transcripciones con puntuación, capitalización y timestamps por palabra, adecuadas para generar subtítulos sincronizados.
- Atención al cliente por voz en dispositivo: el ASR multilingüe en 75 idiomas y la identificación de idioma con `tinylid` permiten enrutar llamadas o consultas de voz sin enviar audio a la nube.
- Transcripción en navegador sin servidor: la compilación a WebAssembly con SIMD128 permite ejecutar el reconocimiento en Chrome (aproximadamente 60× tiempo real en un M5 Pro con 4 hilos), útil para herramientas web de accesibilidad.
- Procesamiento de audio de archivo en pipelines locales: la biblioteca Rust con API C y los modelos `.tzf.gz` se integran en servicios de transcripción por lotes con Silero VAD para segmentar y filtrar silencios.
- Ajuste fino para dominio específico: los checkpoints float32 en `.safetensors` y las recetas de `train/` permiten adaptar el modelo a vocabulario técnico, acentos o idiomas concretos mediante fine-tuning y QAT.
- Identificación de idioma en grabaciones multilingües: `tinylid` analiza únicamente el habla detectada por Silero VAD y clasifica entre 78 idiomas, útil para etiquetado previo a la transcripción.

## Benchmarks y rendimiento

La model card incluye resultados parciales de WER/CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada son:

| Tamaño | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Inglés | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | 7.6 / 2.1 | no disponible | no disponible | no disponible |

El resto de la tabla de benchmarks está truncada en la información disponible; el autor remite a https://dkaraush.github.io/tinyasr/benchmark.html para el conjunto completo. No se han publicado en la información disponible resultados de benchmarks estándar de ASR como LibriSpeech, MLS o Whisper-eval.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 46 MB cargados en RAM con pesos INT4 mantenidos cuantizados; descarga de 30 a 38 MiB por modelo comprimido.
- GPU recomendadas: no se especifican GPU dedicadas; el proyecto está orientado a CPU con kernels SIMD (ARM NEON/i8mm/dotprod, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX) y WebAssembly SIMD128.
- Cabe en GPU consumer y en dispositivos móviles: sí, con huella de memoria muy reducida; rendimiento declarado de aproximadamente 39× tiempo real en Samsung Galaxy Z Fold7 y 120× tiempo real en Apple Silicon M5 Pro con 4 hilos.
- Opciones de despliegue: biblioteca Rust con API C (`cargo build --release --features c-api`), WebAssembly en navegador, y descarga directa de modelos con `hf download`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput: aproximadamente 60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada de contexto completo con `beam=4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR | no disponible (INT4, 30-38 MiB por modelo) | Audio streaming y segunda pasada | 75 | GPL-3.0 | Hugging Face y GitHub |
| MLKit (Google) | no disponible | ASR en dispositivo | no disponible | propietaria | SDK móvil |
| Apple Speech / Dictation | no disponible | ASR en dispositivo | no disponible | propietaria | SDK Apple |
| Whisper (OpenAI) | 39M a 1.55B según variante | Audio, ventana de 30 s | ~99 | MIT (variantes open) | Hugging Face |

La comparativa se limita a los datos disponibles: TinyASR compite en la categoría de ASR en dispositivo de huella mínima frente a soluciones propietarias de Apple y Google, con licencia GPL-3.0 y checkpoints abiertos, a diferencia de Whisper, que ofrece variantes de mayor tamaño y licencia MIT pero con requisitos de memoria superiores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al cubrir 75 idiomas con modelos de 30-38 MiB, es esperable una cobertura desigual entre idiomas mayoritarios y minoritarios.
- Riesgo de alucinación: no se cuantifica; en ASR, los modelos pequeños tienden a producir sustituciones en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: la ventana de audio y el comportamiento en grabaciones muy largas no están especificados; la segmentación de párrafos se delega a `tinypar` para textos de más de 300 caracteres.
- Restricciones de licencia: GPL-3.0 implica obligaciones de copyleft para obras derivadas distribuidas; es un caveat importante para integración en productos propietarios.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `tinyasr` no es un paquete estándar de Hugging Face; la integración requiere compilar la biblioteca Rust o usar los binarios del repositorio de GitHub. Los benchmarks publicados están parcialmente truncados en la información disponible y deben verificarse en la página completa del autor.
- La model card menciona comandos de descarga con el identificador `TelegramMessenger/TinyASR`, distinto del ID `jbmkmbrlb/TinyASR` de esta ficha; conviene verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/jbmkmbrlb/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
