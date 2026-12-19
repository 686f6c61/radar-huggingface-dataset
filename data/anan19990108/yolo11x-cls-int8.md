# anan19990108/yolo11x-cls-int8

## Resumen

YOLO11x-cls-int8 es una versión cuantizada a INT8 del checkpoint oficial de clasificación de imágenes YOLO11x de Ultralytics. El paquete, publicado por el usuario anan19990108, redistribuye el modelo en tres formatos de despliegue: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN), orientado a SoCs Qualcomm con arquitectura Linux AArch64.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224 píxeles. Su relevancia radica en que ofrece una alternativa de inferencia en el borde (edge) con cuantización INT8 y aceleración por NPU Qualcomm, manteniendo la precisión dentro de un punto porcentual respecto al modelo FP32 original en las evaluaciones publicadas.

El repositorio ocupa 0,1 GB e incluye los pesos en ONNX (28,92 MiB), TFLite (28,97 MiB) y el contexto QNN nativo (28,81 MiB), junto con scripts de ejemplo y configuración de preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (red neuronal convolucional de clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con calibración determinista) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial `yolo11x-cls.pt` de Ultralytics (release v8.4.0), una red convolucional para clasificación de imágenes en 1.000 clases de ImageNet. Sobre ese checkpoint se aplicaron transformaciones de grafo y una receta de calibración determinista para producir la versión INT8, documentadas en el directorio `examples/rebuild/`. Los hashes del checkpoint están en `config.json`.

No se dispone de información detallada sobre el conjunto de entrenamiento original (número de tokens no aplica; número de imágenes, composición del dataset y técnicas de regularización no están disponibles en la información proporcionada). La cuantización se realizó mediante PTQ (post-training quantization) con calibración determinista, y el autor indica que se aplicó una normalización obligatoria de la codificación de atención en las variantes ONNX y nativa para compatibilidad con el target.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224 píxeles.
- Inferencia en tres runtimes: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Salida de probabilidades por clase (top-5 en los ejemplos incluidos).
- Preprocesado y postprocesado definidos en `config.json` (etiquetas, layouts de tensores y codificaciones de probabilidad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm con NPU HTP: el paquete incluye un contexto QNN compilado para SoC ID 603 (QAIRT 2.47.0) que permite ejecutar la inferencia en el HTP con latencias p95 de 4,815 ms (JPEG a top-5) en el target de referencia.
- Sistemas de visión en el borde con requisitos de latencia estrictos: la variante TFLite con delegado QNN alcanza 1,676 ms p95, adecuada para pipelines de captura y clasificación en tiempo real.
- Filtrado y etiquetado automático de imágenes en aplicaciones móviles o embebidas: el modelo clasifica recortes de 224 x 224 en 1.000 categorías, útil para organización de galerías o moderación preliminar.
- Integración en pipelines ONNX Runtime en servidores Linux: la variante ONNX (28,92 MiB) puede desplegarse con ONNX Runtime QNN EP en entornos Linux AArch64 con aceleración Qualcomm.
- Prototipado y validación de modelos de clasificación cuantizados: el repositorio incluye scripts de ejemplo (`examples/classify.py`) y una receta de reconstrucción reproducible para comparar FP32 frente a INT8.
- Evaluación de precisión en conjuntos propios: el modelo predice las 1.000 clases y el autor publica métricas top-1/top-5 sobre subconjuntos de ImageNetV2, lo que permite usar el paquete como referencia en auditorías de cuantización.
- Despliegue en sistemas embebidos con memoria limitada: los pesos INT8 de ~29 MiB reducen el footprint frente a la versión FP32, facilitando la integración en dispositivos con restricciones de memoria.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,23% / 87,89% | 67,90% / 86,89% | 68,09% / 87,02% | 67,90% / 86,89% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 75,96% / 93,80% | 76,09% / 93,36% | 76,09% / 93,34% | 76,09% / 93,36% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 84,16% / 97,21% | 83,92% / 96,92% | 84,08% / 97,03% | 83,92% / 96,92% |

Latencia Linux (JPEG a top-5, p95, mismo checkpoint y placa, 224 x 224, afinidad de CPU, orden ABBABAAB, 10 warmups y 500 imágenes por ejecución; mediana de cuatro mediciones p95 por brazo):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,428 ms | 2,563 ms | 5,27% |
| TFLite QNN delegate | 1,676 ms | 1,797 ms | 6,69% |
| QNN nativo | 4,815 ms | 5,047 ms | 4,61% |

El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que el consumo de potencia, térmico y de memoria no se ha medido.

## Requisitos de hardware

- VRAM/tamaño en memoria: los pesos INT8 ocupan ~29 MiB por formato; el modelo cabe holgadamente en memoria de dispositivos embebidos.
- GPU recomendadas: no aplica para GPU de escritorio; el paquete está orientado a NPU Qualcomm HTP (SoC ID 603, QAIRT 2.47.0) en Linux AArch64.
- Compatibilidad con GPU de consumo: no está indicada; el ejemplo Python de CPU funciona para validación, pero el rendimiento objetivo es en HTP.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN y QNN nativo (contexto compilado).
- Latencia estimada: p95 de 2,428 ms (ONNX QNN EP), 1,676 ms (TFLite QNN delegate) y 4,815 ms (QNN nativo) en el target de referencia, incluyendo decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11x-cls-int8 (este) | no disponible | 224 x 224 RGB | 68,23% top-1 FP32 / 67,90% ONNX en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLO11x-cls oficial (Ultralytics) | no disponible | 224 x 224 RGB | referencia FP32 del paquete | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO11 cls cuantizadas | no disponible | 224 x 224 RGB | no disponible | AGPL-3.0 | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa más amplia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial requiere cumplir las obligaciones de la AGPL, incluida la publicación del código fuente correspondiente en caso de distribución o uso en red; consultar la licencia de Ultralytics.
- El autor advierte que el modelo no es un modelo oficial de Qualcomm ni un modelo oficial sin modificar; las variantes ONNX y nativa aplican una normalización obligatoria de la codificación de atención para compatibilidad con el target.
- Las métricas de precisión se han medido sobre subconjuntos de ImageNetV2, no sobre el benchmark oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- La calidad original del modelo con la configuración por defecto del HTP no se ha vuelto a medir para este modelo; las mejoras de velocidad se reportan frente a una referencia compatible.
- No se han medido consumo de potencia, comportamiento térmico ni uso de memoria.
- El modelo está limitado a clasificación de imágenes en 1.000 clases de ImageNet; no soporta texto, agentes ni razonamiento.
- El contexto QNN compilado está restringido a Linux AArch64, SoC ID 603 y QAIRT 2.47.0; fuera de ese entorno no es utilizable.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11x-cls-int8
- Repositorio del paquete (descargas): https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO11x-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11x-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
