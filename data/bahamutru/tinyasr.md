# BahamutRU/TinyASR

## Resumen

TinyASR es una coleccion de modelos y libreria de reconocimiento automatico del habla (ASR) multilingue desarrollada por BahamutRU, orientada a inferencia en dispositivo con un consumo de memoria muy reducido. Los modelos se distribuyen cuantizados en INT4 (entre 30 y 38 MiB comprimidos, unos 46 MB en RAM) y cubren 75 idiomas y variantes de escritura, con checkpoints en float32 disponibles para reentrenamiento y ajuste fino.

La propuesta tecnica combina decodificacion en streaming con una segunda pasada de contexto completo para mejorar la precision, salida con puntuacion, mayusculas, marcas de tiempo por palabra y deteccion de voz integrada mediante Silero VAD. Incluye ademas un identificador de idioma hablado (`tinylid`, 78 idiomas, codificador Whisper-tiny en 4 bits, unos 4 MiB) y un segmentador de parrafos (`tinypar`). El modelo se publica bajo licencia GPL-3.0 y con 0 descargas en el momento de la ficha, lo que lo situa como un proyecto emergente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador de tipo conformer para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming + segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (runtime), float32 (checkpoints de entrenamiento y dequantized) |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf.gz` (runtime INT4), `.safetensors` (float32), `.bin.gz` (tinylid), `.tpar.gz` (tinypar), `.onnx.gz` (Silero VAD) |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura de codificador de tipo Zipformer/Zapformer, orientada a reconocimiento de voz en streaming con baja latencia y bajo coste computacional. El paquete de runtime mantiene los pesos en INT4 en memoria, mientras que se ofrece un checkpoint en float32 para todas las variantes (30 checkpoints originales de entrenamiento y 10 checkpoints dequantized de runtime), junto con `config.json`, `tokens.json` y tokenizadores SentencePiece.

La libreria Rust subyacente incorpora kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), sin dependencias externas. El flujo de inferencia distingue dos modos: streaming en tiempo real sobre la frase abierta y una segunda pasada de contexto completo sobre la grabacion cerrada, que eleva la precision. En cuanto a datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), la model card no proporciona cifras especificas.

## Capacidades

- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura.
- Decodificacion en streaming con actualizaciones en tiempo real de la frase en curso.
- Segunda pasada de contexto completo para aumentar la precision sobre audio ya cerrado.
- Puntuacion, mayusculas, marcas de tiempo por palabra y division automatica en parrafos para textos de mas de 300 caracteres (mediante `tinypar`).
- Deteccion de voz integrada (Silero VAD) y deteccion de fin de turno (`end-of-turn`).
- Identificacion de idioma hablado en 78 idiomas (`tinylid`), con API C propia (`include/tinylid.h`).
- Ejecucion en movil, escritorio y navegador (WebAssembly).
- No se menciona soporte de tool calling, agentes ni vision; el ambito es exclusivamente ASR y procesado de voz.

## Casos de uso

- **Dictado en movil**: Transcripcion en streaming en el dispositivo con puntuacion y mayusculas, sin enviar audio a la nube. Adecuado por su tamano (30-38 MiB) y su velocidad (~39x tiempo real en un Samsung Galaxy Z Fold7).
- **Subtitulado de video en directo**: La segunda pasada de contexto completo y las marcas de tiempo por palabra permiten generar subtitulos alineados temporalmente sobre grabaciones ya cerradas.
- **Transcripcion de reuniones largas**: La division automatica en parrafos (>300 caracteres) y la deteccion de fin de turno facilitan la segmentacion de intervenciones en grabaciones extensas.
- **Aplicaciones en navegador**: Compilado a WebAssembly con SIMD128, permite ASR local en una pagina web sin servidor (~60x tiempo real en Chrome sobre M5 Pro con 4 hilos).
- **Asistentes de voz con deteccion de idioma**: `tinylid` identifica el idioma hablado en 78 idiomas y solo procesa audio detectado por Silero VAD, lo que conviene para enrutar peticiones multilingues.
- **Ajuste fino para dominios especificos**: Los checkpoints float32 y los scripts de `train/` permiten adaptar un modelo por idioma a vocabulario tecnico o acentos concretos mediante fine-tuning y QAT antes de reexportar a `.tzf.gz`.

## Benchmarks y rendimiento

| Tamano | Idioma | FLEURS tinyasr (WER/CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | — | no disponible en el extracto | no disponible | no disponible | no disponible |

Los datos disponibles en la informacion proporcionada se limitan a las filas anteriores; la tabla completa con el resto de idiomas esta en el enlace del benchmark oficial. En ingles, TinyASR queda por detras de Apple Speech en FLEURS (7.8 frente a 7.4 WER) y en Common Voice 17 (13.5 frente a 11.7), pero supera con holgura a MLKit (11.6 y 22.3 WER respectivamente). En ruso, con 5.1 WER en FLEURS, supera a MLKit (11.6).

## Requisitos de hardware

- **VRAM/RAM estimada**: ~46 MB en RAM con los pesos INT4 mantenidos cuantizados; el paquete de descarga es de 30-38 MiB comprimido. `tinylid` ocupa unos 4 MiB y `tinypar` unos 700 KB.
- **GPU**: no requiere GPU dedicada; esta disenado para CPU con SIMD. Funciona en moviles (Samsung Galaxy Z Fold7), Apple Silicon (M5 Pro) y x86_64 con AVX2/AVX-VNNI/AVX-512 VNNI.
- **Consumer GPU**: cabe ampliamente en cualquier GPU, aunque su objetivo es la ejecucion en CPU y en navegador.
- **Despliegue**: libreria Rust con C API (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`), compilable con `cargo build --release --features c-api`; tambien WebAssembly. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto autoregresivo.
- **Rendimiento**: ~39x tiempo real en Samsung Galaxy Z Fold7, ~120x tiempo real en Apple Silicon M5 Pro con 4 hilos y ~60x tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyASR (INT4) | 30-38 MiB | 75 | GPL-3.0 | Hugging Face + GitHub | Streaming + segunda pasada, VAD y LID incluidos |
| MLKit (Google) | no disponible | no disponible | no disponible | SDK movil | Medido en los mismos benchmarks; WER superior a TinyASR en los casos publicados |
| Apple Speech | no disponible | no disponible | no disponible | SDK Apple | Mejor WER que TinyASR en ingles (FLEURS y CV17) |
| Apple Dict | no disponible | no disponible | no disponible | SDK Apple | WER claramente peor que TinyASR en ingles |

