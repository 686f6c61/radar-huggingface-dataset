# litert-community/xfeat-litert

## Resumen

XFeat (Accelerated Features) es un extractor de características locales basado en CNN pura, con aproximadamente 1,5 millones de parámetros, orientado a matching de imágenes para aplicaciones de SLAM, realidad aumentada y registro de imágenes. El modelo original es de código abierto (Apache-2.0) y ha sido re-autorizado por la comunidad litert-community a un formato LiteRT (`.tflite`) nativo de GPU mediante litert_torch, con cuantización FP16 y un tamaño de solo 1,4 MB.

El modelo procesa imágenes en escala de grises de 480×640 píxeles y produce descriptores densos, logits de keypoints y un mapa de fiabilidad. Su relevancia actual radica en que permite ejecutar extracción y matching de características en dispositivos de borde — smartphones, Raspberry Pi 5 e incluso navegadores web vía WebGPU — con latencias medidas entre 4,13 ms y 32,5 ms p50 según plataforma.

La versión LiteRT está optimizada para residencia completa en GPU (72/72 nodos en un solo particionado), evitando operaciones problemáticas como GATHER_ND o tensores de más de 4 dimensiones, lo que la hace adecuada para despliegues on-device en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura (lightweight pure-CNN) para extracción de características locales |
| Parametros totales | ~1,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (xfeat_fp16.tflite, 1,4 MB); versión FP32 disponible (xfeat.tflite) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (.tflite) |

## Arquitectura y entrenamiento

XFeat es una red convolucional pura de aproximadamente 1,5 M de parámetros diseñada para extracción de características locales y matching de imágenes. La versión LiteRT ha sido re-autorizada para ser GPU-nativa: la normalización de instancia (InstanceNorm) se mueve al lado host para evitar desbordamientos en FP16 durante la reducción espacial sobre H·W, y la operación `_unfold2d(x, 8)` se sustituye por una convolución one-hot `Conv2d(1, 64, k=8, s=8)` que es exacta y se ejecuta como un único CONV_2D. El resultado es un grafo sin operaciones GATHER, SELECT, TopK ni Cast, y sin tensores de más de 4 dimensiones, lo que permite residencia completa en GPU.

El modelo original se entrenó con datos públicos de correspondencias (MegaDepth más homografías sintéticas). La entrada es `[1, 480, 640, 1]` en formato NHWC, escala de grises, con InstanceNorm aplicada en host. Las salidas, todas a resolución H/8 × W/8 (60×80), son: `feats` `[1, 64, 60, 80]` (descriptores densos), `keypoints` `[1, 65, 60, 80]` (logits de keypoints) y `heatmap` `[1, 1, 60, 80]` (fiabilidad). El NMS de keypoints, el muestreo bilineal de descriptores y el matching mutual-nearest-neighbor se ejecutan en host. No se dispone de información sobre RLHF/DPO ni sobre composición detallada del dataset de entrenamiento.

## Capacidades

- Extracción de keypoints y descriptores locales densos para matching de imágenes.
- Estima de correspondencias entre dos vistas mediante matching mutual-nearest-neighbor (umbral de coseno ≥ 0,82; se reportan 167 matches verificados entre dos vistas de la misma escena).
- Detección de keypoints con softmax por celda sobre 65 logits (64 posiciones más dustbin) multiplicado por fiabilidad, con NMS 5×5 y top-K.
- Adecuado para SLAM, realidad aumentada, registro de imágenes y reconstrucción.
- Ejecución on-device en GPU (LiteRT CompiledModel con acelerador GPU, ML Drift), NPU (QNN/HTP en Snapdragon) y CPU (XNNPACK con 4 hilos en Raspberry Pi 5).
- Ejecución en navegador mediante LiteRT.js con WebGPU (Chromium 151 sobre M4 Max).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- SLAM en dispositivos móviles: el modelo extrae keypoints y descriptores a 4,13 ms p50 en GPU de Galaxy S26 (LiteRT 2.2.0, ML Drift), lo que permite seguimiento visual en tiempo real en aplicaciones de mapeo y localización dentro de Android.
- Realidad aumentada: el matching de dos vistas con 167 correspondencias mutuas verificadas permite anclar objetos virtuales sobre superficies reales en aplicaciones AR móviles, con latencia inferior a 5 ms en GPU de smartphone.
- Registro de imágenes médicas o satelitales: los descriptores densos y el mapa de fiabilidad facilitan la alineación de pares de imágenes en pipelines de procesamiento por lotes en Raspberry Pi 5 (32,2 ms p50 con CPU XNNPACK a 4 hilos), donde no hay GPU disponible.
- Aplicaciones web de comparación de imágenes: mediante LiteRT.js 2.5.3 con WebGPU (12,7 ms p50 en Chromium 151 sobre M4 Max), se puede ejecutar matching de imágenes directamente en el navegador sin enviar datos a un servidor.
- Detección de duplicados y búsqueda visual en catálogos: el modelo genera descriptores de 64 dimensiones por celda (60×80) que pueden indexarse para recuperar imágenes visualmente similares en bases de datos de productos o documentos.
- Robótica de bajo consumo: en Raspberry Pi 5 con CPU XNNPACK (32,2 ms p50), el modelo permite navegación visual y evitación de obstáculos en robots con recursos limitados, sin necesidad de acelerador GPU.
- Verificación de integridad de documentos: el matching de keypoints entre una foto capturada y una referencia almacenada permite comprobar la autenticidad de documentos o productos mediante correspondencias geométricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay métricas tipo MMLU, HumanEval ni GSM8K, al no ser un modelo de lenguaje). Se dispone de mediciones de latencia on-device:

