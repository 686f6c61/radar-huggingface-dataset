# litert-community/Cloth-Segmentation-U2Net-LiteRT

## Resumen

Cloth-Segmentation-U2Net-LiteRT es una conversión a LiteRT de un modelo U²-Net para segmentación semántica de prendas de ropa, distribuida por la comunidad litert-community. El modelo original, entrenado por levindabhi sobre iMaterialist-Fashion-2019, segmenta cada píxel de una imagen en cuatro clases: fondo, ropa de parte superior, ropa de parte inferior y ropa de cuerpo completo (vestidos). Es la pieza base típica de aplicaciones de moda y probadores virtuales (virtual try-on) que necesitan aislar la prenda antes de recomponerla sobre otra figura.

El artefacto publicado es un único fichero TFLite de 176 MB, con entrada fija de 768×768 en NCHW y salida de logits de 4 canales. A diferencia de la mayoría de publicaciones en Hugging Face orientadas a GPU de servidor, este paquete está pensado para ejecución totalmente en dispositivo: el grafo es una CNN pura y se compila al completo sobre el delegado GPU de LiteRT (254/254 nodos en un único particionado), con soporte declarado también para NPU Hexagon en Snapdragon.

Su relevancia ahora radica en la disponibilidad de runtimes LiteRT (Kotlin `CompiledModel`, Python `ai-edge-litert` y LiteRT.js con WebGPU) y en la documentación de latencias reales en dispositivos móviles, Raspberry Pi 5 y navegador, lo que permite evaluar el coste de despliegue antes de integrar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U²-Net (bloques residuales anidados RSU), CNN pura, cabeza de 4 clases |
| Parámetros totales | no disponible (tamaño del fichero: 176 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×3×768×768 NCHW) |
| Tipos de cuantización | no disponible (la model card describe entrada/salida en float32; no detalla variantes cuantizadas) |
| Idiomas soportados | no aplica (segmentación de imagen; sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), librería `litert` |
| Entrada | Tensor `[1, 3, 768, 768]` NCHW, RGB, normalizado como `(x/255 - 0.5)/0.5`, rango [-1, 1] |
| Salida | Tensor `[1, 4, 768, 768]` de logits; `argmax` por píxel entre las 4 clases |
| Clases | 0 = fondo, 1 = parte superior, 2 = parte inferior, 3 = cuerpo completo (vestido) |
| Aceleradores soportados | GPU (LiteRT `CompiledModel`), GPU OpenCL (`TfLiteGpuDelegateV2`), CPU XNNPACK, NPU Hexagon |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

U²-Net es una red convolucional de segmentación compuesta por bloques residuales anidados (RSU). El modelo publicado deriva de los pesos MIT de `levindabhi/cloth-segmentation`, entrenados sobre el conjunto iMaterialist-Fashion-2019, y expone una cabeza de 4 canales por píxel. Al ser una CNN pura, el grafo completo es compatible con el delegado GPU de LiteRT: 254 de 254 nodos quedan en el delegado, en 1 particionado, con correlación 0,999798 frente a la ejecución en dispositivo. En CPU la salida es exacta respecto a PyTorch (correlación 1,0).

La conversión se realizó con `litert-torch`, mediante el script `build_clothseg.py`, cargando los pesos originales y exportando el grafo de 4 clases. Se aplicó un único parche defensivo: cambiar `align_corners=True` por `False` en los upsampling bilineales, porque el delegado GPU rechaza `align_corners=True`. En navegador con WebGPU se observa una divergencia menor de salida frente a CPU (diferencia relativa máxima de 0,17). No se documenta el número de tokens, la composición del dataset ni técnicas de alineamiento tipo RLHF o DPO, pues el modelo no es generativo de texto.

## Capacidades

