# litert-community/parakeet-tdt_ctc-0.6b-ja

## Resumen

Parakeet TDT-CTC 0.6B (ja) en formato LiteRT es una conversión del modelo de reconocimiento automático del habla `nvidia/parakeet-tdt_ctc-0.6b-ja` de NVIDIA, orientada a la inferencia completamente local en dispositivos móviles y edge. Desarrollada por la comunidad `litert-community`, empaqueta la arquitectura FastConformer híbrida TDT-CTC (0.6B parámetros) en archivos `.tflite` para la API `CompiledModel` de LiteRT, lo que permite transcribir audio japonés con puntuación en Android, Raspberry Pi o navegador sin depender de la nube.

El modelo resuelve el problema del ASR de baja latencia y privacidad en japonés: procesa ventanas de 5 segundos (log-mel `[1, 80, 500]`) a través de un encoder FastConformer que produce estados `[1, 1024, 63]` y un decoder TDT con LSTM y red conjunta sobre un vocabulario de 3072 tokens más blank y 5 duraciones. Se distribuyen cuatro variantes (float32 e int8, cada una en modo stateless y stateful), con la rama TDT separada en firmas `encode` y `decode` compatibles con el sample oficial de LiteRT, de modo que el `TdtDecoder` del repositorio `litert-samples` funciona sin cambios.

Su relevancia actual radica en las mediciones en dispositivo: en un Galaxy S26 con LiteRT 2.2.0, la variante f32 alcanza 63.6 ms p50 en GPU (ML Drift) y 30.3 ms p50 en NPU (QNN/HTP) para la ventana de 5 s, y la variante i8 stateful corre en una Raspberry Pi 5 a 6.89 ms p50 en CPU con XNNPACK a 4 hilos. La licencia CC-BY-4.0 y el requisito de atribución lo hacen aprovechable en productos comerciales, aunque existen limitaciones conocidas de compilación en GPUs Mali y Adreno para la variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida TDT-CTC (Token-and-Duration Transducer + CTC), encoder FastConformer + decoder LSTM + joint network |
| Parametros totales | 0.6B (según nombre y model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas de 5 s; log-mel `[1, 80, 500]` → estados `[1, 1024, 63]`) |
| Tipos de cuantizacion | float32 exacto y int8 dynamic-range quantization (DRQ) |
| Idiomas soportados | Japonés (`ja`) con puntuación |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT `.tflite` (`parakeet_tdt_ctc_0.6b_ja_5s_f32.tflite`, `_i8.tflite`, `_f32_stateful.tflite`, `_i8_stateful.tflite`) + `tokenizer.json` |

Detalles adicionales del paquete: tamaño del repo 6.0 GB; tamaños de archivo 2.4 GB (f32) y 608 MB (i8) por variante; vocabulario de 3078 salidas (3072 tokens + blank id 3072 + 5 duraciones `[0, 1, 2, 3, 4]`); preprocessing NeMo idéntico (16 kHz mono, preemphasis 0.97, n_fft 512, ventana 25 ms, hop 10 ms, 80 bins mel, normalización media/var por característica).

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT-CTC 0.6B en japonés, una arquitectura híbrida que combina un encoder FastConformer (variante eficiente de Conformer con downsampling) con dos cabezas de decodificación: TDT (Token-and-Duration Transducer), que predice simultáneamente tokens y duraciones, y CTC. La conversión a LiteRT separa la rama TDT en dos firmas: `encode`, que recibe log-mel `[1, 80, 500]` float32 y devuelve estados `[1, 1024, 63]` float32, y `decode`, que recibe los estados, ids de token `[1, 64]` int32 y dos estados LSTM `[2, 1, 640]`, y devuelve logits `[1, 63, 64, 3078]` junto con los nuevos estados. En las variantes stateful se expone además una firma `decode_1` de paso único y un `decode` de 4 tokens, lo que reduce drásticamente el número de llamadas frente al bucle stateless de 64 tokens.

No se proporcionan en la información disponible datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La conversión LiteRT no reentrena: mide fidelidad frente a NeMo sobre una lectura de prueba en japonés de 137 s (preámbulo de la Constitución de Japón, Wikimedia Commons, CC0) procesada como 28 ventanas de 5 s. La variante f32 reproduce exactamente las 28/28 ventanas con CER 0.0000 frente a la salida de `transcribe()` de NeMo; la variante i8 (DRQ) coincide en 14/28 ventanas con CER 0.0610. En dispositivo (Pixel 8a GPU, f32), los ids TDT greedy reproducen exactamente el decode de escritorio/NeMo, con correlación de salida del encoder de 0.9999 (diferencia absoluta máxima 0.07).

