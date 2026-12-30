# gessobaran7000/TinyASR

## Resumen
TinyASR (repo `gessobaran7000/TinyASR`) es una biblioteca de reconocimiento automático del habla (ASR) ligera y una colección de modelos Zipformer/Zapformer cuantizados a INT4, con puntos de control en float32 asociados. Se presenta como una alternativa multilingüe para 75 idiomas y variantes de escritura con una huella de descarga muy reducida: aproximadamente 30–38 MiB comprimidos por paquete de idioma y unos 100 MiB en RAM.

El proyecto está orientado a inferencia en dispositivo (móvil, escritorio y navegador vía WebAssembly), con soporte de streaming en tiempo real y una segunda pasada de mayor precisión sobre el contexto completo. Incluye componentes auxiliares: detección de voz (Silero VAD), puntuación y mayúsculas, marcas de tiempo por palabra, segmentación de párrafos (`tinypar`) y detección de idioma hablado (`tinylid`, 78 idiomas, ~4 MiB).

La relevancia actual reside en su propuesta de despliegue local con cero dependencias externas, kernels SIMD para ARM, x86_64 y WASM, y una licencia Apache-2.0 permisiva. La model card declara "competitive" frente a soluciones propietarias como MLKit y Apple Speech/Dictation en FLEURS y Common Voice 17, aunque la información disponible está parcialmente truncada y no permite verificar el conjunto completo de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder ASR cuantizado a INT4) |
| Parametros totales | no disponible (la model card no declara el número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el streaming y la segunda pasada se describen por comportamiento, no por ventana medida) |
| Tipos de cuantizacion | INT4 (runtime `.tzf.gz`); checkpoints float32 en `.safetensors` |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) y `.tzf.gz` (modelos INT4 de runtime) |

## Arquitectura y entrenamiento
TinyASR emplea una arquitectura de tipo Zipformer/Zapformer, es decir, un encoder de reconocimiento del habla de la familia conformer/zipformer con mecanismos de atención y convolutional downsampling orientados a ASR. El repositorio incluye 30 checkpoints originales de entrenamiento/formación y 10 checkpoints de runtime des-cuantizados, todos en `.safetensors` float32 con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. El flujo de entrenamiento incluye: preparación de cortes de audio, entrenamiento del tokenizador, entrenamiento desde cero, fine-tuning, promediado de checkpoints, quantization-aware training (QAT) y exportación a `.tzf.gz`.

La cuantización INT4 se plantea como parte del pipeline (QAT y exportación), con el objetivo de mantener una huella de ~30–38 MiB comprimidos y ~100 MiB de RAM en runtime. La inferencia se realiza en una biblioteca Rust multi-hilo con kernels SIMD específicos para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), y expone API en C. La model card no reporta número exacto de tokens de entrenamiento ni composición del dataset, y no menciona RLHF/DPO; el modelo es un ASR supervisado, no un LLM.

## Capacidades
- Transcripción de voz multilingüe en 75 idiomas y variantes de escritura (incluidos zh, yue, ja, ko, árabe, hindi y varias lenguas eslavas, túrquicas y africanas).
- Streaming con actualizaciones en tiempo real de la frase abierta.
- Segunda pasada de alta precisión sobre la grabación completa en modo contexto completo.
- Puntuación y capitalización automática.
- Marcas de tiempo por palabra (word timestamps).
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (~700 KB).
- Detección de actividad de voz integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado (`tinylid`, 78 idiomas, encoder Whisper-tiny en 4 bits, ~4 MiB) con su propia API C (`include/tinylid.h`), aplicada solo sobre el segmento detectado por VAD.
- Cero dependencias externas y portabilidad a ARM, x86_64 y WebAssembly.
- No se declaran capacidades de visión, audio-clasificación general ni tool calling; el modelo es específicamente ASR.

## Casos de uso
- Dictado y transcripción en dispositivo en apps móviles: integrar la biblioteca Rust/C en Android o iOS (como en la referencia Telegram-Android) para transcripción local con streaming y segunda pasada, aprovechando ~100 MiB de RAM y ~39× tiempo real en Galaxy Z Fold7.
- Notas de voz y mensajería: transcribir mensajes de audio en el cliente, con puntuación, mayúsculas y marcas de tiempo, sin enviar audio a servidores.
- Subtitulado y nácar de video: usar las marcas de tiempo por palabra y la segunda pasada para generar subtítulos sincronizados en varios idiomas.
- Transcripción en navegador: demo WebAssembly en https://dkaraush.github.io/tinyasr/web/ para dictado y grabación local sin backend, con ~60× tiempo real en Chrome (M5 Pro, 4 hilos).
- Detección y enrutado de idioma: combinar `tinylid` con los paquetes ASR para elegir automáticamente el modelo de idioma correcto en sistemas multilingües.
- Segmentación de actas y documentos largos: usar `tinypar` para dividir transcripciones >300 caracteres en párrafos legibles y alimentar resúmenes o búsquedas posteriores.
- Asistentes de voz con detección de turno: aprovechar Silero VAD y end-of-turn para activar el reconocimiento solo cuando hay habla y cerrar turnos de forma fiable.
- Reconocimiento en sistemas embebidos y navegadores sin GPU: ejecutar en ARM con NEON/i8mm o en WASM SIMD128 en equipos sin acelerador dedicado.