- Segmentación semántica de ropa en imagen con 4 clases: fondo, parte superior, parte inferior y cuerpo completo (vestido).
- Extracción de máscaras de prenda utilizables en probadores virtuales y aplicaciones de moda.
- Inferencia totalmente en dispositivo sin delegado CPU: 254/254 nodos del grafo ejecutados en GPU.
- Ejecución en tres entornos documentados: Android (Kotlin, LiteRT `CompiledModel` con acelerador GPU), Python (`ai-edge-litert` `Interpreter`) y navegador (LiteRT.js con WebGPU).
- Soporte de NPU Hexagon en Snapdragon: la model card reporta 65,47 ms de inferencia en NPU v81 frente a 149,9 ms en GPU Adreno.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Probador virtual en aplicaciones móviles: segmentación de la prenda seleccionada para aislarla de la imagen original y recomponerla sobre la figura del usuario, ejecutando toda la inferencia en GPU on-device (~150 ms en Adreno, ~65 ms en NPU Hexagon) sin enviar imágenes a servidores.
- Catálogo de producto automatizado en comercio electrónico: generación de máscaras de prenda y clasificación automática entre parte superior, inferior y vestido para etiquetado y recorte de fondo de las fotos de catálogo.
- Moda y análisis de tendencias offline: procesado en lote de imágenes en Raspberry Pi 5 (6.544,6 ms p50 con XNNPACK a 4 hilos, 1823 MB de memoria pico) para pipelines de investigación que no requieren GPU.
- Aplicaciones web sin backend: uso vía LiteRT.js con WebGPU en Chromium (115 ms p50 en M4 Max), ideal para demos, editores de imagen en navegador o herramientas de análisis que deban mantener las fotos en el cliente.
- Preprocesado en pipelines de recomendación de tallas: la máscara de parte superior/inferior permite medir regiones corporales o estimar ocupación de prenda antes de alimentar modelos de recomendación.
- Depuración y prototipado en Python: el `Interpreter` de `ai-edge-litert` permite validar resultados de segmentación y comparar contra el modelo PyTorch original antes de portar a Android.

## Benchmarks y rendimiento

Datos de latencia publicados en la model card (no son benchmarks de calidad de segmentación):

| Dispositivo | Runtime / backend | Inferencia (p50 o mediana) | Observaciones |
|---|---|---|---|
| Raspberry Pi 5 Model B Rev 1.1 (8 GB, 64-bit) | LiteRT `benchmark_model`, CPU XNNPACK, 4 hilos | 6.544,6 ms | Rango 6.414,9–6.715,9 ms; 69 ejecuciones cronometradas; memoria pico 1.823 MB; sin throttling térmico |
| Chromium 151 en M4 Max | LiteRT.js 2.5.3, WebGPU | 115 ms | La salida difiere de CPU (diferencia relativa máxima 0,17) |
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81, Android 16) | LiteRT `CompiledModel` 2.2.0, NPU Hexagon | 65,47 ms mediana / 62,06 ms mínimo | Carga del modelo 247 ms; artefactos compilados AOT para SM8850 con QAIRT 2.47.0 |
| Samsung Galaxy S26 (mismo dispositivo) | LiteRT `CompiledModel` 2.2.0, GPU Adreno | 149,9 ms mediana / 146,3 ms mínimo | Carga del modelo 1.919 ms; la NPU es 2,29× más rápida en inferencia y 7,76× más rápida en carga |

Cobertura del grafo en GPU:

| Runtime | Backend | Nodos en GPU |
|---|---|---|
| LiteRT `CompiledModel` (`LITERT_CL`) | GPU | 254 / 254 |
| TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 254 / 254 |

