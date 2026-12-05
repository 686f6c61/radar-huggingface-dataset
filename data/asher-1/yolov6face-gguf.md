# Asher-1/YOLOv6Face-GGUF

## Resumen

YOLOv6Face-GGUF es una conversión a formato GGUF de los tres modelos de detección facial YOLOv6Lite (Small, Medium y Large) originalmente publicados por X-AnyLabeling a partir del proyecto Meituan YOLOv6 Face. El repositorio, mantenido por el usuario Asher-1, no entrena ni modifica el modelo: reproduce los exports originales en F32 para que puedan ejecutarse a través del motor GGML YOLO pose de ACloudViewer AICore, sin depender de ONNX ni TensorRT en tiempo de inferencia.

La tarea que resuelve es la detección de caras con cinco puntos clave faciales (ojo izquierdo, ojo derecho, punta de nariz, comisura izquierda y comisura derecha de la boca), lo que lo hace útil para pipelines de anotación automática, alineamiento facial y preprocesado en herramientas de etiquetado como qAnyLabeling. La relevancia es acotada pero concreta: expone modelos de detección facial de pequeño tamaño en un formato portable y verificado numéricamente contra la fuente original.

El modelo es muy pequeño (1.057.785 parámetros en total) y está pensado para ejecución en CPU, CUDA y Vulkan con latencias bajas. El repositorio incluye verificación de aceptación con 36 comparaciones independientes frente a la fuente original, con un error máximo de score de 3,04e-06, lo que respalda la fidelidad de la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv6Lite (CNN de detección de objetos con cabeza de keypoints) |
| Parámetros totales | 1.057.785 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | F32 (único calificado); F16 y Q8_0 no calificados |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (F32) |

Variantes incluidas en el repositorio:

| Archivo | Bytes | Entrada (ancho x alto) | SHA-256 |
|---|---:|---|---|
| `yolov6lite-s-face-source-f32.gguf` | 2.175.808 | 320 x 192 | `37d123541dfd6330a3d6df1361508a6c71fda9eaf9473276fd34419153f7ef85` |
| `yolov6lite-m-face-source-f32.gguf` | 3.103.552 | 320 x 320 | `e592036c48f0ce5bd825ee077ac154de79ecd32043ef9b2ebead50a34562b692` |
| `yolov6lite-l-face-source-f32.gguf` | 4.326.656 | 320 x 320 | `e446232f163c21bc85afb2bc0d50a4b09dcabd0bd6cf6acdb1bf1b58020272e2` |

Parámetros de inferencia por defecto: confianza 0,25, IoU 0,45, `max_det=1000`, cuatro strides de detección, canvas de entrada fijo, reescalado float32 de cajas y keypoints, clipping, redondeo a par y orden de salida NMS invertido.

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv6Lite, una variante ligera de la familia YOLOv6 orientada a detección con cabeza adicional de pose. El modelo emite una caja facial y cinco landmarks de dos coordenadas cada uno, con etiquetas en el orden original `left_eye`, `right_eye`, `nost_tip`, `left_mouth_corner`, `right_mouth_corner` (la grafía `nost_tip` es intencional en la fuente). Los tres tamaños (S, M, L) comparten la misma tarea y difieren en capacidad y resolución de entrada: S usa 320x192 y M/L usan 320x320.

No se documenta en la información disponible el proceso de entrenamiento original (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas). El repositorio de Asher-1 es exclusivamente una conversión: no entrena ni ajusta el modelo. La innovación técnica destacable es la conversión verificable: se fijan las revisiones exactas de X-AnyLabeling-GGML (`52017c623014d5c8f23bce90761d9f1df9a8a9e1`) y de la dependencia ultralytics-ggml (`7c3e610a2a1f05c2be533e63a6f91e547bd17398`), se incluye un `manifest.json` con URLs, hashes y configuraciones, y se documenta un procedimiento de reproducción con `convert_yolo_source_gguf.py` y `--threads 6` como máximo.

## Capacidades

