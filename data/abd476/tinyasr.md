# abd476/TinyASR

## Resumen

TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües basados en arquitectura Zipformer/Zapformer, publicados por el usuario abd476 en Hugging Face (el repositorio asociado pertenece a dkaraush y las instrucciones de descarga de la model card apuntan a TelegramMessenger/TinyASR). El objetivo es ofrecer ASR competitivo en 75 idiomas con un peso muy reducido: entre 30 y 38 MiB por modelo cuantizado en INT4, con unos 100 MiB de RAM en ejecución, apto para dispositivos móviles, escritorio y navegador mediante WebAssembly.

La propuesta se apoya en tres piezas: modelos ASR cuantizados en INT4 (`.tzf.gz`), checkpoints en float32 en formato `.safetensors` para ajuste fino, e identificación de idioma hablado (`tinylid`, 78 idiomas, encoder de Whisper-tiny en 4 bits, unos 4 MiB). Además incluye puntuación, mayúsculas, timestamps por palabra, segmentación de párrafos (`tinypar`), VAD con Silero y detección de fin de turno. Su relevancia radica en que iguala o supera a soluciones propietarias de dispositivos como MLKit y Apple Speech/Dictation en varios idiomas según la tabla de la model card, con una huella de memoria muy inferior a la de modelos ASR grandes tipo Whisper.

El repositorio ocupa 11,4 GB en Hugging Face y contiene 38 paquetes de idioma ASR, 40 checkpoints (30 maestros y 10 desquantizados) y los recursos auxiliares. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder de atención con decodificación en dos pasadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming y segunda pasada de contexto completo; cifra no especificada) |
| Tipos de cuantizacion | INT4 (modelos de ejecución `.tzf.gz`), float32 (checkpoints) |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | `.tzf.gz` (runtime cuantizado INT4), `.safetensors` (float32), `.onnx.gz` (VAD), `.bin.gz` (LID), `.tpar.gz` (segmentación) |

## Arquitectura y entrenamiento

TinyASR emplea modelos Zipformer/Zapformer, una variante de transformer eficiente para ASR con codificador conv-atención de múltiples escalas, pensada para reducir el coste computacional frente a transformadores estándar. La inferencia se organiza en dos pasadas: una pasada en streaming que emite transcripciones parciales en tiempo real y una segunda pasada de contexto completo sobre el audio finalizado, con beam de 4, que mejora la precisión. El autor distingue 30 checkpoints maestros de entrenamiento y 10 checks desquantizados derivados, lo que indica un flujo de entrenamiento con QAT (quantization-aware training) y exportación a INT4.

La model card no detalla el número de tokens de entrenamiento, la composición de los datasets, ni si hubo RLHF o DPO (en ASR sería habitual entrenamiento supervisado con tokenización SentencePiece, algo que sí se menciona: los checkpoints incluyen tokenizadores SentencePiece recuperados). El repositorio de entrenamiento incluye recetas para preparación de datos, entrenamiento de tokenizadores, entrenamiento desde cero, fine-tuning, promediado de checkpoints, QAT y exportación a `.tzf.gz`.

## Capacidades

- Transcripción de voz multilingüe en 75 idiomas con variantes de escritura.
- Streaming en tiempo real con actualización de la frase en curso y segunda pasada de mayor precisión sobre audio completo.
- Puntuación, mayúsculas y timestamps a nivel de palabra.
- Segmentación automática de párrafos para textos largos (más de 300 caracteres) mediante `tinypar` (700 KB).
- Detección de actividad de voz (VAD) integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection), útil en asistentes conversacionales.
- Identificación de idioma hablado con `tinylid` (78 idiomas, encoder de Whisper-tiny en 4 bits, unos 4 MiB), con API C propia (`include/tinylid.h`).
- Ejecución portable sin dependencias: Rust multihilo con SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- API C (`include/tinyasr.h`, `include/tinylid.h`) y demo web en el navegador.
- No es un modelo de lenguaje: no soporta tool calling, agentes, generación de texto, código, matemáticas ni visión.

## Casos de uso

- Dictado en dispositivos móviles: con 30-38 MiB por modelo en INT4 y unos 100 MiB de RAM, el modelo cabe en móviles de gama media y permite dictado sin conexión; la pasada de streaming da texto en vivo y la segunda pasada con beam 4 da la transcripción final.
- Subtitulado y transcripción de reuniones largas: `tinypar` divide automáticamente el texto en párrafos cuando supera los 300 caracteres, y el VAD Silero evita transcribir silencios, reduciendo coste en grabaciones extensas.
- Transcripción en navegador con WebAssembly: la SIMD128 y la demo web oficial permiten ASR completamente cliente, sin enviar audio a servidores, útil para aplicaciones con requisitos de privacidad.
- Asistentes de voz con control de turno: la detección de fin de turno y el VAD integrados permiten saber cuándo el usuario ha terminado de hablar, evitando cortes precipitados en diálogos multiturno.
- Transcripción de audio en idiomas con menos recursos (bangla, swahili, yoruba, cebuano, etc.): el modelo cubre 75 idiomas y en la tabla de la model card supera a MLKit en inglés y ruso sobre FLEURS y Common Voice 17, lo que lo hace atractivo para mercados donde las soluciones propietarias tienen cobertura desigual.
- Localización y moderación de contenido de audio: con `tinylid` se identifica el idioma hablado en 78 idiomas con un modelo de 4 MiB basado en el encoder de Whisper-tiny, antes de enrutar el audio al modelo ASR correspondiente.
- Integración en aplicaciones nativas con Rust o C: la librería compila como `libtinyasr.a` y expone cabeceras C, lo que permite enlazarla en apps Android (referencia Telegram-Android), iOS o escritorio sin dependencias externas.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER / CER en porcentaje; menor es mejor). Solo se incluye aquí la parte de la tabla disponible en la información proporcionada (inglés y ruso); el resto está en el enlace de benchmarks completos.

