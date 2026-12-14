# anan19990108/yolov8l-cls-int8

## Resumen

YOLOv8l-cls-int8 es un paquete de artefactos cuantizados a INT8 del checkpoint oficial de clasificación YOLOv8l de Ultralytics, publicado por el usuario anan19990108. El modelo original predice 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles, y este paquete redistribuye esa misma red en tres formatos de despliegue: ONNX, TFLite y un contexto HTP compilado para Linux AArch64 sobre SoC Qualcomm. No se trata de un modelo nuevo, sino de una conversión de precisión reducida orientada a inferencia en el borde.

La relevancia del paquete es práctica: ofrece artefactos ligeros (en torno a 36 MiB cada uno) con una degradación de precisión declarada inferior a un punto porcentual frente a FP32 en los conjuntos de evaluación reportados, y con latencias de extremo a extremo en el rango de 1,5 a 3,4 ms p95 sobre el hardware Qualcomm de referencia. Está pensado para desarrolladores que necesitan clasificación de imágenes en dispositivos con acelerador neuronal Qualcomm y quieren evitar el proceso de cuantización y compilación.

El repositorio tiene un tamaño de 0,1 GB, 35 descargas y ninguna interacción social. La información disponible no incluye detalles sobre el proceso de entrenamiento original más allá de la referencia al checkpoint de Ultralytics, ni datos de idiomas (no aplica a una tarea de clasificación visual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8l en variante de clasificación (checkpoint oficial de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (ONNX, TFLite y contexto HTP compilado); referencia FP32 |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN HTP (context.bin) |

## Arquitectura y entrenamiento

La red subyacente es el checkpoint de clasificación YOLOv8l de Ultralytics, una CNN con la columna vertebral característica de la familia YOLOv8 adaptada a clasificación de imagen completa. La entrada es un recorte RGB de 224 × 224 y la salida es una distribución sobre las 1.000 clases de ImageNet. El paquete no reentrena el modelo: parte del checkpoint oficial `yolov8l-cls.pt` (v8.4.0) y aplica transformaciones de grafo y una receta de calibración determinista para producir los artefactos INT8, tal como se documenta en el ejemplo de reconstrucción del repositorio.

No se dispone de información sobre el número de tokens o composición del dataset de entrenamiento original, ni sobre si hubo ajuste fino con RLHF o DPO (no aplica a una tarea de clasificación supervisada). La innovación técnica del paquete es la cadena de cuantización post-entrenamiento (PTQ) reproducible y la compilación del contexto para el backend QNN HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0), que permite ejecutar la inferencia en el acelerador neuronal en lugar de en CPU.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante los ejemplos en Python incluidos (runtime por defecto y variante TFLite).
- Salida de las cinco etiquetas con mayor puntuación y sus probabilidades en el ejemplo de referencia.
- Preprocesamiento y decodificación de JPEG en el host; aritmética neuronal en el acelerador HTP.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de clasificador visual.

## Casos de uso

- Clasificación en el borde sobre dispositivos Qualcomm: el contexto HTP compilado permite ejecutar la red en el acelerador neuronal con latencias p95 de 1,5 a 3,4 ms, adecuado para aplicaciones embebidas con requisitos de tiempo real.
- Etiquetado automático de imágenes en pipelines de datos: el modelo puede preetiquetar recortes de 224 × 224 con las 1.000 clases de ImageNet para su posterior revisión humana, reduciendo el coste de anotación.
- Filtrado y enrutamiento de imágenes en aplicaciones móviles: clasificar contenido visual localmente antes de decidir si se sube a un servidor, aprovechando el tamaño reducido de los artefactos (unos 36 MiB).
- Moderación de contenido asistida: usar la clasificación de clases ImageNet como señal auxiliar en un sistema de moderación que combine varios modelos.
- Prototipado rápido de visión en Linux AArch64: el paquete incluye ejemplos de ejecución con ONNX, TFLite y QNN nativo, lo que permite validar la cadena de despliegue sin recompilar.
- Investigación en cuantización: el ejemplo de reconstrucción con transformaciones de grafo y calibración determinista sirve como referencia reproducible para estudiar la degradación de precisión INT8 frente a FP32 en una CNN de clasificación.
- Automatización de control de calidad industrial: clasificar imágenes de producto en categorías predefinidas mapeadas a clases ImageNet, con inferencia en el propio dispositivo de captura.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, medida el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,70% / 86,99% | 66,51% / 86,07% | 66,51% / 86,17% | 66,51% / 86,07% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,94% / 93,31% | 74,91% / 92,52% | 74,88% / 92,57% | 74,91% / 92,52% |
| ImageNetV2 TopImages, confirmación final disjunta | 3869 | 83,51% / 97,08% | 83,46% / 96,59% | 83,48% / 96,67% | 83,46% / 96,59% |

Latencia en Linux (JPEG a top-5, p95, 224 × 224, misma placa y checkpoint):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,061 ms | 2,225 ms | 7,36% |
| TFLite QNN delegate | 1,562 ms | 1,669 ms | 6,41% |
| QNN nativo | 3,368 ms | 3,745 ms | 10,07% |

Las mediciones de latencia usan orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución, con la mediana de cuatro mediciones p95 por brazo. El tiempo incluye decodificación JPEG en memoria, redimensionado y recorte, empaquetado, inferencia HTP y ranking; excluye lecturas de fichero e inicialización. No se midieron consumo, temperatura ni memoria. El autor advierte que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet y que se desconoce el solapamiento con el conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a inferencia en el borde, no a GPU de escritorio.
- GPU recomendadas: no aplica; los runtimes documentados son CPU y el acelerador QNN HTP de Qualcomm.
- Cabe en GPU de consumo: no disponible (no se documenta despliegue en GPU de consumo).
- Hardware de referencia: Linux AArch64 con SoC Qualcomm ID 603 y QAIRT 2.47.0 para el contexto nativo; ONNX Runtime QNN EP y LiteRT/TFLite QNN delegate para las variantes portables.
- Opciones de despliegue: ONNX Runtime (QNN EP), LiteRT/TFLite (delegado QNN), QNN nativo; ejemplos en Python 3.12 con `huggingface_hub` para la descarga.
- Latencia: p95 de 1,562 a 3,368 ms según runtime (ver tabla anterior). Throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YOLOv8l-cls-int8 (este) | no disponible | 224 × 224 RGB | AGPL-3.0 | ONNX, TFLite, QNN HTP | Cuantizado INT8, orientado a Qualcomm |
| YOLOv8l-cls (checkpoint oficial FP32) | no disponible | 224 × 224 RGB | AGPL-3.0 | PyTorch (.pt) | Referencia de precisión FP32 |
| Otros clasificadores ImageNet (ResNet, EfficientNet, ViT) | no disponible | 224 × 224 RGB | variable | variable | No se dispone de comparación numérica en la información proporcionada |

No se han publicado en la información disponible resultados comparativos con modelos alternativos de la misma categoría más allá de la referencia FP32 del propio checkpoint.

## Limitaciones y advertencias

- Solo clasifica las 1.000 clases de ImageNet; cualquier categoría fuera de ese vocabulario no se representa correctamente.
- La evaluación se hizo sobre subconjuntos de ImageNetV2 y el autor reconoce que se desconoce el solapamiento con el conjunto de entrenamiento, por lo que las cifras no equivalen al benchmark oficial de validación.
- No se midieron consumo energético, comportamiento térmico ni uso de memoria, datos relevantes para despliegues en el borde.
- La licencia AGPL-3.0 impone obligaciones de copyleft en red para servicios que expongan el modelo; el uso comercial requiere revisar los términos de Ultralytics.
- El contexto HTP compilado está atado a un SoC y versión de QAIRT concretos (SoC ID 603, QAIRT 2.47.0), lo que limita su portabilidad.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original; no se documentan auditorías de sesgo.
- Riesgo de alucinación de clase: el modelo siempre devuelve una distribución sobre 1.000 clases, incluso ante entradas fuera de distribución, sin mecanismo de rechazo.
- No hay información sobre idiomas ni sobre capacidades de texto; no debe emplearse fuera de tareas de clasificación visual.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8l-cls-int8
- Checkpoint oficial de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Artefactos: `onnx/model.onnx`, `tflite/model.tflite`, `qnn/linux-aarch64-htp/context.bin` (rutas dentro del repositorio)
- Detalles de evaluación: `evaluation/results.json` y `examples/rebuild/README.md` (rutas dentro del repositorio)
