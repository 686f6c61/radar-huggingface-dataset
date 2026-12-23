# anan19990108/yolov8l-cls-int8

## Resumen

`anan19990108/yolov8l-cls-int8` es un paquete de artefactos cuantizados en INT8 del checkpoint oficial de clasificación YOLOv8l de Ultralytics, orientado a inferencia de clasificación de imágenes sobre aceleradores Qualcomm Hexagon (HTP). El autor, `anan19990108`, publica tres formatos equivalentes de 36 MiB aproximadamente cada uno: un grafo ONNX, un modelo TFLite y un contexto compilado de QNN para Linux AArch64 (SoC Qualcomm ID 603, QAIRT 2.47.0). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles.

La relevancia de este paquete es de despliegue, no de arquitectura: no introduce un modelo nuevo, sino una receta reproducible de transformación de grafo y calibración determinista (PTQ con 400 imágenes de entrenamiento) que permite ejecutar un clasificador YOLOv8l con precisión prácticamente idéntica a FP32 en hardware móvil Qualcomm. En ImageNetV2 MatchedFrequency, el modelo pasa de 66,70 % / 86,99 % (Top-1/Top-5) en FP32 a 66,51 % / 86,07 % en ONNX y QNN nativo, y 66,51 % / 86,17 % en TFLite.

El contexto es de 224 × 224 con 1.000 clases; no es un modelo generativo ni multimodal. Su interés para desarrolladores es la combinación de licencia AGPL-3.0, artefactos listos para producción en tres runtimes y métricas de latencia medidas extremo a extremo en placa Linux con HTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación YOLOv8l (variante `-cls` de Ultralytics), no disponible el detalle de capas en la información proporcionada |
| Parametros totales | no disponible (el checkpoint FP32 de origen es `yolov8l-cls.pt`; el paquete pesa ~36 MiB por artefacto en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ, calibración con 400 imágenes de entrenamiento) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (`context.bin`) |

## Arquitectura y entrenamiento

El modelo es la cabeza de clasificación de YOLOv8l de Ultralytics, derivada del checkpoint oficial `yolov8l-cls.pt` (versión 8.4.0). La información proporcionada no detalla el número de capas, bloques ni el esquema exacto de backbone y cabeza; solo confirma que la salida cubre las 1.000 clases de ImageNet y que la entrada es un recorte RGB de 224 × 224. No se indica si hubo fases de RLHF, DPO o ajuste fino adicional: el paquete se presenta como una cuantización del checkpoint oficial, no como un reentrenamiento.

