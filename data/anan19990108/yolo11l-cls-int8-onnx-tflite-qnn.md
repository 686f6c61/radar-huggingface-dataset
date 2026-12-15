# anan19990108/yolo11l-cls-int8-onnx-tflite-qnn

## Resumen

YOLO11l classification INT8 es un paquete de modelos de clasificación de imágenes derivado del checkpoint oficial YOLO11l-cls de Ultralytics, publicado por el usuario anan19990108. El modelo clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos cuantizados a INT8: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN), orientado a SoC Qualcomm con ID 603 sobre Linux AArch64.

El paquete resuelve un problema de despliegue en el borde: ofrece artefactos ya cuantizados y verificados contra el modelo FP32 original, con evaluaciones de precisión en ImageNetV2 y mediciones de latencia en placa. Su relevancia radica en que documenta de forma inusualmente detallada las transformaciones de grafo, la receta de calibración determinista y las diferencias de precisión por runtime, lo que facilita la reproducción y la auditoría.

No es un modelo de lenguaje: es un clasificador de imágenes de visión por computador, por lo que las secciones de arquitectura y capacidades se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO11l en modo clasificación (checkpoint yolo11l-cls de Ultralytics); detalles internos de capas no disponibles |
| Parametros totales | No disponible (el paquete solo distribuye pesos cuantizados INT8; tamaños de fichero: 14,01 MiB ONNX, 13,98 MiB TFLite, 13,80 MiB contexto QNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 224 × 224 RGB |
| Tipos de cuantizacion | INT8 (PTQ por defecto con receta de calibración determinista; normalización de codificación de atención en ONNX/native) |
| Idiomas soportados | No disponible (modelo de visión; etiquetas de clase en inglés según config.json) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT) y contexto compilado QNN HTP (context.bin) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial de clasificación YOLO11l de Ultralytics y se ha convertido a INT8 mediante cuantización post-entrenamiento (PTQ) con una receta de calibración determinista documentada en el ejemplo de reconstrucción del repositorio. Las transformaciones de grafo aplicadas al export ONNX y al contexto nativo incluyen una normalización de la codificación de atención necesaria para cumplir los requisitos de calidad del backend HTP de Qualcomm; el export ONNX por defecto sin esa corrección falló la validación de calidad en HTP y quedó excluido de la comparativa principal de velocidad.

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento original ni sobre técnicas de ajuste adicionales (RLHF/DPO no aplican a un clasificador). El autor indica que el solapamiento con el conjunto de entrenamiento de ImageNet es desconocido, una advertencia relevante para interpretar las métricas.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Preprocesado y postprocesado de referencia incluidos en los ejemplos (decodificación JPEG en memoria, redimensionado/recorte, empaquetado y ranking top-5).
- Ejecución en CPU para el ejemplo Python y en DSP HTP de Qualcomm para el ejemplo nativo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación en dispositivos Qualcomm: el contexto QNN compilado para SoC ID 603 permite ejecutar la inferencia en el DSP HTP con latencias p95 de 1,1 a 2,9 ms por imagen, adecuado para cámaras y dispositivos IoT con ese hardware.
- Filtrado rápido de imágenes en pipelines de datos: con 1,1 ms p95 en TFLite QNN se pueden etiquetar lotes grandes de recortes 224 × 224 para preclasificar datasets antes de anotación humana.
- Verificación de calidad de conversión: el paquete incluye evaluaciones FP32 frente a INT8 en ImageNetV2, útil como referencia para validar que una cuantización propia no degrada más de un punto porcentual.
- Integración en aplicaciones móviles o embebidas con LiteRT: el fichero TFLite de 13,98 MiB y el config.json con layouts de tensores y codificaciones de probabilidad simplifican el despliegue en Android/Linux.
- Benchmarking de aceleradores: las mediciones ABBABAAB con diez calentamientos y 500 imágenes por ejecución sirven como plantilla para comparar backends de inferencia en placa.
- Clasificación de recortes en servidores con ONNX Runtime: el modelo ONNX de 14,01 MiB se integra en servicios Python existentes sin necesidad de GPU, con soporte de QNN EP cuando hay hardware Qualcomm.
- Auditoría de modelos cuantizados: los checksums de artefactos, las auditorías de precisión y el ejemplo de reconstrucción permiten reproducir la conversión desde el checkpoint original.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos (medido el 2026-12-10; todos los runtimes predicen las 1.000 clases):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,86% / 87,12% | 66,68% / 86,49% | 66,78% / 86,42% | 66,68% / 86,49% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,81% / 93,23% | 74,91% / 92,80% | 75,09% / 92,75% | 74,91% / 92,80% |
| ImageNetV2 TopImages, confirmación disjunta final | 3869 | 82,73% / 97,00% | 82,86% / 96,77% | 83,10% / 96,82% | 82,86% / 96,77% |

