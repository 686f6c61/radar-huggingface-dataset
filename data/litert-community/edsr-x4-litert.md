# litert-community/EDSR-x4-LiteRT

## Resumen
EDSR-x4-LiteRT es una implementación optimizada para dispositivos móviles del modelo EDSR (Enhanced Deep Super-Resolution), una red neuronal convolucional para superresolución de imágenes con factor de escala ×4. Desarrollado por litert-community a partir de los pesos originales de eugenesiow/edsr-base (entrenados sobre DIV2K), el modelo se distribuye en formato LiteRT/TFLite con 7,7 MB de peso, pensado para inferencia completamente en GPU o NPU en Android, navegador o Raspberry Pi.

El modelo soluciona el cuello de botella clásico de la superresolución en dispositivos: la capa PixelShuffle produce reshapes de rango 5/6 que los delegados GPU móviles (como Mali) rechazan. La conversión reescribe exactamente PixelShuffle(r) como una ConvTranspose2d agrupada con pesos fijos y luego la transforma en ZeroStuffConvT2d, consiguiendo que el 68/68 del grafo se ejecute en el delegado GPU sin fallback a CPU.

Es relevante ahora porque es el primer modelo de superresolución del zoo litert-community y demuestra una latencia de 12,09 ms en NPU Hexagon (Samsung Galaxy S26) y 31,35 ms en GPU Adreno, junto con 31,7 ms en WebGPU en un M4 Max, lo que habilita ampliación de imagen en tiempo real en móvil y navegador.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | EDSR-baseline (CNN con 16 bloques residuales sin BatchNorm) + sub-pixel upsampler (PixelShuffle reescrito como ZeroStuffConvT2d) |
| Parámetros totales | no disponible (tamaño del fichero: 7,7 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (imagen de entrada fija de 128×128 px; salida 512×512 px) |
| Tipos de cuantización | no disponible (pesos distribuidos como TFLite/LiteRT; relación base_model_relation: quantized) |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`edsr.tflite`) |

## Arquitectura y entrenamiento
EDSR-baseline es una red puramente convolucional compuesta por 16 bloques residuales sin normalización por lotes, seguida de un upsampler sub-píxel que escala la imagen ×4. Los pesos provienen de eugenesiow/edsr-base (super-image, Apache-2.0), entrenado sobre DIV2K siguiendo el paper original EDSR (arXiv:1707.02921, CVPR 2017 winner). No se documenta en la información disponible el número exacto de tokens (no aplica al ser imágenes), la composición del dataset ni el uso de RLHF/DPO, que no corresponden a este tipo de modelo.

La innovación técnica principal es la conversión del grafo para GPU móvil: PixelShuffle(r) se reformula como una ConvTranspose2d agrupada de identidad con pesos fijos (equivalencia exacta), y esta se convierte con ZeroStuffConvT2d (upsample nearest + máscara stride zero-stuff + convolución invertida). El resultado es 68/68 nodos en el delegado GPU con una única partición y una correlación de 0,999946 en dispositivo respecto a la referencia, y correlación 1,0 frente a PyTorch en CPU. La conversión se realizó con litert-torch mediante el script build_edsr.py.

## Capacidades
- Superresolución de imagen ×4: entrada RGB de 128×128 px en formato NCHW con valores normalizados (x/255) y salida RGB de 512×512 px en rango 0–1 (requiere clamp y multiplicar por 255).
- Generación de detalle nítido en texturas (pelo, bigotes, ojos) frente a la interpolación bicúbica.
- Ejecución completamente en GPU LiteRT `CompiledModel` sin fallback a CPU; soporte adicional de NPU Hexagon y CPU con XNNPACK.
- Ejecución en navegador vía LiteRT.js con WebGPU.
- Inferencia en tiempo real en móvil (12,09 ms medianos en NPU Hexagon v81; 31,35 ms en GPU Adreno).
- No soporta tool calling, agentes, capacidades conversacionales ni multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- **Mejora de fotografías en dispositivos Android**: la app carga el `.tflite` en LiteRT `CompiledModel` con acelerador GPU y amplía una imagen 128×128 a 512×512 en ~31 ms en Adreno o ~12 ms en Hexagon, ofreciendo vista previa en tiempo real sin enviar la imagen a la nube.
- **Zoom en apps de cámara o galería**: al visualizar una miniatura o un recorte de baja resolución, el modelo puede sustituir el escalado bicúbico por EDSR ×4 para obtener detalle nítido en el instante de la ampliación.
- **Mejora de miniaturas y previsualizaciones en navegador**: integrado vía LiteRT.js con WebGPU (31,7 ms p50 en un M4 Max), permite ampliar miniaturas subidas por usuarios antes de mostrarlas, sin backend.
- **Restauración de documentos escaneados de baja resolución en Raspberry Pi**: en un Pi 5 con XNNPACK y 4 hilos, procesa cuadros de 128×128 en ~1 s, adecuado para lotes offline de digitalización en el borde.
- **Upscaling previo a modelos de visión artificial**: como paso de preprocesado para detección o segmentación donde las imágenes de entrada son de baja calidad, mejorando la fiabilidad de los detectores posteriores.
- **Optimización de ancho de banda en transmisión de imágenes**: enviar miniaturas de 128×128 desde un dispositivo con conectividad limitada y reconstruir a 512×512 en el receptor (móvil o navegador) localmente.
- **Aplicaciones de realidad aumentada o visores**: insertar el `.tflite` en el pipeline de cámara para ampliar texturas en vivo aprovechando la latencia de 12 ms en NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad perceptual (PSNR/SSIM) en la información disponible. Los datos de rendimiento en dispositivo son:

| Escenario | Backend | Latencia (p50) | Notas |
|---|---|---|---|
| Raspberry Pi 5 Model B Rev 1.1 (8 GB) | CPU / XNNPACK, 4 hilos | 1.015,9 ms (rango 1.012,3–1.021,4 ms) | 150 ejecuciones, memoria pico 766 MB, sin throttling |
| Navegador Chromium 151 en M4 Max | LiteRT.js 2.5.3 / WebGPU | 31,7 ms | Salida coincide con CPU |
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | NPU | 12,09 ms mediana / 11,71 ms mínimo | Carga 110 ms; 50 ejecuciones tras 5 de calentamiento; headroom 0,69 |
| Samsung Galaxy S26 | GPU Adreno | 31,35 ms mediana / 29,78 ms mínimo | Carga 617 ms |

| Runtime | Backend | Grafo en GPU |
|---|---|---|
| LiteRT `CompiledModel` (`LITERT_CL`) | GPU | 68 / 68 |
| TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 68 / 68 |
| TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | — |

## Requisitos de hardware
- VRAM/RAM: el fichero pesa 7,7 MB; en Raspberry Pi 5 la memoria pico medida es de 766 MB durante la inferencia.
- GPU recomendadas: Adreno (GPU móvil Android), Mali (con conversión ZeroStuffConvT2d que evita el rechazo de PixelShuffle), WebGPU en navegador (medido en M4 Max), Hexagon v81 en Snapdragon 8 Elite Gen 5.
- Cabe en cualquier GPU de consumidor y en móviles de gama media-alta; también en CPU (Raspberry Pi 5 a ~1 s por imagen).
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android), TFLite `benchmark_model`, LiteRT.js (navegador), `ai-edge-litert` en Python, y compilación ahead-of-time para NPU con QAIRT 2.47.0.
- Latencia/throughput estimados: 12,09 ms en NPU Hexagon, 31,35 ms en GPU Adreno, 31,7 ms en WebGPU (M4 Max), 1.015,9 ms en CPU (Pi 5, 4 hilos). No se documenta throughput en imágenes por segundo.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada. La model card menciona únicamente que es el primer modelo de superresolución del zoo litert-community y cita el paper EDSR original (arXiv:1707.02921) como referencia arquitectónica, pero no ofrece resultados ni especificaciones de alternativas como ESPCN, FSRCNN, SRCNN o SwinIR. Por tanto, la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias
- Modelo exclusivamente de imagen: no procesa texto, voz ni otro tipo de entrada.
- Entrada fija de 128×128 px en NCHW; no se documenta soporte de resoluciones variables sin redimensionado previo.
- La salida se entrega en rango 0–1 y requiere clamp y multiplicación por 255 antes de convertir a bitmap; no aplicar este paso produce imágenes incorrectas.
- Distribuido con relación `base_model_relation: quantized`, pero no se detalla el esquema de cuantización aplicado.
- La ejecución en NPU Hexagon medida usó artefactos compilados ahead-of-time con QAIRT 2.47.0; la ruta de compilación en dispositivo al primer uso no se midió y requiere diez librerías de runtime adicionales.
- La conversión a GPU asume delegados que aceptan ConvTranspose2d/ZeroStuffConvT2d; el comportamiento en delegados distintos a Mali/Adreno/WebGPU no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del dataset DIV2K y de los pesos originales de eugenesiow/edsr-base.
- Riesgo de artefactos propios de la superresolución convolutional (halos, texturas inventadas) no cuantificado en la model card.
- Sesgos: no evaluados ni documentados; DIV2K es un dataset de fotografías naturales, por lo que el rendimiento en dominios como capturas de pantalla o imágenes médicas no está caracterizado.
- No se han publicado métricas de calidad (PSNR/SSIM) en la información disponible, por lo que la mejora frente a bicúbico debe validarse empíricamente en el caso de uso concreto.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/EDSR-x4-LiteRT
- Modelo base: https://huggingface.co/eugenesiow/edsr-base
- Paper EDSR (CVPR 2017): https://arxiv.org/abs/1707.02921
- Registro de medidas edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/edsr-x4/CARD.md
- Receta GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Receta NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Herramienta de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
