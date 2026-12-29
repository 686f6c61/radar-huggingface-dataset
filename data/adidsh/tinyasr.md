# adidsh/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingüe y una librería de inferencia ligera desarrollada por adidsh, con implementación de referencia en Rust, C API y WebAssembly publicada bajo el repositorio dkaraush/tinyasr. Los modelos se basan en la arquitectura Zipformer/Zapformer, cuantizados a INT4 para inferencia en dispositivo, y cubren 75 idiomas y variantes de escritura con un peso comprimido de aproximadamente 30-38 MiB por paquete y un consumo de unos 100 MiB de RAM.

El problema que resuelve es el despliegue de ASR de calidad competitiva en dispositivos con recursos limitados (móviles, escritorio y navegador) sin dependencias externas, ofreciendo streaming con actualizaciones en tiempo real, una segunda pasada de mayor precisión sobre el audio completo, puntuación, mayúsculas, timestamps por palabra, segmentación de párrafos, detección de actividad vocal (Silero VAD) y detección de fin de turno. Incluye además `tinylid`, un modelo de identificación de idioma hablado para 78 idiomas basado en un encoder de Whisper-tiny cuantizado a 4 bits (~4 MiB).

Es relevante ahora por su rendimiento en tiempo real (~39x sobre un Samsung Galaxy Z Fold7, ~120x en Apple Silicon M5 Pro con 4 hilos, ~60x en Chrome con WebAssembly SIMD) y por ofrecer checkpoints en float32 en formato `.safetensors` junto a scripts de entrenamiento, fine-tuning y QAT, lo que permite reproducir y adaptar los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador de tipo conformer jerárquico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento por ventanas con streaming y segunda pasada de contexto completo) |
| Tipos de cuantizacion | INT4 (modelos de runtime `.tzf.gz`), float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 variantes de idioma y escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (runtime INT4 cuantizado), `.safetensors` (float32), ONNX para Silero VAD |
| Tamano del repo | 11.4 GB |
| Tamano por paquete de runtime | ~30-38 MiB gzipped, ~100 MiB en RAM |
| Libreria | tinyasr (Rust, C API, WebAssembly) |

## Arquitectura y entrenamiento

TinyASR emplea la familia Zipformer/Zapformer, un codificador de tipo conformer con jerarquía de resolución descendente y atención lineal, característico de modelos ASR de producción. Los modelos se entrenan en float32 y posteriormente se cuantizan a INT4 mediante entrenamiento con cuantización consciente (QAT) documentado en `train/README.md`, con exportación a los paquetes de runtime `.tzf.gz`. La model card indica que hay 40 modelos en total: 30 checkpoints originales de entrenamiento/maestro y 10 checkpoints de runtime desquantizados, todos en `.safetensors` con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

El entrenamiento se organiza por paquetes de idiomas (por ejemplo, `en-ru-uk`, `bn`) con preparación de datos, entrenamiento de tokenizadores, fine-tuning, promediado de checkpoints y QAT, según los scripts incluidos en `train/`. No se documenta en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. Tampoco se detalla si la atención es estrictamente lineal o híbrida más allá de la etiqueta "zipformer/zapformer" y de la referencia a streaming con segunda pasada de contexto completo.

## Capacidades

- Reconocimiento de voz multilingüe para 75 variantes de idioma y escritura, con paquetes de runtime separados por combinaciones de idiomas.
- Streaming en tiempo real con actualizaciones en vivo de la frase abierta y segunda pasada de mayor precisión sobre grabaciones completas.
- Puntuación, capitalización y timestamps por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad vocal integrada con Silero VAD y detección de fin de turno.
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny cuantizado a 4 bits, ~4 MiB).
- Ejecución portable sin dependencias en Rust, C API y WebAssembly, con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WASM (SIMD128).
- Soporte de entrada de audio por fragmentos y modo de contexto completo con `beam=4`.

## Casos de uso

