# Lmoore78/TinyASR

## Resumen

TinyASR es una coleccion de modelos de reconocimiento automatico del habla (ASR) multilingue desarrollada por Lmoore78 y publicada en el repositorio de Hugging Face. El proyecto combina una libreria ligera escrita en Rust con modelos cuantizados en INT4 (y sus checkpoints equivalentes en float32) que cubren 75 idiomas y variantes de escritura, con un tamano de descarga de aproximadamente 30-38 MiB por modelo empaquetado en gzip.

El modelo resuelve el problema de la transcripcion de voz en dispositivos con recursos limitados: movil, escritorio y navegador mediante WebAssembly. Su inferencia es sensiblemente mas rapida que el tiempo real (unos 39x en un Samsung Galaxy Z Fold7, unos 120x en Apple Silicon M5 Pro con 4 hilos y unos 60x en Chrome en modo segunda pasada de contexto completo con beam=4), y mantiene los pesos cuantizados en memoria, con unos 46 MB cargados en RAM.

La arquitectura se basa en Zapformer (una variante de Zipformer) y el proyecto se distribuye junto con utilidades practicas: puntuacion, mayusculas, marcas de tiempo por palabra, segmentacion de parrafos para textos largos (mediante el modelo `tinypar` de 700 KB), deteccion de actividad vocal con Silero VAD, deteccion de fin de turno e identificacion del idioma hablado con `tinylid` (78 idiomas, 4 MiB). La relevancia actual radica en que ofrece una alternativa de codigo abierto con licencia GPL-3.0 para transcripcion en el dispositivo, frente a soluciones propietarias como MLKit o Apple Speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (variante de Zipformer, transformer de atencion completa con decodificacion en streaming y segunda pasada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (pesos cuantizados en runtime, `*.tzf.gz`); checkpoints float32 en safetensors |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (float32 y dequantized) y `.tzf.gz` (runtime cuantizado INT4) |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura basada en Zapformer, una variante de Zipformer orientada a reconocimiento de voz con soporte nativo de streaming. El modelo opera en dos modos: una primera pasada en streaming que actualiza en tiempo real la frase abierta y una segunda pasada de contexto completo que reprocesa la grabacion finalizada con mayor precision (beam=4). La cuantizacion en INT4 se aplica a los pesos que permanecen comprimidos en memoria durante la inferencia, lo que reduce el uso de RAM a unos 46 MB por modelo cargado.

El proyecto incluye scripts de entrenamiento y ajuste fino en el directorio `train/`: preparacion de datos, entrenamiento de tokenizadores SentencePiece, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, entrenamiento con cuantizacion (QAT) y exportacion a `.tzf.gz`. No se han publicado en la informacion disponible datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La libreria de inferencia cuenta con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).

## Capacidades

- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura.
- Transcripcion en streaming con actualizacion en tiempo real de la frase abierta.
- Segunda pasada de contexto completo sobre grabaciones finalizadas para mayor precision (beam=4).
- Puntuacion y capitalizacion automaticas en la salida.
- Marcas de tiempo por palabra.
- Segmentacion automatica en parrafos para textos largos (mayores de 300 caracteres) mediante el modelo `tinypar` de 700 KB.
- Deteccion de actividad vocal integrada mediante Silero VAD.
- Deteccion de fin de turno (end-of-turn detection).
- Identificacion del idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny en 4 bits, unos 4 MiB) con API C propia (`include/tinylid.h`).
- Ejecucion portatil y sin dependencias en movil, escritorio y navegador (WebAssembly).
- Ajuste fino disponible a partir de checkpoints float32 con recetas de QAT.

## Casos de uso

- Dictado en movil: la libreria en Rust con kernels SIMD para ARM y el modelo INT4 de 31,9 MiB permiten dictado en tiempo real en un Samsung Galaxy Z Fold7 a unas 39x de tiempo real, conservando los pesos cuantizados en unos 46 MB de RAM.
- Transcripcion en el navegador: la compilacion a WebAssembly con SIMD128 y la inferencia a unas 60x de tiempo real en Chrome (M5 Pro, 4 hilos) habilitan transcripcion local sin servidor y sin enviar audio a la nube.
- Subtitulado y marcas de tiempo: la salida con timestamps por palabra y segmentacion en parrafos (mas de 300 caracteres via `tinypar`) sirve para generar subtitulos y actas de reuniones a partir de grabaciones largas.
- Identificacion de idioma en sistemas de atencion al cliente: `tinylid` (78 idiomas, 4 MiB) clasifica el idioma hablado antes de enrutar la llamada al modelo ASR y al agente adecuados.
- Deteccion de turnos en asistentes de voz: la integracion de Silero VAD y la deteccion de fin de turno permiten gestionar la barge-in y el corte de la grabacion en pipelines conversacionales.
- Integracion en aplicaciones de mensajeria: el proyecto incluye `Telegram-Android` como referencia de integracion real con identificacion de idioma, subtitulado de video/audio y dictado en vivo.
- Ajuste fino para dominios especificos: los checkpoints float32 en safetensors y las recetas de fine-tuning y QAT permiten adaptar el modelo a vocabulario tecnico o jerga de un sector concreto antes de reexportar a `.tzf.gz`.
- Transcripcion offline en entornos con privacidad estricta: el despliegue sin dependencias y sin llamadas de red (Rust nativo o WASM) encaja en aplicaciones donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan WER/CER en FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict para los modelos de 31,9 MiB. La informacion disponible muestra solo el bloque correspondiente a ingles y ruso en FLEURS; el resto de la tabla aparece truncado.