No se han publicado resultados de benchmarks de calidad de segmentación (mIoU, IoU por clase u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; la model card reporta 1.823 MB de memoria pico en CPU sobre Raspberry Pi 5, y carga del modelo en 247 ms (NPU) o 1.919 ms (GPU).
- Tamaño de pesos: 176 MB en un único fichero TFLite.
- GPU móviles recomendadas: Adreno en Snapdragon 8 Elite Gen 5 (Galaxy S26, 149,9 ms) y Tensor G3 (Pixel 8a, cobertura 254/254 nodos en ambas rutas GPU); no se publica latencia numérica en Pixel 8a.
- NPU: Hexagon v81 soportada, con compilación AOT para SM8850 vía QAIRT 2.47.0 o compilación en dispositivo en primera carga.
- GPU de escritorio y consumer: el caso más cercano documentado es WebGPU en Chromium sobre M4 Max (115 ms). No se publican medidas en RTX 4090, A100 ni H100.
- SBC / edge: Raspberry Pi 5 Model B Rev 1.1 con 8 GB de RAM y Raspberry Pi OS 64-bit (6,5 s por inferencia, XNNPACK a 4 hilos).
- Opciones de despliegue: LiteRT `CompiledModel` con acelerador GPU en Android (Kotlin), `ai-edge-litert` `Interpreter` en Python, LiteRT.js con WebGPU en navegador, y `benchmark_model` de LiteRT para mediciones. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput: las cifras por inferencia son las de la tabla anterior; no se publica throughput en imágenes por segundo.

## Comparativa con modelos similares

No se dispone de datos de comparación frente a otros modelos de segmentación de ropa en la información proporcionada. La model card solo referencia el modelo original `levindabhi/cloth-segmentation` (U²-Net, pesos MIT, entrada distinta) y el propio artefacto LiteRT. Los datos de latencia publicados corresponden a distintas rutas de ejecución del mismo modelo (CPU, GPU, NPU, WebGPU), no a modelos rivales.

| Aspecto | Cloth-Segmentation-U2Net-LiteRT | levindabhi/cloth-segmentation (original) |
|---|---|---|
| Arquitectura | U²-Net, 4 clases | U²-Net, 4 clases |
| Formato | TFLite (LiteRT) | PyTorch (referencia) |
| Licencia | MIT | MIT |
| Ejecución | On-device GPU/NPU/CPU, Android, Python, navegador | Entorno Python con PyTorch |
| Fidelidad | Correlación 1,0 vs PyTorch en CPU; 0,999798 en GPU | Referencia |

## Limitaciones y advertencias

- La diferencia de salida entre WebGPU y CPU llega a una diferencia relativa máxima de 0,17, lo que puede alterar bordes de la máscara; conviene validar la ruta de ejecución elegida si la precisión de contorno es crítica.
- Existe un parche de conversión (`align_corners` de `True` a `False` en los upsampling bilineales) impuesto por el delegado GPU: no reproduce exactamente el comportamiento de los upsampling originales.
- Entrada fija de 768×768: no hay soporte documentado de resoluciones dinámicas ni de redimensionado adaptativo; imágenes de alta resolución deben reescalarse antes.
- El modelo cubre solo cuatro clases de ropa (fondo, parte superior, parte inferior, cuerpo completo); no segmenta accesorios, calzado, pelo ni otras categorías de iMaterialist-Fashion.
- No se documenta sesgo demográfico del dataset iMaterialist-Fashion-2019 ni evaluación de robustez en pieles oscuras, cuerpos no estándar o condiciones de iluminación adversas.
- El riesgo de artefactos de segmentación (máscaras borrosas, fusión de prendas con fondo) no está cuantificado: no hay métricas de calidad publicadas.
- Licencia MIT: uso comercial permitido manteniendo el aviso de copyright, aunque no se detalla la atribución requerida de iMaterialist-Fashion ni del código original.
- La ruta NPU publicada requiere artefactos compilados AOT para SM8850 con QAIRT 2.47.0 o la compilación en dispositivo en primera carga con diez librerías de runtime adicionales; la model card advierte de que esa ruta no fue medida en sus pruebas.
- En Raspberry Pi 5 la inferencia supera los 6,5 segundos por imagen, lo que la hace inviable para aplicaciones interactivas.
- La ejecución en navegador no viene acompañada de medidas en dispositivos móviles con WebGPU, solo en M4 Max.
- Descargas e interacción del repositorio son bajas (163 descargas, 3 likes) en la fecha de consulta: la comunidad y el mantenimiento a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Cloth-Segmentation-U2Net-LiteRT
- Repositorio original del modelo y pesos: https://github.com/levindabhi/cloth-segmentation
- Tarjeta de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/cloth-segmentation-u2net/CARD.md
- Receta de despliegue en GPU para Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Receta de despliegue en NPU para Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Herramienta `benchmark_model` de LiteRT: https://ai.google.dev/edge/litert/models/measurement