- Dictado en móvil y escritorio: el modelo ofrece streaming con puntuación y mayúsculas, y el paquete INT4 de ~30-38 MiB cabe en aplicaciones Android/iOS sin servicio en la nube, lo que reduce latencia y preserva la privacidad.
- Subtitulado y transcripción de reuniones: la segunda pasada de contexto completo con `beam=4` mejora la precisión sobre la transcripción en vivo, y los timestamps por palabra permiten generar subtítulos sincronizados.
- Asistentes de voz con detección de fin de turno: la integración de Silero VAD y la detección de fin de turno permiten construir pipelines de escucha continua que activan la respuesta del asistente solo cuando el usuario termina de hablar.
- Aplicaciones web sin instalar: la compilación a WebAssembly con SIMD128 permite transcripción en el navegador (Chrome, Apple Silicon) a ~60x tiempo real sin backend.
- Transcripción multilingüe en atención al cliente: con 75 idiomas y `tinylid` para identificar el idioma hablado, se puede enrutar automáticamente la llamada al agente o cola adecuada.
- Procesado de audio en dispositivos embebidos: los modelos INT4 y la API en C encajan en dispositivos con ~100 MiB de RAM libre, útiles para grabadoras, wearables o sistemas de salud.
- Investigación y fine-tuning: los checkpoints float32 en `.safetensors` y los scripts de `train/` permiten adaptar el modelo a dominios concretos (terminología médica, jurídica o jerga) mediante fine-tuning y QAT.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan tinyasr con MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17 (WER / CER). Se incluye la porción visible:

| Tamano | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | truncado en la informacion disponible | truncado | truncado | truncado |

El resto de la tabla (otros idiomas y columnas de Common Voice 17 para ruso) no está disponible en la información proporcionada; el benchmark completo se publica en https://dkaraush.github.io/tinyasr/benchmark.html. No se han documentado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K porque el modelo es de ASR, no de generación de texto.

## Requisitos de hardware

- VRAM/RAM estimada: ~100 MiB de RAM para el paquete INT4 en ejecución; los checkpoints float32 requerirán más memoria, aunque su tamaño exacto no está disponible.
- GPU recomendadas: no es necesario GPU; la inferencia está optimizada para CPU con SIMD. El repositorio menciona ejecución en Samsung Galaxy Z Fold7 (~39x tiempo real) y en Apple Silicon M5 Pro (~120x tiempo real con 4 hilos).
- Compatibilidad con GPU de consumo: no aplica como requisito; el modelo está diseñado para CPU con SIMD ARM y x86_64.
- Opciones de despliegue: librería Rust con C API (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`), WebAssembly (demo en https://dkaraush.github.io/tinyasr/web/) y referencia de integración en Telegram-Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de ASR).
- Latencia y throughput: ~120x tiempo real en Apple Silicon M5 Pro (4 hilos), ~60x en Chrome con WASM SIMD128, ~39x en Samsung Galaxy Z Fold7, en modo de segunda pasada de contexto completo con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| TinyASR | ASR Zipformer INT4 | ~30-38 MiB por paquete | 75 | Apache 2.0 | Hugging Face + GitHub | Despliegue en dispositivo, WASM, C API |
| MLKit (Google) | ASR en dispositivo | no disponible | no disponible | Propietaria | SDK Android | WER superior a TinyASR en los datos comparados (inglés: 11.6 vs 7.8 en FLEURS) |
| Apple Speech | ASR en dispositivo | no disponible | no disponible | Propietaria | SDK Apple | WER ligeramente mejor en inglés FLEURS (7.4 vs 7.8) |
| Apple Dict | ASR en dispositivo | no disponible | no disponible | Propietaria | SDK Apple | WER peor que TinyASR en inglés (12.1 vs 7.8 en FLEURS) |

No se dispone de datos para comparar con Whisper o otros modelos open source en la información proporcionada.

## Limitaciones y advertencias

- El WER en inglés de TinyASR (7.8 en FLEURS) es ligeramente superior al de Apple Speech (7.4), aunque mejor que MLKit y Apple Dict; en Common Voice 17 English, TinyASR (13.5) está por detrás de Apple Speech (11.7).
- La información sobre sesgos, composición del dataset de entrenamiento y cobertura por idioma no está disponible; conviene validar el WER por idioma antes de usar en producción.
- Los paquetes están separados por grupos de idiomas, lo que implica descargar el paquete correspondiente y no un único modelo universal.
- El modo de segunda pasada de contexto completo requiere una grabación completa, por lo que no es adecuado para transcripción estrictamente en vivo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento ni sobre los modelos base de Silero VAD o Whisper-tiny usados para `tinylid`; conviene revisar sus licencias respectivas.
- El repositorio ocupa 11.4 GB por incluir checkpoints float32 de 40 modelos; para despliegue en producción conviene descargar solo los paquetes `.tzf.gz` necesarios.
- No se documenta el número de parámetros ni la longitud de contexto en unidades de audio, lo que limita el dimensionamiento previo en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/adidsh/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
- Descarga de modelos (comando incluido en la model card): `hf download TelegramMessenger/TinyASR models/en-ru-uk.tzf.gz --local-dir .`
