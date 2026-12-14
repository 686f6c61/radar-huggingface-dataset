# anan19990108/yolo11s-cls-int8

## Resumen

YOLO11s-cls-int8 es un paquete de despliegue del checkpoint oficial de clasificación YOLO11s de Ultralytics, convertido a cuantización INT8 y exportado en tres formatos: ONNX, TFLite y un contexto compilado para el backend QNN HTP de Qualcomm. El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108, no Ultralytics, y su interés radica en que ofrece artefactos listos para ejecución en hardware Qualcomm (SoC ID 603, QAIRT 2.47.0) con latencias medidas por debajo del milisegundo en el dispositivo de referencia.

La arquitectura subyacente es la red de clasificación YOLO11s, un modelo convolucional de la familia YOLO11 orientado a clasificación (no a detección). El paquete no incluye pesos en formato FP32 ni safetensors: solo distribuye los tres artefactos cuantizados (aproximadamente 6,7 MiB cada uno) junto con un `config.json` que define etiquetas, preprocesado, layouts de tensores y codificación de probabilidades.

Es relevante para desarrolladores que despliegan visión en edge con aceleradores Qualcomm, ya que documenta con detalle el proceso de cuantización, la receta de calibración determinista y una comparativa de latencia entre runtimes (ONNX QNN EP, TFLite QNN delegate y QNN nativo). No obstante, la información publicada no incluye el número de parámetros del modelo ni detalles del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s clasificación (CNN, familia Ultralytics YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones); bias y acumulación INT32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (`context.bin`) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial de clasificación `yolo11s-cls.pt` de Ultralytics (release v8.4.0). Se trata de una red convolucional de la familia YOLO11 en su variante "s" (small) configurada para clasificación de 1.000 clases ImageNet sobre recortes de 224 × 224. El paquete no documenta el número de parámetros ni la composición del dataset de entrenamiento original; solo indica que deriva del checkpoint oficial y que se aplicaron modificaciones específicas para el clasificador.

La innovación del paquete está en el pipeline de cuantización y despliegue: cuantización post-entrenamiento (PTQ) por defecto con una receta de calibración determinista, transformaciones de grafo documentadas en `examples/rebuild/README.md`, y una codificación de atención soportada por el backend QNN. Los artefactos se validan contra FP32 en tres subconjuntos de ImageNetV2, con hashes de checkpoint incluidos en `config.json`. El contexto nativo está compilado para Linux AArch64, SoC Qualcomm ID 603 y QAIRT 2.47.0.

## Capacidades

