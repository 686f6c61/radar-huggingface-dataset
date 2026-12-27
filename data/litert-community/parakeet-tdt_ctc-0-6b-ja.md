# litert-community/parakeet-tdt_ctc-0.6b-ja

## Resumen

litert-community/parakeet-tdt_ctc-0.6b-ja es una conversión a LiteRT (`.tflite`) del modelo de reconocimiento automático de voz en japonés nvidia/parakeet-tdt_ctc-0.6b-ja, orientada a inferencia totalmente en dispositivo (GPU móvil, NPU o CPU) mediante la API `CompiledModel` de LiteRT. El modelo original es un FastConformer híbrido con cabeceras TDT y CTC de 0,6B parámetros, desarrollado por NVIDIA dentro de la familia Parakeet, que transcribe audio en japonés con puntuación.

La relevancia de esta ficha radica en que permite ejecutar ASR en japonés sin conexión en teléfonos Android y placas embebidas, con latencias medidas de decenas de milisegundos por ventana de 5 segundos en un Galaxy S26 (NPU) y de 6,89 ms en una Raspberry Pi 5 con la variante int8 stateful. El paquete incluye cuatro variantes de pesos (float32 e int8, estáticas y con estado) más un `tokenizer.json` convertido desde el modelo SentencePiece de NeMo, con paridad de decodificación verificada.

