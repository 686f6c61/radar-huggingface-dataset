# anan19990108/yolo26s-cls-int8-onnx-tflite-qnn

## Resumen

YOLO26s classification INT8 es un paquete de modelos cuantizados a precisión INT8 derivados del checkpoint oficial de clasificación YOLO26s de Ultralytics. El modelo original predice 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles, y esta versión redistribuye el mismo clasificador en tres formatos listos para despliegue en dispositivos Qualcomm: ONNX, TFLite y un contexto compilado para el backend HTP de QNN.

El paquete está orientado a inferencia de muy baja latencia en hardware Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64). Los pesos y activaciones neuronales se ejecutan en INT8 sobre el HTP, con sesgos y acumuladores en INT32, mientras que el preprocesado JPEG y el ranking final se ejecutan en el host. Según las mediciones del autor, cada runtime se mantiene a menos de un punto porcentual del modelo FP32 en Top-1 y Top-5 sobre tres subconjuntos de ImageNetV2.

Es relevante porque demuestra un flujo completo de cuantización y empaquetado multi-runtime para clasificación de imágenes en el borde, con recetas de calibración deterministas y comparativas de latencia reproducibles. El repositorio ocupa 0,0 GB según Hugging Face y los artefactos individuales rondan los 6,6-6,7 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (familia YOLO26s, checkpoint `yolo26s-cls.pt`); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones en 8 bits, sesgos/acumuladores INT32); referencia FP32 disponible para comparación |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés correspondientes a las 1.000 clases de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, 6,71 MiB), TFLite (`tflite/model.tflite`, 6,70 MiB), contexto QNN nativo (`qnn/linux-aarch64-htp/context.bin`, 6,63 MiB) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada del checkpoint oficial de clasificación YOLO26s publicado por Ultralytics (`yolo26s-cls.pt`, release v8.4.0). La arquitectura subyacente es la red de clasificación de la familia YOLO26, que toma recortes RGB de 224 × 224 y produce puntuaciones sobre las 1.000 clases de ImageNet. No se detallan en la información disponible el número de capas, el número de parámetros ni la composición exacta del dataset de entrenamiento original.

La contribución de este repositorio es el proceso de cuantización y empaquetado: cuantización post-entrenamiento (PTQ) con una receta de calibración determinista, transformaciones de grafo para adaptar la atención soportada por el HTP de Qualcomm, y exportación a tres runtimes (ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN). El ejemplo `examples/rebuild/README.md` documenta las transformaciones de grafo y la receta de calibración, y `config.json` incluye hashes de los checkpoints, etiquetas, preprocesado, layouts de tensores y codificaciones de probabilidad. La comparativa de latencia usa pesos PTQ por defecto con E/S en coma flotante restauradas para el brazo de referencia ONNX/nativo.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 con pesos y activaciones en 8 bits y acumulación en INT32.
- Ejecución en tres runtimes: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Preprocesado y ranking en host (decodificación JPEG en memoria, recorte, empaquetado y ordenación Top-5).
- Ejemplos en Python 3.12 (`examples/classify.py`) con soporte de `--runtime tflite` y flujo nativo (`--write-native-input`, `run-native.sh`, `--read-native-scores`).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación en el borde sobre SoC Qualcomm: el contexto QNN nativo (`context.bin`) se ejecuta directamente en el HTP con latencias p95 de 2,197 ms desde JPEG a Top-5, adecuado para pipelines de cámara en dispositivos con QAIRT 2.47.0 y Linux AArch64.
- Etiquetado automático de imágenes a gran escala: el modelo ONNX INT8 (6,71 MiB) permite procesar lotes de recortes 224 × 224 en servidores con ONNX Runtime QNN EP manteniendo una precisión a menos de un punto porcentual del FP32.
- Integración en aplicaciones móviles o embebidas con LiteRT/TFLite: el artefacto `model.tflite` (6,70 MiB) se despliega con el delegado QNN y ofrece la latencia p95 más baja de las tres opciones (0,817 ms desde JPEG a Top-5).
- Filtrado previo en pipelines de visión: usar la clasificación Top-5 para descartar o enrutar imágenes antes de etapas más costosas (detección, segmentación), aprovechando el bajo coste de inferencia.
- Validación de cuantización en CI: el repositorio incluye `evaluation/results.json` con hashes de artefactos y precisión por runtime, lo que permite comparar automáticamente nuevas exportaciones frente a la referencia.
- Reproducción de la receta de calibración: `examples/rebuild/README.md` permite regenerar el grafo corregido y la calibración determinista para adaptar el flujo a otros checkpoints de la familia YOLO26.
- Benchmarking de runtimes QNN: los scripts de ejemplo y las mediciones ABBABAAB con 500 imágenes permiten comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo en la misma placa.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos; cada modelo predice las 1.000 clases. Medido el 2026-12-10.

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63,29% / 84,59% | 62,93% / 83,90% | 63,11% / 83,83% | 62,93% / 83,90% |
| ImageNetV2 Threshold0.7 subconjunto disjunto | 3902 | 72,35% / 91,65% | 72,17% / 91,13% | 72,22% / 90,90% | 72,17% / 91,13% |
| ImageNetV2 TopImages confirmación disjunta final | 3869 | 81,57% / 96,17% | 81,75% / 95,86% | 81,88% / 95,86% | 81,75% / 95,86% |

