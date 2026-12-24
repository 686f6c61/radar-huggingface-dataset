# litert-community/DM-Count-Crowd-LiteRT

## Resumen

DM-Count-Crowd-LiteRT es una conversión a LiteRT del modelo DM-Count (NeurIPS 2020) para conteo de personas en multitudes mediante estimación de mapas de densidad. Lo publica la comunidad litert-community y está pensado para inferencia totalmente en dispositivo (on-device), acelerada por el delegado GPU de LiteRT `CompiledModel` sin caída a CPU. El modelo regresa un mapa de densidad no negativo cuyo sumatorio equivale al número estimado de personas, lo que le permite contar cientos de individuos donde los enfoques basados en detectores se saturan.

La arquitectura es una CNN pura: backbone VGG19 con cabeza de regresión convolucional, y el artefacto publicado ocupa 86 MB (0,1 GB de repositorio). El peso parte del checkpoint de DM-Count entrenado sobre UCF-QNRF y se distribuye bajo licencia MIT. Su relevancia actual radica en que demuestra una conversión completa a GPU (30/30 nodos en un único particionado) con una reescritura exacta del `F.upsample_bilinear` intermedio como dos multiplicaciones por matrices constantes, manteniendo correlación 1,000000 con PyTorch en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura: backbone VGG19 + cabeza de regresion convolucional |
| Parametros totales | no disponible (artefacto de 86 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `[1, 3, 512, 512]`) |
| Tipos de cuantizacion | no disponible (artefacto TFLite/LiteRT; las mediciones citadas usan el fichero publicado tal cual) |
| Idiomas soportados | no disponible (entrada de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`dmcount.tflite`), exportado con litert-torch |

## Arquitectura y entrenamiento

DM-Count es una red convolucional para regresión de densidad. Un backbone VGG19 extrae características y una cabeza convolucional las transforma en un mapa de densidad de salida `[1, 1, 64, 64]` no negativo; la suma de ese mapa es el recuento estimado de personas. La salida es directamente un mapa de densidad, de modo que puede normalizarse por fotograma para superponer un heatmap.

El checkpoint publicado procede de los pesos MIT de cvlab-stonybrook/DM-Count entrenados sobre UCF-QNRF, que según la model card generaliza mejor entre escenas; el repositorio original incluye además una variante NWPU-Crowd. La conversión, realizada con litert-torch (`build_dmcount.py`), requirió una única reescritura exacta: el `F.upsample_bilinear` intermedio con `align_corners=True` (`RESIZE_BILINEAR`, prohibido en el delegado) se reautoriza como dos multiplicaciones por matrices constantes con la constante en el lado derecho (el delegado rechaza `BATCH_MATMUL` con constante a la izquierda). El resultado es 30/30 nodos en el delegado, 1 partición, correlación de 0,9998–1,0 y recuento dentro del 0,4 % frente a PyTorch en imágenes reales de multitudes en un Pixel 8a. No se detalla la composición del dataset ni si hubo RLHF/DPO (no es aplicable a una regresión de densidad pura).

## Capacidades

- Estimación de densidad de personas y recuento por suma del mapa de densidad.
- Funciona con multitudes densas donde los detectores basados en cajas saturan.
- Inferencia completamente en el delegado GPU de LiteRT `CompiledModel`, sin caída a CPU.
- Compatible también con delegado NPU (Hexagon v81) mediante compilación AOT o en el primer arranque.
- Salida de mapa de densidad `[64, 64]` apta para heatmap superpuesto en tiempo casi real.
- Ejecución en navegador con LiteRT.js 2.5.3 y WebGPU.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- **Aforo en eventos y recintos**: captura de una imagen fija y suma del mapa de densidad para estimar ocupación en una zona acotada, útil cuando el recuento supera lo que un detector puede manejar y se necesita una cifra aproximada en tiempo real.
- **Monitorización urbana en dispositivos perimetrales**: despliegue en Raspberry Pi 5 con CPU/XNNPACK (~1924 ms p50) o en terminales Android con GPU, enviando solo el recuento sin subir la imagen a la nube por privacidad.
- **Aplicación móvil Android con GPU**: integración vía Kotlin usando `CompiledModel.Options(Accelerator.GPU)` en un dispositivo Pixel 8a o Galaxy S26, con latencias en el orden de 27 ms (GPU Adreno) o 9,5 ms (NPU Hexagon v81) por inferencia.
- **Demo web con WebGPU**: ejecución en navegador Chromium 151 (LiteRT.js, WebGPU) con 14,8 ms p50, adecuada para prototipos que procesan fotos de usuario sin backend.
- **Análisis de afluencia en comercio**: procesado por lotes de fotografías de cámaras fijas para estimar tendencias horarias de ocupación mediante el mapa de densidad.
- **Investigación en visión por computador**: uso como baseline ligero de DM-Count para comparar rapidez de cuantificación y aceleración en GPU/NPU en pipelines de conteo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No obstante, la model card aporta mediciones de latencia de inferencia en distintos backends:

