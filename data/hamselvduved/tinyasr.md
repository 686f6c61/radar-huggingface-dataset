# hamselvduved/TinyASR

## Resumen

TinyASR es una coleccion de modelos de reconocimiento automatico del habla (ASR) multilingues basados en arquitecturas Zipformer y Zapformer, publicados por el autor hamselvduved en Hugging Face y respaldados por la libreria `tinyasr` (Rust, con API C y compilacion a WebAssembly). El objetivo es ofrecer ASR competitivo en un tamano muy reducido: los modelos cuantizados en INT4 ocupan aproximadamente 30-38 MiB comprimidos en gzip y unos 100 MiB en RAM, e incluyen 38 paquetes de idiomas que cubren 75 idiomas y variantes de escritura.

La propuesta se orienta a inferencia en dispositivo (movil, escritorio y navegador) con soporte de streaming en tiempo real combinado con una segunda pasada de mayor precision sobre el audio completo. Ademas del reconocimiento, el paquete incluye puntuacion, capitalizacion, marcas de tiempo por palabra, segmentacion de parrafos, deteccion de actividad vocal (Silero VAD) e identificacion del idioma hablado (`tinylid`, 78 idiomas). El proyecto se distribuye bajo licencia Apache 2.0 y el repositorio de Hugging Face ocupa 11,4 GB, incluyendo los checkpoints en float32 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder ASR de tipo conformer con atencion limitada a ventanas), con cuantizacion INT4 para ejecucion |
| Parametros totales | no disponible (el repositorio contiene 40 modelos: 30 checkpoints originales y 10 checkpoint des-cuantizados; el dato de parametros por modelo no se publica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en tokens; el modo streaming procesa audio de forma incremental y la segunda pasada es de contexto completo sobre la grabacion terminada |
| Tipos de cuantizacion | INT4 (modelos `.tzf.gz` de ejecucion) y float32 (checkpoints `.safetensors`); no se documentan otros formatos de cuantizacion como INT8 o GGUF |
| Idiomas soportados | 75 idiomas y variantes de escritura en los modelos ASR (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh); 78 idiomas en el modelo de identificacion de idioma hablado `tinylid` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints float32) y `.tzf.gz` (modelos cuantizados INT4 de ejecucion); `tinylid.bin.gz`, `tinypar.tpar.gz` y `silero_vad.onnx.gz` como artefactos auxiliares |

## Arquitectura y entrenamiento

Los modelos emplean arquitecturas Zipformer y Zapformer, variantes de encoder para ASR basadas en conformers con atencion limitada a ventanas y conexiones jerarquicas entre bloques, disenadas para flujos de audio largos con coste computacional reducido. La inferencia se organiza en dos fases: una pasada en streaming que actualiza en tiempo real la frase abierta y una segunda pasada sobre el audio completo cuando la grabacion termina, con un haz de busqueda (`beam=4`) en el modo de contexto completo. El runtime es una libreria multi-hilo en Rust con kernels SIMD especificos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), lo que explica el rendimiento en dispositivos sin GPU dedicada.

El repositorio documenta scripts de entrenamiento y ajuste fino: preparacion de cortes de audio, entrenamiento de tokenizadores SentencePiece recuperados, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento con conciencia de cuantizacion (QAT) y exportacion a `.tzf.gz`. El numero de horas de audio ni la composicion exacta de los conjuntos de entrenamiento no se detallan en la informacion disponible; si se mencionan evaluaciones sobre FLEURS y Common Voice 17. No hay informacion sobre uso de RLHF o DPO, algo esperable en un modelo de ASR y no de generacion de texto. El pipeline auxiliar incluye Silero VAD para segmentar el habla, `tinylid` (encoder de Whisper-tiny en 4 bits, 78 idiomas, unos 4 MiB) para identificar el idioma hablado y `tinypar` (700 KB) para segmentacion de parrafos en textos de mas de 300 caracteres.

## Capacidades

- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura, con paquetes de idiomas combinados (por ejemplo, en-ru-uk).
- Streaming en tiempo real con actualizacion incremental de la frase abierta y segunda pasada de contexto completo para mayor precision.
- Salida enriquecida: puntuacion, capitalizacion, marcas de tiempo por palabra y segmentacion automatica de parrafos.
- Identificacion del idioma hablado con `tinylid` (78 idiomas), alimentada solo por los segmentos detectados por Silero VAD.
- Deteccion de actividad vocal (Silero VAD) integrada y deteccion de fin de turno.
- Ejecucion en dispositivo en movil, escritorio y navegador via WebAssembly, con kernels SIMD para ARM, x86_64 y WASM.
- Exportacion y ejecucion de modelos cuantizados INT4, con checkpoints float32 para ajuste fino.
- No es un modelo de generacion de texto: no tiene tool calling, capacidades de agente, vision ni modo de razonamiento.

## Casos de uso

- Dictado en movil sin conexion: la aplicacion integra el modelo INT4 (30-38 MiB) y usa el modo streaming para mostrar transcripcion en vivo, con la segunda pasada al finalizar para corregir la frase; las marcas de tiempo por palabra permiten seleccionar y editar fragmentos del texto dictado.
- Transcripcion de audio en el navegador: mediante el build WebAssembly del runtime, una web puede transcribir grabaciones subidas por el usuario sin enviar audio a un servidor, lo que simplifica el cumplimiento de privacidad.
- Subtitulado y etiquetado de video: el ejemplo de integracion en Telegram-Android documenta captioning de video y audio; las marcas de tiempo por palabra y la segmentacion de parrafos facilitan generar subtitulos y resumenes de contenido largo.
- Atencion al cliente en cientos de idiomas: con 75 idiomas cubiertos y deteccion de idioma hablado, un sistema de telefonia o chat de voz puede enrutar al agente correcto segun el idioma del cliente y transcribir la llamada en el propio dispositivo o en un servidor modesto.
- Asistentes de voz y agentes conversacionales: la deteccion de fin de turno y el VAD integrado permiten construir un bucle de escucha continua que decide cuando el usuario ha terminado de hablar, requisito habitual en asistentes por voz.
- Busqueda y archivado de reuniones: con la segunda pasada de contexto completo y la segmentacion de parrafos, se pueden transcribir grabaciones largas en servidores con CPU, generando texto indexable con marcas temporales.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones en entornos sin conectividad, como aulas, consultas o actos publicos, con coste de memoria cercano a 100 MiB.

