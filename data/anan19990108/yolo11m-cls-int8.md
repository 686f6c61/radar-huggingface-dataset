# anan19990108/yolo11m-cls-int8

## Resumen

YOLO11m-cls-int8 es un paquete de despliegue del checkpoint oficial de clasificación YOLO11m de Ultralytics, convertido a cuantización INT8 y empaquetado en tres formatos: ONNX, TFLite y un contexto nativo compilado para el backend HTP de Qualcomm (QAIRT). El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108, no Ultralytics, y deriva del checkpoint oficial yolo11m-cls.pt publicado en el repositorio de assets de Ultralytics.

La relevancia de este paquete no está en la arquitectura del modelo (es el clasificador YOLO11m estándar, una CNN) sino en el trabajo de despliegue: pesos y activaciones en ocho bits ejecutados en el acelerador HTP de un SoC Qualcomm, con sesgos y acumulación en INT32, y con latencias de extremo a extremo (decodificación JPEG incluida) de entre 1,0 y 2,6 ms p95 según el runtime. El paquete incluye receta de calibración determinista, hashes de los checkpoints y un ejemplo reproducible de reconstrucción del grafo.

El tamaño del repositorio es de 0,0 GB según Hugging Face, pero los artefactos descritos suman aproximadamente 11,4 MiB cada uno (ONNX, TFLite y context.bin). No hay información sobre el número de parámetros ni sobre la longitud de contexto, ya que no es un modelo generativo sino un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (YOLO11m-cls, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), sesgos y acumulación en INT32 |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), contexto QNN nativo (context.bin) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial yolo11m-cls.pt de Ultralytics, un clasificador convolucional que predice las 1.000 clases de ImageNet desde un recorte RGB de 224 × 224. Este paquete no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) por defecto con una receta de calibración determinista documentada en el ejemplo de reconstrucción, y genera tres artefactos: un grafo ONNX, un modelo TFLite y un contexto compilado para el backend HTP de Qualcomm. Las transformaciones de grafo y la receta de calibración se publican junto con los hashes de los checkpoints en config.json.

La innovación técnica está en el pipeline de despliegue: pesos y activaciones en ocho bits sobre HTP, con decodificación JPEG, recorte, empaquetado, inferencia y ranking incluidos en las mediciones de latencia (las lecturas de fichero y el setup quedan excluidos). El contexto nativo está compilado para QTI Linux AArch64, SoC Qualcomm ID 603 y QAIRT 2.47.0. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante el ejemplo Python (imprime las cinco etiquetas con mayor puntuación y sus probabilidades).
- Salida de puntuaciones nativas en bruto (scores_native.raw) para integración en pipelines propios.
- Preprocesado y ranking en el host; solo la parte neural (pesos y activaciones) se ejecuta en el acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen fija.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el contexto nativo compilado para HTP permite ejecutar la inferencia en el acelerador con latencias p95 de 2,649 ms, adecuado para aplicaciones embebidas con requisitos estrictos de tiempo.
- Filtrado y enrutado previo en pipelines de visión: usar la clasificación ImageNet como etapa barata (1,025 ms p95 con TFLite QNN) para descartar o etiquetar imágenes antes de modelos más costosos.
- Moderación de contenido por categoría: clasificar recortes en las 1.000 clases de ImageNet para detectar categorías sensibles y derivar a revisión humana.
- Indexación y etiquetado automático de catálogos de imágenes: procesar lotes con ONNX Runtime en Linux y almacenar las cinco etiquetas principales con sus probabilidades.
- Prototipado en CPU sin acelerador: el ejemplo Python con ONNX o TFLite funciona en CPU, útil para validar el pipeline antes de desplegar en hardware Qualcomm.
- Benchmarking de runtimes de inferencia: el paquete incluye mediciones comparativas (ONNX QNN EP, TFLite QNN delegate y QNN nativo) con orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución, reutilizable como referencia para comparar despliegues propios.
- Investigación en cuantización: la receta de calibración determinista y los hashes publicados permiten reproducir la conversión INT8 y estudiar la pérdida de precisión frente a FP32.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, medidas el 2026-12-10. Cada runtime predice las 1.000 clases. No son los resultados oficiales de validación de ImageNet y se desconoce el solapamiento con el conjunto de entrenamiento.

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,58% / 86,53% | 65,54% / 85,94% | 65,48% / 86,07% | 65,54% / 85,94% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,04% / 92,93% | 74,14% / 92,49% | 74,47% / 92,31% | 74,14% / 92,49% |
| ImageNetV2 TopImages (confirmación disjunta) | 3869 | 82,97% / 96,59% | 83,02% / 96,54% | 83,28% / 96,46% | 83,02% / 96,54% |

