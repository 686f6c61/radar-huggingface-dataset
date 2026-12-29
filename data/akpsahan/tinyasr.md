# akpsahan/TinyASR

## Resumen

TinyASR es una biblioteca de reconocimiento automático del habla (ASR) y una colección de modelos cuantizados a INT4 con checkpoints en float32 asociados, publicada bajo el identificador `akpsahan/TinyASR` en Hugging Face. El proyecto está orientado a la inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly) con un tamaño de descarga muy reducido, de aproximadamente 30 a 38 MiB por modelo comprimido, cubriendo 75 idiomas y variantes de escritura.

La arquitectura combina bloques Zipformer y Zapformer, con soporte de decodificación en streaming y una segunda pasada de contexto completo para mejorar la precisión sobre grabaciones finalizadas. El paquete incluye componentes auxiliares: `tinylid` para identificación de idioma hablado (78 idiomas, codificador de Whisper-tiny en 4 bits, unos 4 MiB), `tinypar` para segmentación automática de párrafos en textos largos (más de 300 caracteres, 700 KB) y Silero VAD integrado para detección de actividad de voz y de fin de turno.

Su relevancia actual radica en que ofrece ASR multilingüe competitivo con una huella de memoria de aproximadamente 100 MiB en RAM y velocidades de 39 veces tiempo real en un Samsung Galaxy Z Fold7, 120 veces en Apple Silicon (M5 Pro, 4 hilos) y 60 veces en Chrome con WebAssembly, lo que lo hace viable para transcripción local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (red neuronal para ASR en streaming) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta streaming y segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (modelos de runtime `*.tzf.gz`) y float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (checkpoints float32) y `.tzf.gz` (modelos cuantizados INT4 de runtime) |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura basada en Zipformer y Zapformer, diseñada específicamente para reconocimiento del habla en streaming con bajo coste computacional. El sistema funciona en dos fases: una pasada en streaming que emite actualizaciones en tiempo real de la frase abierta y una segunda pasada de contexto completo sobre grabaciones finalizadas que mejora la precisión con `beam=4`. La biblioteca está implementada en Rust con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), sin dependencias externas.

El repositorio incluye scripts de entrenamiento y ajuste fino: preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento consciente de cuantización (QAT) y exportación a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tokenizadores recuperados son de tipo SentencePiece.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones de la frase abierta y segunda pasada de contexto completo sobre grabaciones finalizadas.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo a nivel de palabra.
- Segmentación automática de párrafos para textos largos (más de 300 caracteres) mediante `tinypar`.
- Detección de actividad de voz (VAD) integrada con Silero VAD.
- Detección de fin de turno.
- Identificación de idioma hablado con `tinylid` (78 idiomas, codificador de Whisper-tiny en 4 bits), que solo procesa el habla detectada por Silero VAD.
- Ejecución en dispositivo en móvil, escritorio y navegador mediante WebAssembly con SIMD128.
- API en C (`include/tinyasr.h` e `include/tinylid.h`) y biblioteca Rust.
- Referencia de integración real en Telegram-Android con identificación de idioma, subtitulado de vídeo/audio y dictado en directo.

## Casos de uso

- Dictado en directo en aplicaciones móviles: el modelo en streaming emite actualizaciones en tiempo real de la frase en curso, con puntuación y capitalización, y la segunda pasada de contexto completo refina el resultado al cerrar la frase; cabe en unos 100 MiB de RAM y corre a 39 veces tiempo real en un Galaxy Z Fold7.
- Subtitulado de vídeo y audio en el dispositivo: el pipeline con detección de voz Silero VAD más reconocimiento y marcas de tiempo a nivel de palabra permite generar subtítulos sincronizados sin enviar audio a servidores, con 120 veces tiempo real en Apple Silicon.
- Transcripción multilingüe en aplicaciones de mensajería: con 75 idiomas y variantes de escritura y detección de fin de turno, encaja en interfaces de chat donde el usuario alterna idiomas y necesita transcripción local; Telegram-Android lo usa como referencia de integración.
- Reconocimiento en navegador con WebAssembly: el modelo compilado a WASM con SIMD128 corre a 60 veces tiempo real en Chrome sobre M5 Pro (4 hilos), lo que permite transcripción en páginas web sin servidor y con descargas de 30 a 38 MiB.
- Identificación previa de idioma para enrutado: `tinylid` (78 idiomas, 4 MiB) se ejecuta sobre los segmentos detectados por VAD y permite seleccionar el paquete de ASR adecuado en un pipeline multilingüe.
- Segmentación de transcripciones largas: `tinypar` (700 KB) divide automáticamente en párrafos textos de más de 300 caracteres, lo que sirve para postprocesar reuniones, clases o entrevistas transcritas con el modelo.
- Ajuste fino para un dominio o idioma concreto: los checkpoints float32 en `.safetensors` admiten ajuste fino con los scripts de `train/`, promediado de checkpoints y QAT antes de reexportar a `.tzf.gz`.
- Reconocimiento en dispositivos embebidos con requisitos limitados de memoria: la cuantización INT4 y los kernels SIMD por arquitectura permiten desplegar ASR en ARM sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de la model card para inglés y ruso (FLEURS y Common Voice 17, WER / CER), comparados con MLKit, Apple Speech y Apple Dict. Modelo de 31,9 MiB:

