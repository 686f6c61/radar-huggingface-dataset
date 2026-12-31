# DictionLabs/TinyASR

## Resumen

TinyASR es una colección de modelos y librería de reconocimiento automático del habla (ASR) desarrollada originalmente por el proyecto `tinyasr` de `dkaraush` y espejada en Hugging Face por DictionLabs como copia no oficial del repositorio `TelegramMessenger/TinyASR`. El objetivo es ofrecer ASR multilingüe competitivo con un tamaño de descarga muy pequeño (aproximadamente 30–38 MiB por modelo comprimido) y un consumo de memoria de unos 100 MiB en RAM, pensado para ejecutarse en dispositivos móviles, escritorio y navegador vía WebAssembly.

El sistema se compone de modelos cuantizados a INT4 sobre arquitectura Zipformer (Zapformer) con checkpoints float32 asociados, cubriendo 75 idiomas y variantes de escritura. Incluye además componentes auxiliares: `tinylid` para identificación del idioma hablado (78 idiomas, codificador Whisper-tiny en 4 bits), `tinypar` para segmentación automática en párrafos de textos largos y Silero VAD integrado.

Su relevancia radica en que combina reconocimiento en streaming con una segunda pasada de mayor precisión sobre audio completo, salida con puntuación, capitalización y marcas de tiempo por palabra, con un rendimiento aproximado de 39× tiempo real en un Samsung Galaxy Z Fold7, 120× en Apple Silicon (M5 Pro, 4 hilos) y 60× en Chrome con WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador basado en attention, cuantizado a INT4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesamiento en streaming y segunda pasada sobre audio completo) |
| Tipos de cuantizacion | INT4 (modelos de runtime `.tzf.gz`), float32 (checkpoints `.safetensors`) |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32), `.tzf.gz` (INT4 de runtime), ONNX (Silero VAD) |

## Arquitectura y entrenamiento

TinyASR emplea modelos Zipformer/Zapformer, una arquitectura de encoder para ASR que combina capas de atención y convolución con mecanismos de downsampling, adaptada para inferencia de bajo coste mediante cuantización INT4. El repositorio incluye 40 modelos float32 en safetensors (30 checkpoints originales de entrenamiento y 10 checkpoints de runtime de-cuantizados), configuraciones `config.json`, vocabularios `tokens.json` y tokenizadores SentencePiece recuperados.

Existen scripts de entrenamiento desde cero, fine-tuning, promediado de checkpoints, quantization-aware training (QAT) y exportación a `.tzf.gz`. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. La librería de inferencia está escrita en Rust con kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), sin dependencias externas.

## Capacidades

- Reconocimiento automático del habla en 75 idiomas con variantes de escritura.
- Streaming en tiempo real con actualizaciones de la frase abierta y segunda pasada de mayor exactitud sobre grabaciones completas (modo de contexto completo, `beam=4`).
- Salida con puntuación, capitalización y marcas de tiempo por palabra.
- Segmentación automática en párrafos de textos de más de 300 caracteres mediante el módulo `tinypar` (aproximadamente 700 KB).
- Detección de actividad de voz (VAD) integrada con Silero VAD.
- Detección de fin de turno (end-of-turn detection).
- Identificación del idioma hablado con `tinylid` (78 idiomas, codificador Whisper-tiny de 4 bits, unos 4 MiB), con API C propia (`include/tinylid.h`) y operando solo sobre el habla detectada por Silero VAD.
- Ejecución en dispositivo con modelos comprimidos de 30–38 MiB y unos 100 MiB de RAM.

## Casos de uso

- Dictado en movilidad: integrable en aplicaciones móviles mediante la librería Rust/C, con streaming y marcas de tiempo; el footprint de ~100 MiB en RAM y los modelos de ~30–38 MiB lo hacen viable en terminales como el Samsung Galaxy Z Fold7 con ~39× tiempo real.
- Transcripción en navegador sin backend: compilado a WebAssembly con SIMD128, permite dictado y transcripción local en Chrome con ~60× tiempo real (M5 Pro, 4 hilos), sin enviar audio a servidores.
- Subtitulado y captioning de vídeo/audio: la combinación de `tinylid` para identificar el idioma y la segunda pasada de contexto completo permite generar subtítulos multilingües y segmentados por párrafo.
- Atención al cliente y voz sobre IP: el VAD y la detección de fin de turno permiten construir asistentes de voz con turnos naturales; los 75 idiomas cubren despliegues internacionales.
- Transcripción de reuniones largas: la segmentación automática con `tinypar` para textos de más de 300 caracteres y las marcas de tiempo por palabra facilitan la generación de actas estructuradas.
- Aplicaciones accesibles sin conexión para idiomas de bajos recursos: el soporte de decenas de idiomas (incluidos am, as, bn, km, kn, lo, my, si, ta, te) permite habilitar dictado offline en plataformas que no disponen de ASR nativo.
- Fine-tuning para dominios específicos: los checkpoints float32 en safetensors y los scripts `train/finetune.sh` permiten adaptar un idioma concreto (por ejemplo, `bn`) a jerga sectorial y re-exportar a `.tzf.gz` con QAT.

