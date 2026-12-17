# anan19990108/yolov8m-cls-int8

## Resumen

YOLOv8m-cls-int8 es un paquete de modelos de clasificación de imágenes derivado del checkpoint oficial de clasificación YOLOv8m de Ultralytics, cuantizado a INT8 y distribuido en tres formatos: ONNX, TFLite y un contexto HTP compilado para Qualcomm. El modelo clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet. Lo publica el usuario anan19990108 en Hugging Face con licencia AGPL-3.0.

El interés de este paquete no está en la arquitectura base (el clasificador YOLOv8m de Ultralytics, de unos 16,5 MiB en pesos INT8), sino en que ofrece artefactos listos para ejecutar sobre aceleradores Qualcomm HTP en Linux AArch64 (SoC ID 603, QAIRT 2.47.0), con medidas de precisión y latencia documentadas frente a la versión FP32 y a una referencia de cuantización PTQ por defecto de Qualcomm.

Es relevante para desarrolladores que despliegan clasificación de imágenes en dispositivos con NPU Qualcomm y necesitan una alternativa cuantizada verificada, con receta de reconstrucción reproducible y sin depender de un modelo propietario descargado de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m classification (Ultralytics), red convolucional de clasificación |
| Parametros totales | no disponible (pesos INT8 de 16,56 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (ONNX, TFLite y contexto QNN HTP) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (16,56 MiB), TFLite (16,57 MiB), QNN context.bin (16,56 MiB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en la arquitectura YOLOv8m de Ultralytics, que predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224. Los pesos originales provienen del checkpoint oficial `yolov8m-cls.pt` (release v8.4.0 de Ultralytics) y se han transformado y cuantizado a INT8 mediante un flujo de calibración determinista documentado en el repositorio (`examples/rebuild/README.md`), que incluye las transformaciones de grafo y la receta de calibración.

El paquete no documenta el número de tokens ni la composición del dataset de entrenamiento original (son datos de Ultralytics, no del autor del paquete). La cuantización se ha validado sobre ImageNetV2 en tres subconjuntos, y el autor indica explícitamente que el solapamiento con el conjunto de entrenamiento es desconocido y que estas medidas no sustituyen al benchmark oficial de validación de ImageNet. La innovación destacable es la portabilidad: el mismo checkpoint se ofrece como ONNX, TFLite y contexto HTP compilado para el backend QNN de Qualcomm.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Preprocesamiento y postprocesado definidos en `config.json` (etiquetas, layout de tensores, codificación de probabilidades).
- Ejemplos de Python (CPU, TFLite y ruta nativa QNN) y script de reconstrucción reproducible.
- No soporta generación de texto, tool calling, agentes, visión general (solo clasificación), audio ni capacidades multilingües.

## Casos de uso

- Clasificación en dispositivos con NPU Qualcomm: el contexto HTP compilado permite ejecutar la inferencia en el acelerador de un SoC Qualcomm (ID 603) en Linux AArch64, con latencias p95 de 1,1–2,6 ms por imagen según runtime.
- Pipelines de visión en el borde (edge): el paquete ONNX/TFLite de 16,5 MiB cabe en memoria de dispositivos embebidos y se integra en aplicaciones LiteRT o ONNX Runtime sin GPU dedicada.
- Filtrado y etiquetado previo de imágenes: clasificación rápida de recortes 224 × 224 para enrutar imágenes a modelos más pesados o a revisión humana.
- Verificación de despliegues cuantizados: los datos de precisión (Top-1/Top-5 en ImageNetV2) y de latencia permiten comparar el impacto de la cuantización INT8 frente a FP32 antes de adoptar el modelo en producción.
- Reproducción de cuantización: la receta de calibración y las transformaciones de grafo sirven como plantilla para cuantizar otros checkpoints YOLOv8 con el flujo PTQ de Qualcomm.
- Benchmarking de runtimes QNN: los scripts de ejemplo (ONNX, TFLite, nativo) permiten medir latencia y precisión de cada backend sobre el mismo hardware y entrada.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, medida el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,05% / 85,68% | 64,62% / 84,85% | 64,80% / 84,87% | 64,62% / 84,85% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 73,65% / 92,62% | 73,35% / 91,82% | 73,53% / 91,98% | 73,35% / 91,82% |
| ImageNetV2 TopImages, confirmación disjunta final | 3869 | 82,32% / 97,05% | 82,27% / 96,77% | 82,32% / 96,77% | 82,27% / 96,77% |

Latencia p95 de JPEG a top-5 en Linux (mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, 10 warmups y 500 imágenes por ejecución; mediana de cuatro medidas p95 por brazo):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,305 ms | 1,468 ms | 11,10% |
| TFLite QNN delegate | 1,117 ms | 1,174 ms | 4,78% |
| QNN nativo | 2,612 ms | 2,972 ms | 12,14% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparación; no es un modelo descargado de Qualcomm. El tiempo incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. La aritmética neuronal corre en HTP; el preprocesado JPEG y el ranking, en el host. El autor indica que el consumo de energía, térmica y memoria no se ha medido.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa unos 0,1 GB en disco; cada artefacto pesa aproximadamente 16,5 MiB. No se publican requisitos de memoria en ejecución.
- GPU recomendadas: no aplica; el paquete está orientado a CPU (ONNX Runtime, LiteRT) y a NPU Qualcomm HTP (SoC ID 603, QAIRT 2.47.0).
- Cabe en dispositivos embebidos con NPU Qualcomm; no se documenta soporte en GPU de consumo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP en Linux AArch64. Python 3.12 para los ejemplos.
- Latencia: p95 de 1,117 ms (TFLite QNN delegate), 1,305 ms (ONNX QNN EP) y 2,612 ms (QNN nativo) por imagen en el hardware de referencia. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m-cls-int8 (este) | no disponible (16,56 MiB INT8) | 224 × 224 RGB | 64,62–82,32% Top-1 en ImageNetV2 según subconjunto | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLOv8m-cls (FP32, Ultralytics) | no disponible | 224 × 224 RGB | 65,05–82,32% Top-1 en ImageNetV2 (referencia FP32 del paquete) | AGPL-3.0 | GitHub Ultralytics |
| Checkpoint cuantizado con PTQ train400 por defecto de Qualcomm | no disponible | 224 × 224 RGB | Precisión verificada en el fixture de 500 imágenes; p95 de referencia 1,174–2,972 ms | no disponible | No es un modelo descargado de Qualcomm |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El solapamiento entre ImageNetV2 y el conjunto de entrenamiento original es desconocido; las métricas presentadas no sustituyen al benchmark oficial de validación de ImageNet.
- La licencia AGPL-3.0 impone obligaciones de código abierto en uso comercial y de red; debe revisarse junto con la licencia de Ultralytics antes de desplegar en producción.
- El contexto QNN compilado está atado a un hardware concreto (Qualcomm SoC ID 603, QAIRT 2.47.0, Linux AArch64); no es portable a otras plataformas.
- No se han medido consumo de energía, comportamiento térmico ni uso de memoria.
- El modelo solo realiza clasificación de imágenes; no tiene capacidades de texto, agentes ni tool calling.
- Los pesos INT8 introducen una pérdida de precisión de hasta aproximadamente un punto porcentual frente a FP32 en las métricas evaluadas.
- El autor no documenta sesgos del modelo ni limitaciones por dominio; al ser un clasificador ImageNet, hereda los sesgos y clases del dataset original.
- El repositorio tiene 71 descargas y 0 likes; no hay evidencia de adopción amplia ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8m-cls-int8
- Paquete completo (descarga): https://huggingface.co/anan19990108/yolov8m-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv8m classification: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8m-cls.pt
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: evaluation/results.json (en el repositorio del paquete)
- Receta de reconstrucción: examples/rebuild/README.md (en el repositorio del paquete)
