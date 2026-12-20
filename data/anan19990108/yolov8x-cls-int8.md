# anan19990108/yolov8x-cls-int8

## Resumen

`anan19990108/yolov8x-cls-int8` es una versión cuantizada a INT8 del clasificador de imágenes YOLOv8X de Ultralytics, preparada para inferencia en dispositivos de borde. El modelo clasifica imágenes RGB de 224×224 en las 1.000 clases de ImageNet y se distribuye en tres formatos: ONNX (grafo QDQ), TFLite y un contexto QNN específico para el HTP de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47). Lo publica el usuario `anan19990108` en Hugging Face, derivado del checkpoint oficial `yolov8x-cls.pt` de la release v8.4.0 de Ultralytics.

La particularidad de esta versión es que elimina la cuantización terminal de Softmax y devuelve logits enteros en lugar de probabilidades, preservando el orden Top-5. Incluye un `config.json` con las 1.000 etiquetas, nombres exactos de tensores, formas, escalas y puntos cero, además de scripts de ejemplo para ONNX, TFLite y la ruta nativa QNN. El repositorio ocupa 0,3 GB y cada artefacto pesa en torno a 55 MiB.

Es relevante para desarrolladores que necesitan un clasificador ImageNet compacto y de baja latencia en hardware Qualcomm, con precisión verificada frente a FP32 en subconjuntos de ImageNetV2 y latencias p95 del orden de 2-5 ms en Linux.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv8X classification, Ultralytics v8.4.0) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones W8A8, sesgo/acumulación INT32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ), TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en la arquitectura YOLOv8X de Ultralytics, en su variante de clasificación (`yolov8x-cls`), que procesa entradas RGB de 224×224 y produce logits sobre las 1.000 clases de ImageNet. La versión publicada aplica cuantización de 8 bits a pesos y activaciones (W8A8) con acumulación y sesgos en INT32, y sustituye la salida Softmax cuantizada por logits enteros. Los códigos de salida se decodifican como `(code − zero_point) × scale`; no son probabilidades, por lo que deben ordenarse de forma descendente y resolver empates por ID de clase.

No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, técnicas de ajuste). El checkpoint de origen es el oficial de Ultralytics v8.4.0, con SHA-256 `78eee110c8dddafcd5b0b7742eba9a351f117a2f67944c86019bd53138f00954`. El autor indica que el solapamiento con el conjunto de entrenamiento de ImageNet es desconocido. Se incluyen instrucciones de reconstrucción para reproducir los grafos ONNX y TFLite a partir de artefactos fijados.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de entradas RGB de 224×224.
- Salida de logits enteros cuantizados con orden Top-5 preservado.
- Inferencia en tres runtimes: ONNX (QDQ), TFLite y QNN nativo sobre HTP de Qualcomm.
- Ejecución en CPU mediante los backends de ejemplo (ONNX y TFLite) y en acelerador HTP en Linux AArch64.
- Decodificación de etiquetas y metadatos (escalas, puntos cero, formas) a través de `config.json`.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación en dispositivos de borde con Qualcomm HTP: el contexto QNN nativo permite ejecutar la inferencia en el acelerador HTP (SoC ID 603) con latencias p95 de 5,15 ms por imagen, adecuado para cámaras o dispositivos móviles con presupuesto de cómputo limitado.
- Etiquetado automático de imágenes a gran escala: el modelo clasifica 1.000 categorías ImageNet con Top-1 superior al 67 % en ImageNetV2 MatchedFrequency, útil para preetiquetar datasets o filtrar contenido.
- Filtrado y moderación de contenido visual: al devolver logits enteros y orden Top-5, se pueden aplicar umbrales sobre clases concretas para descartar o marcar imágenes en pipelines de ingestión.
- Integración en aplicaciones móviles Android con TFLite: el artefacto TFLite (55,31 MiB) con entrada INT8 y delegado QNN validado permite desplegar el clasificador en apps nativas con latencia p95 de 2,35 ms.
- Servicios de búsqueda visual y recuperación: usar los logits o las clases Top-K como características semánticas para indexar y recuperar imágenes similares en catálogos.
- Monitorización industrial y control de calidad: clasificación rápida de piezas o escenas en líneas de producción con hardware embebido, aprovechando el bajo consumo y la latencia de milisegundos.
- Benchmarking de cuantizadores y runtimes: el paquete incluye métricas comparativas FP32 frente a ONNX, TFLite y nativo, útil para evaluar contratos de despliegue y precisión de cuantización en un caso real.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre subconjuntos de ImageNetV2 (mismos recortes RGB, 1.000 clases):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,78 % / 87,40 % | 67,58 % / 87,39 % | 67,62 % / 87,44 % | 67,58 % / 87,39 % |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,01 % / 93,44 % | 75,47 % / 93,44 % | 75,68 % / 93,44 % | 75,47 % / 93,44 % |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 84,03 % / 97,29 % | 83,87 % / 97,11 % | 83,77 % / 97,16 % | 83,87 % / 97,11 % |