## Benchmarks y rendimiento

Los resultados publicados comparan tinyasr con MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17, con WER/CER por idioma. Se reproducen a continuacion las filas disponibles en la informacion proporcionada (modelo de 31,9 MiB):

| Idioma | FLEURS broadcast WER / CER | tinyasr | MLKit | Apple Speech | Apple Dict | Common Voice 17 WER / CER | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|---|---|---|---|---|
| Ingles | 31,9 MiB | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 | 31,9 MiB | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| Ruso | 31,9 MiB | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | 10,8 / 3,0 | 31,9 MiB | no disponible | no disponible | no disponible | no disponible |

La tabla completa, con el resto de idiomas y variantes, esta en la pagina de benchmarks enlazada mas abajo; los datos de otros idiomas no estan incluidos en la informacion proporcionada. En rendimiento bruto, la model card declara aproximadamente 39x tiempo real en Samsung Galaxy Z Fold7, 120x tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60x tiempo real en Chrome (M5 Pro, 4 hilos), en modo de segunda pasada con contexto completo y `beam=4`.

## Requisitos de hardware

- VRAM: practicamente nula; los modelos cuantizados INT4 ocupan un pico aproximado de 100 MiB en RAM y no requieren GPU.
- GPU: no necesarias. Cualquier CPU con SIMD moderno es valida; el runtime aprovecha AVX-512 VNNI, AVX-VNNI, AVX2 y AVX en x86_64, `i8mm`/`dotprod`/NEON en ARM y SIMD128 en WebAssembly.
- Cabe en cualquier dispositivo consumer, incluidos smartphones y navegadores; no es necesario un A100, H100 ni una RTX 4090.
- Opciones de despliegue: libreria Rust del repositorio `tinyasr` con feature `c-api` (genera `libtinyasr.a` y cabeceras `tinyasr.h` y `tinylid.h`), ejecucion en WebAssembly para navegador, y descarga directa de paquetes `.tzf.gz` o checkpoints safetensors con `hf download`. No se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI para estos modelos.
- Latencia y throughput: aproximadamente 39x tiempo real en Samsung Galaxy Z Fold7, 120x en Apple Silicon M5 Pro con 4 hilos y 60x en Chrome con 4 hilos (modo de segunda pasada con `beam=4`); el rendimiento en streaming puro no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr (31,9 MiB) | ~30-38 MiB gzip | 75 idiomas / variantes | streaming + segunda pasada de contexto completo | Apache 2.0 | Hugging Face y GitHub, runtime Rust/C/WASM |
| Apple Speech | integrado en sistema | no disponible | no disponible | propietaria | solo ecosistema Apple |
| Apple Dict | integrado en sistema | no disponible | no disponible | propietaria | solo ecosistema Apple |
| MLKit | integrado en Android | no disponible | no disponible | propietaria (terminos de uso) | solo Android/Google |

En los datos publicados, tinyasr supera a MLKit en los dos idiomas con resultados completos (por ejemplo, 13,5 de WER frente a 22,3 en ingles sobre Common Voice 17), queda por detras de Apple Speech en ingles (7,8 frente a 7,4 en FLEURS) y por delante de Apple Dict en ambos casos. La ventaja diferencial es la portabilidad multiplataforma y la licencia permisiva frente a las soluciones propietarias de plataforma. No hay datos publicados frente a otros modelos abiertos como Whisper o Distil-Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- El WER en ingles sobre Common Voice 17 (13,5) es notablemente superior al de FLEURS (7,8), lo que indica sensibilidad a la variabilidad de acentos, ruido y calidad de grabacion.
- La cobertura de 75 idiomas no implica calidad homogenea: solo se aportan cifras de benchmark para un subconjunto (la tabla visible incluye ingles y ruso), y el resto no esta verificado en la informacion disponible.
- Recuento reducido de descargas y likes en el momento de la ficha; el proyecto es reciente y su ecosistema de usuarios es limitado.
- La ejecucion requiere compilar el runtime Rust o usar los paquetes `.tzf.gz` con las herramientas del repositorio GitHub; no hay integracion directa con librerias estandar como Transformers o sherpa-onnx.
- Los modelos ASR no generan texto libre ni mantienen razonamiento: no deben usarse para tareas que requieran comprension semantica, tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero los modelos auxiliares empaquetados (`silero_vad.onnx.gz`) pueden tener sus propias condiciones que conviene revisar antes de redistribuir.
- Riesgo de alucinacion en audio con ruido, silencios o idiomas no cubiertos; el uso de VAD y de deteccion de idioma previa mitiga parcialmente este problema.
- El tamaño del repositorio (11,4 GB) puede ser un obstaculo operativo si se clona completo en lugar de descargar paquetes concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamselvduved/TinyASR
- Repositorio GitHub (Rust, API C y WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmarks completos: https://dkaraush.github.io/tinyasr/benchmark.html
- Integracion de referencia en Telegram Android: https://github.com/TelegramMessenger/Telegram-Android
