# litert-community/wav2vec2-keyword-spotting

## Resumen

`litert-community/wav2vec2-keyword-spotting` es una conversión a LiteRT (formato `.tflite`) del modelo `superb/wav2vec2-base-superb-ks`, un clasificador de palabras clave (keyword spotting) basado en wav2vec2-base y entrenado sobre el corpus Speech Commands. Lo publica la comunidad `litert-community` dentro del ecosistema de Google AI Edge, con el objetivo de ejecutar la inferencia íntegramente en dispositivo (GPU, NPU o CPU) sin depender de la nube.

El modelo recibe un segundo de audio mono a 16 kHz en bruto (waveform en `[-1, 1]`, `[1, 16000]`) y devuelve 12 logits correspondientes a las etiquetas `yes`, `no`, `up`, `down`, `left`, `right`, `on`, `off`, `stop`, `go`, `_unknown_` y `_silence_`. La conversión se ha troceado en dos grafos (`w2v2_frontend_fp16.tflite` de 9 MB y `w2v2_head_fp16.tflite` de 181 MB) porque el grafo completo, de 1008 nodos, supera el límite de compilación de shaders de las GPU Mali.

Su relevancia radica en que demuestra un pipeline de audio completamente ejecutable en el delegado GPU de `CompiledModel` (LITERT_CL), sin paso de mel ni FFT y sin fallback a CPU, con latencias de milisegundos en móvil de gama alta y en navegador vía WebGPU. La licencia Apache-2.0 y el tamaño del repositorio (0,2 GB) facilitan su integración en aplicaciones Android y en prototipos web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer encoder de 12 capas con extractor de características convolucional 1D) |
| Parametros totales | no disponible (el repositorio ocupa 0,2 GB en dos grafos fp16: 9 MB frontend + 181 MB head) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio fija de 1 segundo (16000 muestras a 16 kHz → 49 frames de 768 dimensiones) |
| Tipos de cuantizacion | fp16 (grafos `w2v2_frontend_fp16.tflite` y `w2v2_head_fp16.tflite`) |
| Idiomas soportados | no disponible (etiquetas de Speech Commands en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`) |

## Arquitectura y entrenamiento

El modelo deriva de `superb/wav2vec2-base-superb-ks`, un checkpoint de wav2vec2-base afinado para la tarea SUPERB de keyword spotting sobre Speech Commands. La arquitectura original consta de un extractor de características convolucional (7 convoluciones 1D con stride y GroupNorm) seguido de proyección de características, 12 capas de transformer con embeddings posicionales convolucionales, suma ponderada de las 13 salidas ocultas (`use_weighted_layer_sum`), proyector, mean-pooling y clasificador lineal de 12 clases. El checkpoint usa `do_normalize=False`, por lo que el waveform en bruto se introduce directamente.

La conversión a LiteRT se ha realizado con `litert-torch` (paridad de correlación 1,0 frente al original) aplicando varias reescrituras para hacer el grafo compatible con el delegado GPU: GELU estándar reemplazado por tanh-GELU, GroupNorm convertido a GN4D, fusión de `weight_norm` en la convolución posicional, eliminación de `create_bidirectional_mask` y acumulación incremental de la suma ponderada de capas con constantes `softmax(layer_weights)` precalculadas. Como el grafo completo (1008 nodos) excede el límite de compilación de shaders Mali, se divide en dos subgrafos: frontend (134/134 nodos en LITERT_CL) y head (893/893 nodos en LITERT_CL). No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de audio en 12 etiquetas de Speech Commands: `yes`, `no`, `up`, `down`, `left`, `right`, `on`, `off`, `stop`, `go`, `_unknown_`, `_silence_`.
- Inferencia sobre waveform en bruto a 16 kHz, sin extracción de mel ni FFT.
- Ejecución completamente en dispositivo en GPU mediante el delegado `CompiledModel` de LiteRT (LITERT_CL), también en NPU (QNN/HTP) y CPU con XNNPACK.
- Ejecución en navegador vía LiteRT.js y WebGPU (Chromium 151 sobre M4 Max).
- Paridad numérica con la ejecución en CPU: correlación de logits 0,9995 entre dispositivo y CPU.
- Sin soporte de tool calling, agentes, generación de texto ni capacidades multilingües más allá de las etiquetas en inglés.

## Casos de uso

- Activación por voz en dispositivos móviles: el modelo procesa una ventana fija de 1 segundo a 16 kHz en 5,29 ms p50 en GPU (Galaxy S26) o 9,20 ms p50 en NPU, lo que permite detección de palabras clave en tiempo real sin conexión.
- Asistentes de voz locales en Android: integración mediante `CompiledModel` en Kotlin con los dos grafos (`frontend` y `head`) y `Accelerator.GPU`, usando el sample `compiled_model_api/audio_classification` de `google-ai-edge/litert-samples`.
- Aplicaciones IoT y edge computing: en Raspberry Pi 5 con CPU/XNNPACK a 4 hilos se obtiene 106 ms p50, suficiente para un bucle de clasificación continuo en un dispositivo embebido sin acelerador dedicado.
- Aplicaciones web sin backend: ejecución con LiteRT.js 2.5.3 y WebGPU sobre Chromium 151 en M4 Max con 3,37 ms p50 (frontend y head son 12,2 ms p50), con salida idéntica a CPU, lo que permite prototipar interfaces de voz directamente en el navegador.
- Control por comandos en sistemas embebidos y robótica sencilla: las 12 etiquetas (`up`, `down`, `left`, `right`, `on`, `off`, `stop`, `go`) permiten mapear gestos verbales a acciones discretas sin modelo de reconocimiento de voz completo.
- Investigación y evaluación de pipelines on-device: el repositorio `john-rocky/edge-compat` publica mediciones por dispositivo (Galaxy S26, Pixel 8a, Raspberry Pi 5, Chromium/WebGPU) que sirven como referencia para comparar delegados y backends.
- Filtrado previo de audio en cadenas ASR: el modelo puede actuar como etapa de detección de activación para decidir si vale la pena invocar un sistema de reconocimiento de voz más pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (accuracy sobre Speech Commands, etc.) en la información disponible. La model card solo reporta verificación funcional y métricas de latencia:

| Dispositivo / runtime | Backend | Latencia p50 (frontend) | Latencia p50 (head) |
|---|---|---|---|
| Galaxy S26 · LiteRT 2.2.0 | GPU (ML Drift) | 5,29 ms | 9,20 ms |
| Galaxy S26 · LiteRT 2.2.0 | NPU (QNN/HTP) | did not run (`invoke_failed`) | 5,67 ms |
| Raspberry Pi 5 · LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 106 ms | 106 ms |
| Chromium 151 en M4 Max · LiteRT.js 2.5.3 | WebGPU | 3,37 ms | 12,2 ms |

Resultados adicionales: 10/10 palabras clave correctas en habla real y correlación de logits dispositivo vs. CPU de 0,9995. En Pixel 8a (Tensor G3) con `benchmark_model` + `TfLiteGpuDelegateV2`, el frontend ejecuta 134/134 nodos en GPU y la head 52/893 nodos en GPU (el resto cae a CPU en ese delegado).

## Requisitos de hardware

- VRAM/RAM: los grafos pesan 9 MB (frontend) y 181 MB (head) en fp16; es viable en dispositivos con poca memoria, como un Raspberry Pi 5 o un móvil de gama media.
- GPU recomendadas: válido en GPU de móvil con soporte LITERT_CL (Pixel 8a con Tensor G3, Galaxy S26 con ML Drift); en navegador, WebGPU en Apple M4 Max.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de ~200 MB en fp16, cabe sin problemas en cualquier GPU de consumo con WebGPU o delegado equivalente.
- Opciones de despliegue: LiteRT (`CompiledModel` en Android/Kotlin), `ai-edge-litert` Interpreter en Python para escritorio, LiteRT.js + WebGPU en navegador. También se ha probado con el `benchmark_model` de TFLite usando `TfLiteGpuDelegateV2`.
- Latencia y throughput: 3,37–12,2 ms p50 en GPU/NPU de móvil y navegador; 106 ms p50 en Raspberry Pi 5 CPU. No se ha publicado throughput sostenido.
- Limitación conocida: en Galaxy S26 con NPU QNN/HTP el frontend no ejecuta (`invoke_failed`); el grafo completo tampoco compila en shaders Mali y requiere el split frontend/head.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto / ventana | Licencia | Ejecución on-device |
|---|---|---|---|---|---|
| `litert-community/wav2vec2-keyword-spotting` | TFLite / LiteRT (fp16) | no disponible (repo 0,2 GB en 2 grafos) | audio fijo de 1 s a 16 kHz | Apache-2.0 | GPU (LITERT_CL), NPU, CPU, WebGPU |
| `superb/wav2vec2-base-superb-ks` (modelo base) | PyTorch (safetensors) | wav2vec2-base (~95 M, no confirmado en la información) | audio fijo de 1 s a 16 kHz | Apache-2.0 | Requiere conversión a LiteRT/ONNX |
| Otros modelos de keyword spotting (p. ej. CNN de Speech Commands) | TFLite / Keras | no disponible | audio fijo de 1 s | Apache-2.0 (variable) | CPU/GPU básica |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija de 1 segundo a 16 kHz; audios más largos deben trocearse manualmente y audios más cortos se rellenan con ceros (según el ejemplo de la model card).
- Solo 12 etiquetas cerradas (`yes`, `no`, `up`, `down`, `left`, `right`, `on`, `off`, `stop`, `go`, `_unknown_`, `_silence_`), en inglés; no es un sistema de reconocimiento de voz general.
- La etiqueta `_unknown_` no distingue entre palabras fuera del vocabulario; el modelo no genera transcripción.
- El modelo base está entrenado en Speech Commands, con posibles sesgos de acento, género, ruido y entorno de grabación no reflejados en la información disponible.
- La conversión usa `do_normalize=False`; introducir audio con normalización distinta a `[-1, 1]` a 16 kHz puede degradar la salida.
- En Galaxy S26 con NPU QNN/HTP el frontend falla con `invoke_failed`; es necesario un fallback a GPU/CPU.
- El grafo completo no compila en shaders Mali: es obligatorio usar la arquitectura split `frontend + head`.
- La head pesa 181 MB; en Android debe copiarse a `filesDir` (por ejemplo, con `install_to_device.sh`), lo que afecta al tamaño de la APK y al primer arranque.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el origen de los datos de Speech Commands para usos sensibles.
- Riesgo de alucinación no aplicable (es un clasificador, no un modelo generativo); sin embargo, puede producir clasificaciones erróneas con audio fuera de distribución.
- Sin métricas de precisión publicadas en la información disponible; no se puede garantizar un umbral de rendimiento sin evaluar en el propio caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/wav2vec2-keyword-spotting
- Modelo base: https://huggingface.co/superb/wav2vec2-base-superb-ks
- LiteRT (documentación): https://ai.google.dev/edge/litert
- Herramienta de medición LiteRT/TFLite: https://ai.google.dev/edge/litert/models/measurement
- Registro de mediciones edge-compat (frontend): https://github.com/john-rocky/edge-compat/blob/main/cards/wav2vec2-keyword-spotting__w2v2_frontend_fp16/CARD.md
- Registro de mediciones edge-compat (head): https://github.com/john-rocky/edge-compat/blob/main/cards/wav2vec2-keyword-spotting__w2v2_head_fp16/CARD.md
- Repositorio oficial de samples LiteRT (Android, `compiled_model_api/audio_classification`): https://github.com/google-ai-edge/litert-samples
