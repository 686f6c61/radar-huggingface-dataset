# konstbet/transcribepsy2-0.6b-onnx

## Resumen

TranscribePsy2-0.6B ONNX es una exportación en formato ONNX del modelo de reconocimiento automático del habla qvac/TranscribePsy2-0.6B (Tether AI Research), un transductor TDT basado en FastConformer con 0,6 mil millones de parámetros y entrenado para 25 idiomas europeos. La exportación la mantiene el usuario konstbet y está optimizada para ejecución en el navegador mediante ONNX Runtime Web, con variantes cuantizadas para WebGPU y para CPU/WASM, pensadas para la extensión de Chrome Brevier y otras aplicaciones basadas en parakeet.js.

El modelo resuelve el problema de la transcripción de voz en el dispositivo sin depender de la nube: incluye un codificador FastConformer (4 bits con activaciones int8 para WebGPU, o 8 bits para CPU), un decodificador conjunto LSTM de dos capas con 640 dimensiones y un vocabulario SentencePiece BPE de 8203 entradas. La ventana de audio máxima es de unos 400 segundos (6 399 999 muestras a 16 kHz) y la decodificación es greedy TDT con un máximo de 10 tokens por frame del codificador.

Su relevancia radica en que ofrece una alternativa ligera (442 MB en w4a8) con mejor WER macro que la exportación anterior de Parakeet Ultra en 17 de 25 idiomas, manteniendo una velocidad de inferencia muy alta (RTF mediano de 0,0145 en WebGPU sobre RTX 4070 Ti) y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer TDT (transductor token-and-duration) con decodificador LSTM de 2 capas y 640 dimensiones |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio máxima de 6 399 999 muestras (~400 s a 16 kHz) |
| Tipos de cuantizacion | w4a8 (pesos 4 bits, activaciones int8, block size 32) para WebGPU; int8 (pesos 8 bits, block size 64) para CPU/WASM; decodificador QInt8 dinámico |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime); ficheros encoder-model.w4a8.onnx, encoder-model.int8.onnx, decoder_joint-model.int8.onnx |

## Arquitectura y entrenamiento

El modelo es un transductor TDT (token-and-duration transducer) con codificador FastConformer, derivado de NVIDIA Parakeet-TDT-0.6B-v3 y ajustado finamente por Tether AI Research (qvac/TranscribePsy2-0.6B). El codificador procesa entradas de audio de 16 kHz mono en float32 con un front-end log-mel estilo NeMo (128 bins, ventana de 25 ms, hop de 10 ms, FFT de 512 puntos, normalización por característica). El factor de subsampling es 8, de modo que la salida del codificador tiene forma `[batch, 1024, ceil(frames/8)]`.

El decodificador conjunto combina una red de predicción LSTM de 2 capas y 640 dimensiones con la proyección conjunta TDT, que emite 8203 logits de token (incluido el blank id 8202) y 5 logits de duración (0 a 4). El sesgo de salida del token `<unk>` (id 0) se fija a −1e4 para que la decodificación greedy nunca lo emita. La exportación ONNX aplica optimizaciones de grafo: plegado de operaciones, rel-shift y reescritura de convoluciones pointwise a MatMul. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos con detección automática del idioma (sin prompt de idioma).
- Decodificación greedy TDT con hasta 10 tokens por frame del codificador y duraciones de 0 a 4.
- Modo verbatim (transcripción literal); los pesos opcionales de modo clean no están incluidos en este repositorio.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU (w4a8) y fallback CPU/WASM (int8).
- Robustez al ruido: evaluado con ruido rosa a 10 dB y 5 dB SNR y babble de 4 hablantes a 8 dB SNR.
- Procesamiento de audio de hasta ~400 segundos por pasada.
- No soporta tool calling, function calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción en el navegador para extensiones de Chrome: integrado en Brevier mediante el motor `parakeet-tdt`, usa w4a8 en WebGPU e int8 en WASM, permitiendo dictado y subtitulado sin enviar audio a servidores.
- Subtitulado de vídeo y reuniones: con una ventana de ~400 s por pasada y RTF mediano de 0,0145 en WebGPU, puede transcribir grabaciones largas en tiempo real o más rápido que tiempo real en un portátil con GPU.
- Atención al cliente y análisis de llamadas: la detección automática de idioma en 25 lenguas europeas permite procesar conversaciones multilingües sin configurar el idioma manualmente.
- Accesibilidad y dictado por voz: la ejecución local en WASM (RTF ~0,22–0,23) hace viable el dictado en equipos sin GPU dedicada.
- Investigación en ASR multilingüe: el repositorio publica checksums, vocabulario y config compatibles con onnx-asr, lo que facilita reproducir evaluaciones sobre FLEURS y comparar cuantizaciones.
- Procesamiento de audio ruidoso: los resultados con ruido rosa y babble (15,57 % WER a 10 dB SNR frente a 16,87 % del modelo anterior) lo hacen adecuado para grabaciones de campo o entornos con ruido de fondo.
- Integración en pipelines de análisis de audio en producción: los ficheros ONNX y el vocabulario permiten ejecutar el modelo con onnxruntime en servidores o en el edge sin dependencias de Python.