| Plataforma | Runtime | Backend | Latencia p50 (xfeat) | Latencia p50 (xfeat_fp16) |
|---|---|---|---|---|
| Galaxy S26 | LiteRT 2.2.0 | GPU (ML Drift) | 4,13 ms | 4,31 ms |
| Galaxy S26 | LiteRT 2.2.0 | NPU (QNN/HTP) | 607 ms | 385 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 32,2 ms | 32,5 ms |
| Chromium 151 (M4 Max) | LiteRT.js 2.5.3 | WebGPU | 12,7 ms | 12,4 ms |

Adicionalmente, en Pixel 8a con TFLite `benchmark_model` (TfLiteGpuDelegateV2, OpenCL): xfeat.tflite ejecuta 72/72 nodos en GPU y xfeat_fp16.tflite 73/73. XNNPACK rechaza ambos grafos FP16 (`failed to delegate DEPTHWISE_CONV_2D`), por lo que no hay cifra CPU utilizable con esa ruta. La salida GPU coincide con CPU/PyTorch (correlación 0,9999).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo pesa 1,4 MB en FP16, por lo que la huella de memoria es mínima y cabe en cualquier GPU moderna.
- GPU recomendadas: GPU integrada de smartphones (ML Drift de LiteRT, verificado en Galaxy S26 y Pixel 8a), GPU de Raspberry Pi 5, GPU de M4 Max vía WebGPU; no se requieren GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen; cualquier GPU consumer soporta el modelo. También funciona en CPU (Raspberry Pi 5, 32,2 ms p50) y en NPU Snapdragon (QNN/HTP, 607 ms p50 en Galaxy S26).
- Opciones de despliegue: LiteRT CompiledModel API (Android/Kotlin con `com.google.ai.edge.litert:litert:2.1.5`), TFLite Interpreter (Python, `ai_edge_litert`), TFLite `benchmark_model` con TfLiteGpuDelegateV2, LiteRT.js con WebGPU en navegador. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: 4,13 ms p50 en GPU de Galaxy S26; 12,7 ms p50 en WebGPU sobre M4 Max; 32,2 ms p50 en CPU de Raspberry Pi 5. No se proporciona throughput (imágenes por segundo) explícito, aunque a partir de las latencias p50 se puede estimar aproximadamente 240 fps en Galaxy S26 GPU y 31 fps en Raspberry Pi 5 CPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. No obstante, por categoría cabe señalar que XFeat compite con extractores de características locales clásicos como SuperPoint o ALIKED, pero no se dispone de datos de rendimiento, tamaño ni licencia de estos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo de visión para matching de imágenes; no genera texto, no razona ni soporta instrucciones en lenguaje natural.
- La entrada está fijada a 480×640 en escala de grises; imágenes de otras resoluciones o en color requieren preprocesado (resize y conversión a L) en host.
- La normalización InstanceNorm debe aplicarse en host (`(g - mean)/sqrt(var+1e-5)`); omitirla degrada la calidad de los descriptores.
- El matching mutual-nearest-neighbor, el NMS de keypoints y el muestreo bilineal se ejecutan en host, por lo que el coste total de la aplicación supera la latencia del modelo en sí.
- XNNPACK declina los grafos FP16 (fallo en DEPTHWISE_CONV_2D), por lo que en CPU se depende de kernels de referencia o de otras rutas; el rendimiento CPU medido en Raspberry Pi 5 usa LiteRT 2.2.0.dev20260804, una versión de desarrollo.
- El backend NPU (QNN/HTP) en Galaxy S26 es sustancialmente más lento que la GPU (607 ms frente a 4,13 ms p50), por lo que no se recomienda para aplicaciones de baja latencia.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y aviso de licencia. No se han identificado restricciones adicionales.
- El modelo original se entrenó con MegaDepth y homografías sintéticas; no se dispone de información sobre sesgos o dominios de imagen no cubiertos (por ejemplo, imágenes nocturnas, térmicas o de baja textura).
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero el matching puede producir correspondencias falsas en escenas repetitivas o con poca textura; el umbral de coseno (≥ 0,82) y el mapa de fiabilidad ayudan a filtrarlas.
- El modelo solo produce geometría (keypoints y descriptores); no detecta caras, identidades ni atributos personales, según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/xfeat-litert
- Registro de mediciones edge-compat (xfeat): https://github.com/john-rocky/edge-compat/blob/main/cards/xfeat__xfeat/CARD.md
- Registro de mediciones edge-compat (xfeat_fp16): https://github.com/john-rocky/edge-compat/blob/main/cards/xfeat__xfeat_fp16/CARD.md
- Aplicación de ejemplo y script de conversión (LiteRT samples): https://github.com/google-ai-edge/litert-samples
- Herramienta de medición TFLite benchmark_model: https://ai.google.dev/edge/litert/models/measurement
- Imagen de muestra (Wikimedia Commons, dominio público): https://commons.wikimedia.org/wiki/File:Lily_the_Golden_Retriever_in_the_grass.jpg