La ventana de audio procesada es fija de 5 segundos (features log-mel `[1, 80, 500]`), por lo que el uso típico implica trocear el audio en ventanas de esa duración. El modelo es de solo japonés y se distribuye bajo licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido Transducer (TDT + CTC) |
| Parámetros totales | 0,6B (0,6b según el identificador del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de audio de 5 s (`[1, 80, 500]` log-mel) |
| Tipos de cuantización | float32 y int8 dynamic-range (DRQ) |
| Idiomas soportados | japonés (ja) |
| Licencia | cc-by-4.0 |
| Formato de pesos | LiteRT `.tflite` (encode/decode); `tokenizer.json` |
| Librería | litert |
| Tamaño del repositorio | 6,0 GB |
| Firma `encode` | entrada log-mel `[1, 80, 500]` f32; salida estados `[1, 1024, 63]` f32 |
| Firma `decode` | estados `[1, 1024, 63]`, tokens `[1, 64]` i32, LSTM h/c `[2, 1, 640]`; salida logits `[1, 63, 64, 3078]`, nuevas h/c |
| Vocabulario | 3072 tokens + blank (id 3072) + 5 duraciones TDT `[0, 1, 2, 3, 4]` |
| Preprocesado | 16 kHz mono, preemphasis 0.97, n_fft 512, win 25 ms, hop 10 ms, 80 bins mel, normalización media/var por feature |

## Arquitectura y entrenamiento

El modelo base es un FastConformer con cabeceras de Token-and-Duration Transducer (TDT) y CTC. La conversión a LiteRT expone la rama TDT en dos firmas: `encode` (el encoder FastConformer, que transforma features log-mel de 5 s en 63 estados de 1024 dimensiones) y `decode` (red de predicción LSTM más la red conjunta, que produce logits de 3078 dimensiones: 3072 tokens, blank y 5 duraciones). Este diseño coincide con el del ejemplo oficial de reconocimiento de voz de LiteRT para `parakeet-tdt-0.6b-v3`, de modo que el `TdtDecoder` del sample funciona sin cambios.

Existen dos variantes de grafo: una sin estado, con decodificación de 64 tokens por paso, y otra con estado, con `decode` de 4 tokens más una firma `decode_1` de un solo paso, que acelera notablemente la decodificación. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada. La conversión sí documenta fidelidad: en un test de lectura en japonés de 137 s procesado como 28 ventanas de 5 s, la variante f32 coincide exactamente con `transcribe()` de NeMo en 28/28 ventanas (CER 0,0000), mientras que la int8 coincide en 14/28 con CER 0,0610. En escritorio, la correlación de la salida de `encode` frente a NeMo fp32 es 1,000 (diferencia máxima absoluta 1,6e-05); en GPU del Pixel 8a con f32, la correlación es 0,9999 (diferencia máxima 0,07).

## Capacidades

- Reconocimiento automático de voz en japonés con puntuación, en modo offline y en dispositivo.
- Transducción TDT con modelado explícito de duraciones `[0, 1, 2, 3, 4]`, lo que reduce emisiones de blank y pasos de decodificación.
- Cabecera CTC disponible en el modelo base (la conversión expone la rama TDT).
- Procesamiento por ventanas fijas de 5 segundos con features log-mel.
- Ejecución en GPU móvil (ML Drift/OpenCL), NPU Hexagon (QNN/HTP mediante compilación ahead-of-time) y CPU (XNNPACK), con LiteRT y LiteRT.js.
- Compatibilidad directa con el `TdtDecoder` del sample oficial de LiteRT.
- Decodificación greedy verificada con paridad exacta frente a NeMo en la variante f32.
- No dispone de capacidades de visión, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Dictado y transcripción en aplicaciones Android sin conexión: el modelo cabe en el dispositivo y, con la variante f32 en la GPU del Pixel 8a, transcribe más rápido que en tiempo real por ventana de 5 s; la variante i8 en CPU de Raspberry Pi 5 logra 6,89 ms p50 por ventana stateful, adecuado para asistentes de voz locales.
- Subtitulado y actas de reuniones en japonés: troceando el audio en ventanas de 5 s y encadenando el decodificador TDT se obtiene texto con puntuación, útil en herramientas de notas que no pueden enviar audio a la nube por privacidad.
- Atención al cliente telefónica en japonés: la ejecución en NPU (30,3 ms p50 en Galaxy S26 con QNN/HTP) permite reconocimiento de baja latencia en centros de llamadas con requisitos de soberanía de datos.
- Dispositivos IoT y robótica con Raspberry Pi: la variante i8 stateful sobre CPU/XNNPACK con 4 hilos (6,89 ms p50 por ventana) habilita comandos de voz locales en placas de bajo coste.
- Transcripción de archivos históricos o de archivo en japonés: el modelo base reporta CER 6,4 en JSUT basic5000, 7,1 en Common Voice 8 y 9,0 en TEDxJP-10K, cifras razonables para archivado masivo en local.
- Evaluación y prototipado en navegador: existe soporte de LiteRT.js con WebGPU, aunque las pruebas registradas con Chromium 151 en M4 Max no llegaron a ejecutarse; sirve como vía de integración para demos web una vez resuelto el despliegue.
- Integración en pipelines de accesibilidad: transcripción en tiempo real de voz a texto en aplicaciones de ayuda a personas con discapacidad auditiva, con procesamiento local y sin dependencia de red.

## Benchmarks y rendimiento

Calidad del modelo base (NeMo, según la model card de `nvidia/parakeet-tdt_ctc-0.6b-ja`):

| Conjunto | CER |
|---|---|
| JSUT basic5000 | 6,4 |
| Common Voice 8 | 7,1 |
| TEDxJP-10K | 9,0 |

Fidelidad de la conversión LiteRT frente a NeMo (test de 137 s, 28 ventanas de 5 s):

| Variante | Ventanas idénticas a NeMo | CER frente a NeMo |
|---|---|---|
| f32 | 28/28 | 0,0000 |
| i8 (DRQ) | 14/28 | 0,0610 |

Rendimiento medido en dispositivo (edge-compat, ventana de 5 s):

| Variante | Dispositivo / runtime | Latencia p50 | Estado |
|---|---|---|---|
| f32 | Galaxy S26, LiteRT 2.2.0, GPU (ML Drift) | 63,6 ms | OK (2026-08-27) |
| f32 | Galaxy S26, LiteRT 2.2.0, NPU (QNN/HTP) | 30,3 ms | OK (2026-08-27) |
| f32 | Chromium 151 en M4 Max, LiteRT.js 2.5.3, WebGPU | no ejecutado | No ejecutado (2026-08-13) |
| f32 stateful | Galaxy S26, GPU (ML Drift) | 63,0 ms | OK (2026-08-27) |
| f32 stateful | Galaxy S26, NPU (QNN/HTP) | 30,3 ms | OK (2026-08-27) |
| i8 | Galaxy S26, GPU (ML Drift) | no ejecutado | `compile_failed` (2026-08-27) |
| i8 | Galaxy S26, NPU (QNN/HTP) | no ejecutado | `aot_compile_failed` (2026-08-27) |
| i8 | Raspberry Pi 5, LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 110 ms | OK (2026-08-31) |
| i8 stateful | Raspberry Pi 5, CPU/XNNPACK 4 hilos | 6,89 ms | OK (2026-08-31) |
| i8 stateful | Galaxy S26, GPU / NPU | no ejecutado | fallo de compilación (2026-08-27) |

## Requisitos de hardware

- Tamaño de pesos: 2,4 GB por variante float32 y 608 MB por variante int8 (más 0,5 MB de tokenizer).
- Memoria: la variante int8 (608 MB) es la única realista para móviles de gama media y Raspberry Pi; la f32 requiere al menos ~2,4 GB de memoria disponible para los pesos, más buffers de activación.
- GPU recomendadas: GPU móviles compatibles con ML Drift/OpenCL (Mali-G715 en Pixel 8a, Adreno en Galaxy S26 con Snapdragon 8 Elite Gen 5). En Pixel 8a la f32 delega completamente (1862/1862 y 2083/2083 nodos en `LITERT_CL`).
- NPU: Hexagon (QNN/HTP) en Galaxy S26 mediante compilación ahead-of-time, con 30,3 ms p50 en f32.
- CPU: XNNPACK en Raspberry Pi 5 con 4 hilos; la i8 stateful alcanza 6,89 ms p50.
- Limitación conocida: la variante i8 falla al compilar en GPU Mali (`Unable to parse bc coord for BATCH axis` en el codegen OpenCL de ML Drift; reproducido en LiteRT 2.1.3 y 2.1.5) y también en la GPU Adreno del Galaxy S26; en Pixel 8a la i8 se ejecuta correctamente en CPU.
- Despliegue: LiteRT `CompiledModel` (Android), LiteRT.js con WebGPU (navegador, sin ejecución verificada en Chromium 151 sobre M4 Max), y CPU/XNNPACK en Linux embebido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de ASR en `.tflite`.
- Latencia: entre 6,89 ms y 110 ms p50 por ventana de 5 s según variante y dispositivo; con la variante f32 en GPU del Pixel 8a la transcripción es más rápida que el tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/parakeet-tdt_ctc-0.6b-ja | ASR japonés, LiteRT `.tflite` | 0,6B | Ventana fija de 5 s | CC BY 4.0 | Hugging Face (213 descargas) |
| nvidia/parakeet-tdt_ctc-0.6b-ja (base) | ASR japonés, NeMo/PyTorch | 0,6B | no disponible en la información | no disponible en la información | Hugging Face (modelo base) |
| nvidia/parakeet-tdt-0.6b-v3 | ASR, LiteRT, multilingüe | 0,6B | igual layout encode/decode | no disponible en la información | Hugging Face; usado en el sample oficial de LiteRT |

No se han publicado resultados de benchmarks de otros modelos comparables en la información disponible. La única comparación cuantitativa documentada es la fidelidad frente a NeMo (CER 0,0000 en f32 y 0,0610 en i8 sobre el test de 137 s).

## Limitaciones y advertencias

- El modelo es exclusivamente japonés; no cubre otros idiomas.
- Ventana fija de 5 segundos: el audio más largo debe trocearse en ventanas, con riesgo de cortes en palabras si no se solapan.
- La variante int8 pierde fidelidad frente a NeMo (CER 0,0610, 14/28 ventanas idénticas), mientras que la f32 es exacta.
- La variante i8 no compila en GPU Mali ni en la GPU Adreno medida; requiere CPU o revisión del codegen.
- La variante f32 no se ha ejecutado en navegador con WebGPU (`did not run`).
- Tensor G5 no fue probado en esta conversión.
- Riesgo de alucinación inherente a los modelos ASR en audio ruidoso o con acentos no representados; no se han publicado análisis de sesgo lingüístico en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario conservar la referencia a litert-community y a NVIDIA como origen del modelo base.
- El repositorio ocupa 6,0 GB por incluir las cuatro variantes; en producción conviene descargar solo el archivo `.tflite` necesario.
- El modelo base (NeMo) y el convertido difieren en formato y runtime; no es sustituible directamente en pipelines de PyTorch sin adaptar la carga.

## Enlaces

- https://huggingface.co/litert-community/parakeet-tdt_ctc-0.6b-ja
- https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
- https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_f32/CARD.md
- https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_f32_stateful/CARD.md
- https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_i8/CARD.md
- https://github.com/john-rocky/edge-compat/blob/main/cards/parakeet-tdt_ctc-0.6b-ja__parakeet_tdt_ctc_0.6b_ja_5s_i8_stateful/CARD.md
