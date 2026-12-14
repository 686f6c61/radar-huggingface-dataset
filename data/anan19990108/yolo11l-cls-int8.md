# anan19990108/yolo11l-cls-int8

## Resumen

YOLO11l-cls-int8 es un paquete de artefactos de clasificación de imágenes derivado del checkpoint oficial YOLO11l de Ultralytics, convertido a precisión INT8 y empaquetado en tres formatos de despliegue: ONNX, TFLite y un contexto nativo compilado para el backend HTP de Qualcomm. El modelo resuelve la tarea de clasificación de imágenes sobre 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224 píxeles. Lo publica el usuario anan19990108 en Hugging Face.

La relevancia de este paquete no está en la arquitectura del modelo (heredada de YOLO11l classification), sino en el trabajo de cuantización y en la validación cruzada de tres runtimes INT8 frente a la referencia FP32. El autor reporta que los tres artefactos se mantienen dentro de un punto porcentual de la precisión FP32 en Top-1 y Top-5 sobre subconjuntos de ImageNetV2, y publica mediciones de latencia en hardware Qualcomm con aceleración HTP.

El repositorio es pequeño (inferior a 0,1 GB) y contiene únicamente los pesos convertidos y la configuración, no los scripts de entrenamiento del modelo base. La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11l classification (red neuronal convolucional de clasificación, checkpoint oficial de Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 224 x 224 RGB) |
| Tipos de cuantización | INT8 (post-training quantization); referencia FP32 para comparación |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (14,01 MiB), TFLite (13,98 MiB), contexto QNN nativo para HTP Linux AArch64 (13,80 MiB) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint de clasificación YOLO11l publicado por Ultralytics, una red convolucional que predice 1.000 clases de ImageNet. Este paquete no reentrena el modelo: parte del checkpoint oficial y aplica un proceso de cuantización post-training (PTQ) determinista, documentado en el ejemplo de reconstrucción del repositorio, que incluye las transformaciones de grafo y la receta de calibración necesarias para regenerar los artefactos.

La innovación técnica destacable es la normalización de la codificación de atención requerida por el backend HTP de Qualcomm: según la model card, la exportación ONNX por defecto sin esa corrección fallaba los controles de calidad del HTP y fue excluida de la comparativa principal de velocidad. El paquete incluye además un contexto compilado (`context.bin`) para el SoC Qualcomm con ID 603 y QAIRT 2.47.0. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia INT8 en tres runtimes: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante los ejemplos en Python incluidos (runtime ONNX o TFLite).
- Salida de las cinco etiquetas con mayor puntuación y sus probabilidades en el ejemplo de clasificación.
- Definición de etiquetas, preprocesamiento, layouts de tensores y codificación de probabilidades en `config.json`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador Qualcomm: el contexto HTP compilado permite ejecutar la inferencia en el DSP del SoC, con latencias de milisegundos según las mediciones del autor.
- Etiquetado automatizado de lotes de imágenes: el modelo predice las 1.000 clases de ImageNet y puede usarse para preetiquetar datasets antes de revisión humana.
- Filtrado rápido en pipelines de visión: con p95 de 1,1 a 2,9 ms por imagen en el hardware probado, sirve como etapa de clasificación previa a modelos más costosos.
- Despliegue en aplicaciones móviles o embebidas: el artefacto TFLite de 13,98 MiB encaja en presupuestos de almacenamiento ajustados.
- Validación de pipelines de cuantización: el paquete incluye receta de calibración y auditorías de precisión, útil como referencia para equipos que convierten modelos a INT8.
- Clasificación en entornos con CPU únicamente: los ejemplos en Python permiten ejecutar el modelo sin acelerador, útil para pruebas y desarrollo.
- Benchmarking de runtimes: los tres artefactos permiten comparar ONNX Runtime, TFLite y QNN nativo sobre el mismo checkpoint y el mismo hardware.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre subconjuntos de ImageNetV2 (medición del 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,86% / 87,12% | 66,68% / 86,49% | 66,78% / 86,42% | 66,68% / 86,49% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,81% / 93,23% | 74,91% / 92,80% | 75,09% / 92,75% | 74,91% / 92,80% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 82,73% / 97,00% | 82,86% / 96,77% | 83,10% / 96,82% | 82,86% / 96,77% |

Latencia JPEG a top-5 (p95, mediana de cuatro mediciones por brazo, 500 imágenes por ejecución):

| Runtime | p95 candidato | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,543 ms | 1,712 ms | 9,91% |
| TFLite QNN delegate | 1,122 ms | 1,221 ms | 8,17% |
| QNN nativo | 2,875 ms | 3,213 ms | 10,52% |

Las mediciones de latencia se realizaron en la misma placa, con entrada de 224 x 224, afinidad de CPU fija, orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución. El tiempo incluye decodificación JPEG en memoria, redimensionado y recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. La aritmética neuronal se ejecuta en el HTP y el preprocesamiento JPEG y el ranking en el host. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet y que se desconoce el solapamiento con el conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está orientado a inferencia en CPU y en el acelerador HTP de Qualcomm, no a GPU de escritorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no hay datos; el tamaño de los artefactos (unos 14 MiB) sugiere que cabría en cualquier GPU, pero no se documenta su ejecución en GPU.
- Hardware validado: SoC Qualcomm con ID 603, QAIRT 2.47.0, Linux AArch64, con backend QNN HTP.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con delegado QNN, contexto nativo QNN HTP, y ejecución en CPU mediante los ejemplos en Python (Python 3.12).
- Latencia: p95 de 1,122 ms (TFLite), 1,543 ms (ONNX) y 2,875 ms (nativo) en el hardware Qualcomm probado.
- Throughput: no disponible.
- Consumo, temperatura y memoria: no medidos según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO11l-cls-int8 (este) | no disponible | 224 x 224 RGB | ONNX, TFLite, QNN HTP | AGPL-3.0 | Cuantizado INT8, validado en Qualcomm HTP |
| YOLO11l classification (oficial Ultralytics) | no disponible | 224 x 224 RGB | PyTorch (.pt) | AGPL-3.0 | Checkpoint FP32 de origen |
| Otros clasificadores ImageNet cuantizados | no disponible | variable | variable | variable | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo clasifica entre las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto.
- Las mediciones de precisión se hicieron sobre subconjuntos de ImageNetV2, no sobre el conjunto oficial de validación de ImageNet, y se desconoce el solapamiento con el conjunto de entrenamiento.
- Las latencias solo están validadas en un SoC Qualcomm concreto (ID 603) y QAIRT 2.47.0; no son extrapolables a otro hardware.
- El contexto nativo requiere Linux AArch64 y el runtime QNN correspondiente; no es portable a otras plataformas.
- La licencia AGPL-3.0 impone obligaciones de liberación de código fuente para servicios en red que usen el modelo; para uso comercial conviene revisar las condiciones de Ultralytics.
- Riesgo de sesgo heredado del checkpoint base de Ultralytics y del dataset ImageNet, no documentado en esta model card.
- No se han medido consumo energético, temperatura ni uso de memoria.
- El repositorio tiene 33 descargas y 0 likes, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo11l-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11l-cls-int8/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11l-cls-int8/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo11l-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint oficial YOLO11l classification: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11l-cls-int8/blob/main/evaluation/results.json
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolo11l-cls-int8/blob/main/examples/rebuild/README.md
