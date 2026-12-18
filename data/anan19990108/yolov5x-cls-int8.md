# anan19990108/yolov5x-cls-int8

## Resumen

YOLOv5x-cls-int8 es un paquete de artefactos cuantizados a INT8 del checkpoint oficial de clasificación de imágenes YOLOv5x (Ultralytics), derivado de `yolov5x-cls.pt` v7.0. El autor, anan19990108, publica tres variantes empaquetadas: un modelo ONNX (46,48 MiB), un modelo TFLite/LiteRT (46,58 MiB) y un contexto compilado para el backend HTP de Qualcomm (46,37 MiB). El modelo resuelve clasificación de imágenes sobre 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles.

Su relevancia radica en que demuestra una cuantización INT8 con pérdida de precisión inferior a un punto porcentual respecto a FP32 en tres distribuciones de evaluación (ImageNetV2 MatchedFrequency, Threshold0.7 y TopImages), verificada en tres runtimes distintos. Incluye además mediciones de latencia en Linux AArch64 sobre el DSP HTP de Qualcomm (SoC ID 603), con p95 de 2,314 ms en TFLite QNN delegate, y publica la receta determinista de calibración y las transformaciones de grafo para reconstruir los artefactos.

La arquitectura subyacente es una red convolucional YOLOv5x en configuración de clasificación (no detección), con normalización ImageNet ejecutada dentro del grafo INT8. La licencia es AGPL-3.0, heredada de Ultralytics.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional YOLOv5x en modo clasificación (familia YOLOv5 de Ultralytics) |
| Parametros totales | No disponible (el paquete pesa 0,1 GB en total; cada artefacto INT8 ronda los 46 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (calibración PTQ determinista; no se publican otros formatos) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes; sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite/LiteRT y contexto QNN HTP compilado (`context.bin`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv5x adaptada a clasificación de imágenes, con salida de 1.000 clases de ImageNet. La entrada es un recorte RGB de 224 × 224 píxeles. La normalización ImageNet se ejecuta dentro del grafo INT8, lo que elimina la necesidad de preprocesado de normalización en el host. Los layouts de tensor difieren entre runtimes: ONNX y el contexto nativo esperan `uint8` RGB en formato NCHW, mientras que TFLite espera `int8` RGB en NHWC.

El proceso de cuantización es PTQ (post-training quantization) determinista, documentado en `examples/rebuild/README.md`, que incluye las transformaciones de grafo y la receta de calibración. El autor indica que el recorte con Pillow difiere ligeramente del recorte legacy con OpenCV de Ultralytics, lo que explica pequeñas diferencias de precisión. Los hashes del checkpoint original están en `config.json`. No se documenta el número de tokens ni datos de entrenamiento propios: el modelo hereda el entrenamiento del checkpoint oficial de Ultralytics.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, y contexto nativo QNN HTP.
- Preprocesado integrado: normalización ImageNet dentro del grafo INT8.
- Salida de probabilidades por clase (el ejemplo de Python imprime las cinco etiquetas y probabilidades más altas).
- Sin capacidades de texto, tool calling, agentes, multilingüe, visión generativa, audio ni modo de razonamiento.
- No es un modelo generativo ni un modelo de lenguaje; no soporta chat ni instrucciones.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos Qualcomm: el contexto HTP compilado permite ejecutar inferencia en el DSP del SoC (ID 603) con latencias p95 de 2–5 ms, adecuado para cámaras inteligentes y wearables.
- Pipelines de visión en producción con ONNX Runtime: el modelo ONNX de 46,48 MiB se integra en servicios existentes que ya usan ONNX Runtime con QNN EP, sin cambiar el formato de pesos.
- Aplicaciones móviles con LiteRT/TFLite: el artefacto TFLite de 46,58 MiB con QNN delegate es la opción de menor latencia medida (2,314 ms p95) para apps Android que usen el delegate de Qualcomm.
- Filtrado y etiquetado automático de datasets: con 66,80 % Top-1 en ImageNetV2 MatchedFrequency, el modelo sirve para preetiquetar grandes volúmenes de imágenes antes de revisión humana.
- Moderación de contenido por categoría visual: clasificación rápida de imágenes subidas por usuarios en 1.000 clases, con la latencia de milisegundos como ventaja frente a modelos más grandes.
- Prototipado de clasificación en edge: el tamaño de 46 MiB y la cuantización INT8 permiten desplegar en dispositivos con memoria limitada, usando la receta de reconstrucción publicada para recompilar si se cambia el hardware objetivo.
- Benchmarking de cuantización: el paquete incluye auditorías de precisión y checksums, útil como referencia para comparar metodologías PTQ en INT8.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,90 % / 86,76 % | 66,80 % / 86,51 % | 66,87 % / 86,39 % | 66,80 % / 86,51 % |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,30 % / 92,95 % | 74,24 % / 92,52 % | 74,35 % / 92,57 % | 74,24 % / 92,52 % |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 83,33 % / 96,48 % | 83,10 % / 96,33 % | 83,07 % / 96,43 % | 83,10 % / 96,33 % |

Latencia en Linux AArch64, JPEG a top-5 p95 (medido el 2026-12-03, 224 × 224, afinidad de CPU fija, orden ABBABAAB, 10 warmups y 500 imágenes por ejecución, mediana de cuatro mediciones p95 por brazo; incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia HTP y ranking; excluye lecturas de fichero e inicialización):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 3,270 ms | 3,317 ms | 1,44 % |
| TFLite QNN delegate | 2,314 ms | 2,484 ms | 6,86 % |
| QNN native | 5,366 ms | 5,683 ms | 5,58 % |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ `train400` por defecto de Qualcomm, reconstruido para la comparación. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. Consumo, temperatura y memoria no se midieron.

## Requisitos de hardware

- VRAM/RAM: cada artefacto INT8 ocupa unos 46 MiB; el paquete completo 0,1 GB. No se publican requisitos de memoria en ejecución.
- GPU: no se documenta soporte GPU. El objetivo es el DSP HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64).
- Consumer GPU: no disponible; el paquete está orientado a hardware Qualcomm, no a GPU de consumo.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, y QNN native runtime sobre Linux AArch64. El ejemplo Python funciona en CPU para el flujo básico.
- Latencia: p95 de 2,314 ms (TFLite QNN delegate), 3,270 ms (ONNX QNN EP) y 5,366 ms (QNN native) en el hardware de referencia.
- Throughput: no disponible de forma explícita; con 500 imágenes por ejecución y p95 de milisegundos, el orden de magnitud es de cientos de imágenes por segundo en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5x-cls-int8 (este) | No disponible (INT8 ~46 MiB) | 224 × 224 RGB | 66,80 % Top-1 en ImageNetV2 MatchedFrequency (ONNX) | AGPL-3.0 | Hugging Face, ONNX/TFLite/QNN |
| YOLOv5x-cls FP32 oficial (Ultralytics) | No disponible | 224 × 224 RGB | 66,90 % Top-1 en la misma evaluación | AGPL-3.0 | GitHub Ultralytics |
| Otros clasificadores ImageNet INT8 | No disponible | Variable | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada; la única comparación documentada es contra el propio checkpoint FP32 y contra la cuantización de referencia de Qualcomm.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar compatibilidad antes de uso comercial cerrado.
- Precisión limitada: 66,80 % Top-1 en ImageNetV2 MatchedFrequency; no es un modelo de última generación en clasificación.
- Solapamiento con el conjunto de entrenamiento desconocido: las métricas no sustituyen el benchmark oficial de validación de ImageNet.
- Dependencia de hardware: las ventajas de latencia solo se verifican en Qualcomm SoC ID 603 con QAIRT 2.47.0 y Linux AArch64; en otros entornos el rendimiento no está medido.
- Preprocesado específico: el recorte con Pillow difiere del legacy OpenCV de Ultralytics, lo que puede introducir discrepancias frente a pipelines existentes.
- Sin mediciones de consumo, temperatura ni memoria en ejecución.
- Modelo de visión sin capacidades de texto ni multilingües; no apto para tareas generativas.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original de Ultralytics; no se documentan auditorías de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5x-cls-int8
- Checkpoint oficial YOLOv5x-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5x-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Detalles de evaluación: `evaluation/results.json` (incluido en el repositorio del modelo)
- Receta de reconstrucción: `examples/rebuild/README.md` (incluida en el repositorio del modelo)