## Benchmarks y rendimiento

Evaluación realizada con el harness `scripts/qvac-bench.mjs` de Brevier: Chrome 159, ONNX Runtime Web 1.31.1, runtime parakeet.js, decodificación greedy por enunciado completo, RTX 4070 Ti (codificador WebGPU + decodificador WASM). Corpus: Google FLEURS validation, 25 idiomas × 20 clips (500 clips, 88,9 min de audio).

| Modelo / precision | WER macro | CER macro | RTF mediano | Descarga |
|---|---:|---:|---:|---:|
| TranscribePsy2-0.6B w4a8 (este repo) | 11,30 % | 3,23 % | 0,0145 | 442 MB |
| Parakeet Ultra 0.6B w4a8 (modelo previo de Brevier) | 12,59 % | 3,67 % | 0,0180 | 402 MB |
| TranscribePsy2-0.6B fp16 referencia | 10,62 % | 3,04 % | 0,0162 | 1261 MB |
| Parakeet Ultra 0.6B fp16 referencia | 11,49 % | 3,32 % | 0,0223 | 1236 MB |

Resultados adicionales:

| Prueba | TranscribePsy2-0.6B | Parakeet Ultra |
|---|---:|---:|
| Ruido rosa 10 dB SNR (125 clips) | 15,57 % WER | 16,87 % WER |
| Ruido rosa 5 dB SNR | 20,83 % WER | 23,42 % WER |
| Babble 4 hablantes 8 dB SNR | 16,10 % WER | 17,54 % WER |
| LibriSpeech (16 enunciados) | 3,35 % WER | 3,35 % WER |
| Conversación solapada de 4 hablantes (47 s) | 10,95 % WER, RTF 0,0078 | 10,95 % WER, RTF 0,0098 |
| Clip MP4 ruidoso (ruido rosa 8 dB, H.264 + AAC) | 12,41 % WER | 11,68 % WER |

Mejor WER que Parakeet Ultra en 17 de 25 idiomas en w4a8 (21 de 25 en fp16), con mayores ganancias en griego, letón, esloveno, croata, eslovaco y estonio. Regresiones en lituano, italiano, rumano, finés, neerlandés, checo y ucraniano. La velocidad en CPU/WASM w8a8 está empatada con la exportación anterior (RTF mediano ~0,22–0,23 en 125 clips); WebGPU es ~20–25 % más rápido.

## Requisitos de hardware

- VRAM estimada: el codificador w4a8 ocupa 424 MB y el decodificador int8 18 MB; el conjunto completo descargado son 442 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 4070 Ti (usada en la evaluación); cualquier GPU con soporte WebGPU en navegador para la variante w4a8.
- Cabe en GPU consumer: sí, en todas las GPU con WebGPU; también funciona en CPU mediante WASM con la variante int8 (690 MB de codificador).
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM), onnxruntime en servidor, parakeet.js, extensión Brevier; compatible con el descriptor config.json de onnx-asr.
- Latencia y throughput: RTF mediano de 0,0145 en WebGPU sobre RTX 4070 Ti (más rápido que tiempo real); RTF ~0,22–0,23 en CPU/WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER macro (FLEURS) | Licencia | Formato |
|---|---|---:|---:|---|---|
| TranscribePsy2-0.6B ONNX w4a8 | 0,6B | 25 | 11,30 % | Apache 2.0 | ONNX |
| Parakeet Ultra 0.6B ONNX w4a8 | 0,6B | 25 | 12,59 % | Apache 2.0 | ONNX |
| NVIDIA Parakeet-TDT-0.6B-v3 | 0,6B | 25 | no disponible en la informacion | Apache 2.0 | NeMo / safetensors |
| TranscribePsy2-0.6B fp16 | 0,6B | 25 | 10,62 % | Apache 2.0 | ONNX |

## Limitaciones y advertencias

- Regresiones de precisión frente a Parakeet Ultra en lituano, italiano, rumano, finés, neerlandés, checo y ucraniano; polaco e italiano empeoran en todas las condiciones limpias y ruidosas.
- En un clip MP4 ruidoso concreto el WER fue peor que el del modelo anterior (12,41 % frente a 11,68 %), aunque dentro de la varianza de un solo clip.
- Modo verbatim únicamente: no incluye los pesos de modo clean, por lo que no se puede producir transcripción normalizada.
- Sin prompt de idioma: la detección es automática, lo que puede ser menos preciso en clips muy cortos o con mezcla de idiomas.
- Ventana máxima de ~400 segundos por pasada; audios más largos requieren segmentación.
- Riesgo de alucinación propio de modelos ASR en silencios o ruido extremo; el sesgo de `<unk>` a −1e4 evita emitir ese token, pero no elimina inserciones espurias.
- La cuantización w4a8 introduce una pérdida de 0,68 puntos de WER macro frente a fp16 (11,30 % frente a 10,62 %).
- Licencia Apache 2.0: uso comercial permitido con atribución; consultar ATTRIBUTIONS.md del repositorio para las atribuciones de datasets y modelos upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/transcribepsy2-0.6b-onnx
- Modelo base qvac: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Extensión Brevier: https://konstbet.github.io/brevier-site/
