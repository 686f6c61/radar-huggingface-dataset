# JulianMess/dictify-speech-engine-models

## Resumen

tinyasr es una librería de reconocimiento automático del habla (ASR) y una colección de modelos Zipformer cuantizados en INT4, con checkpoints en float32 asociados, publicada en este repositorio de Hugging Face bajo el identificador JulianMess/dictify-speech-engine-models. El proyecto original procede del repositorio GitHub dkaraush/tinyasr, mantenido por dkaraush, y está orientado a inferencia en dispositivo (móvil, escritorio y navegador mediante WebAssembly) con un tamaño de descarga muy reducido: aproximadamente 30-38 MiB por modelo comprimido y unos 100 MiB en RAM.

El paquete cubre 75 idiomas y variantes de escritura e incluye 40 modelos (30 checkpoints originales de entrenamiento más 10 checkpoints de runtime dequantizados), además de componentes auxiliares: un identificador de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB), un segmentador de párrafos (`tinypar`, 700 KB) y Silero VAD. La relevancia actual reside en que ofrece ASR multilingüe con streaming y segunda pasada de contexto completo en un footprint que cabe en dispositivos sin GPU dedicada, con licencia Apache 2.0 y soporte de cuantización INT4.

La arquitectura declarada es Zipformer (etiquetada también como Zapformer en la documentación del proyecto), con soporte de inferencia multihilo en Rust, kernels SIMD para ARM, x86_64 y WebAssembly, y un pipeline de entrenamiento y cuantización-aware training incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio con streaming y segunda pasada de contexto completo; no se especifica ventana en tokens) |
| Tipos de cuantizacion | INT4 (runtime, `.tzf.gz`); float32 en checkpoints `.safetensors` |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh); `tinylid` cubre 78 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4), `.safetensors` (float32), ONNX para Silero VAD (`silero_vad.onnx.gz`), `.tpar.gz` para `tinypar`, `.bin.gz` para `tinylid` |

## Arquitectura y entrenamiento

Los modelos principales son Zipformer/Zapformer, una arquitectura de reconocimiento del habla de tipo transformer con mecanismos de atención y estructura de encoder orientada a streaming. El repositorio incluye 40 modelos: 30 checkpoints originales de entrenamiento como `model.safetensors` y 10 checkpoints de runtime dequantizados como `model.dequantized.safetensors`, junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. El conjunto se organiza en 38 paquetes de idioma de runtime (`*.tzf.gz`) y un manifiesto (`checkpoints/manifest.json`).

