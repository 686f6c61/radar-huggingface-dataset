# lansing/MegaDetector-V6-yolov10-c-ONNX

## Resumen

MegaDetector V6 es un detector de objetos especializado en fauna salvaje desarrollado por Microsoft, que identifica tres clases: animal, persona y vehículo en imágenes de trampas cámara. Este repositorio, publicado por el usuario lansing, contiene exportaciones a formato ONNX en precisión FP32 del checkpoint upstream, pensadas para despliegue en motores de inferencia que consumen ONNX Runtime.

Las exportaciones se basan en la variante YOLOv10-C de la familia V6 de MegaDetector (el sufijo "c" corresponde al tamaño compacto de la familia YOLO) y se ofrecen en tres resoluciones de entrada (320, 448 y 640 píxeles), dos disposiciones de entrada (NHWC en uint8 y NCHW en float32) y dos formatos de salida (`det`, con coordenadas en píxeles de entrada, y `v9`, con el diseño estilo YOLOv9). El objetivo es facilitar la integración en pipelines de procesado de imágenes de cámaras trampa sin depender de PyTorch en tiempo de inferencia.

Es relevante porque MegaDetector es el estándar de facto en la comunidad de ecología y conservación para filtrar y clasificar automáticamente grandes volúmenes de imágenes de trampas cámara, y estas exportaciones ONNX reducen la fricción de despliegue en entornos de producción, edge o servidores sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-C (detector de objetos one-stage) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de 320, 448 o 640 px) |
| Tipos de cuantizacion | FP32 (exportaciones en precisión completa); entrada uint8 en variantes NHWC |
| Idiomas soportados | no aplica (modelo de visión; sin datos de idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12 ficheros; entrada uint8 NHWC o float32 NCHW; salidas `det` [1, 300, 6] o `v9` [1, 7, 300]) |

## Arquitectura y entrenamiento

MegaDetector V6 emplea la arquitectura YOLOv10 en su variante "C", un detector one-stage de la familia YOLO optimizado para detección en tiempo real. El modelo toma imágenes redimensionadas a 320, 448 o 640 píxeles y devuelve hasta 300 detecciones por imagen con tres clases: `0=animal`, `1=person`, `2=vehicle`. Las exportaciones ONNX mantienen las salidas en FP32 y ofrecen dos convenciones: `det`, con coordenadas en píxeles de la imagen de entrada, y `v9`, con el diseño de salida de YOLOv9 de forma [1, 7, 300].

No se ha publicado en la información disponible el número de parámetros, el volumen de tokens o imágenes de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO (no aplicables a un detector de objetos). El repositorio indicado como exportador es `lansing/megadetector-v6-engine` en la revisión `2e1b79a`, y el checkpoint original procede del proyecto `microsoft/megadetector`.

## Capacidades

- Detección de objetos en imágenes con tres clases: animal, persona y vehículo.
- Procesamiento de imágenes en tres resoluciones de entrada (320, 448 y 640 píxeles).
- Inferencia vía ONNX Runtime, con soporte para entradas uint8 NHWC y float32 NCHW.
- Salidas en dos formatos: `det` (coordenadas en píxeles de entrada, [1, 300, 6]) y `v9` (layout estilo YOLOv9, [1, 7, 300]).
- Uso típico en filtrado y clasificación automática de imágenes de trampas cámara.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- **Filtrado de grandes volúmenes de imágenes de trampas cámara**: el modelo permite descartar automáticamente imágenes vacías o clasificar las que contienen animales, personas o vehículos, reduciendo el trabajo manual en proyectos de monitorización de fauna. La exportación ONNX permite ejecutarlo en servidores sin PyTorch.
- **Monitorización de fauna en edge computing**: las variantes a 320 px y en formato uint8 NHWC están pensadas para entornos con recursos limitados, como cámaras trampa conectadas o mini-PC de campo, donde ONNX Runtime ofrece menor huella que un stack de entrenamiento completo.
- **Detección de presencia humana en entornos naturales**: la clase `person` permite identificar intrusiones en áreas protegidas o detectar actividad humana en zonas de seguimiento ecológico.
- **Clasificación de vehículos en imágenes de campo**: la clase `vehicle` permite separar imágenes con tráfico rodado de las de fauna pura, útil en estudios de impacto ambiental o control de accesos en reservas.
- **Análisis por lotes en pipelines de conservación**: integración en procesos batch que procesan miles de imágenes nocturnas y diurnas, con salidas normalizadas (`det` o `v9`) que se pueden encadenar con clasificadores de especies posteriores.
- **Procesamiento en tiempo real en sistemas de vigilancia naturalista**: con resoluciones de 320 o 448 px y salidas directas en píxeles, el modelo puede integrarse en pipelines de vídeo o secuencias para alertar de detecciones en campo.
- **Validación y auditoría de datasets**: uso de MegaDetector como etapa de limpieza para detectar y eliminar imágenes con personas o vehículos antes de entrenar modelos específicos de especies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de datos publicados sobre parámetros totales, VRAM estimada, latencia ni throughput en la información proporcionada.
- El repositorio ocupa 0,1 GB, lo que indica un modelo compacto; las exportaciones a 320 px en uint8 NHWC son las más indicadas para hardware con recursos limitados.
- No se han documentado GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se confirma compatibilidad con GPU de consumo concretas; la ejecución vía ONNX Runtime permite despliegue en CPU y en GPU compatibles con ONNX Runtime.
- Opciones de despliegue indicadas en la documentación: ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MegaDetector V6 YOLOv10-C (este modelo) | YOLOv10-C | animal, person, vehicle | AGPL-3.0 | ONNX (FP32) | Hugging Face |
| MegaDetector V6 (upstream, microsoft/megadetector) | YOLOv10 (variantes) | animal, person, vehicle | no disponible en la información proporcionada | no disponible en la información proporcionada | GitHub |
| Otras variantes de MegaDetector (V5 y anteriores) | no disponible en la información proporcionada | animal, person, vehicle | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible |

No se dispone de comparativas cuantitativas de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft fuerte; el uso en servicios en red puede requerir la publicación del código fuente modificado. Revisar compatibilidad antes de un uso comercial o propietario.
- Es un modelo de detección de objetos, no un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni generación de texto.
- Riesgo de falsos positivos y falsos negativos inherente a los detectores de objetos; no se han publicado métricas de precisión o recall en la información disponible.
- Las coordinadas de salida dependen del formato elegido (`det` en píxeles de entrada, `v9` con layout YOLOv9); un uso incorrecto del formato puede provocar errores de interpretación de detecciones.
- El modelo está entrenado para las tres clases indicadas; no reconoce especies concretas ni otras categorías.
- No hay datos publicados sobre sesgos, dominio de entrenamiento (condiciones de iluminación, geografía, tipo de cámara) ni degradación en escenarios fuera de distribución.
- Los ficheros se publicaron recientemente (diciembre de 2026) con 0 descargas y 0 likes; no hay validación de la comunidad ni historial de uso en producción.
- No se dispone de información sobre rendimiento fuera de las resoluciones de entrada especificadas (320, 448 y 640 px).

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX
- Repositorio upstream: https://github.com/microsoft/megadetector
- Exportador: https://github.com/lansing/megadetector-v6-engine
- Fichero de manifiesto (referenciado en la model card): `manifest.json` dentro del repositorio de Hugging Face.