| Dispositivo / backend | Latencia p50 | Notas |
|---|---|---|
| Pixel 8a, GPU LiteRT `CompiledModel` (`LITERT_CL`) | no numérico en card (30/30 nodos en GPU) | Correlación 0,9998–1,0 vs PyTorch; recuento dentro del 0,4 % |
| Galaxy S26, NPU Hexagon v81 | 9,54 ms (mín. 9,16 ms) | Carga 139 ms; 6,79x más rápido en carga que GPU |
| Galaxy S26, GPU Adreno | 27,64 ms (mín. 27,38 ms) | Carga 943 ms; NPU 2,90x más rápida |
| Raspberry Pi 5, CPU/XNNPACK (4 hilos) | 1924 ms | Electron 2.2.0.dev20260804; sin throttling térmico |
| Chromium 151 en M4 Max, WebGPU (LiteRT.js 2.5.3) | 14,8 ms | Salida coincide con CPU |

## Requisitos de hardware

- **VRAM/RAM**: artefacto de 86 MB en disco; no se detalla consumo de memoria en inferencia, aunque la entrada `[1,3,512,512]` y la salida `[1,1,64,64]` son ligeras y cabe en dispositivos con poca memoria.
- **GPU móvil**: Adreno (Galaxy S26) y GPU Tensor G3 (Pixel 8a) con ≈27 ms p50 y todas las capas en GPU.
- **NPU**: Hexagon v81 (Snapdragon 8 Elite Gen 5 / SM8850) con 9,54 ms p50 y 139 ms de carga (requiere artefactos AOT compilados con QAIRT 2.47.0 o compilación en primer carga).
- **CPU de borde**: Raspberry Pi 5 (4 hilos XNNPACK) con 1924 ms p50.
- **Navegador**: WebGPU en Chromium 151 (14,8 ms p50 en M4 Max).
- **Consumer GPU de escritorio**: no hay mediciones publicadas; el modelo está orientado a borde/móvil.
- **Opciones de despliegue**: LiteRT `CompiledModel` (Android/Kotlin, Python), `benchmark_model` de TFLite, LiteRT.js y WebGPU.
- **Throughput/latencia**: los valores anteriores son orientativos; no se publica throughput formal.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card cita como referencia el propio DM-Count de PyTorch y la variante NWPU-Crowd, pero sin tabla de comparación formal.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DM-Count-Crowd-LiteRT | no disponible (86 MB) | no aplica (visión, 512×512) | 9,54 ms NPU / 27,64 ms GPU en Galaxy S26 | MIT | Hugging Face litert-community |
| DM-Count (PyTorch original) | no disponible | no disponible | no disponible | MIT | GitHub cvlab-stonybrook |
| DM-Count NWPU-Crowd (variante) | no disponible | no disponible | no disponible | MIT | GitHub cvlab-stonybrook |

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; el conteo sobre multitudes densas puede verse afectado por la distribución de escenas similar a UCF-QNRF.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el recuento depende de la calidad de la imagen; el uso en escenas no representativas puede derivar en estimaciones sesgadas.
- Limitaciones de entrada: tamaño fijo `[1, 3, 512, 512]` RGB con normalización ImageNet; no hay documentación sobre variaciones de iluminación, ángulos u oclusiones.
- Sin componente de texto ni multilingüe; el campo de idiomas no está especificado en la ficha porque no aplica.
- La reescritura de `upsample_bilinear` introduce dependencias del delegado LiteRT: si el runtime cambia el soporte de tales operaciones, la conversión podría requerir revisión.
- Licencia MIT: permite uso comercial, pero conviene mantener la atribución al repositorio y revisar los términos del checkpoint DM-Count original.
- Las métricas de NPU requieren artefactos específicos (AOT con QAIRT 2.47.0) y bibliotecas adicionales; el flujo "como está publicado" usa GPU o compilación en primer arranque, sin medición dada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/DM-Count-Crowd-LiteRT
- Repositorio original DM-Count: https://github.com/cvlab-stonybrook/DM-Count
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/dm-count-crowd/CARD.md
- Recetas Android NPU y GPU: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md y https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta de medición LiteRT `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