El proyecto documenta un pipeline de entrenamiento completo en `train/`: preparación de datos de audio, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, quantization-aware training (QAT) y exportación a `.tzf.gz`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Como innovaciones técnicas destacables, la librería incorpora kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), inferencia multihilo en Rust, decodificación en modo streaming con segunda pasada de contexto completo (`beam=4`), VAD integrado (Silero), detección de fin de turno y segmentación automática de párrafos para textos largos (más de 300 caracteres mediante `tinypar`).

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones de la frase abierta y segunda pasada de mayor precisión sobre grabaciones finalizadas.
- Puntuación, capitalización y marcas de tiempo por palabra en la salida.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar`.
- Detección de actividad de voz integrada (Silero VAD) y detección de fin de turno.
- Identificación del idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB), con API C propia (`include/tinylid.h`) y aplicada solo al audio detectado por VAD.
- Inferencia en dispositivo en móvil, escritorio y navegador (WebAssembly), con biblioteca Rust sin dependencias externas y API C.
- Soporte de cuantización INT4 para descarga mínima (~30-38 MiB comprimidos) y ~100 MiB en RAM.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming actualiza la frase abierta en tiempo real y la segunda pasada de contexto completo corrige el texto al finalizar, con ~39× tiempo real en Samsung Galaxy Z Fold7, lo que permite dictado fluido sin GPU.
- Subtitulado y transcripción en navegador: el soporte WebAssembly con SIMD128 y ~60× tiempo real en Chrome (M5 Pro, 4 hilos) permite transcribir audio localmente sin enviar datos a servidores.
- Transcripción multilingüe de reuniones: con 75 idiomas, `tinylid` para detectar el idioma hablado y `tinypar` para dividir textos largos en párrafos, el modelo puede procesar grabaciones de varias horas y generar actas segmentadas.
- Atención al cliente con voz: la detección de fin de turno y el VAD integrado permiten construir asistentes conversacionales que saben cuándo ha terminado de hablar el usuario, con huella de ~100 MiB en RAM para despliegue en dispositivos de borde.
- Integración en aplicaciones de mensajería: el repositorio cita Telegram-Android como referencia real de integración con `tinylid`, subtitulado de vídeo/audio y dictado en vivo, lo que demuestra su viabilidad en clientes de mensajería con millones de usuarios.
- Procesamiento por lotes en servidores sin GPU: los modelos INT4 de ~30-38 MiB permiten transcribir grandes volúmenes de audio en CPU con AVX-512 VNNI o AVX2, reduciendo costes frente a modelos ASR de mayor tamaño.
- Fine-tuning para dominios específicos: los checkpoints float32 en `.safetensors` y los scripts de `train/` permiten adaptar un modelo de idioma concreto (por ejemplo, bengalí o español) a vocabulario técnico o acentos propios con QAT y exportación posterior a `.tzf.gz`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial (FLEURS y Common Voice 17, WER/CER) frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles en la información proporcionada son:

| Tamano | Idioma | FLEURS tinyasr (WER/CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr (WER/CER) | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | (no disponible en el extracto) | (no disponible) | (no disponible) | (no disponible) |

La tabla completa está publicada en https://dkaraush.github.io/tinyasr/benchmark.html. No se han publicado en la información disponible resultados de benchmarks estándar de texto como MMLU, HumanEval o GSM8K, dado que el modelo es exclusivamente ASR. Tampoco se detallan métricas de latencia y throughput más allá de los factores de tiempo real citados (~39× en Galaxy Z Fold7, ~120× en Apple Silicon M5 Pro con 4 hilos, ~60× en Chrome con M5 Pro y 4 hilos, en modo segunda pasada con `beam=4`).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 100 MiB en RAM para los modelos ASR INT4 de ~30-38 MiB comprimidos; no requiere GPU dedicada.
- GPU recomendadas: no aplica; el diseño es para CPU y aceleradores SIMD. En ARM se aprovechan `i8mm`, `dotprod` y NEON; en x86_64, AVX-512 VNNI, AVX-VNNI, AVX2 y AVX.
- Cabe en GPU de consumo: sí, aunque el caso de uso principal es CPU; no se documentan requisitos de VRAM para GPU.
- Opciones de despliegue: biblioteca Rust con API C (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`), WebAssembly para navegador y descarga de paquetes individuales mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× tiempo real en Apple Silicon M5 Pro (4 hilos) y ~60× tiempo real en Chrome sobre M5 Pro (4 hilos), en modo segunda pasada de contexto completo con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| tinyasr (este repositorio) | 31.9 MiB (modelo INT4; 40 checkpoints en total) | 75 | Apache 2.0 | Rust/C, WebAssembly, móvil y escritorio | Streaming + segunda pasada, VAD y LID incluidos |
| MLKit (Google) | no disponible | no disponible | propietaria | SDK móvil | Comparado en la tabla de benchmarks; WER superior en inglés y ruso según los datos citados |
| Apple Speech | no disponible | no disponible | propietaria | SDK Apple | Mejor WER en inglés en FLEURS (7.4/3.2) según la tabla; sin datos para ruso |
| Apple Dict | no disponible | no disponible | propietaria | SDK Apple | Peor rendimiento que tinyasr en los idiomas comparados |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados más allá de lo indicado. Otras alternativas open source de ASR (por ejemplo, Whisper o wav2vec2) no aparecen en la información proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un modelo entrenado con datos multilingües, es previsible un rendimiento desigual entre idiomas con menos recursos, pero no hay cifras publicadas aquí.
- Riesgo de alucinación: no se cuantifica; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no vistos, y no hay evaluación de robustez en la información disponible.
- Limitaciones de contexto o idioma: la cobertura es de 75 idiomas y variantes de escritura, pero la tabla de benchmarks solo muestra inglés y ruso en el extracto disponible; no hay datos de calidad para el resto. La ventana de contexto en tokens no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción todavía muy limitada; además, el identificador del repositorio (JulianMess/dictify-speech-engine-models) no coincide con el nombre del proyecto (tinyasr) ni con los comandos de descarga de la model card (`TelegramMessenger/TinyASR`), lo que puede indicar un espejo o una publicación no oficial. El modelo no genera texto libre ni soporta tool calling; su uso se limita a transcripción de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JulianMess/dictify-speech-engine-models
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Referencia de integración real (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
- Checkpoints float32: `checkpoints/README.md` dentro del repositorio
- Scripts de entrenamiento: `train/README.md` dentro del repositorio