Latencia en Linux (JPEG a top-5, p95, mediciones del 2026-12-10):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,276 ms | 1,441 ms | 11,43% |
| TFLite QNN delegate | 1,025 ms | 1,114 ms | 7,99% |
| QNN nativo | 2,649 ms | 2,979 ms | 11,07% |

Las mediciones incluyen decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluyen lecturas de fichero y setup. La comparación ONNX/nativo usa los mismos pesos PTQ por defecto y la misma codificación de atención soportada, con E/S en coma flotante restauradas. No hay mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a aceleradores integrados (HTP de Qualcomm), no a GPU discretas.
- GPU recomendadas: no aplica para el contexto nativo; el ejemplo ONNX/TFLite puede ejecutarse en CPU. No se documentan requisitos de GPU.
- Cabe en GPU consumer: no hay datos; el tamaño de los artefactos (≈11,4 MiB) sugiere que cabría en cualquier GPU, pero no se proporcionan mediciones.
- Acelerador objetivo: SoC Qualcomm ID 603, QTI Linux AArch64, QAIRT 2.47.0 para el contexto nativo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y QNN HTP nativo (context.bin). Python 3.12 para los ejemplos.
- Latencia: 1,025 ms p95 (TFLite QNN), 1,276 ms p95 (ONNX QNN EP) y 2,649 ms p95 (QNN nativo), con decodificación JPEG incluida.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión Top-1 (ImageNetV2 MF) | Licencia | Formatos |
|---|---|---|---|---|---|
| YOLO11m-cls-int8 (este paquete) | no disponible | 224 × 224 RGB | 65,54% (ONNX) | AGPL-3.0 | ONNX, TFLite, QNN |
| YOLO11m-cls (checkpoint oficial, FP32) | no disponible | 224 × 224 RGB | 65,58% (referencia FP32) | AGPL-3.0 | PyTorch (.pt) |
| Otros clasificadores ImageNet de tamaño medio | no disponible | 224 × 224 RGB | no disponible | varía | varía |
| Modelos de clasificación con despliegue Qualcomm | no disponible | varía | no disponible | varía | varía |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación con alternativas externas.

## Limitaciones y advertencias

- Es un clasificador de imagen, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; Ultralytics ofrece licencias comerciales alternativas, pero este paquete no las incluye.
- Las precisiones reportadas no son los resultados oficiales de validación de ImageNet y se desconoce el solapamiento con el conjunto de entrenamiento, por lo que pueden estar infladas.
- No hay mediciones de potencia, temperatura ni memoria, críticas para despliegues en dispositivos embebidos.
- El contexto nativo está compilado para una plataforma concreta (QTI Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otro hardware sin recompilar.
- El paquete tiene 26 descargas y 0 likes, sin validación independiente de la comunidad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de ImageNet.
- Los ejemplos requieren Python 3.12 y dependencias específicas; no se documentan requisitos de GPU ni de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo11m-cls-int8
- Checkpoint oficial de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11m-cls.pt
- Licencia del paquete: https://huggingface.co/anan19990108/yolo11m-cls-int8/blob/main/LICENSE
- Ejemplo de reconstrucción y receta de calibración: https://huggingface.co/anan19990108/yolo11m-cls-int8/blob/main/examples/rebuild/README.md
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11m-cls-int8/blob/main/evaluation/results.json
- Licencias de Ultralytics: https://www.ultralytics.com/license
