# anan19990108/yolo26l-cls-int8

## Resumen

`anan19990108/yolo26l-cls-int8` es una versión cuantizada a INT8 del clasificador de imágenes YOLO26L de Ultralytics, publicada por el usuario anan19990108. El modelo realiza clasificación de imágenes a 224×224 sobre las 1.000 clases de ImageNet y se distribuye en tres formatos compilados para despliegue en el borde: ONNX (con QDQ), TFLite y un contexto nativo QNN para el HTP de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47).

La aportación principal frente al checkpoint original es la cuantización de pesos y activaciones a 8 bits (W8A8 con acumulación INT32) manteniendo una precisión dentro de un punto porcentual respecto al modelo FP32 en las tres distribuciones de evaluación reportadas. Además, el modelo devuelve logits enteros en lugar de probabilidades tras Softmax, lo que preserva el orden Top-5 en puntuaciones pequeñas y elimina la cuantización terminal de la capa Softmax.

Es relevante para desarrolladores que necesitan ejecutar un clasificador de alta precisión en dispositivos con aceleración NPU/HTP de Qualcomm con latencias de milisegundo (p95 de 1,18 ms a 2,93 ms según runtime) y un tamaño de artefacto de unos 14 MiB por formato. La licencia AGPL-3.0 condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO26L (clasificador), cuantizada W8A8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones W8A8, sesgo/acumulación INT32) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ), TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint oficial `yolo26l-cls.pt` de Ultralytics (release v8.4.0, SHA-256 original `7a3aebb7de6f5d79f0153da627a5f68bd3d7df30e648c0fdb7f9217986ee129e`). La arquitectura subyacente es el clasificador YOLO26L, una CNN de la familia YOLO26 orientada a clasificación de imágenes a 224×224 sobre ImageNet (1.000 clases). No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de ajuste fino con RLHF/DPO, ya que el modelo base es un clasificador de visión y la model card no los documenta.

La innovación técnica destacable es la cuantización W8A8 completa con acumulación INT32 y la decisión de eliminar la cuantización terminal de Softmax: el modelo devuelve logits enteros (códigos) que deben decodificarse como `(code − zero_point) × scale` y ordenarse de forma descendente, rompiendo empates por ID de clase. El archivo `config.json` incluye las 1.000 etiquetas, nombres exactos de tensores, formas, escalas y zero points. Se proporcionan instrucciones de reconstrucción (`examples/rebuild/README.md`) para reproducir los grafos ONNX y TFLite a partir de artefactos fijados, y el contexto QNN nativo es específico del target (SoC ID 603).

## Capacidades

- Clasificación de imágenes a 224×224 sobre las 1.000 clases de ImageNet.
- Inferencia cuantizada INT8 con entrada RGB entera (UINT8 en ONNX/QNN, INT8 menos 128 en TFLite) y salida de logits enteros.
- Ejecución en tres runtimes: ONNX Runtime (con QNN Execution Provider validado en Linux), TFLite (con delegado QNN validado en Linux) y QNN nativo sobre HTP de Qualcomm.
- Decodificación de logits a puntuaciones mediante escala y zero point, con ordenación Top-K por código descendente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vídeo.

## Casos de uso

- Clasificación en el borde con NPU Qualcomm: el contexto QNN nativo (SoC ID 603) permite ejecutar el clasificador directamente sobre el HTP con latencia p95 de 2,93 ms (JPEG a Top-5, incluyendo decodificación en host), adecuado para cámaras industriales o dispositivos IoT con presupuesto de latencia estricto.
- Filtrado previo en pipelines de visión: usar el modelo como etapa de clasificación rápida (1,18 ms p95 con TFLite QNN delegate) para descartar o enrutar imágenes antes de modelos más costosos como detectores o segmentadores.
- Moderación y etiquetado automático de contenido: clasificación Top-5 sobre imágenes de usuario en servicios web, aprovechando el tamaño reducido (13,8–14,0 MiB por formato) para despliegue en contenedores ligeros.
- Clasificación en dispositivos móviles y embebidos: el formato TFLite INT8 (13,98 MiB) con entrada INT8 es compatible con delegados QNN en Android/Linux, útil para aplicaciones de reconocimiento de objetos cotidianos sin conexión.
- Verificación de precisión en producción: los scripts de ejemplo (`examples/classify.py`) permiten comparar la salida ONNX, TFLite y nativa frente a FP32 sobre un conjunto propio, validando que la degradación se mantiene dentro del punto porcentual reportado.
- Automatización de control de calidad visual: clasificación de piezas o productos en líneas de fabricación con entrada RGB 224×224, donde la salida de logits enteros simplifica la integración con lógica de umbrales en el host.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 reportada por el autor (prediciendo las 1.000 clases, mismos recortes RGB):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,50% / 87,38% | 67,38% / 87,27% | 67,49% / 87,32% | 67,38% / 87,27% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,09% / 93,41% | 75,86% / 93,54% | 75,99% / 93,49% | 75,86% / 93,54% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 83,25% / 97,26% | 83,25% / 97,16% | 83,64% / 97,26% | 83,25% / 97,16% |