| Tamano | Idioma | Benchmark | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|---|
| 31,9 MiB | Ingles | FLEURS (WER / CER) | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| 31,9 MiB | Ingles | Common Voice 17 (WER / CER) | 13,5 / 6,6 | 22,3 / 12,9 | 11,7 / 5,8 | 20,4 / 11,7 |
| 31,9 MiB | Ruso | FLEURS (WER / CER) | 5,1 / 1,4 | 11,6 / 3,4 | no disponible | no disponible |

El resto de resultados por idioma esta en la pagina de benchmarks enlazada por el autor. No se han publicado en la informacion disponible las metricas de velocidad por plataforma mas alla de los factores de tiempo real indicados en la model card (39x en Galaxy Z Fold7, 120x en Apple Silicon M5 Pro y 60x en Chrome con beam=4).

## Requisitos de hardware

- RAM en inferencia: aproximadamente 46 MB cargados con los pesos INT4 comprimidos en memoria, segun la model card.
- Tamano de descarga: unos 30-38 MiB gzip por modelo empaquetado `.tzf.gz`.
- GPU recomendadas: no se especifican; el proyecto prioriza CPU con SIMD (ARM NEON/i8mm/dotprod, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX y WebAssembly SIMD128).
- Cabe en GPU de consumo: no es un requisito; el despliegue esta pensado para CPU movil, escritorio y navegador.
- Opciones de despliegue: libreria Rust nativa con C API (`libtinyasr.a`, cabeceras `tinyasr.h` y `tinylid.h`), compilacion a WebAssembly, y modelos descargables individualmente desde Hugging Face con `hf download`.
- Latencia y throughput estimados: unos 39x tiempo real en Samsung Galaxy Z Fold7, unos 120x en Apple Silicon M5 Pro (4 hilos) y unos 60x en Chrome (M5 Pro, 4 hilos) en modo segunda pasada de contexto completo con beam=4.
- Requisitos de compilacion: compilacion con `cargo build --release --features c-api` del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Plataformas | Observaciones |
|---|---|---|---|---|---|
| TinyASR | 31,9 MiB (INT4) | 75 (78 en `tinylid`) | GPL-3.0 | Rust nativo, C API, WebAssembly | Streaming y segunda pasada, VAD y puntuacion incluidos |
| MLKit (Google) | no disponible | no disponible | propietaria | Android | Referencia de la comparativa del autor; peor WER/CER en ingles y ruso segun la tabla publicada |
| Apple Speech | no disponible | no disponible | propietaria | Apple | Mejor WER/CER que TinyASR en ingles segun la tabla, pero sin modelo equivalente para otros sistemas |
| Apple Dict | no disponible | no disponible | propietaria | Apple | Peor WER/CER que TinyASR en ingles segun la tabla publicada |

No se dispone de datos publicados en la informacion proporcionada sobre otros modelos ASR open source comparables (tamano, contexto, rendimiento o disponibilidad).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al cubrir 75 idiomas con modelos de tamano reducido, la calidad puede variar considerablemente entre idiomas y variantes de escritura.
- Riesgo de alucinacion: como en todo sistema ASR, el modelo puede generar transcripciones incorrectas en audio con ruido, acentos marcados o vocabulario fuera de dominio; la segunda pasada de contexto completo reduce, pero no elimina, este riesgo.
- Limitaciones de contexto: no se especifica la ventana de contexto del modelo; en streaming la frase abierta se actualiza en tiempo real y solo la segunda pasada completa la precision sobre la grabacion.
- Restricciones de licencia: GPL-3.0 implica obligaciones de copyleft si se distribuye el modelo o la libreria integrada en un producto; para uso comercial en software propietario habria que evaluar el cumplimiento o buscar una licencia alternativa, que no se ofrece en la informacion disponible.
- En la model card el comando de descarga hace referencia a `TelegramMessenger/TinyASR`, mientras que el repositorio consultado es `Lmoore78/TinyASR`; conviene verificar la ruta correcta antes de integrar en produccion.
- Los checkpoints float32 y la cuantizacion INT4 no tienen metricas de degradacion publicadas en la informacion disponible.
- El proyecto se publica con 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento; evaluar estabilidad y soporte antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lmoore78/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmarks completos: https://dkaraush.github.io/tinyasr/benchmark.html
- Integracion de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
