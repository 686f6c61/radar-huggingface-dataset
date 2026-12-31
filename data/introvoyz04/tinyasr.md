# introvoyz04/TinyASR

## Resumen

TinyASR es una coleccion de modelos de reconocimiento automatico del habla (ASR) multilingues desarrollada por introvoyz04, distribuida bajo el identificador `introvoyz04/TinyASR` en Hugging Face. Se basa en arquitecturas Zipformer/Zapformer cuantizadas a INT4, con checkpoints en float32 para reentrenamiento, y cubre 75 idiomas y variantes de escritura. El objetivo es ofrecer precision competitiva en un tamano de descarga muy reducido (aproximadamente 30-38 MiB por modelo), pensado para inferencia en dispositivo: movil, escritorio y navegador mediante WebAssembly.

El proyecto incluye componentes auxiliares: deteccion de actividad de voz Silero VAD, identificacion de idioma hablado (`tinylid`, 78 idiomas, encoder Whisper-tiny de 4 bits, unos 4 MiB), segmentacion de parrafos (`tinypar`, 700 KB) y deteccion de fin de turno. La libreria de inferencia es un proyecto Rust multihilo con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).

Su relevancia actual radica en que combina streaming en tiempo real con una segunda pasada de mayor precision sobre el contexto completo, salida con puntuacion, mayusculas y marcas de tiempo por palabra, todo en un paquete de decenas de MiB y sin dependencias externas. El repositorio de Hugging Face ocupa 11,4 GB, pero ese volumen corresponde al conjunto de checkpoints float32 y artefactos de entrenamiento; los modelos de ejecucion cuantizados son mucho mas pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder acustico de tipo transformer eficiente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (soporta streaming y segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (modelos de ejecucion `.tzf.gz`); checkpoints float32 en `.safetensors` |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4) y `.safetensors` (checkpoints float32) |

## Arquitectura y entrenamiento