Latencia Linux (JPEG a Top-5, p95, 500 imágenes por ejecución, orden ABBABAAB, 10 calentamientos, core 7, mediana de cuatro p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,834 ms | 3,032 ms | 6,54 % |
| TFLite QNN delegate | 2,352 ms | 2,399 ms | 1,95 % |
| QNN nativo | 5,153 ms | 5,495 ms | 6,23 % |

Las mediciones incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. Los pesos y activaciones se ejecutan como W8A8 en HTP con sesgo/acumulación INT32. No hay mediciones de potencia, térmica ni memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM/RAM estimada: cada artefacto pesa unos 55 MiB (ONNX 55,22 MiB, TFLite 55,31 MiB, QNN 55,25 MiB); el repositorio completo ocupa 0,3 GB. El consumo en memoria durante la inferencia no está documentado.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está orientado a CPU y al acelerador HTP de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47).
- Consumer GPU: no se documenta soporte GPU; los ejemplos usan backends de CPU.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN, y runtime QNN nativo. Los scripts de ejemplo (`examples/classify.py`, `examples/run-native.sh`) cubren las tres rutas.
- Latencia y throughput: p95 de 2,35-5,15 ms por imagen según runtime en Linux (ver tabla de benchmarks); no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/yolov8x-cls-int8` | no disponible | 224×224 RGB | INT8 (W8A8) | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLOv8X classification oficial (Ultralytics v8.4.0) | no disponible | 224×224 RGB | FP32 | AGPL-3.0 | GitHub Ultralytics (checkpoint .pt) |
| Otros clasificadores ImageNet cuantizados | no disponible | 224×224 RGB | INT8 | variable | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la única comparación concreta disponible es frente a la versión FP32 del mismo checkpoint, con diferencias inferiores a un punto porcentual en todas las métricas y distribuciones evaluadas.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicación del código fuente derivado; revisar antes de uso comercial propietario.
- Las salidas son logits enteros, no probabilidades; cualquier umbral o interpretación debe aplicar la decodificación `(code − zero_point) × scale` y ordenar de forma descendente con desempate por ID de clase.
- El solapamiento del entrenamiento original con ImageNet es desconocido, por lo que las métricas sobre ImageNetV2 no equivalen a validación oficial de ImageNet.
- El contexto QNN es específico del objetivo (SoC ID 603, QAIRT 2.47, Linux AArch64); no es portable a otros SoC ni versiones de SDK sin reconstrucción.
- No hay mediciones de potencia, térmica ni memoria, lo que dificulta planificar presupuestos energéticos en producción.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original de Ultralytics; no se documentan análisis de sesgo.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La cuantización puede degradar ligeramente la precisión en clases poco representadas; las métricas publicadas solo cubren agregados Top-1/Top-5.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8x-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Descarga QNN context: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint original YOLOv8X classification (Ultralytics v8.4.0): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8x-cls.pt
