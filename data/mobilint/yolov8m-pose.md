# mobilint/YOLOv8m-pose

## Resumen

mobilint/YOLOv8m-pose es una versión cuantizada y compilada del modelo Ultralytics YOLOv8m en su variante de estimación de pose (detección de keypoints), publicada por Mobilint para su acelerador ARIES-RB. El modelo original es un detector de un solo disparo basado en la arquitectura YOLOv8 de Ultralytics, orientado a localizar personas y estimar sus puntos clave corporales en imagen. Mobilint redistribuye los pesos en formato MXQv7 (propietario de su toolchain) junto con un ONNX, con modos de ejecución `single`, `multi`, `global4` y `global8`.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje, sino un modelo de visión por computador empaquetado para un runtime y hardware concretos. Su interés práctico radica en que incluye una evaluación reproducible sobre COCO val2017 (5000 muestras) con un mAP50-95 de 0,63688 y una retención del 98,75 % respecto al modelo de referencia, lo que permite auditar la pérdida de precisión introducida por la cuantización. El repositorio ocupa 0,2 GB y el artefacto MXQ pesa 32 946 212 bytes.

Al estar derivado de Ultralytics/YOLOv8, hereda la licencia AGPL-3.0, con las implicaciones que ello tiene para uso comercial y distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de un solo disparo, variante pose/keypoint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (empaquetado en MXQv7; el grado de cuantización no se detalla) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`) y ONNX |
| Tarea (pipeline) | keypoint-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Relación con el base | quantized |
| Tamaño del repositorio | 0,2 GB |
| Tamaño del artefacto MXQ | 32 946 212 bytes |
| SHA-256 del MXQ | ef3efc9140539fa3f3943de256b03292058662cefb85e125e75777715b769aba |
| Modos soportados | single, multi, global4, global8 |
| Librería | mobilint |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv8m-pose de Ultralytics: una red convolucional de detección en una sola etapa que, además de las cajas delimitadoras de personas, regresa un conjunto de keypoints con sus coordenadas y visibilidad. La variante "m" (medium) es el escalón intermedio de la familia YOLOv8, pensado para equilibrar precisión y coste computacional frente a las variantes n/s (más ligeras) y l/x (más pesadas).

Mobilint no entrena el modelo desde cero: toma los pesos de Ultralytics, los cuantiza y los compila para su acelerador ARIES-RB mediante su toolchain (hash `2ce0bc8a4676` en la release check 1.5.1). El paquete incluye un artefacto MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que corresponden a distintas configuraciones de compilación/paralelismo del runtime. No se documentan en la información disponible los detalles del dataset de entrenamiento original (composición, número de imágenes, aumentos de datos) ni si hubo fases de ajuste fino posteriores a la cuantización.

## Capacidades

- Detección de personas con cajas delimitadoras y estimación de keypoints corporales (pose estimation) sobre imágenes.
- Salida compatible con el protocolo de evaluación COCO keypoint mAP (`coco/coco-keypoint-map@1`).
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) para adaptarse a distintas configuraciones del acelerador ARIES-RB.
- Distribución en dos formatos: MXQv7 para el runtime de Mobilint y ONNX para interoperabilidad.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No se documentan capacidades de visión adicionales (segmentación, clasificación, detección de objetos genérica) en la información disponible.

## Casos de uso

- Análisis de pose en aplicaciones de fitness y rehabilitación: el modelo devuelve keypoints corporales por persona, lo que permite calcular ángulos articulares y comparar la ejecución de un ejercicio contra una referencia. Su mAP50-95 de 0,63688 en COCO val2017 es adecuado para prototipos y productos con tolerancia moderada al error.
- Monitorización de seguridad laboral: detección de posturas de riesgo (trabajo en altura, manipulación de cargas) en flujos de vídeo, ejecutando el modelo en el acelerador ARIES-RB con el modo `multi` para procesar varias cámaras.
- Control de aforo y análisis de comportamiento en espacios comerciales: combinación de detección de personas y pose para estimar orientación y trayectorias, con la ventaja de que el artefacto MXQ pesa solo 32,9 MB y cabe en dispositivos embebidos.
- Animación y captura de movimiento de bajo coste: extracción de esqueletos 2D a partir de vídeo para alimentar rigs de personajes o herramientas de motion capture sin hardware dedicado.
- Deporte y arbitraje asistido: seguimiento de keypoints para detectar eventos (contactos, posiciones de pie) en aplicaciones de análisis deportivo, usando el modo `single` cuando se procesa un único flujo.
- Investigación en visión por computador: el paquete incluye evaluación reproducible con hashes de anotaciones y de la lista de muestras, lo que facilita la comparación de la pérdida por cuantización frente al YOLOv8m-pose original de Ultralytics en un entorno controlado.

## Benchmarks y rendimiento

Datos de la release check 1.5.1 (run `20261205T091500Z-81718779`, toolchain `2ce0bc8a4676`) sobre COCO val2017, 5000 muestras:

| Metrica | Valor |
|---|---|
| mAP50-95 (keypoints) | 0,63688 |
| Retención de mAP50-95 respecto al modelo base | 98,75 % |
| Protocolo de evaluación | coco/coco-keypoint-map@1 |
| Conjunto de evaluación | coco/val2017/all |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni métricas adicionales (mAP50, AR, latencia).

## Requisitos de hardware

- El artefacto principal está compilado en MXQv7 para el acelerador ARIES-RB de Mobilint; su ejecución en producción requiere ese hardware y el runtime `mobilint`.
- Tamaño del artefacto MXQ: 32 946 212 bytes (aproximadamente 31,4 MiB), lo que indica un modelo compacto y apto para dispositivos embebidos.
- Existe una exportación ONNX en el repositorio, que permite inferencia en GPU o CPU mediante ONNX Runtime, aunque no se documentan en la información disponible los requisitos de VRAM ni el rendimiento en ese formato.
- No se dispone de datos de VRAM estimada, GPU recomendadas, latencia ni throughput para ninguno de los formatos.
- Opciones de despliegue documentadas: runtime de Mobilint sobre ARIES-RB (modos `single`, `multi`, `global4`, `global8`). Para ONNX, el despliegue estándar sería ONNX Runtime, sin datos de rendimiento publicados en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8m-pose | no disponible | no aplica | mAP50-95 0,63688 en COCO val2017 (5000 muestras) | AGPL-3.0 | Hugging Face, formato MXQv7 y ONNX |
| Ultralytics/YOLOv8m-pose (base) | no disponible | no aplica | no disponible en la información proporcionada | AGPL-3.0 | Ultralytics / Hugging Face |
| Otras variantes YOLOv8-pose (n, s, l, x) | no disponible | no aplica | no disponible en la información proporcionada | AGPL-3.0 | Ultralytics |

La única comparación cuantitativa disponible es la retención del 98,75 % de mAP50-95 frente al modelo base, según la propia release check de Mobilint. No se han proporcionado datos de otros modelos de estimación de pose (por ejemplo, familias basadas en ViT o en detectores de dos etapas) para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: el uso en servicios en red puede obligar a liberar el código fuente de la aplicación que lo integra. Es un punto crítico para uso comercial y para productos propietarios.
- El artefacto principal (MXQv7) está atado al acelerador ARIES-RB y al runtime de Mobilint; fuera de ese ecosistema solo es utilizable la exportación ONNX, cuyo rendimiento no está documentado.
- La cuantización introduce una pérdida de precisión del 1,25 % en mAP50-95 respecto al modelo base; en escenarios con keypoints ocluidos o personas de pequeño tamaño el impacto puede ser mayor que la media reportada.
- El modelo está entrenado para keypoints de personas según el esquema COCO (17 puntos); no cubre pose de animales, manos ni rostro detallado.
- No se documentan sesgos específicos, pero al derivar de YOLOv8 sobre COCO hereda los sesgos de ese dataset en cuanto a distribución demográfica, iluminación y contextos de captura.
- Riesgo de falsos positivos y de keypoints mal localizados en imágenes con oclusiones severas, multitudes o resoluciones bajas; no hay métricas desagregadas por condición en la información disponible.
- No se especifican los detalles de cuantización (por ejemplo, si es INT8 o de otro tipo), lo que dificulta estimar el impacto en dominios distintos de COCO.
- El repositorio tiene un historial mínimo (21 descargas, 0 likes) y la model card es fundamentalmente un volcado de metadatos de la release check; no hay documentación de uso, ejemplos de código ni guía de integración.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8m-pose
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8m_pose
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLOv8 (referenciado en la model card; no se proporciona URL directa)
