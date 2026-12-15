# anan19990108/yolo26m-cls-int8-onnx-tflite-qnn

## Resumen

YOLO26m classification INT8 es un paquete de modelos cuantizados a 8 bits derivados del checkpoint oficial de clasificación `yolo26m-cls.pt` de Ultralytics (familia YOLO26, versión v8.4.0). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles y se distribuye en tres formatos: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN). Lo publica el usuario `anan19990108` en Hugging Face bajo licencia AGPL-3.0.

El interés del paquete es de despliegue en el borde: no se trata de un modelo nuevo, sino de una receta reproducible de cuantización (PTQ por defecto, con transformaciones de grafo y calibración determinista documentadas) orientada a aceleradores NPU de Qualcomm en Linux AArch64. El autor reporta latencias de inferencia de 0,997 ms (TFLite QNN delegate) a 2,646 ms (QNN nativo) en p95 para el pipeline completo desde JPEG hasta top-5, y una degradación inferior a un punto porcentual respecto al modelo FP32 en tres subconjuntos de ImageNetV2.

Es relevante para desarrolladores que necesitan clasificación de imágenes de baja latencia en dispositivos con SoC Qualcomm (ID 603, QAIRT 2.47.0) y quieren una alternativa verificable frente a exportaciones ONNX por defecto. El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB pese a que los artefactos suman unos 34 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación de la familia YOLO26 (Ultralytics); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, bias/acumulación INT32); PTQ por defecto |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas en inglés de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (11,46 MiB), TFLite (11,46 MiB), contexto QNN HTP `context.bin` (11,36 MiB) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint de clasificación `yolo26m-cls.pt` de Ultralytics, publicado en el release v8.4.0. La model card no detalla la arquitectura interna (número de capas, bloques, mecanismos de atención), pero el paquete menciona explícitamente "necessary supported attention encoding" en el contexto de la comparación ONNX/nativo, lo que indica que el grafo incluye algún mecanismo de atención codificado de forma específica para el backend. La entrada es un recorte RGB de 224 × 224 y la salida son puntuaciones sobre 1.000 clases de ImageNet.

El entrenamiento no se describe en la información disponible: no hay datos sobre número de tokens, composición del dataset, ni si hubo ajuste fino o RLHF (no aplica en un clasificador). Lo que sí se documenta es el proceso de cuantización: cuantización post-entrenamiento (PTQ) con pesos por defecto, transformaciones de grafo y una receta de calibración determinista reproducible mediante el ejemplo `examples/rebuild/README.md`. Para ONNX y QNN nativo se restauró la E/S en coma flotante y se aplicó una "corrección compartida" del grafo neural; TFLite usa la referencia compilada por defecto. El autor advierte que la comparación de latencias es una reconstrucción propia, no un modelo de Qualcomm descargado ni una exportación ONNX por defecto sin tocar.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate y QNN nativo sobre HTP.
- Ejecución en CPU mediante el ejemplo en Python (`examples/classify.py`), que imprime las cinco etiquetas y probabilidades más altas.
- Pipeline completo desde JPEG en memoria: decodificación, recorte, empaquetado, inferencia y ranking.
- Salida de puntuaciones nativas leíbles (`scores_native.raw`) para integración con el runtime QNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de visión puro.
- Capacidades multilingües: no disponibles (las etiquetas son las 1.000 clases estándar de ImageNet en inglés).

## Casos de uso

- Clasificación de imágenes en dispositivos con SoC Qualcomm: el paquete incluye un `context.bin` compilado para QTI Linux AArch64, SoC ID 603 y QAIRT 2.47.0, lo que permite desplegar directamente sobre el HTP sin recompilar el grafo.
- Pipelines de visión en el borde con requisitos de latencia estricta: con 0,997 ms p95 en TFLite QNN delegate para el pipeline completo desde JPEG, es adecuado para aplicaciones de cámara en tiempo real donde el presupuesto por frame es de pocos milisegundos.
- Filtrado y etiquetado automático de imágenes a gran escala: la ventana de contexto no aplica, pero el modelo procesa 1.000 clases con una degradación inferior a un punto porcentual frente a FP32, lo que lo hace viable para preetiquetado masivo antes de revisión humana.
- Integración en aplicaciones móviles o embebidas con LiteRT: el formato TFLite de 11,46 MiB cabe en memoria de dispositivos con recursos limitados y se ejecuta mediante el delegado QNN.
- Validación de exportaciones ONNX: el paquete sirve como referencia para comparar una exportación ONNX por defecto frente a una versión con E/S en coma flotante y corrección de grafo, con métricas de precisión y latencia documentadas.
- Sistemas de control de calidad industrial: la clasificación de 1.000 clases sobre recortes de 224 × 224 permite inspección visual de productos en líneas de producción con latencia sub-milisegundo en el acelerador.
- Investigación en cuantización: el ejemplo de reconstrucción con calibración determinista y hashes de checkpoint permite reproducir y auditar el proceso de PTQ.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, con 1.000 clases predichas en todos los casos. Medido el 2026-12-10.

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,07% / 86,49% | 66,00% / 85,52% | 66,07% / 85,56% | 66,00% / 85,52% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,30% / 92,85% | 74,45% / 92,13% | 74,24% / 92,00% | 74,45% / 92,13% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 83,28% / 97,05% | 83,23% / 96,41% | 83,35% / 96,43% | 83,23% / 96,41% |

