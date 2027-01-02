# amircolab5/NAFNet-GoPro-width32-LiteRT

## Resumen

NAFNet-GoPro-width32 en formato LiteRT es una conversión optimizada para dispositivos del modelo NAFNet (Nonlinear Activation Free Network, ECCV 2022) de Megvii Research, especializado en restauración de imagen y, en esta variante, en eliminación de desenfoque de movimiento (motion deblurring). El modelo original es una U-Net compuesta por bloques NAF sin funciones de activación, lo que produce una CNN limpia y adecuada para aceleración en GPU. Esta versión ha sido reautorizada numéricamente para ejecutarse íntegramente en la GPU `CompiledModel` (ML Drift) de LiteRT en Android.

La relevancia de esta ficha radica en que demuestra una conversión on-device completamente fiel al modelo PyTorch original (correlación 1.000000), con un tamaño de 38 MB en fp16 y 2179/2179 nodos residentes en GPU. Se han publicado mediciones en varios dispositivos: Galaxy S26 (30,9 ms p50 en GPU y 18,6 ms p50 en NPU Hexagon), Raspberry Pi 5 (821 ms p50 en CPU/XNNPACK con 4 hilos) y navegador Chromium con WebGPU (20,8 ms p50). El modelo es relevante ahora porque muestra que las técnicas de restauración de imagen de investigación pueden llevarse a producción en dispositivos móviles sin pérdida numérica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NAFNet (U-Net con NAFBlocks, sin funciones de activación, CNN fully convolutional) |
| Parámetros totales | no disponible (variante width32; tamaño de artefacto 38 MB en fp16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 256×256 RGB NCHW) |
| Tipos de cuantización | fp16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`nafnet_fp16.tflite`) |

## Arquitectura y entrenamiento

NAFNet es una U-Net con bloques NAF (Nonlinear Activation Free) que eliminan por completo las funciones de activación; sustituyen la activación por SimpleGate (multiplicación por partición de canales). En esta variante GoPro-width32, el modelo está entrenado para eliminación de desenfoque de movimiento. La conversión a LiteRT se realizó con litert-torch y requirió tres reautorizaciones numéricamente exactas para que la GPU pudiera ejecutar el grafo completo: `LayerNorm2d` reescrito como LayerNorm por canal segura en fp16 (las reducciones `Σ_c x` y `Σ_c (x−μ)²` alcanzan ~15M y desbordan fp16, por lo que se calcula en dominio escalado `x/128`), `AdaptiveAvgPool2d(1)` en el Simplified Channel Attention reescrito como dos medias de eje único, y el upsample `Conv2d(1×1)+PixelShuffle(2)` como `Conv2d` más depth-to-space `ZeroStuffConvT2d`. El resultado son 2179/2179 nodos en GPU, ningún operador prohibido, tensores ≤4D y correlación TFLite-vs-PyTorch de 1,0.

No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo pasos de RLHF o DPO (no aplica o no disponible en este tipo de modelo de restauración de imagen). El modelo base es `megvii-research/NAFNet`.

## Capacidades

- Restauración de imagen y eliminación de desenfoque de movimiento (motion deblurring) sobre entradas RGB de 256×256 (cualquier tamaño múltiplo de 16 en la arquitectura).
- Inferencia totalmente en GPU en Android mediante `CompiledModel` (ML Drift) y en NPU Hexagon v81 (QNN/HTP).
- Inferencia en navegador con WebGPU mediante LiteRT.js.
- Inferencia en CPU/XNNPACK en Raspberry Pi 5 (con limitaciones: XNNPACK rechaza los grafos fp16 y cae a kernels de referencia en algunos backend).
- Pipeline `image-to-image` compatible con la librería LiteRT / TFLite.
- No dispone de capacidades de texto, visión-de-lenguaje, tool calling ni agentes; es un modelo puramente de imagen a imagen.
- Reautorización numéricamente exacta que mantiene correlación 1.0 con el modelo PyTorch original.

## Casos de uso

- **Restauración de fotos en aplicaciones móviles Android**: el modelo se integra mediante `CompiledModel` con acelerador GPU (30,9 ms p50 en Galaxy S26) o NPU (18,6 ms p50) para eliminar desenfoque de movimiento en fotos capturadas por el usuario, con un tamaño de artefacto de solo 38 MB en fp16 que cabe en el APK.
- **Preprocesado en pipelines de video en tiempo real**: con 18,6 ms p50 por fotograma en NPU (≈53 FPS), puede aplicarse a flujos de cámara en dispositivos de gama alta para estabilización o mejora de nitidez antes de la codificación.
- **Edición de imagen en navegador sin servidor**: a través de LiteRT.js con WebGPU (20,8 ms p50 en M4 Max con Chromium 151), permite ofrecer deblurring on-device en una aplicación web sin enviar imágenes a la nube.
- **Procesado en dispositivos embebidos (Raspberry Pi 5)**: con 821 ms p50 en CPU/XNNPACK con 4 hilos, es viable para aplicaciones de bajo volumen como cámaras de vigilancia o sistemas de inspección que requieran restauración offline.
- **Aplicaciones de fotografía médica o científica**: como módulo de preprocesado para reducir desenfoque de movimiento en capturas antes de análisis posteriores, aprovechando que el modelo es fully convolutional y admite entradas de tamaño múltiplo de 16.
- **Pipeline de reentrenamiento o fine-tuning edge**: al ser un artefacto LiteRT con reautorización exacta, sirve como plantilla (recipe reproducible con litert-torch) para portar otros modelos de restauración a GPU/NPU de dispositivos.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (p50, un acelerador por proceso, 5 runs de calentamiento + N=50, estado térmico NONE):