- Clasificación de imágenes en 1.000 clases ImageNet a partir de recortes RGB de 224 × 224.
- Salida de probabilidades por clase (top-1 y top-5); el ejemplo de Python imprime las cinco etiquetas con mayor puntuación.
- Ejecución en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo vía HTP.
- Preprocesado de imagen (decodificación JPEG, recorte y empaquetado) documentado en `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No incluye modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación en tiempo real en dispositivos edge con SoC Qualcomm: el contexto nativo QNN y las latencias p95 por debajo de 2,2 ms (JPEG a top-5, incluyendo decodificación y ranking) lo hacen adecuado para pipelines de cámara en movilidad.
- Moderación de contenido visual automatizada: clasificación rápida de imágenes entrantes en 1.000 categorías para filtrar o etiquetar antes de un análisis más profundo.
- Indexado y etiquetado de bibliotecas de imágenes: el modelo puede asignar categorías ImageNet a grandes volúmenes de fotos con un coste computacional mínimo (artefactos de ~6,7 MiB).
- Preclasificación en sistemas de visión por computador: usar la salida top-k como señal previa para activar detectores o modelos más pesados solo en categorías relevantes.
- Despliegue en entornos sin GPU dedicada: la variante TFLite con delegado QNN permite ejecutar en CPU/NPU de Qualcomm con latencia p95 de 0,798 ms.
- Prototipado de pipelines de cuantización: el paquete incluye la receta de reconstrucción y calibración, útil como referencia para convertir otros checkpoints YOLO a INT8 con QNN.
- Aplicaciones de bajo consumo en AArch64 Linux: el contexto compilado evita la compilación en el dispositivo y reduce el tiempo de arranque en producción.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, medida el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 62,50% / 84,13% | 62,18% / 83,51% | 62,44% / 83,58% | 62,18% / 83,51% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 71,42% / 91,11% | 71,19% / 90,54% | 71,40% / 90,67% | 71,19% / 90,54% |
| ImageNetV2 TopImages (confirmación disjunta) | 3869 | 81,05% / 96,02% | 80,82% / 95,63% | 81,16% / 95,58% | 80,82% / 95,63% |

Latencia Linux (JPEG a top-5, p95, mediana de cuatro mediciones, 500 imágenes, diez calentamientos):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,884 ms | 1,049 ms | 15,67% |
| TFLite QNN delegate | 0,798 ms | 0,881 ms | 9,38% |
| QNN nativo | 2,198 ms | 2,503 ms | 12,19% |

El autor advierte que no son resultados oficiales de validación de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que la comparativa de latencia es una reconstrucción propia, no un modelo Qualcomm descargado ni una exportación ONNX por defecto sin tocar.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; los artefactos ocupan ~6,7 MiB cada uno y están pensados para ejecución en NPU/CPU de Qualcomm, no en GPU de escritorio.
- GPU recomendadas: no disponibles; el paquete está orientado a aceleradores Qualcomm HTP (SoC ID 603) y a CPU.
- Compatibilidad con GPU de consumo: no documentada; el ejemplo nativo requiere Linux AArch64 con QAIRT 2.47.0.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo vía HTP; el ejemplo Python de CPU usa los mismos artefactos.
- Latencia: p95 de 0,798 ms (TFLite), 0,884 ms (ONNX) y 2,198 ms (nativo) por imagen, incluyendo decodificación JPEG, recorte, empaquetado, inferencia y ranking; lecturas de fichero y setup excluidos.
- Throughput: no disponible de forma explícita; se puede derivar aproximadamente de la latencia por imagen en el hardware de referencia.
- Consumo, temperatura y memoria: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO11s-cls-int8 (este) | no disponible | 224 × 224 RGB | ONNX, TFLite, QNN | AGPL-3.0 | Cuantizado INT8, orientado a Qualcomm HTP |
| YOLO11s-cls (checkpoint oficial Ultralytics) | no disponible | 224 × 224 RGB | PyTorch | AGPL-3.0 | FP32, sin cuantizar; base de este paquete |
| Otros clasificadores ImageNet (p. ej. ResNet, MobileNet) | no disponible en esta ficha | variable | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

La información disponible no permite una comparación numérica fiable con alternativas de la misma categoría más allá del checkpoint oficial de origen.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases ImageNet; no detecta objetos, no segmenta y no genera texto.
- Las métricas publicadas no son resultados oficiales de validación de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido.
- El contexto nativo está compilado para un SoC Qualcomm concreto (ID 603) y QAIRT 2.47.0; no es portable a otro hardware sin recompilar.
- La licencia AGPL-3.0 impone obligaciones de liberación del código fuente si se distribuye el modelo modificado o se ofrece como servicio en red; revisar las condiciones de Ultralytics antes de uso comercial.
- Riesgo de sesgo y alucinación: como clasificador, puede confundir clases visualmente similares y hereda los sesgos del dataset ImageNet original.
- No se documentan limitaciones idiomáticas ni de contexto porque no es un modelo de lenguaje.
- El autor no proporciona datos de consumo energético, temperatura ni memoria, lo que dificulta planificar despliegues con restricciones térmicas.
- El repositorio tiene un tamaño de 0,0 GB declarado y pocas descargas (29) y likes (0); la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo11s-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11s-cls-int8/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11s-cls-int8/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo11s-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO11s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación (referenciado en la model card): evaluation/results.json
- Ejemplo de reconstrucción (referenciado en la model card): examples/rebuild/README.md
