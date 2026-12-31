# Mikehade01/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingüe desarrollada por Mikehade01 (con repositorio asociado en GitHub bajo el usuario dkaraush y referencias a TelegramMessenger en los ejemplos de descarga). Se trata de modelos basados en arquitectura Zipformer/Zapformer, cuantizados a INT4, con checkpoints en float32 también disponibles. El objetivo es ofrecer ASR competitivo en 75 idiomas con un tamaño de descarga muy reducido (~30-38 MiB por modelo comprimido) y un consumo de memoria en torno a 100 MiB en RAM, pensado para inferencia en dispositivo (móvil, escritorio y navegador vía WebAssembly).

La propuesta de valor es doble: por un lado, la eficiencia extrema (inferencia a ~39x tiempo real en un Samsung Galaxy Z Fold7, ~120x en Apple Silicon M5 Pro con 4 hilos y ~60x en Chrome con WebAssembly); por otro lado, un conjunto de utilidades listas para producción como streaming con segunda pasada de mayor precisión, puntuación y capitalización, timestamps por palabra, segmentación automática de párrafos, detección de actividad de voz (Silero VAD), detección de fin de turno e identificación de idioma hablado (`tinylid`, 78 idiomas). El repositorio ocupa 11.4 GB e incluye modelos cuantizados, checkpoints float32 en safetensors, scripts de entrenamiento y fine-tuning.

La relevancia actual radica en que cubre un nicho poco atendido: ASR multilingüe de alta eficiencia, sin dependencias, con licencia Apache 2.0 y soporte para despliegue en navegador, lo que facilita su integración en aplicaciones de dictado, subtitulado y asistentes de voz en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (transformer eficiente para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio; ventana de contexto de audio no especificada) |
| Tipos de cuantizacion | INT4 (runtime), float32 (checkpoints) |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4), `.safetensors` (checkpoints float32), `model.dequantized.safetensors` (checkpoints dequantizados) |

## Arquitectura y entrenamiento

TinyASR emplea una arquitectura Zipformer/Zapformer, una familia de transformers eficientes diseñados específicamente para reconocimiento del habla, con atención lineal y mecanismos de downsampling temporal que reducen el coste computacional frente a transformers estándar. Los modelos se distribuyen en dos formatos: runtime cuantizado a INT4 en archivos `.tzf.gz` (38 paquetes de idiomas ASR) y checkpoints float32 en `.safetensors` (40 modelos: 30 checkpoints originales de entrenamiento/maestro como `model.safetensors` y 10 checkpoints dequantizados como `model.dequantized.safetensors`), junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados.

El repositorio incluye scripts y recetas de entrenamiento en `train/` que cubren preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, quantización-aware training (QAT) y exportación a `.tzf.gz`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF/DPO (en ASR estos métodos no son habituales; lo relevante sería el uso de QAT, que sí se menciona). Como innovaciones técnicas destacables: cuantización INT4 con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128); streaming con segunda pasada de contexto completo; y componentes auxiliares empaquetados (`tinylid` para identificación de idioma hablado, `tinypar` para segmentación de párrafos, Silero VAD).

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 75 idiomas y variantes de escritura, con 38 paquetes de idiomas ASR.
- Streaming en tiempo real con actualizaciones en vivo de la frase en curso, más una segunda pasada de mayor precisión sobre grabaciones completas.
- Puntuación y capitalización automáticas en la salida.
- Timestamps por palabra.
- Segmentación automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz (VAD) integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny cuantizado a 4 bits, ~4 MiB, con API C propia en `include/tinylid.h`), que solo procesa el audio detectado por Silero VAD.
- Inferencia en dispositivo con biblioteca Rust multi-hilo y kernels SIMD, sin dependencias externas.
- Soporte para móvil, escritorio y navegador (WebAssembly).
- No se mencionan capacidades de visión, audio generativo, tool calling ni agentes multi-paso (es un modelo ASR, no un LLM).

## Casos de uso

