# anan19990108/yolov8x-cls-int8

## Resumen

YOLOv8X-cls-int8 es una versión cuantizada a 8 bits del clasificador de imágenes YOLOv8X de Ultralytics, adaptada para clasificación de ImageNet a 224×224 píxeles. El modelo original se entrena sobre el checkpoint oficial v8.4.0 de YOLOv8X classification y se convierte a formatos de inferencia entera (ONNX QDQ, TFLite y contexto QNN nativo) con pesos y activaciones de 8 bits (W8A8) e INT32 para sesgos y acumulación. Lo publica el usuario anan19990108 en Hugging Face y su interés radica en que permite ejecutar un clasificador de gama alta en hardware de borde con aceleradores neuronales (HTP de Qualcomm) manteniendo una precisión casi idéntica a FP32.

El modelo devuelve logits cuantizados en lugar de probabilidades, lo que preserva el orden Top-5 incluso con puntuaciones pequeñas, y requiere que el usuario decodifique los valores como (code − zero_point) × scale. Está pensado para despliegues en Linux AArch64 sobre SoC Qualcomm (ID 603) con QAIRT 2.47, aunque también ofrece rutas de ejecución en CPU mediante ONNX Runtime y TFLite. El repositorio ocupa 0,3 GB e incluye los tres formatos de pesos, el fichero config.json con las 1.000 etiquetas y los nombres, formas, escalas y zero points exactos de los tensores.

La relevancia actual del modelo es doble: por un lado, demuestra que la cuantización INT8 de un clasificador moderno puede mantener la precisión dentro de un punto porcentual respecto a FP32 en distribuciones de ImageNetV2; por otro, ofrece latencias de 2,3 a 5,2 ms por imagen de extremo a extremo (JPEG a Top-5) en el acelerador HTP, lo que lo hace útil para pipelines de visión en tiempo real en dispositivos empotrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8X classification (backbone y cabeza de clasificación de Ultralytics), convertida a grafos enteros ONNX QDQ, TFLite y QNN |
| Parámetros totales | no disponible (el checkpoint original YOLOv8X-cls ronda los 56M, pero no se confirma en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 RGB) |
| Tipos de cuantización | INT8 W8A8 con sesgos y acumulación INT32; entrada UINT8 o INT8 según formato; salida de logits enteros |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (55,22 MiB), TFLite (55,31 MiB) y contexto QNN nativo (55,25 MiB); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación de imágenes derivada del checkpoint oficial `yolov8x-cls.pt` de Ultralytics (release v8.4.0, SHA-256 78eee110c8dddafcd5b0b7742eba9a351f117a2f67944c86019bd53138f00954). La arquitectura subyacente es la de YOLOv8 en su variante de clasificación, con backbone convolucional y cabeza de clasificación sobre 1.000 clases de ImageNet, a resolución de entrada 224×224. No se trata de un transformer ni de un modelo híbrido SSM.

El entrenamiento original corresponde al checkpoint publicado por Ultralytics; esta ficha no aporta detalles sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje. La innovación técnica del artefacto publicado es el proceso de conversión: se generan dos grafos (ONNX con QDQ por defecto y TFLite compilado por defecto) y un contexto QNN específico para el SoC ID 603, con pesos y activaciones en W8A8 sobre HTP. La variante candidata elimina la cuantización terminal de Softmax/probabilidades y devuelve logits enteros, lo que cambia el contrato de salida respecto al modelo original. Las instrucciones de reconstrucción permiten reproducir los dos grafos a partir de artefactos fijados, mientras que los contextos nativos dependen del SDK y del target.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a 224×224 píxeles.
- Inferencia entera W8A8 con decodificación de logits mediante (code − zero_point) × scale.
- Preservación del orden Top-5 incluso con puntuaciones pequeñas al devolver logits en lugar de probabilidades.
- Ejecución en tres runtimes: ONNX Runtime (con QNN Execution Provider validado en Linux), TFLite (con delegado QNN validado en Linux) y QNN nativo sobre HTP.
- Entrada UINT8 RGB NHWC en ONNX y QNN nativo; INT8 RGB menos 128 en NHWC en TFLite.
- Salida de logits UINT8 (ONNX y QNN nativo) o INT8 (TFLite).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Clasificación en tiempo real en dispositivos de borde: con latencias p95 de 2,3 a 5,2 ms por imagen (JPEG a Top-5) en HTP, el modelo es adecuado para preprocesado o filtrado en cámaras y wearables con SoC Qualcomm.
- Moderación de contenido visual automatizada: la clasificación en 1.000 clases permite etiquetar imágenes entrantes en pipelines de subida y derivar a revisión humana las categorías sensibles, con la ventaja de ejecutarse localmente sin enviar datos a la nube.
- Indexación y búsqueda de imágenes: generar etiquetas Top-5 por imagen para construir índices de búsqueda o metadatos en bibliotecas fotográficas y catálogos de producto.
- Control de calidad industrial: clasificar piezas o productos en líneas de fabricación con latencias de milisegundos y modelos de 55 MiB que caben en memoria de dispositivos empotrados.
- Clasificación previa en pipelines de visión más complejos: usar el modelo como primera etapa para filtrar o enrutar imágenes antes de detectores o segmentadores más costosos, reduciendo el cómputo total.
- Investigación en cuantización: servir como referencia reproducible para comparar la precisión INT8 frente a FP32 en ONNX, TFLite y QNN, ya que el repositorio incluye resultados de evaluación en tres distribuciones de ImageNetV2 y scripts de reconstrucción.
- Despliegue en robótica y vehículos autónomos ligeros: la ventana de 224×224 y el consumo entero permiten integrar el clasificador en sistemas de percepción con presupuesto energético restringido, aunque las mediciones de potencia y térmicas no están disponibles.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre ImageNetV2 (prediciendo las 1.000 clases, mismos recortes RGB):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,78% / 87,40% | 67,58% / 87,39% | 67,62% / 87,44% | 67,58% / 87,39% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,01% / 93,44% | 75,47% / 93,44% | 75,68% / 93,44% | 75,47% / 93,44% |
| ImageNetV2 TopImages (confirmación disjunta) | 3869 | 84,03% / 97,29% | 83,87% / 97,11% | 83,77% / 97,16% | 83,87% / 97,11% |