Dado que no se dispone de tamanos, licencias ni parametros de los sistemas de Apple y Google, la comparativa se limita a las metricas de WER/CER publicadas por el autor. No se identifica otra libreria ASR multiclase de 75 idiomas y tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia GPL-3.0**: impone obligaciones de copyleft en obras derivadas; para integraciones en productos propietarios es necesario evaluar legalmente su compatibilidad, porque una obra derivada puede quedar sujeta a la misma licencia.
- **Metricas incompletas**: la informacion solo barniza parte de la tabla; el resto de idiomas (espanol incluido) no esta desglosado en el extracto, por lo que hay que consultar el benchmark completo antes de adoptarlo.
- **Riesgo de alucinacion y errores**: aunque no se documentan tasas de insercion de texto inventado, en ASR con decodificacion por haz (`beam=4`) existe ese riesgo, en especial con ruido o audio de baja calidad.
- **Idiomas de bajo recurso**: el paquete de 30-38 MiB y la cuantizacion INT4 pueden penalizar idiomas con menos datos de entrenamiento; no se dispone de resultados detallados por idioma.
- **Proyecto emergente**: 0 descargas y 0 me gusta en el momento de la ficha; no hay historial publico de mantenimiento ni de soporte.
- **Integracion**: no ofrece API Python estandar de Hugging Face (`transformers`), sino la libreria `tinyasr` en Rust/C/WASM, lo que limita su adopcion en pipelines Python sin wrappers propios.
- **Checkpoints dequantized**: los 10 modelos de runtime dequantized no son identicos a los 30 checkpoints originales de entrenamiento; deben usarse los originales para retomar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BahamutRU/TinyASR
- GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integracion (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