El autor indica que cada runtime se mantiene dentro de un punto porcentual de FP32 en cada métrica sobre las tres distribuciones. Threshold0.7 y TopImages son subconjuntos disjuntos fijos; el conjunto final TopImages se abrió después de que los dos primeros pasaran. Se desconoce el solapamiento con el conjunto de entrenamiento y estos no son los resultados oficiales de validación de ImageNet.

Latencia en Linux, medidas el 2026-12-10, p95 desde JPEG hasta top-5:

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,274 ms | 1,437 ms | 11,34% |
| TFLite QNN delegate | 0,997 ms | 1,084 ms | 8,10% |
| QNN nativo | 2,646 ms | 2,986 ms | 11,40% |

Condiciones: mismo checkpoint, placa, entradas y afinidad de núcleos; orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución; el valor es la mediana de cuatro mediciones p95 por brazo. El tiempo incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluye lecturas de fichero y configuración. Pesos y activaciones neuronales son de 8 bits y se ejecutan en HTP; bias y acumulación son INT32; el preprocesado JPEG y el ranking corren en el host. No hay mediciones de potencia, térmica ni memoria.

## Requisitos de hardware

- VRAM/RAM: los artefactos pesan entre 11,36 y 11,46 MiB, por lo que la huella de pesos es mínima; no se publican cifras de memoria total en ejecución.
- GPU recomendadas: no aplica en el sentido habitual; el paquete está orientado a NPU HTP de Qualcomm (SoC ID 603) sobre QTI Linux AArch64 con QAIRT 2.47.0.
- GPU de consumo: no se documenta soporte para GPU de consumo; el ejemplo en Python se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, QNN nativo sobre HTP y ejecución en CPU mediante `examples/classify.py`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de visión).
- Latencia estimada: 0,997 ms (TFLite QNN delegate), 1,274 ms (ONNX QNN EP) y 2,646 ms (QNN nativo) en p95 para el pipeline completo desde JPEG.
- Throughput: no disponible explícitamente; implícitamente, del orden de 378 a 1.003 imágenes por segundo según el runtime, si se mantuviera la latencia p95 como referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m cls INT8 (este paquete) | no disponible | no aplica (224 × 224) | 66,00–66,07% top-1 en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLO26m cls FP32 (checkpoint oficial Ultralytics) | no disponible | no aplica (224 × 224) | 66,07% top-1 en la misma evaluación | AGPL-3.0 | Release de Ultralytics v8.4.0 |
| Exportación ONNX por defecto sin corrección | no disponible | no aplica (224 × 224) | no disponible | AGPL-3.0 | Referencia citada en la model card |
| Otros clasificadores ImageNet de tamaño similar | no disponible | no aplica | no disponible | variable | no disponible |

No se han publicado en la información disponible comparativas con otros clasificadores de la misma categoría (por ejemplo, ResNet, EfficientNet o ViT de tamaño comparable). La única comparación documentada es frente al propio modelo FP32 y frente a una exportación ONNX por defecto, con reducciones de latencia del 8,10% al 11,40% y pérdida de precisión inferior a un punto porcentual.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al estar entrenado sobre ImageNet, hereda los sesgos de etiquetado y representación de ese dataset.
- Alucinación: no aplica en el sentido de generación de texto, pero el clasificador siempre asigna una de las 1.000 clases, incluso ante entradas fuera de distribución o de baja calidad.
- Limitaciones de contexto e idioma: entrada fija de 224 × 224 RGB; no hay soporte multilingüe ni procesamiento de texto. Las etiquetas son las 1.000 clases estándar de ImageNet en inglés.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de liberación de código fuente en determinados usos, incluido el uso en red. Ultralytics ofrece licencias comerciales alternativas; hay que revisar los términos antes de uso comercial cerrado.
- Solapamiento con el conjunto de entrenamiento desconocido: los resultados de precisión no son los oficiales de validación de ImageNet y el autor advierte explícitamente de que se desconoce el solapamiento con el entrenamiento.
- Comparación de latencias autocontruida: el autor aclara que no es un modelo de Qualcomm descargado ni una exportación ONNX por defecto sin modificar; la referencia ONNX/nativo usa E/S en coma flotante y una corrección de grafo compartida.
- Ausencia de mediciones de potencia, térmica y memoria: no hay datos para dimensionar el consumo energético ni el comportamiento sostenido en el dispositivo.
- Dependencia de versión: el `context.bin` está compilado para SoC ID 603 y QAIRT 2.47.0 en QTI Linux AArch64; otras plataformas requerirán recompilación.
- Tamaño del repo reportado como 0.0 GB: incoherencia con los artefactos descargables (unos 34 MiB en total), a tener en cuenta al automatizar descargas.
- Repositorio con 35 descargas y 0 likes: sin validación comunitaria significativa; conviene verificar los hashes de checkpoint incluidos en `config.json` antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26m-cls-int8-onnx-tflite-qnn
- ONNX: https://huggingface.co/anan19990108/yolo26m-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolo26m-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN HTP: https://huggingface.co/anan19990108/yolo26m-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO26m cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Repositorio Ultralytics: https://github.com/ultralytics
- Ejemplo de reconstrucción y calibración: examples/rebuild/README.md (dentro del repositorio de Hugging Face)
- Detalles de evaluación: evaluation/results.json (dentro del repositorio de Hugging Face)