## Benchmarks y rendimiento
La model card incluye una tabla parcial de benchmarks en FLEURS y Common Voice 17 (WER/CER) frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada están truncados; se reproduce lo visible:

| Tamano | Idioma | FLEURS (WER/CER) tinyasr | MLKit | Apple Speech | Apple Dict | CV17 (WER/CER) tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | 5.1 / 1.4 | 11.6 / 3.4 | no disponible | 10.8 / 3.0 | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados completos para el resto de idiomas; la tabla oficial completa está en https://dkaraush.github.io/tinyasr/benchmark.html.

Rendimiento declarado:
- ~39× tiempo real en Samsung Galaxy Z Fold7.
- ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos), modo segunda pasada de contexto completo (`beam=4`).
- ~60× tiempo real en Chrome (M5 Pro, 4 hilos) vía WebAssembly.
- Huella: ~30–38 MiB gzipped por modelo, ~100 MiB de RAM.

## Requisitos de hardware
- VRAM/RAM: no requiere GPU; ~100 MiB de RAM en runtime con modelos INT4 de ~30–38 MiB comprimidos.
- GPU recomendadas: no disponibles para este modelo; está diseñado para CPU/SoC.
- Consumer GPU: no aplica como requisito; puede ejecutarse en CPU de móviles, portátiles y navegadores. Referencias declaradas: Samsung Galaxy Z Fold7 (ARM) y Apple M5 Pro.
- Opciones de despliegue: biblioteca nativa Rust con API C (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`), WebAssembly (demo web), y paquetes `.tzf.gz` de runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~39× tiempo real en Z Fold7, ~120× en M5 Pro (4 hilos) en segunda pasada, ~60× en Chrome (M5 Pro, 4 hilos).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| TinyASR | Zipformer/Zapformer INT4 | 75 | ~30–38 MiB gzip; ~100 MiB RAM | Apache-2.0 | Hugging Face + GitHub | En dispositivo, streaming, VAD, LID integrados |
| MLKit (Google) | ASR propietario | no disponible | no disponible | propietaria | SDK Android | Comparado en FLEURS/CV17; WER mayor en los datos parciales |
| Apple Speech | ASR propietario | no disponible | no disponible | propietaria | SDK Apple | Mejor WER en inglés FLEURS según la tabla parcial |
| Apple Dictation | ASR propietario | no disponible | no disponible | propietaria | SDK Apple | Peor WER que Apple Speech en los datos parciales |
| Whisper (OpenAI) | Transformer ASR | multilingüe | mayor (no disponible aquí) | MIT (versión open source) | Hugging Face | No incluido en la tabla de la model card |

La comparativa está limitada a los datos visibles; no se dispone de resultados completos de Whisper u otros modelos abiertos en la información proporcionada.

## Limitaciones y advertencias
- La model card está parcialmente truncada en la información disponible; faltan el número de parámetros, la longitud de contexto, la composición del dataset y los resultados completos de benchmarks.
- El repositorio en Hugging Face pertenece a `gessobaran7000/TinyASR`, pero los comandos de la model card apuntan a `TelegramMessenger/TinyASR` y al repositorio GitHub `dkaraush/tinyasr`; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- El repo ocupa 11.4 GB por incluir checkpoints float32 además de los paquetes INT4; no confundir el tamaño del repo con el tamaño de inferencia.
- La cuantización INT4 puede degradar el WER/CER en idiomas de bajos recursos; los benchmarks visibles solo cubren inglés y ruso.
- No hay datos publicados de sesgos por idioma, acento o dominio; el rendimiento en audio ruidoso, música o habla superpuesta no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse las licencias de los componentes auxiliares incluidos (Silero VAD, tokenizadores SentencePiece, `tinylid` derivado de Whisper-tiny).
- La detección de idioma `tinylid` es independiente y puede fallar en utterances muy cortas o con cambio de idioma.
- No es un modelo de lenguaje: no genera respuestas ni razona; solo transcribe audio.

## Enlaces
- Hugging Face: https://huggingface.co/gessobaran7000/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración (Telegram Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: https://huggingface.co/gessobaran7000/TinyASR/tree/main/checkpoints/float32
- Scripts de entrenamiento: https://huggingface.co/gessobaran7000/TinyASR/tree/main/train