## Benchmarks y rendimiento

Resultados parciales publicados en la model card (WER / CER, menores es mejor) en FLEURS y Common Voice 17 para inglés con un paquete de 31,9 MiB:

| Dataset | Metrica | tinyasr | MLKit | Apple Speech | Apple Dict |
|---|---|---|---|---|---|
| FLEURS (en) | WER / CER | 7,8 / 3,4 | 11,6 / 5,6 | 7,4 / 3,2 | 12,1 / 5,6 |
| Common Voice 17 (en) | WER / CER | 13,5 / 6,6 | 22,3 / 12,9 | no disponible en el extracto | no disponible en el extracto |

La tabla completa con todos los idiomas está en `https://dkaraush.github.io/tinyasr/benchmark.html`. No se han publicado en la información disponible resultados para otros paquetes de idiomas ni de benchmarks estándar tipo MMLU o HumanEval, que no son aplicables a un modelo ASR.

## Requisitos de hardware

- Memoria en inferencia: aproximadamente 100 MiB de RAM para el modelo ASR de runtime en INT4; el paquete `tinylid` ocupa unos 4 MiB y `tinypar` unos 700 KB.
- GPU dedicada: no se requieren; la librería utiliza SIMD en CPU (ARM NEON/`i8mm`/`dotprod`, x86_64 AVX-512 VNNI/AVX-VNNI/AVX2/AVX y WebAssembly SIMD128).
- Cabe en dispositivos de consumo: móviles como Samsung Galaxy Z Fold7 (~39× tiempo real) y Apple Silicon M5 Pro con 4 hilos (~120× tiempo real nativo, ~60× en Chrome con WebAssembly), siempre en modo de segunda pasada `beam=4`.
- Despliegue: librería nativa Rust con API C (`libtinyasr.a`, `include/tinyasr.h`, `include/tinylid.h`) y compilación a WebAssembly; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: tiempos de ejecución medidos como múltiplos de tiempo real según dispositivo (39×, 60× y 120× en los casos citados); no se proporcionan latencias absolutas en milisegundos.

## Comparativa con modelos similares

Comparativa para inglés, paquete de 31,9 MiB, según los datos publicados en la model card (WER / CER):

| Modelo | Tamano | FLEURS (en) | Common Voice 17 (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr | 31,9 MiB | 7,8 / 3,4 | 13,5 / 6,6 | apache-2.0 | Hugging Face + GitHub (Rust/C/WASM) |
| MLKit | no disponible | 11,6 / 5,6 | 22,3 / 12,9 | no disponible | SDK de Google (propietario) |
| Apple Speech | no disponible | 7,4 / 3,2 | no disponible en el extracto | no disponible | API del sistema Apple |
| Apple Dict | no disponible | 12,1 / 5,6 | no disponible en el extracto | no disponible | API del sistema Apple |

Para otros modelos open source de ASR comparables (por ejemplo Whisper o Parakeet) no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial de `TelegramMessenger/TinyASR` en un commit concreto (`0b8ad96c...`); el autor del espejo no es Telegram ni DictionLabs. Para producción conviene verificar el repositorio original.
- No se indican sesgos conocidos en la información disponible; al tratarse de un modelo multilingüe de cobertura amplia, el rendimiento por idioma puede variar notablemente y debe medirse en el caso de uso concreto.
- Riesgo de alucinación en transcripción: como en todo ASR, audio ruidoso o de dominio no visto puede producir sustituciones; la segunda pasada de contexto completo mejora la exactitud respecto al streaming puro.
- El soporte de contexto es por streaming y segunda pasada; no se documenta la longitud máxima de audio ni el tratamiento de grabaciones extremadamente largas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; sin embargo, los componentes propietarios de terceros referenciados (Silero VAD, claves/tokenizadores) deben revisarse por separado.
- No se publican números de parámetros totales ni detalle de datos de entrenamiento, lo que limita la reproducibilidad del entrenamiento más allá de los scripts aportados.
- El número de descargas y "likes" del espejo es 0 y la fecha de actualización es muy reciente, por lo que el ecosistema y la documentación comunitaria son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/TinyASR
- Repositorio original: https://huggingface.co/TelegramMessenger/TinyASR
- GitHub de la librería: https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmarks completos: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia: https://github.com/TelegramMessenger/Telegram-Android