Latencia en Linux (JPEG a Top-5, p95; mediana de cuatro mediciones p95 por brazo; diez warmups y 500 imágenes por ejecución; orden ABBABAAB):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,888 ms | 1,048 ms | 15,32% |
| TFLite QNN delegate | 0,817 ms | 0,889 ms | 8,06% |
| QNN nativo | 2,197 ms | 2,496 ms | 11,98% |

Notas del autor: los resultados no son la validación oficial de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido; Threshold0.7 y TopImages son subconjuntos disjuntos fijos y el conjunto TopImages final se abrió tras superar los dos primeros. Las mediciones de potencia, térmicas y de memoria no están disponibles.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; los artefactos pesan entre 6,63 y 6,71 MiB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no aplica GPU convencional; el destino es el HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64).
- Cabe en hardware de consumo: sí, en dispositivos con SoC Qualcomm compatibles; también se ejecuta en CPU mediante los ejemplos en Python (ONNX/TFLite) sin requisitos de GPU.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo vía `run-native.sh`; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de imagen).
- Latencia y throughput: p95 desde JPEG a Top-5 de 0,888 ms (ONNX QNN EP), 0,817 ms (TFLite QNN delegate) y 2,197 ms (QNN nativo) en la placa de referencia; throughput no publicado.
- Entorno: Python 3.12 para los ejemplos; `requirements.txt` incluido en el paquete.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s-cls INT8 (este) | Clasificador CNN cuantizado INT8 | 224 × 224 RGB | Top-1 62,93-81,88% según subconjunto ImageNetV2 | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLO26s-cls FP32 (Ultralytics) | Clasificador CNN FP32 | 224 × 224 RGB | Top-1 63,29-81,57% en los mismos subconjuntos | AGPL-3.0 | Release oficial de Ultralytics |
| Otros clasificadores ImageNet móviles (p. ej. MobileNetV3, EfficientNet-Lite) | Clasificadores CNN ligeros | 224 × 224 RGB | No disponible en la información proporcionada | Varía (Apache-2.0, BSD, etc.) | Amplia disponibilidad en TFLite/ONNX |

La comparativa con modelos de terceros no se puede completar con datos verificados en la información proporcionada; las cifras de YOLO26s FP32 son la referencia directa del propio autor.

## Limitaciones y advertencias

- Los resultados de precisión no son la validación oficial de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido; pueden estar sesgados al alza.
- El contexto QNN nativo está compilado para un objetivo concreto (Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otros SoC o versiones de QAIRT sin recompilación.
- La licencia AGPL-3.0 impone obligaciones de copyleft en uso comercial y redistribución; Ultralytics ofrece licencias comerciales alternativas según su página de licencias.
- El modelo solo realiza clasificación de imagen en 1.000 clases de ImageNet; no soporta detección, segmentación, texto ni otras modalidades.
- No hay mediciones de potencia, térmicas ni de memoria publicadas, lo que limita la planificación de despliegues en producción.
- La comparativa de latencia es una reconstrucción propia del autor con E/S en coma flotante restauradas, no un modelo de Qualcomm descargado ni una exportación ONNX por defecto sin modificar.
- Riesgo de sesgo heredado del checkpoint original de YOLO26s y de ImageNet; no se documentan análisis de sesgo específicos.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26s-cls-int8-onnx-tflite-qnn
- ONNX: https://huggingface.co/anan19990108/yolo26s-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolo26s-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/yolo26s-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLO26s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