Latencia Linux (JPEG a top-5, p95, mismas placa y afinidad de CPU, orden ABBABAAB, diez calentamientos, 500 imágenes por ejecución, mediana de cuatro mediciones p95 por brazo):

| Runtime | p95 candidato | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,543 ms | 1,712 ms | 9,91% |
| TFLite QNN delegate | 1,122 ms | 1,221 ms | 8,17% |
| QNN nativo | 2,875 ms | 3,213 ms | 10,52% |

El tiempo incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. La aritmética neuronal corre en HTP y el preprocesado y ranking en el host. El autor advierte de que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el objetivo principal (HTP de Qualcomm); en CPU el modelo ONNX/TFLite de ~14 MiB ocupa decenas de MiB de RAM, sin cifra oficial publicada.
- GPU recomendadas: no disponible; el paquete está orientado a Qualcomm QNN HTP (SoC ID 603, QAIRT 2.47.0, Linux AArch64) y a CPU.
- Cabe en GPU de consumo: no hay datos publicados; al ser un clasificador de 14 MiB en INT8, cabría en cualquier GPU, pero no se documenta soporte CUDA.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, runtime QNN nativo (context.bin) y ejecución en CPU mediante los ejemplos Python.
- Latencia y throughput: p95 de 1,122 ms (TFLite QNN), 1,543 ms (ONNX QNN EP) y 2,875 ms (QNN nativo) por imagen en la placa de prueba; consumo, temperatura y memoria no medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión ImageNetV2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11l-cls INT8 (este paquete) | No disponible (INT8 ~14 MiB) | 224 × 224 | 66,68–66,86% top-1 (MatchedFrequency) | AGPL-3.0 | Hugging Face, 37 descargas |
| YOLO11l-cls oficial FP32 (Ultralytics) | No disponible en la información | 224 × 224 | 66,86% top-1 (referencia del paquete) | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO11-cls (n, s, m, x) | No disponible | 224 × 224 | No disponible | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos de otros clasificadores comparables (ResNet, EfficientNet, ViT) en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes, no un modelo de lenguaje: no genera texto, código ni razonamiento.
- El solapamiento del conjunto de evaluación con el entrenamiento de ImageNet es desconocido; las métricas de ImageNetV2 no sustituyen al benchmark oficial de validación.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red requiere publicar el código correspondiente o adquirir licencia de Ultralytics.
- El contexto QNN nativo está compilado para un SoC concreto (ID 603) y QAIRT 2.47.0 sobre Linux AArch64; no es portable a otros aceleradores sin recompilación.
- El export ONNX por defecto sin normalización de codificación de atención falla la validación de calidad en HTP; hay que usar los artefactos corregidos del paquete.
- Consumo energético, temperatura y uso de memoria no han sido medidos.
- Riesgo de sesgo heredado del checkpoint YOLO11l-cls y de ImageNet; no se documentan análisis de sesgo.
- El repositorio tiene 37 descargas y 0 likes, con tamaño de repo de 0,0 GB según Hugging Face; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11l-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11l-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11l-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo11l-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO11l-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