La innovación técnica está en el pipeline de conversión: el repositorio incluye transformaciones de grafo y una receta de calibración determinista (`examples/rebuild/README.md`) que produce los tres artefactos. La cuantización es post-entrenamiento (PTQ) con 400 imágenes, y se compara contra una referencia reconstruida del mismo checkpoint (no contra un modelo oficial de Qualcomm descargado). Los hashes del checkpoint están en `config.json`, que también define etiquetas, preprocesado, layouts de tensores y codificación de probabilidades.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet sobre recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con EP QNN, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Ejecución en CPU para el ejemplo Python (sin acelerador), útil para validación funcional.
- Salida de top-5 con etiquetas y probabilidades mediante `examples/classify.py`.
- Modo nativo con entrada RGB cruda (`--write-native-input`) y lectura de puntuaciones nativas (`--read-native-scores`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Clasificación en dispositivos móviles Qualcomm: el contexto QNN compilado para SoC ID 603 y QAIRT 2.47.0 permite ejecutar el clasificador en el HTP sin recompilar, con latencia p95 de 3,368 ms por imagen JPEG a top-5 en la placa de referencia.
- Pipelines de visión en el borde con TFLite: el delegado QNN de LiteRT ofrece la menor latencia medida (1,562 ms p95), adecuado para aplicaciones Android/Linux embebido que ya usan LiteRT.
- Servicios de moderación o etiquetado automático de imágenes: 1.000 clases ImageNet cubren categorías genéricas de objetos, animales y escenas; la cuantización INT8 reduce el peso a ~36 MiB, viable en memoria de dispositivo.
- Validación de pipelines de cuantización: el paquete incluye receta determinista de calibración y scripts de evaluación, útil como referencia para equipos que cuantizan sus propios modelos YOLO.
- Clasificación en CPU sin acelerador: el ejemplo Python con ONNX Runtime en CPU permite pruebas de integración y CI sin hardware Qualcomm.
- Benchmarking de runtimes: las métricas de latencia y precisión por runtime permiten comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo en la misma placa y con el mismo checkpoint.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, según la model card (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,70 % / 86,99 % | 66,51 % / 86,07 % | 66,51 % / 86,17 % | 66,51 % / 86,07 % |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,94 % / 93,31 % | 74,91 % / 92,52 % | 74,88 % / 92,57 % | 74,91 % / 92,52 % |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 83,51 % / 97,08 % | 83,46 % / 96,59 % | 83,48 % / 96,67 % | 83,46 % / 96,59 % |

Latencia JPEG a top-5 (p95, mediana de cuatro mediciones p95 por brazo, 500 imágenes, 10 warmups, orden ABBABAAB, misma placa y afinidad de CPU):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,061 ms | 2,225 ms | 7,36 % |
| TFLite QNN delegate | 1,562 ms | 1,669 ms | 6,41 % |
| QNN nativo | 3,368 ms | 3,745 ms | 10,07 % |

La latencia incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluye lectura de ficheros e inicialización. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/RAM: cada artefacto ocupa ~36 MiB en INT8; el repo completo es de 0,1 GB. No se publican cifras de memoria en ejecución.
- Aceleradores soportados: Qualcomm Hexagon HTP (SoC ID 603, QAIRT 2.47.0) para el contexto QNN; ONNX Runtime QNN EP y LiteRT/TFLite QNN delegate sobre Linux AArch64.
- CPU: el ejemplo Python funciona en CPU sin acelerador (Python 3.12).
- GPU: no se menciona soporte CUDA ni GPU de escritorio en la información proporcionada.
- Despliegue: ONNX Runtime, LiteRT/TFLite y QNN nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia: p95 de 1,562 ms (TFLite QNN delegate), 2,061 ms (ONNX QNN EP) y 3,368 ms (QNN nativo) en la placa Linux de referencia. No se publican cifras de throughput ni de consumo energético, térmico o de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión ImageNetV2 (Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/yolov8l-cls-int8` | no disponible (INT8 ~36 MiB) | 224 × 224 RGB | 66,51 % (MatchedFrequency, ONNX) | AGPL-3.0 | Hugging Face, tres runtimes |
| YOLOv8l-cls oficial (FP32) | no disponible | 224 × 224 RGB | 66,70 % (MatchedFrequency) | AGPL-3.0 | Ultralytics |
| Otras variantes YOLOv8-cls (s, m, x) | no disponible | 224 × 224 RGB | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos con otros clasificadores cuantizados (ResNet, EfficientNet, MobileNet) en la información proporcionada.

## Limitaciones y advertencias

- Precisión: la cuantización INT8 introduce una pérdida de hasta ~0,9 puntos en Top-5 frente a FP32 en ImageNetV2 MatchedFrequency (86,99 % → 86,07 %).
- Evaluación: las métricas provienen de subconjuntos de ImageNetV2, no del benchmark oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- Hardware: el contexto QNN compilado está atado a SoC Qualcomm ID 603, Linux AArch64 y QAIRT 2.47.0; no es portable a otras plataformas sin recompilación.
- Licencia: AGPL-3.0 impone obligaciones de copyleft para uso en red y redistribución; para uso comercial propietario debe revisarse la licencia de Ultralytics.
- Alcance: solo clasificación de imágenes en 1.000 clases ImageNet; no hay detección, segmentación, generación de texto ni capacidades multimodales.
- Sesgos: no se documentan sesgos del checkpoint base ni del proceso de cuantización.
- Producción: no se publican mediciones de consumo energético, térmico ni de memoria; la latencia se midió en una única placa de referencia.
- Reproducibilidad: la referencia de latencia es un checkpoint reconstruido por el autor, no un modelo oficial de Qualcomm descargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov8l-cls-int8
- Paquete completo (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/yolov8l-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv8l-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