- Detección de caras: localiza una caja rectangular por cara en la imagen de entrada.
- Detección de keypoints faciales: emite cinco landmarks (dos ojos, punta de nariz y dos comisuras de boca) con coordenadas de dos dimensiones.
- Tres variantes de capacidad: Small, Medium y Large, con distinta resolución de entrada y tamaño de pesos.
- Ejecución multiplataforma: verificado en CPU, CUDA y Vulkan.
- Integración con qAnyLabeling mediante el importador custom-GGUF existente.
- Integración con la API pública YOLO de AICore.
- Salida con NMS invertido, clipping y reescalado float32 determinista.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Anotación automática de caras en herramientas de etiquetado: el modelo puede precargar cajas y landmarks en qAnyLabeling mediante el importador custom-GGUF, reduciendo el trabajo manual en datasets de rostros.
- Alineamiento facial previo a reconocimiento: los cinco keypoints permiten calcular una transformación afín para normalizar caras antes de pasarlas a un modelo de verificación o identificación.
- Preprocesado en pipelines de visión en producción: al ejecutarse en CPU, CUDA y Vulkan con pesos F32 de entre 2 y 4 MB, puede desplegarse en dispositivos de borde o entornos sin acelerador dedicado.
- Filtrado y recorte de rostros en datasets masivos: la ventana de detección fija de 320x192 o 320x320 y `max_det=1000` permiten procesar lotes de imágenes con un coste computacional muy bajo.
- Detección en aplicaciones de escritorio con ACloudViewer: el motor GGML YOLO pose de AICore carga directamente estos GGUF sin necesidad de ONNX ni TensorRT.
- Verificación de conversiones y control de calidad: el repositorio incluye `ACCEPTANCE.json` con 36 comparaciones independientes, útil como referencia para validar pipelines de conversión propios.
- Análisis de vídeo frame a frame: aunque la aceptación sobre vídeo arbitrario queda abierta según el autor, el tamaño del modelo permite inferencia de baja latencia en flujos continuos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio sí documenta métricas de aceptación de la conversión:

| Métrica | Resultado |
|---|---|
| Comparaciones independientes frente a fuente original | 36 (CPU, CUDA, Vulkan) |
| Error máximo de score | 3,039836883544922e-06 |
| Coincidencia de cajas, landmarks y agrupación | Exacta |
| Estabilidad de salida | Pasa en todos los casos |
| Importaciones qAnyLabeling custom-GGUF | 18 (Qt5 y Qt6, tres repeticiones reales) |
| Barrido inicial de cuantización | 81 casos: 50 pasan, 31 fallan |
| F16 y Q8_0 | No calificados, no incluidos |

El autor indica explícitamente que no se reclama ninguna mejora de velocidad ("no speedup is claimed").

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos F32 (2,1 MB en S, 4,3 MB en L); el consumo real vendrá dominado por buffers de entrada y activaciones, no por el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU integrada o dedicada con Vulkan o CUDA, e incluso en CPU pura.
- Opciones de despliegue: motor GGML YOLO pose de ACloudViewer AICore, importador custom-GGUF de qAnyLabeling, y el runtime nativo con SHA-256 `884eeba6cee1185bf2dcd7a900799242fe728990ab1d6a577d7b887ca0722817`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no reclama mejoras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Formato |
|---|---:|---|---|---|---|
| YOLOv6Face-GGUF (este) | 1.057.785 | 320x192 / 320x320 | Caja + 5 keypoints faciales | GPL-3.0 | GGUF F32 |
| YOLOv8n COCO pose (referencia citada por el autor) | no disponible | no disponible | Pose corporal COCO | AGPL-3.0 (Ultralytics) | varios |
| YOLO11s detection (referencia citada por el autor) | no disponible | no disponible | Detección de objetos | AGPL-3.0 (Ultralytics) | varios |

El autor menciona que los modelos YOLOv8n COCO pose y YOLO11s detection conservan seis comparaciones frente a la fuente original en los tres backends, pero no se aportan parámetros ni resultados de precisión comparables. No hay datos suficientes para una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo el archivo F32 está calificado; F16 y Q8_0 quedaron sin calificar tras un barrido con 31 fallos de 81 casos.
- La aceptación sobre flujo de trabajo upstream completo, Windows/macOS nativos, vídeo arbitrario y release queda abierta según el autor.
- No se ha establecido la aceptación del catálogo integrado ni de la descarga automática en AICore.
- La corrección del consumidor de esqueleto still/live de qYOLO está pendiente y no se reclama en esta publicación.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; la dependencia de conversión ultralytics-ggml es AGPL-3.0, con condiciones adicionales.
- Es un modelo puramente visual: no procesa lenguaje, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de sesgo y alucinación en detección: no se documentan evaluaciones de sesgo demográfico ni tasas de falsos positivos/negativos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-05) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-1/YOLOv6Face-GGUF
- Proyecto original Meituan YOLOv6 Face: https://github.com/meituan/YOLOv6/tree/yolov6-face
- Exports originales X-AnyLabeling v0.1.0: https://github.com/CVHub520/X-AnyLabeling/releases/tag/v0.1.0
- Repositorio X-AnyLabeling: https://github.com/CVHub520/X-AnyLabeling