## Capacidades

- Reconocimiento automático del habla en japonés con puntuación, a partir de audio de 16 kHz mono procesado en ventanas de 5 segundos.
- Decodificación híbrida TDT (token y duración) y CTC, con blank id 3072 y duraciones `[0, 1, 2, 3, 4]`.
- Inferencia totalmente local en dispositivo (on-device), sin servicios en la nube.
- Ejecución en GPU móvil (ML Drift / OpenCL, `LITERT_CL`) y NPU Hexagon (QNN/HTP) mediante compilación ahead-of-time, además de CPU con XNNPACK.
- Ejecución en navegador mediante LiteRT.js y WebGPU (soportado por la librería, aunque las pruebas registradas no llegaron a ejecutarse).
- Compatibilidad directa con el `TdtDecoder` del sample oficial de LiteRT para `parakeet-tdt-0.6b-v3`.
- Tokenizador en formato HF-tokenizers (`tokenizer.json`) con paridad de decodificación verificada frente al SentencePiece de NeMo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción local en aplicaciones Android: integrar los `.tflite` mediante `CompiledModel` y la GPU/NPU del terminal para dictado o subtitulado sin enviar audio a servidores; en un Galaxy S26 la ventana de 5 s se procesa en 30.3 ms p50 en NPU y 63.6 ms p50 en GPU, lo que permite transcripción prácticamente en tiempo real.
- Subtitulado y actas de reuniones en japonés: procesar el audio en ventanas de 5 s con la variante stateful (decode de 4 tokens + `decode_1`) para reducir llamadas de decodificación y mantener latencia baja en streaming.
- Asistentes de voz embebidos en kioscos o electrodomésticos: la variante i8 de 608 MB corre en CPU en una Raspberry Pi 5 a 6.89 ms p50 (stateful, 4 hilos, XNNPACK), adecuada para dispositivos sin GPU.
- Investigación y archivística de audio japonés: transcripción por lotes en hardware de bajo coste con la variante i8, aceptando un CER de 0.0610 frente a NeMo a cambio de 608 MB de huella de memoria.
- Aplicaciones de privacidad y cumplimiento normativo: al ejecutarse íntegramente en el dispositivo, el audio no sale del terminal, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Prototipado web: emplear LiteRT.js 2.5.3 con WebGPU para demos en navegador, teniendo en cuenta que las pruebas registradas en Chromium 151 sobre M4 Max no llegaron a ejecutarse.
- Validación de pipelines de ASR: usar la variante f32 como referencia exacta (CER 0.0000 frente a NeMo en las 28 ventanas de prueba) para verificar implementaciones propias de preprocesado y decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER/CER sobre datasets estándar, MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones en dispositivo y de fidelidad de conversión:

| Variante | Plataforma | Runtime | Resultado (5 s) |
|---|---|---|---|
| f32 | Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 63.6 ms p50 |
| f32 | Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | 30.3 ms p50 |
| f32 stateful | Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 63.0 ms p50 |
| f32 stateful | Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | 30.3 ms p50 |
| i8 | Galaxy S26 | LiteRT 2.2.0, GPU / NPU | No ejecutado: `compile_failed` / `aot_compile_failed` |
| i8 | Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 110 ms p50 |
| i8 stateful | Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 6.89 ms p50 |
| f32 | Pixel 8a (Tensor G3 / Mali-G715) | LiteRT 2.1.5, GPU | encode 239 ms, decode 95 ms por llamada; ~2.1 s por ventana de 5 s |
| i8 | Pixel 8a | LiteRT 2.1.5, CPU | encode 1157 ms, decode 380 ms por llamada |
| Cualquiera | Chromium 151 en M4 Max | LiteRT.js 2.5.3, WebGPU | No ejecutado |

Fidelidad de conversión (lectura japonesa de 137 s, 28 ventanas de 5 s):

| Variante | Ventanas idénticas a NeMo `transcribe()` | CER frente a NeMo |
|---|---|---|
| f32 | 28 / 28 | 0.0000 |
| i8 (DRQ) | 14 / 28 | 0.0610 |

## Requisitos de hardware

