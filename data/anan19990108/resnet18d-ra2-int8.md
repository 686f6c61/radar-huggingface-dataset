# anan19990108/resnet18d-ra2-int8

## Resumen

resnet18d-ra2-int8 es una versión cuantizada a 8 bits de un modelo ResNet-18D entrenado con recetas de aumento de datos RandAugment (ra2) y preentrenado en ImageNet-1k. Lo publica el usuario anan19990108 en Hugging Face, partiendo del checkpoint original de la librería timm (`timm/resnet18d.ra2_in1k`). El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

La relevancia de esta ficha no está en la arquitectura (una ResNet clásica), sino en el trabajo de empaquetado y cuantización orientado a inferencia en el borde. El autor incluye una evaluación de precisión sobre tres particiones de ImageNetV2 y mediciones de latencia p95 en un SoC QCS8550 con QAIRT 2.47.0, comparando contra una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub. Los tres artefactos (ONNX, TFLite y nativo) usan pesos y activaciones de 8 bits con entrada/salida en bytes.

Se trata de un modelo pequeño (ResNet-18D, en torno a 11-12 millones de parámetros), pensado para clasificación de imágenes en dispositivos con recursos limitados, no para tareas generativas. Su licencia Apache-2.0 y la disponibilidad de formatos estándar lo hacen directamente desplegable en pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18D (CNN residual con bloque de downsample mejorado), receta ra2_in1k de timm |
| Parametros totales | no disponible en la informacion proporcionada (ResNet-18D ronda ~11-12 M, dato no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8, pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (`context.bin`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 en su variante "D", que modifica el bloque de reduccion de resolucion respecto a la ResNet-18 estandar (downsample con convolucion de mayor soporte y stride en el camino principal). El checkpoint base `timm/resnet18d.ra2_in1k` fue entrenado en ImageNet-1k con la receta de aumentos RandAugment (ra2) de timm. No se dispone de detalles sobre el número exacto de épocas, tokens o composición del dataset de preentrenamiento más allá de ImageNet-1k.

La innovación de esta versión es el proceso de cuantización y empaquetado: se generan tres artefactos INT8 independientes con entrada/salida en bytes (no en float), lo que elimina la conversión de frontera. El modelo incorpora la normalización dentro del grafo. La entrada es RGB crudo en formato NCHW para ONNX/nativo y NHWC con signo para TFLite. El contexto QNN está compilado para el HTP del QCS8550 con QAIRT 2.47.0.260601114230 y requiere bibliotecas de runtime y DSP suministradas por separado.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia INT8 en CPU (ONNX Runtime, LiteRT) y en acelerador HTP de Qualcomm (QNN).
- Salida de cinco clases principales con IDs, etiquetas y probabilidades cuantizadas.
- Preprocesamiento integrado (normalización incluida en el grafo).
- Tres formatos de despliegue con contrato de tensores documentado (`config.json`).
- No soporta tool calling, agentes, generación de texto, visión multimodal, audio ni razonamiento multi-paso.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo procesa recortes de 224x224 en un SoC QCS8550 con latencia p95 de 0,8-2,1 ms según runtime, adecuado para aplicaciones móviles o embebidas que necesitan etiquetar imágenes en tiempo real.
- Filtrado previo en pipelines de visión: como clasificador ligero para descartar o enrutar imágenes antes de modelos más pesados, aprovechando su bajo coste computacional.
- Etiquetado automático de datasets: clasificación masiva de imágenes en 1.000 categorías para organizar o depurar colecciones.
- Prototipado en CPU: el artefacto ONNX se ejecuta en CPU con ONNX Runtime sin necesidad de GPU, útil para entornos de desarrollo y CI.
- Despliegue en dispositivos Android/Linux con LiteRT: el TFLite INT8 permite inferencia en CPU o con el delegado QNN en dispositivos Qualcomm.
- Aceleración en hardware Qualcomm: el contexto QNN nativo explota el HTP para latencias mínimas en productos con QCS8550 u HTP compatible.
- Benchmarking de cuantización: sirve como referencia para comparar pipelines de cuantización W8A8 frente a alternativas con frontera float.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con los tres artefactos INT8 (los tres INT8 coinciden):

| Particion ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 59,24% / 81,66% | 59,09% / 81,54% |
| disjoint | 3.902 | 68,48% / 89,72% | 68,61% / 89,70% |
| topimages-confirm | 3.869 | 79,53% / 95,37% | 79,56% / 95,45% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,291 | 0,894 | 30,8% |
| tflite | 1,086 | 0,801 | 26,2% |
| native | 2,730 | 2,141 | 21,5% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y mantiene E/S float. No se midió la validación completa de ImageNet-1k. La superposición con el preentrenamiento es desconocida y el preprocesamiento difiere del de los benchmarks de paper.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el modelo es INT8 y está pensado para CPU y NPU. En GPU, el peso INT8 ocuparía del orden de decenas de MB (dato no confirmado en la información).
- GPU recomendadas: no se reportan; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm.
- Cabe en GPU consumer: sí, por tamaño, aunque no es el objetivo del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT (CPU y delegado QNN), runtime nativo QNN (`qnn-net-run`) con QAIRT 2.47.0.
- Latencia: p95 de 0,801 ms (TFLite), 0,894 ms (ONNX) y 2,141 ms (nativo) en QCS8550 HTP; no se reporta throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Formatos |
|---|---|---|---|---|---|
| resnet18d-ra2-int8 | no disponible (~11-12 M estimado) | 224x224 | INT8 W8A8 | Apache-2.0 | ONNX, TFLite, QNN |
| timm/resnet18d.ra2_in1k (base) | no disponible | 224x224 | FP32 | Apache-2.0 | safetensors |
| Referencia Qualcomm AI Hub W8A8 | mismo checkpoint | 224x224 | INT8 W8A8 con E/S float | no disponible | QNN |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no cubre categorías fuera de ese vocabulario.
- La evaluación se hizo sobre ImageNetV2, no sobre la validación completa de ImageNet-1k.
- La superposición con el preentrenamiento es desconocida, lo que puede inflar las métricas.
- El preprocesamiento difiere del usado en los benchmarks de paper, por lo que la comparación directa con cifras publicadas no es fiable.
- El contexto QNN requiere QAIRT 2.47.0.260601114230 y bibliotecas de runtime/DSP suministradas por separado; no es portable a otro hardware sin recompilar.
- Las latencias se midieron únicamente en QCS8550 HTP; no hay datos para otras plataformas.
- La comparación de latencia usa artefactos con presupuestos de optimización distintos (E/S byte frente a float), no aísla algoritmos de cuantización.
- Riesgo de sesgo heredado de ImageNet-1k (clases y distribución desequilibradas).
- Licencia Apache-2.0 para el modelo, pero las etiquetas WordNet tienen su propia licencia (ver `THIRD_PARTY_LICENSES.txt`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet18d-ra2-int8
- Modelo base (timm): https://huggingface.co/timm/resnet18d.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/resnet18d.ra2_in1k/resolve/ad962375b19d6416bf7e99bfcad25c9510a3d96c/model.safetensors
- README del modelo base (pin): https://huggingface.co/timm/resnet18d.ra2_in1k/blob/ad962375b19d6416bf7e99bfcad25c9510a3d96c/README.md
- Licencia: https://huggingface.co/anan19990108/resnet18d-ra2-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnet18d-ra2-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet18d-ra2-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet18d-ra2-int8/blob/main/SHA256SUMS
