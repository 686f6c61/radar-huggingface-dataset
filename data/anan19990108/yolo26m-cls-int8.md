# anan19990108/yolo26m-cls-int8

## Resumen

YOLO26m-cls-int8 es una versión cuantizada a INT8 del checkpoint de clasificación YOLO26m de Ultralytics, publicada por el usuario anan19990108. El modelo original predice 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles, y esta ficha distribuye tres artefactos de despliegue: un modelo ONNX, un modelo TFLite y un contexto compilado para el backend HTP (Hexagon Tensor Processor) de Qualcomm en Linux AArch64.

El paquete está orientado a inferencia de baja latencia en hardware Qualcomm, con pesos y activaciones en 8 bits y acumulación en INT32. Según las mediciones del autor, las latencias p95 de JPEG a top-5 son de aproximadamente 1,0 ms en TFLite con delegado QNN y 1,3 ms en ONNX Runtime con QNN EP, sobre el SoC Qualcomm con ID 603 y QAIRT 2.47.0.

La relevancia de esta publicación es doble: por un lado, demuestra que la cuantización INT8 mantiene la precisión dentro de un punto porcentual respecto a FP32 en las tres distribuciones de evaluación reportadas; por otro lado, incluye la receta de calibración determinista y las transformaciones de grafo para reproducir el resultado. La licencia es AGPL-3.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación (YOLO26m-cls de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), acumulación INT32, entrada/salida float en ONNX y TFLite |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación derivada del checkpoint oficial yolo26m-cls.pt de Ultralytics. La arquitectura concreta de YOLO26m-cls no se detalla en la información proporcionada; el paquete se limita a describir el proceso de cuantización y despliegue. La entrada es un recorte RGB de 224 × 224 y la salida es un vector de probabilidades sobre 1.000 clases de ImageNet.

El proceso de conversión aplica cuantización post-entrenamiento (PTQ) con una receta de calibración determinista documentada en el ejemplo de reconstrucción. Las transformaciones de grafo y los hashes de los checkpoints están incluidos en config.json y en evaluation/results.json. No se especifica el número de tokens ni la composición del dataset de entrenamiento original, ni si hubo RLHF o DPO (no aplica a un clasificador de imágenes).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia de baja latencia en hardware Qualcomm mediante QNN HTP, con pesos y activaciones en 8 bits.
- Despliegue en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN compilado.
- Ejecución en CPU mediante los ejemplos en Python incluidos (ONNX y TFLite).
- Preprocesamiento de JPEG, recorte y empaquetado en el host; la red neuronal se ejecuta en el HTP.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y edge con acelerador Qualcomm: el contexto compilado para HTP permite ejecutar la inferencia en menos de 3 ms p95, adecuado para aplicaciones de cámara en tiempo real.
- Filtrado y etiquetado automático de grandes lotes de imágenes: el modelo predice las 1.000 clases de ImageNet y puede usarse para preetiquetar datasets antes de una revisión humana.
- Moderación de contenido visual en pipelines de servidor: la versión ONNX con QNN EP ofrece latencias de aproximadamente 1,3 ms p95, lo que permite procesar flujos de vídeo a alta cadencia.
- Sistemas embebidos con Linux AArch64: el artefacto context.bin está probado en QTI Linux AArch64 con QAIRT 2.47.0, lo que facilita la integración en dispositivos con SoC Qualcomm.
- Prototipado rápido en CPU: los ejemplos classify.py permiten validar el modelo en un portátil antes de desplegarlo en el hardware objetivo.
- Benchmarking de cuantización: el paquete incluye recetas de calibración y comparativas FP32 frente a INT8, útil para evaluar el impacto de la cuantización en precisión y latencia en otros modelos.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,07% / 86,49% | 66,00% / 85,52% | 66,07% / 85,56% | 66,00% / 85,52% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,30% / 92,85% | 74,45% / 92,13% | 74,24% / 92,00% | 74,45% / 92,13% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 83,28% / 97,05% | 83,23% / 96,41% | 83,35% / 96,43% | 83,23% / 96,41% |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones por brazo, 500 imágenes por ejecución):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,274 ms | 1,437 ms | 11,34% |
| TFLite QNN delegate | 0,997 ms | 1,084 ms | 8,10% |
| QNN nativo | 2,646 ms | 2,986 ms | 11,40% |

Las mediciones se realizaron el 2026-12-10 sobre el mismo checkpoint, placa, entradas y afinidad de núcleos, con orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución. Los tiempos incluyen decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluyen lecturas de fichero y setup. No se proporcionan mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo es de 11,46 MiB en ONNX y TFLite, y 11,36 MiB en contexto QNN, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no aplica GPU; el objetivo principal es el Hexagon Tensor Processor (HTP) de Qualcomm. La inferencia en CPU es posible mediante ONNX Runtime o TFLite.
- Cabe en cualquier GPU consumer: sí, por tamaño, aunque el paquete no está optimizado para CUDA.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo (context.bin) en QTI Linux AArch64 con QAIRT 2.47.0, y ejecución en CPU con los ejemplos en Python.
- Latencia y throughput: p95 de 0,997 ms a 2,646 ms según runtime, sobre el SoC Qualcomm con ID 603. Throughput no reportado explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión ImageNetV2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m-cls-int8 (este) | no disponible | 224 × 224 RGB | 66,00% / 85,52% top-1/top-5 (ONNX) | AGPL-3.0 | Hugging Face |
| YOLO26m-cls FP32 (base) | no disponible | 224 × 224 RGB | 66,07% / 86,49% top-1/top-5 | AGPL-3.0 | Ultralytics |
| Otros clasificadores ImageNet de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto, no razona y no soporta tool calling ni agentes.
- Las métricas de precisión corresponden a subconjuntos de ImageNetV2, no a la validación oficial de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- La licencia AGPL-3.0 impone obligaciones de liberación de código fuente para uso comercial en red; es necesario revisar los términos de Ultralytics antes de un despliegue en producción.
- El artefacto context.bin está compilado para un SoC Qualcomm concreto (ID 603) y QAIRT 2.47.0; no es portable a otro hardware sin recompilación.
- No se proporcionan mediciones de potencia, temperatura ni memoria, lo que limita la planificación de despliegues con restricciones térmicas.
- El modelo solo cubre las 1.000 clases de ImageNet; no detecta objetos fuera de ese vocabulario ni proporciona localización.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de entrenamiento.
- El repositorio tiene un tamaño de 0,0 GB reportado y 31 descargas, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26m-cls-int8
- Modelo ONNX: https://huggingface.co/anan19990108/yolo26m-cls-int8/resolve/main/onnx/model.onnx?download=true
- Modelo TFLite: https://huggingface.co/anan19990108/yolo26m-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/yolo26m-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO26m-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