| Conjunto | Idioma | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|
| FLEURS (WER / CER) | English | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| FLEURS (WER / CER) | Russian | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | 10,8 / 3,0 |
| Common Voice 17 (WER / CER) | English | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |

La model card enlaza un benchmark completo en `dkaraush.github.io/tinyasr/benchmark.html`, pero los datos de los demás idiomas no están completos en la información disponible. Los resultados de Common Voice 17 para ruso y los de otros sistemas en ese conjunto no aparecen en el fragmento proporcionado.

Prestaciones de inferencia reportadas en modo de segunda pasada con contexto completo y `beam=4`:

| Plataforma | Velocidad |
|---|---|
| Samsung Galaxy Z Fold7 | ~39x tiempo real |
| Apple Silicon (M5 Pro, 4 hilos, nativo) | ~120x tiempo real |
| Chrome con WebAssembly (M5 Pro, 4 hilos) | ~60x tiempo real |

## Requisitos de hardware

- Memoria: aproximadamente 100 MiB de RAM por modelo en ejecución, con descargas gzipped de 30 a 38 MiB por paquete de idioma.
- Aceleración: kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128); no requiere GPU ni dependencias externas.
- GPU recomendadas: no disponible; el diseño está orientado a CPU y uso en dispositivo.
- Dispositivos de referencia: Samsung Galaxy Z Fold7 (móvil ARM) y Apple Silicon M5 Pro con 4 hilos.
- Despliegue: biblioteca Rust con API C (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`), WebAssembly para navegador, y carga de modelos `.tzf.gz` o de checkpoints float32 en `.safetensors`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 39x tiempo real en Galaxy Z Fold7, 120x en Apple Silicon nativo y 60x en Chrome, en modo de segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Caracteristica | tinyasr (31,9 MiB) | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|
| Tamaño de descarga | ~30-38 MiB | no disponible | no disponible | no disponible |
| Idiomas | 75 | no disponible | no disponible | no disponible |
| FLEURS English (WER / CER) | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| FLEURS Russian (WER / CER) | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | 10,8 / 3,0 |
| Common Voice 17 English (WER / CER) | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| Licencia | Apache 2.0 | no disponible | propietaria (integrada en el sistema) | propietaria (integrada en el sistema) |
| Disponibilidad | Modelo abierto en Hugging Face y GitHub | servicio de Google Play Services | solo para plataformas Apple | solo para plataformas Apple |

En inglés, Apple Speech obtiene mejor WER y CER en FLEURS (7,4 / 3,2 frente a 7,8 / 3,4) y en Common Voice 17 (11,7 / 5,8 frente a 13,5 / 6,6); tinyasr supera a MLKit y Apple Dict en ambos conjuntos y supera a los tres sistemas comparados en ruso según los datos disponibles. Solo tinyasr y MLKit tienen datos para ruso en FLEURS en la información proporcionada. La comparación de tamaño de descarga y de número de idiomas de los sistemas alternativos no está disponible.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo; los resultados de benchmarks solo están completos para inglés y ruso en el material disponible.
- Riesgo de alucinación: no evaluado en la información disponible; el reconocimiento de voz puede generar texto plausible en segmentos de audio con ruido o silencio, aunque el paquete integra Silero VAD para filtrar segmentos sin habla.
- La cuantización INT4 de los modelos de runtime implica una pérdida de precisión no cuantificada en la información disponible frente a los checkpoints float32; para máxima precisión deberían usarse los checkpoints float32.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- El fragmento de model card menciona descargas mediante `TelegramMessenger/TinyASR`, mientras que la ficha de Hugging Face corresponde a `akpsahan/TinyASR`; conviene verificar la procedencia y la integridad de los pesos antes de desplegarlos en producción.
- La biblioteca `tinyasr` no está en los ecosistemas estándar de inferencia (vLLM, llama.cpp, TGI); requiere compilar el repositorio Rust con la feature de API C o usar WebAssembly.
- La madurez del proyecto es baja según los indicadores de Hugging Face (0 descargas y 0 likes en el momento de la consulta), por lo que no existe todavía validación de terceros.

## Enlaces

- Modelos en Hugging Face: https://huggingface.co/akpsahan/TinyASR
- Repositorio GitHub (Rust / API C / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en directo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
- Documentación de checkpoints: `checkpoints/README.md` en el repositorio de Hugging Face
- Documentación de entrenamiento: `train/README.md` en el repositorio de Hugging Face