Latencia Linux (JPEG a Top-5, p95, mismas condiciones de medición: orden ABBABAAB, 10 calentamientos, 500 imágenes por ejecución, core 7, mediana de cuatro valores p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,545 ms | 1,714 ms | 9,88% |
| TFLite QNN delegate | 1,183 ms | 1,267 ms | 6,61% |
| QNN nativo | 2,927 ms | 3,273 ms | 10,56% |

Las mediciones incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. No se reportan mediciones de potencia, térmicas ni de memoria. El autor advierte que no son resultados oficiales de validación de ImageNet y que el solapamiento con el entrenamiento upstream es desconocido.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el artefacto por formato ocupa entre 13,80 y 14,01 MiB, por lo que la huella en memoria es muy reducida (del orden de decenas de MiB incluyendo activaciones).
- GPU recomendadas: no aplica para los runtimes validados; el despliegue está orientado a NPU/HTP de Qualcomm (SoC ID 603) y a backends CPU para los ejemplos en Python.
- Cabe en GPU consumer y en dispositivos embebidos: sí, el tamaño de 14 MiB por formato permite ejecución en dispositivos móviles y embebidos con delegado QNN; no se documenta compatibilidad con CUDA.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider (Linux), TFLite con delegado QNN (Linux), QNN nativo sobre HTP con QAIRT 2.47 y Linux AArch64; los ejemplos de Python usan backends CPU.
- Latencia y throughput estimados: p95 de 1,183 ms (TFLite QNN delegate), 1,545 ms (ONNX QNN EP) y 2,927 ms (QNN nativo) para el pipeline completo JPEG a Top-5 sobre 500 imágenes. No se reporta throughput (imágenes por segundo) ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/yolo26l-cls-int8 | no disponible | 224×224 RGB | 67,38% Top-1 / 87,27% Top-5 (ImageNetV2 MatchedFrequency, ONNX) | AGPL-3.0 | Hugging Face, ONNX/TFLite/QNN |
| Ultralytics/YOLO26L (FP32, base) | no disponible | 224×224 RGB | 67,50% Top-1 / 87,38% Top-5 (ImageNetV2 MatchedFrequency) | AGPL-3.0 | Ultralytics, checkpoint .pt |
| Otros clasificadores ImageNet cuantizados INT8 | no disponible | 224×224 RGB | no disponible | variable | no disponible |

La comparativa directa más relevante es con el checkpoint FP32 del que deriva: la versión INT8 pierde entre 0,01 y 0,23 puntos porcentuales de Top-1 según runtime y distribución, a cambio de reducir el tamaño a unos 14 MiB y habilitar inferencia en HTP con latencias de milisegundo. No se dispone de datos de otros clasificadores cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un clasificador ImageNet hereda los sesgos de las 1.000 clases de ImageNet y del dataset de entrenamiento upstream, cuyo solapamiento con las evaluaciones es desconocido.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo siempre asigna una de las 1.000 clases aunque la imagen no pertenezca a ninguna; no se reporta clase "desconocida".
- Limitaciones de contexto o idioma: entrada fija de 224×224 RGB; no es multilingüe ni procesa texto. Los resultados de precisión son sobre ImageNetV2 y subconjuntos disjuntos, no sobre la validación oficial de ImageNet.
- Restricciones de licencia: AGPL-3.0, lo que obliga a liberar el código derivado en caso de distribución o servicio en red; para uso comercial cerrado puede requerir licencia alternativa de Ultralytics.
- Caveats para producción: el contexto QNN nativo es específico del target (SoC ID 603, QAIRT 2.47, Linux AArch64) y no es portable; las mediciones de latencia excluyen lectura de ficheros e inicialización; no hay datos de potencia, térmica ni memoria; la salida son logits enteros, no probabilidades, por lo que cualquier consumidor debe aplicar la decodificación `(code − zero_point) × scale` y ordenar por código descendente rompiendo empates por ID de clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26l-cls-int8
- Repositorio del paquete ONNX/TFLite/QNN: https://huggingface.co/anan19990108/yolo26l-cls-int8-onnx-tflite-qnn
- Checkpoint original YOLO26L (Ultralytics v8.4.0): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26l-cls.pt
- Detalles de evaluación: `evaluation/results.json` (dentro del repositorio)
- Instrucciones de reconstrucción: `examples/rebuild/README.md` (dentro del repositorio)
- Licencia: `LICENSE` (AGPL-3.0, dentro del repositorio)
- Avisos de terceros: `THIRD_PARTY_LICENSES.txt` (dentro del repositorio)
- Sumas de verificación: `SHA256SUMS` (dentro del repositorio)
