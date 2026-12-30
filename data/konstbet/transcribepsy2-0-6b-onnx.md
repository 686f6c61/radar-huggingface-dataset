# konstbet/transcribepsy2-0.6b-onnx

## Resumen

TranscribePsy2-0.6B ONNX es la exportación en formato ONNX de un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros, desarrollado originalmente por Tether AI Research (`qvac/TranscribePsy2-0.6B`) y adaptado por konstbet para ejecución en navegador mediante ONNX Runtime Web. Está afinado a partir de NVIDIA Parakeet-TDT-0.6B-v3 y emplea una arquitectura FastConformer con transductor TDT (Token-and-Duration Transducer), lo que permite decodificación conjunta de tokens y duraciones sin necesidad de modelos de lenguaje externos.

El modelo cubre 25 idiomas europeos con detección automática de idioma (sin prompt explícito) y está cuantizado en dos variantes: w4a8 (4 bits, para WebGPU) e int8 (para CPU/WASM), lo que reduce el peso de descarga a 442 MB en el modo WebGPU frente a 1.261 MB de la referencia fp16. Su relevancia radica en que demuestra que un ASR multilingüe de calidad competitiva puede ejecutarse íntegramente en el navegador del usuario, sin enviar audio a servidores, lo que resulta atractivo para extensiones como Brevier y aplicaciones con requisitos de privacidad o latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + transductor TDT (encoder Conformer con subsampling ×8, decoder LSTM de 2 capas y 640 dimensiones, joint TDT) |
| Parametros totales | 0,6 mil millones (aproximadamente, según nombre y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable como contexto textual; `max_audio_samples` = 6.399.999 (aproximadamente 400 s de audio a 16 kHz); `max_tokens_per_step` = 10 por frame del encoder |
| Tipos de cuantizacion | w4a8 (pesos 4 bits MatMulNBits con activaciones int8, block size 32) para WebGPU; int8 (pesos 8 bits MatMulNBits, block size 64) para CPU/WASM; decoder_joint en QInt8 dinámico; referencia fp16 disponible en el modelo base |
| Idiomas soportados | 25 idiomas europeos: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (variantes `encoder-model.w4a8.onnx`, `encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`), copias comprimidas `.zst` y ficheros auxiliares `vocab.txt`, `config.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint `qvac/TranscribePsy2-0.6B`, que a su vez es un fine-tuning de `nvidia/parakeet-tdt-0.6b-v3`. La arquitectura combina un encoder FastConformer con factor de subsampling 8 (que reduce la secuencia temporal de frames mel a una cuarta parte del tamaño original en la dimensión de tiempo efectiva: `ceil(frames/8)`), un decoder LSTM de 2 capas y 640 dimensiones que actúa como red de predicción, y una cabeza joint TDT que emite simultáneamente 8.203 logits de tokens (incluido el token blank 8.202) y 5 logits de duración (0 a 4 frames). El vocabulario es un SentencePiece BPE de 8.203 entradas con marcador de palabra `▁`.

En la exportación se aplicaron optimizaciones de grafo: plegado de operaciones, reescritura de convoluciones puntuales a MatMul y eliminación de desviaciones relativas, además de fijar el sesgo del token `<unk>` (id 0) a −1e4 para que la decodificación voraz nunca lo emita. El decoder convierte dinámicamente a QInt8. La decodificación es un bucle voraz TDT con un máximo de 10 tokens por frame del encoder. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; el autor remite a `ATTRIBUTIONS.md` para las atribuciones del modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos con detección automática de idioma, sin necesidad de indicar el idioma en la entrada.
- Transcripción en modo verbatim (se incluye únicamente el modo verbatim; los pesos opcionales de modo limpio no están incluidos).
- Entrada de audio a 16 kHz mono float32 con front-end log-mel estilo NeMo (128 bins, ventana de 25 ms, salto de 10 ms, FFT de 512 puntos, normalización por característica).
- Decodificación por transductor TDT que modela conjuntamente tokens y duraciones, evitando el uso de un modelo de lenguaje externo en inferencia.
- Ejecución en navegador mediante ONNX Runtime Web con dos backends: WebGPU (variante w4a8) y CPU/WASM (variante int8), con selección automática según disponibilidad.
- Carga de modelos con descompresión zstd en el worker de Brevier (mediante `fzstd`) y fallback a los ficheros sin comprimir.
- No se reportan capacidades de traducción, diarización de hablantes, timestamps por palabra, tool calling ni razonamiento multi-paso, ya que es exclusivamente un modelo de ASR.

## Casos de uso

- Transcripción en directo dentro del navegador: una extensión como Brevier puede capturar audio del micrófono y transcribirlo localmente con la variante w4a8 en WebGPU, sin enviar datos a un servidor, gracias a que el modelo pesa 442 MB en descarga y usa un bucle TDT de baja latencia (RTF mediano de 0,0145).
- Reuniones y notas de voz multilingües: con 25 idiomas y detección automática, se pueden transcribir grabaciones de hasta 400 segundos por pasada sin indicar previamente el idioma, útil para equipos distribuidos en Europa.
- Subtitulado y accesibilidad web: integración en reproductores o extensiones que generan subtítulos en cliente, aprovechando la ventana de audio de aproximadamente 400 s y el reducido tamaño de descarga para no penalizar la carga de la página.
- Aplicaciones de privacidad regulada (sanidad, banca, legal): al ejecutarse íntegramente en el dispositivo del usuario, el audio no sale del cliente, lo que simplifica el cumplimiento de normativas de protección de datos en despliegues europeos.
- Dictado por voz en editores y herramientas ofimáticas web: el modelo puede alimentar un campo de texto mediante streaming por bloques, ya que el encoder admite lotes y la latencia está dominada por el front-end y la decodificación TDT.
- Procesamiento por lotes en servidor con ONNX Runtime: la variante int8 permite desplegar el encoder (690 MB) y el decoder (18 MB) en CPU o en GPUs modestas para transcribir archivos de audio en un pipeline backend, manteniendo la licencia Apache 2.0 sin restricciones comerciales.
- Filtrado y moderación de contenido en audio generado por usuarios: transcripción previa en cliente y envío únicamente del texto resultante, reduciendo el ancho de banda y el riesgo de exposición de audio sensible.

## Benchmarks y rendimiento

Los resultados publicados en la model card se midieron con el arnés `scripts/qvac-bench.mjs` de Brevier en Chrome 159, ONNX Runtime Web 1.31.1, decodificación voraz sobre lautterance completa, con GPU RTX 4070 Ti (encoder WebGPU y decoder WASM). Corpus: validación de Google FLEURS, 25 idiomas × 20 clips (500 clips, 88,9 minutos de audio).

| Modelo / precision | Macro WER | Macro CER | RTF mediano | Descarga |
|---|---:|---:|---:|---:|
| TranscribePsy2-0.6B w4a8 (este repo) | 11,30 % | 3,23 % | 0,0145 | 442 MB |
| Parakeet Ultra 0.6B w4a8 (modelo previo de Brevier) | 12,59 % | 3,67 % | 0,0180 | 402 MB |
| TranscribePsy2-0.6B fp16 (referencia) | 10,62 % | 3,04 % | 0,0162 | 1261 MB |
| Parakeet Ultra 0.6B fp16 (referencia) | 11,49 % | 3,32 % | 0,0223 | 1236 MB |

Pruebas de robustez al ruido (25 idiomas, 5 clips por idioma, 125 clips):

| Condición | TranscribePsy2-0.6B | Parakeet Ultra 0.6B |
|---|---:|---:|
| Ruido rosa a 10 dB SNR (WER) | 15,57 % | 16,87 % |
| Ruido rosa a 5 dB SNR (WER) | 20,83 % | 23,42 % |
| Babble de 4 hablantes a 8 dB SNR (WER) | 16,10 % | no disponible en la información disponible |

El modelo supera al export anterior de Parakeet Ultra en 17 de 25 idiomas en w4a8 (21 de 25 en fp16), con mayores ganancias en griego, letón, esloveno, croata, eslovaco y estonio. Se observan regresiones en lituano, italiano, rumano, finés, neerlandés, checo y ucraniano. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al ser un modelo exclusivamente de ASR.

## Requisitos de hardware

- Descarga y almacenamiento: 442 MB en modo WebGPU w4a8 (encoder 424 MB + decoder 18 MB + vocabulario); 708 MB en modo CPU/WASM int8 (encoder 690 MB + decoder 18 MB); las copias comprimidas en zstd reducen la descarga a 390 MB, 647 MB y 12,8 MB respectivamente.
- VRAM/RAM estimada para inferencia en WebGPU: cabe holgadamente en GPUs de consumo; la referencia de medición es una RTX 4070 Ti. En CPU/WASM, el uso de memoria ronda el giga y medio de RAM por la carga de los grafos int8.
- GPUs recomendadas: cualquier GPU con soporte WebGPU (RTX 30/40/50, AMD RDNA2+, Apple Silicon con GPU en Chrome/Safari recientes) para la variante w4a8; para despliegue en servidor se puede usar CPU con AVX2/AVX-512 para int8 o GPUs tipo A100/H100 si se reexporta a precisión superior.
- Cabe en GPU de consumo: sí, sin necesidad de GPUs de datacenter; el límite principal es el soporte de WebGPU del navegador y la memoria disponible de la GPU integrada o discreta.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM) en navegador; ONNX Runtime nativo en servidor; compatibilidad declarada con el runtime `parakeet.js` y con descriptores `config.json` de onnx-asr; no se reporta soporte directo en vLLM, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a ASR TDT).
- Latencia y throughput: RTF mediano de 0,0145 con w4a8 en RTX 4070 Ti (encoder WebGPU y decoder WASM) y 0,0162 en fp16, lo que implica transcripción más rápida que tiempo real por un factor aproximado de 60-70×. No hay datos de throughput en CPU ni en otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER macro (FLEURS, w4a8 o equivalente) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| TranscribePsy2-0.6B ONNX (este repo) | ~0,6 B | 400 s por pasada, 25 idiomas | 11,30 % (w4a8) | Apache 2.0 | Hugging Face, ONNX para navegador |
| Parakeet Ultra 0.6B ONNX (previo de Brevier) | ~0,6 B | 400 s por pasada, 25 idiomas | 12,59 % (w4a8) | Apache 2.0 (según modelo base) | Canales de Brevier |
| qvac/TranscribePsy2-0.6B (fp16) | ~0,6 B | 400 s por pasada, 25 idiomas | 10,62 % (fp16) | Apache 2.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 (base) | ~0,6 B | 25 idiomas europeos, TDT | no disponible en la información proporcionada para esta comparativa | no disponible en la información proporcionada | Hugging Face |

En términos comparativos, la exportación w4a8 pierde 0,68 puntos de WER macro respecto a la referencia fp16 (11,30 % frente a 10,62 %) pero reduce el tamaño de descarga de 1.261 MB a 442 MB, un 65 % menos, y mejora tanto el WER como el RTF frente al modelo previo de Brevier.

## Limitaciones y advertencias

- Regresiones de precisión en idiomas concretos: el autor reporta empeoramiento relativo frente a Parakeet Ultra en lituano, italiano, rumano, finés, neerlandés, checo y ucraniano; conviene validar estos idiomas antes de producción.
- Solo se incluye el modo verbatim: no se distribuyen los pesos de modo limpio (clean mode), por lo que no es posible eliminar muletillas o disfluencias sin un postprocesado propio.
- Riesgo de alucinación en audio con ruido o silencios prolongados: como todo modelo ASR, puede emitir texto inventado en segmentos sin voz clara; el modo TDT no usa modelo de lenguaje externo que lo mitigue.
- Límite de audio por pasada: `max_audio_samples` fija el techo en 6.399.999 muestras (aproximadamente 400 s a 16 kHz), por lo que audios más largos deben trocearse y concatenarse.
- Sin idioma explícito: la detección de idioma es automática y no se puede forzar; en audios muy cortos o con mezcla de idiomas la transcripción puede cambiar de idioma de forma inconsistente.
- Cuantización agresiva: la variante w4a8 reduce calidad frente a fp16 (0,68 puntos de WER macro adicionales) y puede degradar aún más en idiomas fuera del conjunto de pruebas (por ejemplo, acentos no europeos).
- Requisitos del navegador: la ruta rápida depende de WebGPU; los usuarios sin WebGPU caen a la ruta WASM int8, con un peso de descarga de 708 MB y latencia no medida en la información disponible.
- Licencia y atribuciones: Apache 2.0 permite uso comercial, pero el autor exige conservar `LICENSE` y `ATTRIBUTIONS.md` con las atribuciones de los datasets y modelos upstream (`qvac/TranscribePsy2-0.6B` y `nvidia/parakeet-tdt-0.6b-v3`).
- No apto para otras tareas: no es un modelo de lenguaje; no realiza traducción, resumen ni generación de texto a partir de prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/transcribepsy2-0.6b-onnx
- Modelo base original: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Sitio de la extensión Brevier: https://konstbet.github.io/brevier-site/
- No se proporcionan en las búsquedas realizadas otros enlaces a papers, blogs o demos adicionales.