- Dictado en vivo en aplicaciones móviles: el modo streaming con actualizaciones en tiempo real de la frase en curso permite mostrar transcripciones parciales mientras el usuario habla, y la segunda pasada de contexto completo corrige la salida al finalizar; con ~39x tiempo real en un Galaxy Z Fold7 y ~100 MiB de RAM, es viable en dispositivos de gama alta sin servidor.
- Subtitulado y transcripción de vídeo/audio en el navegador: la demo web y el soporte WebAssembly (~60x tiempo real en Chrome con M5 Pro, 4 hilos) permiten transcribir archivos de audio localmente sin enviar datos a la nube, útil para privacidad y para aplicaciones web sin backend.
- Asistentes de voz y detección de fin de turno: la combinación de Silero VAD, `tinylid` (identificación de idioma hablado) y detección de fin de turno permite construir pipelines de voz que detectan cuándo el usuario empieza y termina de hablar, y en qué idioma, antes de pasar el texto a un LLM o a un sistema de comandos.
- Atención al cliente automatizada multilingüe: con 75 idiomas y 38 paquetes ASR, se puede desplegar un front-end de transcripción para call centers o chats de voz que cubra múltiples mercados con un único stack ligero, reduciendo costes de infraestructura frente a APIs en la nube.
- Transcripción de reuniones y notas de voz largas: la segmentación automática de párrafos (`tinypar`, >300 caracteres) y los timestamps por palabra facilitan generar actas o resúmenes estructurados a partir de grabaciones largas, con la segunda pasada de contexto completo para mayor precisión.
- Integración en aplicaciones de mensajería (referencia a Telegram-Android): el repositorio cita Telegram-Android como ejemplo de integración real con identificación de idioma hablado, subtitulado de vídeo/audio y dictado en vivo, lo que demuestra su viabilidad en apps de mensajería con requisitos de tamaño y latencia estrictos.
- Fine-tuning para dominios específicos: los checkpoints float32 en safetensors y las recetas de `train/` (QAT, promediado de checkpoints, exportación a `.tzf.gz`) permiten adaptar un modelo de un idioma concreto (por ejemplo, `bn`) a vocabulario técnico o acentos específicos y volver a cuantizar para despliegue.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial (cortada en la información disponible) con resultados en FLEURS y Common Voice 17 (WER / CER) frente a MLKit, Apple Speech y Apple Dict. Los datos disponibles son:

| Tamano | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | (no disponible en el extracto) | (no disponible) | (no disponible) | (no disponible) |

El resto de la tabla (otros idiomas y tamaños) no está disponible en la información proporcionada. La model card enlaza a un benchmark completo en https://dkaraush.github.io/tinyasr/benchmark.html.

Rendimiento de inferencia declarado por el autor:
- ~39x tiempo real en Samsung Galaxy Z Fold7.
- ~120x tiempo real en Apple Silicon (M5 Pro, 4 hilos).
- ~60x tiempo real en Chrome (M5 Pro, 4 hilos, WebAssembly), en modo segunda pasada de contexto completo con `beam=4`.

## Requisitos de hardware

- VRAM/RAM estimada: ~100 MiB en RAM para los modelos runtime INT4 (~30-38 MiB comprimidos en gzip por modelo).
- GPU recomendadas: no se especifican GPU dedicadas; el diseño está orientado a CPU con kernels SIMD (ARM NEON/i8mm/dotprod, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX) y WebAssembly SIMD128.
- Cabe en GPU consumer: no aplica directamente; el modelo está pensado para ejecutarse en CPU de móvil, escritorio y navegador. No hay datos de despliegue en GPU.
- Opciones de despliegue: biblioteca nativa Rust con API C (`libtinyasr.a`, headers `include/tinyasr.h` y `include/tinylid.h`), WebAssembly para navegador, y descarga de paquetes individuales vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR de este tipo).
- Latencia y throughput: ~39x tiempo real en Galaxy Z Fold7, ~120x en M5 Pro (4 hilos), ~60x en Chrome WebAssembly (M5 Pro, 4 hilos) con `beam=4` en segunda pasada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyASR | ~30-38 MiB (INT4 runtime) | 75 | Apache 2.0 | Hugging Face + GitHub + WebAssembly | Zipformer/Zapformer, streaming, VAD, LID incluidos |
| MLKit (Google) | no disponible | no disponible | propietaria | SDK móvil | Comparado en benchmarks: peor WER/CER que TinyASR en inglés y ruso según la tabla parcial |
| Apple Speech | no disponible | no disponible | propietaria | SDK Apple | En inglés FLEURS 7.4/3.2 frente a 7.8/3.4 de TinyASR; en CV17 11.7/5.8 frente a 13.5/6.6 |
| Apple Dict | no disponible | no disponible | propietaria | SDK Apple | Peor que TinyASR en inglés y ruso según la tabla parcial |

No se dispone de comparativas con otros modelos open source (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo multilingüe entrenado con datos no especificados, es esperable variación de precisión entre idiomas y acentos.
- Riesgo de alucinación: no se cuantifica; en ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso o con habla solapada.
- Limitaciones de contexto o idioma: aunque cubre 75 idiomas, la precisión varía (en inglés FLEURS 7.8 WER frente a 5.1 en ruso); no se especifica cobertura por variante dialectal ni rendimiento en audio con ruido extremo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los componentes empaquetados (Silero VAD, `tinylid` basado en Whisper-tiny de OpenAI, `tinypar`) por si imponen condiciones adicionales; no se detallan en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere un proyecto reciente o poco adoptado; la librería `tinyasr` no es estándar en el ecosistema (requiere compilar desde Rust o usar WebAssembly); los benchmarks publicados son parciales en la información disponible y conviene consultar la página completa antes de decidir.
- El repo ocupa 11.4 GB, aunque los modelos runtime individuales son pequeños; la descarga completa incluye checkpoints float32 y scripts de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Mikehade01/TinyASR
- GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia (Telegram-Android): https://github.com/TelegramMessenger/Telegram-Android