| Runtime / Backend | Dispositivo | Latencia p50 | Carga | Notas |
|---|---|---|---|---|
| LiteRT `CompiledModel` GPU (ML Drift) | Galaxy S26 (Snapdragon 8 Elite Gen 5) | 30,89 ms (min 30,04) | 1840 ms | 1.66x más lento que NPU |
| LiteRT `CompiledModel` NPU (QNN/HTP Hexagon v81) | Galaxy S26 | 18,58 ms (min 18,07) | 204 ms | Compilación inicial JIT 88 s |
| LiteRT `CompiledModel` GPU (ML Drift) | Galaxy S26 | 30,9 ms p50 | — | Datos edge-compat |
| LiteRT `CompiledModel` NPU (QNN/HTP) | Galaxy S26 | 18,6 ms p50 | — | Datos edge-compat |
| LiteRT 2.2.0.dev20260804 CPU/XNNPACK (4 hilos) | Raspberry Pi 5 | 821 ms p50 | — | — |
| LiteRT.js 2.5.3 WebGPU | Chromium 151, M4 Max | 20,8 ms p50 | — | Salida coincide con CPU |
| LiteRT `CompiledModel` GPU (`LITERT_CL`) | Pixel 8a (Tensor G3) | runs (verificado) | — | 2179/2179 nodos en GPU |
| TFLite `benchmark_model` GPU (`TfLiteGpuDelegateV2`) | Pixel 8a | runs (más lento que `LITERT_CL`) | — | Delegado OpenCL clásico |
| TFLite `benchmark_model` CPU (XNNPACK, 4 hilos) | Pixel 8a | no usable | — | XNNPACK declina el grafo fp16 |

Precisión numérica: correlación device-vs-PyTorch 1.000000 y tflite-vs-torch 1.0.

## Requisitos de hardware

- **Tamaño en disco / memoria**: 38 MB en fp16; adecuado para dispositivos con memoria muy limitada.
- **Android con GPU**: cualquier terminal con soporte de GPU delegate de LiteRT / OpenCL (Pixel 8a con Tensor G3 verificado; Galaxy S26 con Adreno verificado).
- **Android con NPU**: Galaxy S26 con Snapdragon 8 Elite Gen 5 (Hexagon v81) verificado; requiere QNN/HTP y compilación JIT inicial de 88 s por primera carga.
- **Raspberry Pi 5 (CPU)**: funciona con XNNPACK a 4 hilos (~821 ms por inferencia).
- **Navegador**: WebGPU en Chromium 151 sobre Apple M4 Max (~20,8 ms).
- **GPU de escritorio**: no se han publicado datos específicos de A100, H100 o RTX 4090; la ejecución esperada sería en CPU/GPU con `ai_edge_litert` o mediante el modelo PyTorch base.
- **Opciones de despliegue**: LiteRT `CompiledModel` (Kotlin/Java), LiteRT `Interpreter` (Python), TFLite `benchmark_model`, LiteRT.js (WebGPU), `TfLiteGpuDelegateV2`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican al ser un modelo de imagen).
- **Latencia y throughput**: ver tabla de benchmarks. En NPU: 18,58 ms p50 (≈53,8 inferencias/s) sobre Galaxy S26. En GPU: 30,89 ms p50 (≈32,4 inferencias/s). En Raspberry Pi 5: 821 ms p50 (≈1,2 inferencias/s).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de restauración on-device en la información disponible. Se indica "no disponible".

## Limitaciones y advertencias

- **Tamaño de entrada fijo en la práctica**: la exportación se hizo a 256×256; aunque la arquitectura admite múltiplos de 16, no hay validación publicada para otras resoluciones.
- **Precisión fp16**: los tensores fp16 pueden desbordar en reducciones de LayerNorm; la reautorización lo mitiga, pero cualquier modificación del grafo debe respetar el dominio escalado `x/128`. El delegado Mali calcula siempre en fp16 independientemente del dtype del modelo.
- **XNNPACK puede rechazar el grafo**: en CPU, XNNPACK declina `DEPTHWISE_CONV_2D` en grafos fp16, por lo que la inferencia CPU no es fiable en todos los dispositivos (en Raspberry Pi 5 se midió, pero en Pixel 8a no fue usable).
- **Compilación JIT inicial en NPU**: 88 s la primera vez en Galaxy S26; las cargas posteriores usan caché (204 ms).
- **Licencia MIT**: permite uso comercial, modificación y redistribución, manteniendo el aviso de copyright.
- **Riesgo de artefactos**: el autor señala que sin la reautorización fp16-safe aparecen artefactos de cuadrícula en el delegado Mali. Ejecutar el artefacto fuera de LiteRT puede exponer estos artefactos.
- **Modelo específico de cámara**: NAFNet-GoPro-width32 está entrenado para motion deblurring sobre el dataset GoPro; no se garantiza rendimiento en otros tipos de degradación (ruido, compresión JPEG, baja iluminación).
- **Idiomas**: no aplica (modelo de imagen), pero no dispone de capacidades de lenguaje.
- **No hay datos de sesgo** publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amircolab5/NAFNet-GoPro-width32-LiteRT
- Modelo base: https://github.com/megvii-research/NAFNet
- Repositorio de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/nafnet-gopro-width32/CARD.md
- Guía NPU: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android
- Ejemplo Android oficial (LiteRT samples): https://github.com/google-ai-edge/litert-samples (ruta `compiled_model_api/image_restoration`)
- Documentación `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
