# anan19990108/yolo26l-cls-int8-onnx-tflite-qnn

## Resumen

YOLO26L-cls-int8 es una versión cuantizada a INT8 del clasificador de imágenes YOLO26L de Ultralytics, publicada por el usuario anan19990108 en Hugging Face. El modelo original está entrenado sobre ImageNet y clasifica imágenes RGB de 224×224 en 1.000 clases. Esta variante convierte los pesos y activaciones a 8 bits y se distribuye en tres formatos: ONNX (QDQ), TFLite y un contexto nativo de QNN para el HTP de Qualcomm, lo que permite ejecutarlo en dispositivos con aceleración NPU.

La diferencia principal respecto al checkpoint original es que el modelo devuelve logits cuantizados enteros en lugar de probabilidades tras Softmax, preservando el orden Top-5 en puntuaciones pequeñas y eliminando la cuantización terminal. El paquete ocupa unos 0,1 GB e incluye un `config.json` con las 1.000 etiquetas, nombres de tensores, formas, escalas y puntos cero, además de scripts de ejemplo para inferencia en CPU y en el HTP nativo de Linux AArch64.

Su relevancia radica en que proporciona una ruta de despliegue edge lista para usar con pérdida de precisión inferior a un punto porcentual respecto a FP32 en los conjuntos evaluados, y con latencias p95 de entre 1,2 y 2,9 ms en el HTP de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imágenes (familia YOLO26, checkpoint `yolo26l-cls.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8 en HTP, con sesgos y acumulación INT32); entrada UINT8 en ONNX y QNN, INT8 con desplazamiento de −128 en TFLite |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ, 14,01 MiB), TFLite (13,98 MiB), contexto QNN nativo (13,80 MiB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial `yolo26l-cls.pt` de Ultralytics, release v8.4.0 (SHA-256 del original: `7a3aebb7de6f5d79f0153da627a5f68bd3d7df30e648c0fdb7f9217986ee129e`). Se trata de un clasificador de imágenes de la familia YOLO26 en su variante "large" (L), con entrada RGB de 224×224 y salida sobre 1.000 clases de ImageNet. No se dispone de datos sobre el número de parámetros, el número de tokens de entrenamiento (no aplica) ni la composición exacta del dataset más allá de ImageNet.

La innovación técnica de esta publicación es el pipeline de cuantización y empaquetado: se generan dos grafos (ONNX QDQ y TFLite) más un contexto QNN específico para el SoC ID 603 con QAIRT 2.47 en Linux AArch64. La cuantización es W8A8 con acumulación INT32 en el HTP. El modelo elimina la cuantización terminal de Softmax y devuelve logits enteros; la decodificación se realiza como `(code − zero_point) × scale`, ordenando los códigos de forma descendente y resolviendo empates por ID de clase. El repositorio incluye instrucciones de reconstrucción para reproducir los grafos a partir de artefactos fijados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de entradas RGB de 224×224.
- Inferencia cuantizada INT8 con salida en logits enteros (no probabilidades), preservando el orden Top-5.
- Ejecución en tres runtimes: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN y QNN nativo sobre HTP.
- Inferencia en CPU mediante backends de ONNX y TFLite incluidos en los scripts de ejemplo.
- Decodificación de etiquetas y ranking Top-5 mediante el `config.json` incluido (escalas, puntos cero, nombres de tensores).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el contexto QNN nativo está validado para SoC ID 603 en Linux AArch64, con latencia p95 de 2,927 ms por imagen, adecuado para pipelines de visión en tiempo real en cámaras o robots.
- Clasificación en servidores Linux con aceleración QNN: el grafo ONNX con QNN EP ofrece 1,545 ms p95, útil para servicios de etiquetado de imágenes de alto throughput.
- Aplicaciones móviles o embebidas con TFLite: el modelo TFLite (13,98 MiB) con delegado QNN logra 1,183 ms p95, pensado para apps Android o Linux embebido con aceleración NPU.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en 1.000 categorías para triaje previo antes de modelos más costosos.
- Organización y etiquetado automático de bibliotecas de imágenes: el modelo puede clasificar lotes de imágenes en CPU o NPU para indexar colecciones por categoría.
- Prototipado de pipelines de visión con cuantización: los scripts de ejemplo y el `config.json` permiten validar la precisión y el contrato de salida antes de integrar el modelo en producción.
- Benchmarking de cuantizadores y runtimes: el repositorio incluye comparativas de latencia y precisión entre ONNX, TFLite y QNN nativo, útil para evaluar despliegues en hardware Qualcomm.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre ImageNetV2 (prediciendo las 1.000 clases):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,50% / 87,38% | 67,38% / 87,27% | 67,49% / 87,32% | 67,38% / 87,27% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,09% / 93,41% | 75,86% / 93,54% | 75,99% / 93,49% | 75,86% / 93,54% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 83,25% / 97,26% | 83,25% / 97,16% | 83,64% / 97,26% | 83,25% / 97,16% |

Latencia en Linux (JPEG a Top-5, p95, 500 imágenes por ejecución, orden ABBABAAB, 10 warmups, core 7):

| Runtime | p95 candidato | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,545 ms | 1,714 ms | 9,88% |
| TFLite QNN delegate | 1,183 ms | 1,267 ms | 6,61% |
| QNN nativo | 2,927 ms | 3,273 ms | 10,56% |

Las mediciones incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. No se dispone de mediciones de potencia, térmicas ni de memoria. Los resultados no son validación oficial de ImageNet y el solapamiento con el entrenamiento original es desconocido.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa entre 13,80 y 14,01 MiB en disco, por lo que la huella en memoria es mínima (del orden de decenas de MiB incluyendo buffers de activación).
- GPU recomendadas: no se especifican; el modelo está orientado a NPU Qualcomm (HTP) y CPU, no a GPU de escritorio.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; no requiere VRAM significativa.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN, QNN nativo (QAIRT 2.47, Linux AArch64, SoC ID 603) y backends CPU de ONNX/TFLite.
- Latencia estimada: p95 de 1,183 ms (TFLite QNN), 1,545 ms (ONNX QNN EP) y 2,927 ms (QNN nativo) en el hardware de referencia; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión Top-1 (ImageNetV2 MF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26L-cls-int8 (este) | no disponible | no aplica | 67,38% ONNX / 67,49% TFLite | AGPL-3.0 | Hugging Face, 3 formatos |
| YOLO26L-cls FP32 (Ultralytics, base) | no disponible | no aplica | 67,50% | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO26-cls (n/s/m) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos de otros clasificadores cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de precisión proceden de ImageNetV2 y no son validación oficial de ImageNet; el solapamiento con los datos de entrenamiento originales es desconocido.
- La salida son logits cuantizados enteros, no probabilidades; es obligatorio aplicar `(code − zero_point) × scale` y ordenar códigos descendentes con desempate por ID de clase.
- El contexto QNN nativo es específico del SoC ID 603, Linux AArch64 y QAIRT 2.47; no es portable a otros targets sin reconstrucción.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución; revisar antes de integrar en productos propietarios.
- No se han publicado mediciones de potencia, térmicas ni de memoria.
- El modelo solo realiza clasificación de imágenes; no soporta texto, audio, tool calling ni razonamiento.
- El autor es un usuario individual (anan19990108) con 41 descargas y 0 likes; el soporte y mantenimiento no están garantizados.
- La cuantización INT8 puede degradar la precisión en distribuciones de imagen distintas de las evaluadas; se recomienda validar en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn
- Checkpoint original YOLO26L-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26l-cls.pt
- Repositorio Ultralytics: https://github.com/ultralytics
- Descarga ONNX: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Configuración y etiquetas: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/blob/main/config.json
- Resultados de evaluación: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Instrucciones de reconstrucción: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
