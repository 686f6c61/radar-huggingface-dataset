# gcjfggc/TinyASR

## Resumen

TinyASR (repositorio `gcjfggc/TinyASR`) es una familia de modelos de reconocimiento automático del habla (ASR) multilingüe de código abierto, publicada bajo licencia GPL-3.0 y distribuida en formato `safetensors` (checkpoints float32) junto con pesos INT4 cuantizados para inferencia en dispositivo. Según la model card, cubre 75 idiomas y variantes de escritura con un tamaño de descarga de aproximadamente 30-38 MiB por modelo (gzip) y unos 46 MB en RAM, lo que sitúa el despliegue en móvil, escritorio y navegador (WebAssembly).

La arquitectura se etiqueta como Zipformer/Zapformer, con inferencia en streaming en dos fases: una pasada en vivo con actualizaciones en tiempo real de la frase abierta y una segunda pasada de contexto completo sobre grabaciones finalizadas. El autor declara velocidades de aproximadamente 39× tiempo real en un Samsung Galaxy Z Fold7, 120× en Apple Silicon y 60× en Chrome (WebAssembly, 4 hilos, modo beam=4).

La relevancia actual está en su propuesta de ASR multilingüe con huella mínima: incluye Silero VAD, detección de fin de turno, puntuación, mayúsculas, marcas de tiempo por palabra y segmentación de párrafos (`tinypar`, 700 KB), además de identificación de idioma hablado (`tinylid`, 78 idiomas, ~4 MiB). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el enlace de la model card apunta a rutas del espacio `TelegramMessenger/TinyASR`, distinto del ID declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (según etiquetas y model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | INT4 (runtime) y float32 (checkpoints de entrenamiento) |
| Idiomas soportados | 75 idiomas y variantes de escritura: af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model.dequantized.safetensors`) y runtime `.tzf.gz` |

## Arquitectura y entrenamiento

La model card identifica el modelo como Zipformer/Zapformer, con 38 paquetes de idioma de runtime en `models/` y 40 modelos en `checkpoints/float32/` (30 checkpoints originales de entrenamiento y 10 checkpoints de runtime dequantizados). El repositorio incluye `config.json`, `tokens.json`, tokenizadores SentencePiece recuperados y `checkpoints/manifest.json`. El código de inferencia es una biblioteca Rust multihilo con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), con C API mediante `include/tinyasr.h` e `include/tinylid.h`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de RLHF o DPO. El repositorio incluye recetas en `train/` para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, entrenamiento con conciencia de cuantización (QAT) y exportación a `.tzf.gz`. Se menciona un componente adicional, `tinypar` (700 KB), para segmentación de párrafos en textos de más de 300 caracteres, y `tinylid`, un codificador Whisper-tiny de 4 bits con 78 idiomas para identificación de idioma hablado.

## Capacidades

- Reconocimiento de voz multilingüe en 75 idiomas y variantes de escritura, con paquetes por idioma.
- Inferencia en streaming con actualizaciones en tiempo real de la frase abierta y segunda pasada de contexto completo sobre audio finalizado.
- Puntuación, mayúsculas y marcas de tiempo por palabra en la salida.
- Segmentación automática de párrafos para textos largos mediante `tinypar`.
- Integración de Silero VAD para filtrar silencio y detección de fin de turno.
- Identificación de idioma hablado con `tinylid` (78 idiomas) sobre el segmento detectado por VAD.
- Ejecución en dispositivo en ARM, x86_64 y WebAssembly, vía C API expuesta por la biblioteca Rust.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: el modelo es exclusivamente de ASR.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: la librería expone inferencia en streaming con actualizaciones de la frase abierta y detección de fin de turno, adecuada para transcripción continua sin esperar a la finalización de la grabación.
- Subtitulado y transcripción de grabaciones: la segunda pasada de contexto completo sobre el audio finalizado y las marcas de tiempo por palabra permiten generar subtítulos sincronizados.
- Transcripción multilingüe en móvil sin red: con un tamaño de descarga declarado de 30-38 MiB gzip y ~46 MB en RAM, los modelos caben en dispositivos con poca memoria.
- Aplicaciones en navegador: la compilación a WebAssembly con SIMD128 y la demo web del autor habilitan ASR en cliente sin backend.
- Preprocesado de voz para asistentes: Silero VAD y detección de fin de turno permiten activar el reconocimiento solo cuando hay habla y cerrar turnos automáticamente.
- Análisis de audio con segmentación: `tinylid` identifica el idioma hablado y `tinypar` divide transcripciones largas en párrafos, útil para indexación y búsqueda de archivos de audio.
- Integración en aplicaciones de mensajería: la model card referencia Telegram-Android como ejemplo de integración real, incluyendo dictado en vivo y subtítulos de audio y vídeo.

## Benchmarks y rendimiento

La model card incluye una tabla de WER/CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles están parcialmente truncados en la información de la consulta; se muestran las filas completas disponibles:

| Tamaño | Idioma | tinyasr FLEURS (WER/CER) | MLKit FLEURS | Apple Speech FLEURS | Apple Dict FLEURS | tinyasr CV17 (WER/CER) | MLKit CV17 | Apple Speech CV17 | Apple Dict CV17 |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Inglés | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |

El conjunto completo está en https://dkaraush.github.io/tinyasr/benchmark.html. No se dispone del resto de filas en la información proporcionada.

## Requisitos de hardware

- Memoria: aproximadamente 46 MB en RAM con pesos INT4 mantenidos cuantizados; tamaño en disco de 30-38 MiB por modelo gzip.
- Velocidad declarada: ~39× tiempo real en Samsung Galaxy Z Fold7; ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos); ~60× tiempo real en Chrome (M5 Pro, 4 hilos, WebAssembly) en modo de segunda pasada de contexto completo con `beam=4`.
- GPU dedicada: no se requiere ni se documenta; la ejecución es en CPU/SoC mediante SIMD (ARM `i8mm`/`dotprod`/NEON, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX).
- Caben holgadamente en móviles y equipos de consumo; no se especifican modelos concretos de GPU.
- Opciones de despliegue: biblioteca Rust con C API (`libtinyasr.a`, `tinyasr.h`, `tinylid.h`), carga de paquetes `.tzf.gz`, y compilación a WebAssembly.
- Latencia y throughput: no se publican cifras de latencia absoluta ni de throughput en transcripciones por segundo; solo los múltiplos de tiempo real indicados.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de modelo.

## Comparativa con modelos similares

| Aspecto | TinyASR | MLKit | Apple Speech |
|---|---|---|---|
| Tipo | ASR multilingüe de código abierto | ASR de plataforma (Google) | ASR de plataforma (Apple) |
| Idiomas | 75 (según model card) | no disponible | no disponible |
| Tamaño | 30-38 MiB gzip | no disponible | no disponible |
| FLEURS inglés (WER/CER) | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 |
| CV17 inglés (WER/CER) | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 |
| Licencia | GPL-3.0 | propietaria | propietaria |
| Disponibilidad | Repositorio Hugging Face y GitHub | no disponible | no disponible |

No se dispone de datos de otros modelos de código abierto comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos ni composición de los datos de entrenamiento; no se puede evaluar la cobertura demográfica o de acentos.
- Riesgo de alucinación y errores de transcripción: los WER/CER publicados van de 3.4 a 13.5 en los casos disponibles, con peor rendimiento en Common Voice que en FLEURS.
- Cobertura lingüística desigual: se listan 75 idiomas, pero no hay métricas por idioma más allá del extracto disponible; algunos idiomas pueden tener calidad muy inferior.
- Licencia GPL-3.0: impone obligaciones de copyleft para el código derivado; debe revisarse antes de su integración en productos propietarios. El ID del repositorio (`gcjfggc/TinyASR`) no coincide con las rutas de descarga citadas en la model card (`TelegramMessenger/TinyASR`), lo que puede afectar a la trazabilidad.
- El modelo es exclusivamente de ASR: no soporta generación de texto ni razonamiento; no debe usarse para esas tareas.
- No se indican límites de duración de audio por ventana; las pruebas de contexto largo deben validarse empíricamente.
- La biblioteca requiere compilación con Rust y C API; no hay integración estándar de ecosistema Python tipo `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/gcjfggc/TinyASR
- Repositorio GitHub (Rust, C API, WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Repositorio citado en comandos de descarga: https://huggingface.co/TelegramMessenger/TinyASR