- Huella de pesos: 2.4 GB para las variantes float32 y 608 MB para las int8; el repositorio completo ocupa 6.0 GB.
- GPU móviles compatibles: se ha verificado la ejecución f32 en Pixel 8a (Mali-G715) y Galaxy S26 (Snapdragon 8 Elite Gen 5) mediante `LITERT_CL` (delegación completa: 1862/1862 y 2083/2083 nodos). La variante i8 falla al compilar en GPU Mali (error `Unable to parse bc coord for BATCH axis` en ML Drift OpenCL, reproducido en LiteRT 2.1.3 y 2.1.5) y también en la GPU del Galaxy S26.
- NPU: la variante f32 funciona en la NPU Hexagon (QNN/HTP) del Galaxy S26 tras compilación ahead-of-time; la i8 falla con `aot_compile_failed`.
- CPU: la variante i8 funciona en Raspberry Pi 5 con LiteRT 2.2.0.dev20260804 y XNNPACK a 4 hilos; en Pixel 8a la i8 se ejecuta en CPU con tiempos de encode 1157 ms y decode 380 ms.
- Tiempos de compilación en Pixel 8a: 25–37 s para f32 en GPU y 5.2 s para i8 en CPU.
- No cabe en GPUs de consumo de gama alta con 24 GB de VRAM en formato LiteRT únicamente; para servidores y escritorio el modelo base se distribuye en formato NeMo, no documentado en esta información.
- Opciones de despliegue documentadas: LiteRT `CompiledModel` (Android, Linux), LiteRT.js (navegador, WebGPU) y el sample oficial de reconocimiento de voz de `litert-samples`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 30.3 ms p50 por ventana de 5 s en NPU del Galaxy S26; ~2.1 s end-to-end por ventana en Pixel 8a con f32 en GPU usando el bucle stateless; 6.89 ms p50 en Raspberry Pi 5 con la i8 stateful. El throughput no se reporta de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / despliegue | Idiomas | Precisión medida | Licencia |
|---|---|---|---|---|---|
| litert-community/parakeet-tdt_ctc-0.6b-ja | 0.6B | LiteRT `.tflite`, on-device | japonés | CER 0.0000 (f32) y 0.0610 (i8) frente a NeMo en 28 ventanas | CC-BY-4.0 |
| nvidia/parakeet-tdt_ctc-0.6b-ja (modelo base) | 0.6B | NeMo (no LiteRT) | japonés | Referencia de la conversión; métricas de benchmark no disponibles aquí | No disponible en esta información |
| parakeet-tdt-0.6b-v3 (usado en el sample de LiteRT) | 0.6B | LiteRT, mismo layout de grafo | No disponible en esta información | No disponible | No disponible en esta información |

No se dispone de datos suficientes en la información proporcionada para comparar con otros motores ASR on-device (por ejemplo Whisper en LiteRT) en precisión, tamaño y latencia.

## Limitaciones y advertencias

- Solo japonés: la model card indica `language: ja`; no hay soporte multilingüe.
- Ventana fija de 5 segundos: el audio debe trocearse en ventanas `[1, 80, 500]`; las transcripciones se recomponen por ventanas, lo que puede afectar a la coherencia entre segmentos.
- La variante i8 pierde fidelidad: solo 14/28 ventanas coinciden con NeMo y el CER sube a 0.0610 frente a 0.0000 en f32.
- La variante i8 no compila en GPU Mali ni en la GPU del Galaxy S26 (`compile_failed`), y falla en la NPU Hexagon (`aot_compile_failed`); en esos dispositivos debe usarse la f32 o ejecutar la i8 en CPU.
- La ejecución en navegador con LiteRT.js 2.5.3 y WebGPU no llegó a ejecutarse en las pruebas registradas (Chromium 151, M4 Max).
- No se han probado dispositivos Tensor G5 en esta conversión; la compatibilidad con Adreno se infiere del layout del grafo del sample oficial `parakeet-tdt-0.6b-v3`.
- El tamaño de 2.4 GB de las variantes f32 limita su uso a dispositivos con suficiente almacenamiento y memoria.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución. Debe verificarse la licencia del modelo base de NVIDIA antes de producción.
- Riesgo de alucinación y errores propios de ASR en audio ruidoso, con acentos marcados o vocabulario técnico; no se documentan métricas de WER en condiciones reales.
- No es un modelo de lenguaje general: no genera texto libre, no razona ni soporta tool calling.
- Etiquetas de razonamiento (`think`) no aplicables: el modelo no es de razonamiento conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/parakeet-tdt_ctc-0.6b-ja
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Sample oficial de LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
- Ficha de compatibilidad f32: https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_f32/CARD.md
- Ficha de compatibilidad f32 stateful: https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_f32_stateful/CARD.md
- Ficha de compatibilidad i8: https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_i8/CARD.md
- Ficha de compatibilidad i8 stateful: https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_i8_stateful/CARD.md
- Repositorio edge-compat: https://github.com/john-rocky/edge-compat
