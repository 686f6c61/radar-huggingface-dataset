# bola23/yolo26n-plate-detection

## Resumen

YOLO26n-plate-detection es un detector de objetos de un solo clase entrenado por el usuario bola23 (perfil de Hugging Face) para localizar matrículas dentro de recortes de vehículos. Es un ajuste fino del modelo YOLO26n de Ultralytics a 640 píxeles, liberado dentro de un pipeline de cuatro etapas (detección de vehículo, detección de matrícula, verificación y OCR). El modelo devuelve cajas delimitadoras (bounding boxes) y puntuaciones de confianza para la clase de matrícula.

El artefacto es un único checkpoint en formato PyTorch (`.pt`) llamado `plate-detector-v4.pt`, con 708 tensores de estado que coinciden con el checkpoint fuente. El repositorio del modelo ocupa 0.0 GB y la ficha se publicó el 29 de diciembre de 2026, sin descargas ni «likes» registrados en el momento de la consulta. Está pensado como etapa intermedia de propuesta: las cajas generadas deben pasar por un verificador de matrícula antes de extraer caracteres.

La relevancia práctica del modelo reside en su rol en el pipeline: se usa un umbral de propuesta bajo (0.20) para no perder matrículas, lo que obliga a filtrar posteriormente falsos positivos (rejillas, rotulación, soportes vacíos). No hay información disponible sobre licencia de pesos ni sobre los datos de entrenamiento utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de objetos de una clase; no disponible el detalle de backbone/neck |
| Parametros totales | no disponible (708 tensores de estado en `plate-detector-v4.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada a 640 píxeles en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en la ficha; se remite a los términos de Ultralytics (https://www.ultralytics.com/license) |
| Formato de pesos | PyTorch `.pt` (checkpoint `plate-detector-v4.pt`) |
| Libreria / runtime | `ultralytics` (ejemplo con `ultralytics==8.4.231`) |
| Pipeline declarado | `object-detection` |
| SHA-256 del checkpoint | `0849f46b1af5de46351fc62b65854a2f4e66690be3b6e74ff2d5786c7d067007` |
| Resolucion de entrenamiento | 640 px |
| Umbral de propuesta recomendado | 0.20 |
| Clases | 1 (matrícula) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLO26n, la variante «nano» de la familia YOLO26 de Ultralytics, sobre imágenes de 640 píxeles. El checkpoint liberado corresponde a la ejecución «V4» del entrenamiento; la ficha menciona que el pipeline «V5» emplea un umbral de propuesta de 0.20. La salida es de detección estándar: cajas `xyxy` y puntuaciones de confianza para una única clase.

No se han publicado en la información disponible el número de imágenes de entrenamiento, la composición del dataset, la procedencia de las anotaciones, ni si hubo validación humana, aumentos de datos o técnicas de regularización específicas. La release elimina rutas de máquina e historial de entrenamiento y se limita a verificar la integridad del checkpoint: los 708 tensores de estado coinciden con el checkpoint fuente. La ficha advierte explícitamente de que las métricas de OCR de extremo a extremo y el recall del verificador no pueden atribuirse solo a este detector.

## Capacidades

- Detección de cajas delimitadoras de matrícula sobre recortes de vehículos, con puntuación de confianza asociada.
- Salida de una sola clase, lo que simplifica el postprocesado y reduce el número de cajas a gestionar.
- Funciona integrado en un pipeline secuencial: detección de vehículo → detección de matrícula → verificación → OCR.
- En el ejemplo de la ficha se usa con `imgsz=640`, `conf=0.20` y se itera sobre `result.boxes.xyxy` y `result.boxes.conf`.
- No dispone de capacidad generativa de texto, razonamiento, matemáticas ni tool calling.
- No dispone de capacidades de audio ni de OCR integrado: la lectura de caracteres corresponde a una etapa posterior del pipeline.
- Compatible con `huggingface_hub` para descarga y con la API de `ultralytics` para inferencia.
- Capacidades multilingües: no procede (modelo de visión).

## Casos de uso

- Control de accesos en aparcamientos: el detector propone las cajas de matrícula dentro del recorte del vehículo y el verificador descarta falsos positivos antes de lanzar el OCR que autoriza la entrada. El bajo umbral de 0.20 reduce los olvidos en placas pequeñas.
- Peajes y telepeaje con cámara fija: la detección a 640 píxeles permite procesar fotogramas por encuadre; la salida de una sola clase simplifica la lógica de seguimiento de matrícula por vehículo.
- Auditoría de flota y lectura de matrículas en imágenes archivadas: el modelo sirve como primera etapa de un pipeline offline de reconocimiento sobre lotes de imágenes de vehículos, alimentando un OCR posterior.
- Análisis de tráfico y aparcamiento en vía pública: integrado tras un detector de vehículos (`trafficvision-vehicle-rfdetr-medium`), permite contar vehículos con matrícula legible y descartar los que no la tienen.
- Sistemas de gestión de residentes y accesos a urbanizaciones: con confirmación por verificador (`mobilenetv3-small-plate-verification`), evita activar el OCR sobre rejillas, rotulación o soportes vacíos que superan el umbral de propuesta.
- Prototipos de visión por computador para desarrollo: el checkpoint en `.pt` se carga directamente con `ultralytics`, lo que permite pruebas rápidas de detección de placas antes de decidir si se despliega una solución completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha no incluye métricas de precisión, exhaustividad ni mAP, ni resultados de OCR atribuibles al detector. Se indica expresamente que las métricas de OCR de extremo a extremo y el recall del verificador no pueden atribuirse solo a este detector.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Por el tipo de modelo (YOLO26n, entrada a 640 píxeles), el consumo es de un orden bajo dentro de la familia YOLO, pero no hay dato publicado.
- GPU recomendadas: no disponibles en la información aportada; no se especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no confirmada por la ficha; no se dispone de una tabla de VRAM por cuantización.
- Opciones de despliegue: la única vía documentada es `ultralytics==8.4.231` con `YOLO("plate-detector-v4.pt")` y `model.predict("vehicle.jpg", imgsz=640, conf=0.20)`. No se documentan exportaciones a ONNX, TensorRT ni despliegue con vLLM, llama.cpp, Ollama o TGI (herramientas de texto, no aplicables directamente).
- Latencia y throughput: no disponibles.
- Checkpoint único en PyTorch `.pt`; el repositorio ocupa 0.0 GB según el tamaño declarado.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bola23/yolo26n-plate-detection | Detección de matrículas (1 clase) | no disponible | Entrenamiento a 640 px | no disponible (remite a términos de Ultralytics) | Hugging Face, checkpoint `plate-detector-v4.pt` |
| bola23/trafficvision-vehicle-rfdetr-medium | Detección de vehículos (etapa previa) | no disponible | no disponible | no disponible | Hugging Face |
| bola23/mobilenetv3-small-plate-verification | Verificación de matrícula (etapa posterior) | no disponible | no disponible | no disponible | Hugging Face |
| bola23/trafficvision-plate-ocr-cct-s | OCR de matrícula (etapa posterior) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento face a otros detectores de matrículas (no disponibles). La comparativa se limita a la relación de las cuatro etapas del pipeline documentado por el autor.

## Limitaciones y advertencias

- Rejillas, rotulación y soportes de matrícula vacíos pueden superar el umbral de propuesta de 0.20 y generar falsos positivos; el propio autor recomienda pasar cada recorte por el verificador.
- Las matrículas pequeñas o desenfocadas pueden no detectarse.
- Modelo de una sola clase: no devuelve tipo de vehículo, país ni formato de matrícula.
- No se han publicado métricas de precisión ni de exhaustividad; no hay benchmarks verificables en la ficha.
- No hay información sobre resonancia sesgada, composición del dataset ni sesgos conocidos.
- Licencia de los pesos no disponible; la ficha remite a los términos de Ultralytics (https://www.ultralytics.com/license) y pide revisar los permisos de las fuentes de entrenamiento antes de redistribuir.
- La card no otorga derechos sobre los datos de entrenamiento subyacentes.
- Se recomienda usar solo imágenes autorizadas y proteger la información identificativa (matrículas).
- La ficha elimina rutas de máquina e historial de entrenamiento; no es posible reproducir el ajuste con la información publicada.
- El checkpoint ofrece únicamente integridad verificable (708 tensores coincidentes con la fuente), no calidad de detección.
- Las métricas de OCR de extremo a extremo y el recall del verificador no pueden imputarse solo a este detector.
- No hay información sobre cuantizaciones, despliegue en runtime alternativo ni latencia en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/bola23/yolo26n-plate-detection
- Etapa previa (detección de vehículos): https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium
- Etapa de verificación de matrícula: https://huggingface.co/bola23/mobilenetv3-small-plate-verification
- Etapa de OCR de matrícula: https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s
- Términos de licencia de Ultralytics: https://www.ultralytics.com/license