| Tamaño | Idioma | FLEURS tinyasr | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | English | 7.8 / 3.4 | 11.6 / 5.6 | **7.4 / 3.2** | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | **11.7 / 5.8** | 20.4 / 11.7 |
| 31.9 MiB | Russian | **5.1 / 1.4** | 11.6 / 3.4 | — | 10.8 / 3.0 | (dato no disponible en el extracto) | | | |

Para el resto de idiomas y para las métricas de latencia/throughput, consultar la página de benchmarks referenciada en el repositorio. No se han publicado datos de benchmarks de tipo MMLU, HumanEval o GSM8K porque el modelo no es de lenguaje.

## Requisitos de hardware

- Tamaño de los modelos: 30-38 MiB comprimidos en gzip por paquete de idioma en INT4.
- RAM estimada en ejecución: unos 100 MiB.
- GPU/Acelerador: no requiere GPU; está optimizado para CPU con kernels SIMD.
- Rendimiento declarado: unas 39× tiempo real en Samsung Galaxy Z Fold7, unas 120× tiempo real en Apple Silicon M5 Pro con 4 hilos, y unas 60× tiempo real en Chrome (M5 Pro, 4 hilos) en modo segunda pasada de contexto completo con beam=4.
- Caben en cualquier dispositivo con más de 100 MiB libres: móviles Android/iOS, Raspberry Pi inmobiliarias, portátiles y navegador vía WebAssembly.
- Despliegue: librería nativa Rust compilada como `libtinyasr.a` con API C, o descarga directa de paquetes `.tzf.gz` desde Hugging Face; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que son irrelevantes para un modelo ASR.
- No se han publicado cifras de latencia absoluta por segundo de audio ni throughput en unidades distintas a las anteriores.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Rendimiento (FLEURS EN WER) | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (INT4, 31.9 MiB) | 30-38 MiB por paquete | 75 | Apache 2.0 | 7.8 / 3.4 (WER/CER) | Hugging Face + GitHub + WASM |
| MLKit (Google) | no disponible | multilingüe (no detallado) | propietaria | 11.6 / 5.6 | SDK propietario |
| Apple Speech | no disponible | multilingüe | propietaria | 7.4 / 3.2 | iOS/macOS |
| Apple Dictation | no disponible | multilingüe | propietaria | 12.1 / 5.6 | iOS/macOS |

No se han publicado comparativas directas frente a Whisper-small/base ni frente a wav2vec2 en la información disponible; podría considerarse el tamaño (30-38 MiB en INT4) como referencia indirecta a modelos tipo Whisper-tiny, pero los números de esos modelos no constan aquí.

## Limitaciones y advertencias

- No es un modelo multimodal ni de propósito general: no procesa texto ni imagen; cualquier uso fuera de ASR/LID está fuera de su diseño.
- No se detalla en la información disponible la composición del dataset de entrenamiento ni si hubo mitigación de sesgos; se desconoce el impacto de acentos y variantes dialectales.
- El modelo está cuantizado a INT4 en producción; sin una pasada de segunda vuelta o contexto completo, la precisión de streaming puede ser inferior a la transcrita en modo batch.
- Los datos de la model card corresponden a los modelos en inglés y ruso; el rendimiento en los 73 idiomas restantes debe contrastarse con la página de benchmarks completa antes de decidir su uso en producción.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones de atribución correspondientes.
- El repositorio pesa 11,4 GB por incluir todos los checkpoints, paquetes y recursos auxiliares; para despliegue en producción, descargar solo el paquete de idioma necesario.
- Los modelos entrenados por abd476 y publicados en Hugging Face tienen 0 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad es mínimo por el momento.
- La documentación indica que la demo pública y los repositorios principales los mantiene dkaraush / TelegramMessenger, no la cuenta abd476, lo que conviene verificar para trazabilidad y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/abd476/TinyASR
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmarks: https://dkaraush.github.io/tinyasr/benchmark.html
- Repositorio Rust/C/WebAssembly: https://github.com/dkaraush/tinyasr
- Referencia de integración: https://github.com/TelegramMessenger/Telegram-Android