TinyASR emplea modelos Zipformer/Zapformer, una familia de encoders de reconocimiento del habla disenada para reducir el coste computacional frente a transformers convencionales manteniendo precision. Los modelos se distribuyen en dos formatos: pesos cuantizados a INT4 para ejecucion en dispositivo (38 paquetes de idioma en el directorio `models/`) y checkpoints float32 en `.safetensors` para 40 modelos (30 de entrenamiento original y 10 desquantizados de runtime), acompanados de `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

El repositorio incluye recetas de entrenamiento en `train/` que cubren preparacion de datos, entrenamiento de tokenizadores, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento consciente de cuantizacion (QAT) y exportacion de vuelta a `.tzf.gz`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. La innovacion tecnica destacada es la combinacion de streaming en tiempo real con una segunda pasada de contexto completo (`beam=4`) para mejorar la precision sobre grabaciones terminadas, junto con kernels SIMD especificos por arquitectura y un modelo de identificacion de idioma hablado integrado.

## Capacidades

- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones continuas de la frase abierta.
- Segunda pasada de contexto completo sobre grabaciones finalizadas para mayor precision.
- Salida con puntuacion, mayusculas, marcas de tiempo por palabra y division automatica en parrafos para textos largos (mas de 300 caracteres) mediante `tinypar`.
- Deteccion de actividad de voz integrada con Silero VAD.
- Deteccion de fin de turno (end-of-turn detection).
- Identificacion de idioma hablado mediante `tinylid` (78 idiomas, encoder Whisper-tiny de 4 bits).
- Ejecucion en movil, escritorio y navegador (WebAssembly) con inferencia multihilo y SIMD.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio y movil: el modo streaming actualiza la frase abierta mientras el usuario habla y la segunda pasada de contexto completo corrige el resultado final con puntuacion y mayusculas.
- Transcripcion de reuniones y notas de voz: la division automatica en parrafos para textos de mas de 300 caracteres y las marcas de tiempo por palabra facilitan la generacion de actas y la navegacion por el audio.
- Subtitulado y captioning de video: la integracion de Silero VAD y la deteccion de fin de turno permiten segmentar el audio y alinear los subtitulos con precision en grabaciones de varias horas.
- Asistentes de voz en el dispositivo: el bajo consumo de memoria (aproximadamente 100 MiB en RAM) y la ejecucion sin dependencias externas permiten desplegar ASR local en Android, iOS o navegador sin enviar audio a la nube.
- Identificacion automatica de idioma en contenido multimedia: `tinylid` permite enrutar el audio al paquete de idioma adecuado antes de transcribir, util en plataformas con contenido en 75 idiomas.
- Integracion en aplicaciones de mensajeria: el modelo se ha usado como referencia en Telegram-Android para dictado en vivo y captioning de audio y video, lo que demuestra su viabilidad en produccion con las restricciones de un cliente movil.
- Transcripcion en lote de archivos de audio largos: la segunda pasada de contexto completo con `beam=4` ofrece mayor precision que el modo streaming cuando no se requiere latencia baja.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan TinyASR con MLKit, Apple Speech y Apple Dict sobre FLEURS y Common Voice 17 (WER / CER). La model card disponible esta truncada, por lo que solo se muestran los datos de ingles y parte de ruso.

| Tamano | Idioma | tinyasr FLEURS | MLKit FLEURS | Apple Speech FLEURS | Apple Dict FLEURS | tinyasr CV17 | MLKit CV17 | Apple Speech CV17 | Apple Dict CV17 |
|---|---|---|---|---|---|---|---|---|---|
| 31,9 MiB | Ingles | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | 10,8 / 3,0 | no disponible | no disponible | no disponible | no disponible |

El benchmark completo esta disponible en https://dkaraush.github.io/tinyasr/benchmark.html. En FLEURS en ingles, TinyASR obtiene 7,8 % de WER frente a 1,6 puntos menos que Apple Speech (7,4) y 3,8 puntos mejor que MLKit (11,6); en Common Voice 17, Apple Speech sigue siendo mejor (11,7 frente a 13,5). En ruso, TinyASR supera claramente a MLKit y Apple Dict en FLEURS.

En cuanto a velocidad, la model card reporta aproximadamente 39 veces tiempo real en Samsung Galaxy Z Fold7, 120 veces tiempo real en Apple Silicon (M5 Pro, 4 hilos) y 60 veces tiempo real en Chrome (M5 Pro, 4 hilos) en modo segunda pasada de contexto completo con `beam=4`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica aproximadamente 100 MiB en RAM para los modelos de ejecucion INT4 de 30-38 MiB.
- GPU recomendadas: no se especifican GPU dedicadas; el proyecto esta orientado a CPU y aceleracion SIMD en ARM y x86_64.
- Cabe en hardware de consumo: si, incluso en moviles (Samsung Galaxy Z Fold7) y en navegador via WebAssembly.
- Opciones de despliegue: libreria nativa Rust `tinyasr` con API C (`include/tinyasr.h`, `include/tinylid.h`), compilacion con `cargo build --release --features c-api`, y WebAssembly para navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: aproximadamente 39x tiempo real en Galaxy Z Fold7, 120x en Apple Silicon M5 Pro (4 hilos) y 60x en Chrome (M5 Pro, 4 hilos), en segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Contexto / modalidad | Licencia | Rendimiento (FLEURS en ingles, WER) |
|---|---|---|---|---|---|
| TinyASR (introvoyz04) | 31,9 MiB (modelo INT4) | 75 | Streaming + segunda pasada; on-device, WebAssembly | Apache-2.0 | 7,8 |
| MLKit (Google) | no disponible | no disponible | On-device movil | Propietaria | 11,6 |
| Apple Speech | no disponible | no disponible | On-device iOS/macOS | Propietaria | 7,4 |
| Apple Dict | no disponible | no disponible | On-device iOS/macOS | Propietaria | 12,1 |

La comparativa publicada en la model card se limita a soluciones propietarias de Google y Apple; no se han aportado datos frente a Whisper, wav2vec2 o modelos open source de ASR. En los datos disponibles, TinyASR queda cerca de Apple Speech en FLEURS en ingles y por delante de MLKit y Apple Dict, con licencia permisiva Apache-2.0 y despliegue multiplataforma.

## Limitaciones y advertencias

- No se detallan sesgos conocidos ni riesgos de alucinacion especificos del modelo en la informacion disponible.
- La cobertura de idiomas es amplia (75), pero la calidad puede variar de forma significativa entre idiomas; los datos de benchmark completos no estan disponibles en la informacion proporcionada, solo los de ingles y parte de ruso.
- La cuantizacion INT4 puede introducir perdida de precision frente a los checkpoints float32; el proyecto incluye QAT para mitigarla, pero no se publican comparativas de WER entre ambas variantes.
- La libreria de inferencia es Rust con API C y no ofrece integraciones con frameworks habituales de ASR (por ejemplo, pipelines de `transformers` o servidores compatibles con OpenAI), lo que limita su adopcion directa en stacks existentes.
- No se dispone de informacion sobre el consumo energetico ni sobre el comportamiento en entornos sin SIMD.
- Aunque la licencia es Apache-2.0 para los pesos y modelos, las dependencias de terceros (Silero VAD, Whisper-tiny para `tinylid`) tienen sus propias licencias que deben verificarse antes de uso comercial.
- El repositorio tiene el identificador `introvoyz04/TinyASR`, pero la model card hace referencia a `TelegramMessenger/TinyASR` en los comandos de descarga; conviene verificar la ubicacion canonica antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/introvoyz04/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integracion real (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