Latencia en Linux (JPEG a Top-5, p95, mediciones emparejadas sobre el mismo checkpoint, orden ABBABAAB, diez calentamientos, 500 imágenes por ejecución, core 7, mediana de cuatro valores p95 por brazo):

| Runtime | p95 candidato | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,834 ms | 3,032 ms | 6,54% |
| TFLite QNN delegate | 2,352 ms | 2,399 ms | 1,95% |
| QNN nativo | 5,153 ms | 5,495 ms | 6,23% |

Las latencias incluyen decodificación JPEG en memoria, redimensionado y recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. Los pesos y activaciones se ejecutan como W8A8 en HTP con sesgos y acumulación INT32; la decodificación de imagen y el ranking se ejecutan en el host. No se proporcionan mediciones de potencia, térmicas ni de memoria. El solapamiento con el entrenamiento upstream es desconocido y estos no son resultados oficiales de validación de ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a inferencia entera en CPU y aceleradores, no a GPU con pesos en coma flotante.
- GPU recomendadas: no se especifican; el artefacto está validado en Linux AArch64 con acelerador HTP de Qualcomm (SoC ID 603) y en CPU mediante ONNX Runtime y TFLite.
- Cabe en GPU de consumo: no aplica directamente, ya que los formatos publicados son ONNX QDQ, TFLite y contexto QNN; el tamaño de 55 MiB por formato es compatible con memoria de dispositivos empotrados.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN, QNN nativo con QAIRT 2.47, y backends de CPU para ONNX y TFLite.
- Latencia y throughput: p95 de 2,352 ms (TFLite QNN delegate), 2,834 ms (ONNX QNN EP) y 5,153 ms (QNN nativo) por imagen de extremo a extremo en el hardware de referencia; no se publica throughput agregado ni latencias en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto / clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8X-cls-int8 (este) | no disponible | 224×224 RGB | 1.000 clases ImageNet | AGPL-3.0 | Hugging Face, ONNX/TFLite/QNN |
| YOLOv8X-cls (FP32, Ultralytics) | no disponible | 224×224 RGB | 1.000 clases ImageNet | AGPL-3.0 | GitHub Ultralytics, checkpoint .pt |
| Otros clasificadores INT8 de ImageNet | no disponible | variable | 1.000 clases | variable | no disponible en la información proporcionada |

La comparación directa con alternativas cuantizadas de la misma categoría no está disponible en la información proporcionada; el propio autor compara únicamente contra el checkpoint FP32 del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al entrenarse sobre ImageNet, hereda los sesgos de representación de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el clasificador puede asignar etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa imágenes RGB de 224×224 y no soporta otros idiomas ni modalidades.
- Restricciones de licencia: AGPL-3.0, lo que impone obligaciones de copyleft sobre el código derivado y su distribución en red; es necesario revisar las notas de terceros (THIRD_PARTY_LICENSES.txt) antes de uso comercial.
- La salida son logits cuantizados, no probabilidades; es obligatorio decodificar con (code − zero_point) × scale y ordenar códigos de forma descendente rompiendo empates por ID de clase.
- El contexto QNN es específico del target (SoC ID 603, QAIRT 2.47) y no es portable a otros SoC o versiones de SDK.
- El solapamiento entre el entrenamiento upstream y las distribuciones de evaluación es desconocido; los resultados no son validación oficial de ImageNet.
- No se han publicado mediciones de potencia, térmicas ni de memoria, lo que limita la planificación de despliegues con presupuesto energético.
- El autor no documenta el número exacto de parámetros del checkpoint original ni detalles del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov8x-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8x-cls-int8/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8x-cls-int8/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8x-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLOv8X-cls v8.4.0: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8x-cls.pt
- Repositorio Ultralytics: https://github.com/ultralytics
