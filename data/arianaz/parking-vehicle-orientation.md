# arianaz/parking-vehicle-orientation

## Resumen

`arianaz/parking-vehicle-orientation` es un detector de objetos de dos clases basado en YOLO26 y entrenado con la librería Ultralytics, publicado por el usuario arianaz. Su tarea concreta es determinar, en imágenes de videovigilancia de aparcamientos, si cada vehículo muestra al objetivo su parte frontal (`front`) o trasera (`rear`), devolviendo el rectángulo delimitador del vehículo completo junto con la etiqueta de clase. No es un modelo de propósito general: está especializado en una tarea muy acotada dentro de un dominio concreto.

El repositorio ofrece dos variantes entrenadas con los mismos datos y la misma configuración: `yolo26n` (unos 5,4 MB de pesos, con exportación ONNX de 9,6 MB) y `yolo26s` (unos 20,3 MB). La variante n alcanza mAP50-95 de 0,890 y la s alcanza 0,895, con mAP50 prácticamente idéntico (0,958 y 0,957). El entrenamiento se hizo sobre un conjunto muy pequeño de 140 imágenes de 1920×1080 procedentes de 14 cámaras fijas de un único aparcamiento, con 898 cajas anotadas.

La relevancia de este modelo es acotada pero clara para proyectos de visión por computador en entornos de estacionamiento: permite clasificar la orientación de vehículos en tiempo real (unos 7 ms por imagen en una RTX 3090 a 960×960, aproximadamente 140 FPS) con un consumo de recursos muy bajo. Su licencia AGPL-3.0 y el reducido tamaño del conjunto de datos condicionan seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia YOLO de Ultralytics) |
| Parametros totales | No disponible (no se publica el recuento de parámetros; los pesos ocupan 5,4 MB en `yolo26n` y 20,3 MB en `yolo26s`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32/AMP; no se documentan cuantizaciones INT8 ni FP16 explícitas) |
| Idiomas soportados | zh, en (etiquetas y documentación del repositorio; el modelo no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`) y ONNX (`best.onnx`, solo para `yolo26n`, entrada 960×960) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26, arquitectura de una etapa con extracción de características tipo backbone y cabeza de detección, entrenado con Ultralytics 8.4.161. Se parte de los pesos preentrenados `yolo26n.pt` y `yolo26s.pt` y se hace fine-tuning sobre la tarea específica de dos clases (`front` y `rear`). No hay información sobre el número total de tokens ni sobre composición de datasets más allá de las imágenes de aparcamiento; se trata de un modelo de visión, no de lenguaje, por lo que no aplican conceptos como RLHF o DPO.

Los detalles de entrenamiento son idénticos en ambas variantes: 100 épocas, batch de 16, paciencia de 30, optimizador automático, tasa de aprendizaje inicial de 0,01, `close_mosaic` a 10, semilla 0, precisión mixta AMP y GPU NVIDIA RTX 3090. El conjunto de datos consta de 140 imágenes de 1920×1080 procedentes de 14 cámaras fijas de un mismo aparcamiento, con 898 cajas anotadas (558 `front` y 340 `rear`). La partición es temporal: las primeras 8 jornadas de cada cámara para entrenamiento (112 imágenes, 722 cajas) y las 2 últimas para validación (28 imágenes, 176 cajas), lo que evita la fuga de información entre fotogramas adyacentes. El tamaño de entrada recomendado es 960×960, sensiblemente superior al estándar de 640, porque los vehículos lejanos ocupan solo unas decenas de píxeles.

## Capacidades

- Detección de vehículos en imágenes de vigilancia con salida de caja delimitadora del vehículo completo.
- Clasificación binaria de orientación visible: `0 = front` (se ven parrilla, faros, parachoques delantero) y `1 = rear` (se ven pilotos traseros, luneta, marco de matrícula).
- Inferencia en tiempo real: aproximadamente 7 ms por imagen en RTX 3090 a 960×960 (2,5 ms de preprocesado, 3,5 ms de inferencia y 1,0 ms de postprocesado), lo que equivale a unos 140 FPS.
- Exportación ONNX disponible para la variante `yolo26n`, ejecutable con onnxruntime u otros runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No incorpora modo de pensamiento, visión generativa ni audio.

## Casos de uso

- Gestión de plazas de aparcamiento: el modelo permite determinar qué vehículos han entrado de frente o de espaldas a una plaza, lo que resulta útil para sistemas de control de ocupación y para detectar maniobras incorrectas o plazas ocupadas en sentido contrario.
- Control de accesos y flujos de tráfico en aparcamientos: combinando la detección de orientación con la posición de la caja se puede inferir la dirección de circulación de los vehículos en pasillos y validar el sentido correcto de entrada y salida.
- Seguridad y videovigilancia: en instalaciones con cámaras fijas, el modelo permite identificar vehículos que circulan en sentido contrario o que permanecen estacionados en orientación anómala, generando alertas de bajo coste computacional.
- Auditoría de ocupación en tiempo real: con 140 FPS en una RTX 3090, un único servidor puede procesar simultáneamente las 14 cámaras de un aparcamiento a 960×960 sin cuello de botella.
- Aplicaciones de análisis de aparcamiento en el borde (edge): la variante `yolo26n` en ONNX (9,6 MB) cabe en dispositivos con poca memoria y permite inferencia local en cámaras o mini-PC sin depender de la nube.
- Investigación en visión por computador aplicada a movilidad: el modelo sirve como punto de partida para experimentos de detección de orientación de vehículos, con métricas reproducibles y una configuración de entrenamiento documentada.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (validación de 28 imágenes, 176 cajas):

| Variante | Mejor época | Precision | Recall | mAP50 | mAP50-95 | Época 100 (mAP50 / mAP50-95) |
|---|---|---|---|---|---|---|
| `yolo26n` | 85 | 0,938 | 0,937 | 0,958 | 0,890 | 0,937 / 0,868 |
| `yolo26s` | 82 | 0,915 | 0,896 | 0,957 | 0,895 | 0,946 / 0,875 |

Métricas por clase de `yolo26n` tras revalidar los pesos subidos (RTX 3090, `imgsz=960`, Ultralytics 8.4.161):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 176 | 0,938 | 0,937 | 0,959 | 0,890 |
| front | 120 | 0,962 | 0,933 | 0,976 | 0,917 |
| rear | 56 | 0,913 | 0,940 | 0,941 | 0,863 |

No se han publicado comparaciones con otros modelos en la información disponible. Las métricas proceden de un único conjunto de validación de 28 imágenes, sin validación cruzada ni múltiples semillas, por lo que la diferencia de 0,005 en mAP50-95 entre n y s no debe considerarse significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra exacta; por el tamaño de los pesos (5,4 MB en `yolo26n` y 20,3 MB en `yolo26s`) y el tamaño de entrada de 960×960, el consumo es muy bajo y cabe con holgura en cualquier GPU con al menos 2-4 GB de VRAM.
- GPU recomendadas: el autor reporta entrenamiento y validación en NVIDIA RTX 3090. Cualquier GPU moderna (RTX 3060 en adelante, A10, L4, T4, A100, H100) puede ejecutar la inferencia sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con más de 2 GB de VRAM; también en CPU para cargas ligeras.
- Opciones de despliegue: Ultralytics (Python y CLI), ONNX Runtime para la exportación `best.onnx` de `yolo26n`, y en general cualquier runtime que soporte el formato ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de detección.
- Latencia y throughput: aproximadamente 7 ms por imagen (unos 140 FPS) en RTX 3090 a 960×960 para `yolo26n`. La velocidad de `yolo26s` no se midió por separado.
- Parámetros de inferencia recomendados: `imgsz=960` y `conf=0.25`. Reducir a 640 degrada apreciablemente el rendimiento porque los vehículos lejanos ocupan pocos píxeles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia cualitativa, este modelo se sitúa en la categoría de detectores YOLO especializados de dos clases, frente a alternativas genéricas como los modelos YOLOv8/YOLO11 preentrenados en COCO (que detectan vehículos pero no su orientación) o detectores de orientación de vehículos entrenados con datasets públicos como VeRi o BIT-Vehicle (no documentados en esta ficha). No hay datos objetivos para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Dominio muy restringido: los datos provienen de un único aparcamiento con 14 cámaras fijas; no se ha validado la generalización a otros emplazamientos, ángulos de cámara, condiciones de iluminación o tipos de vehículo.
- Conjunto de datos muy pequeño: 140 imágenes y 898 cajas, con una validación de solo 28 imágenes y 176 cajas. Las métricas tienen alta varianza y conviene reentrenar o afinar con datos del escenario objetivo antes de usar en producción.
- La comparación entre `yolo26n` y `yolo26s` procede de dos entrenamientos independientes sin validación cruzada ni múltiples semillas; la diferencia de rendimiento es pequeña y no concluyente.
- La etiqueta `front`/`rear` describe qué parte del vehículo es visible desde la cámara, no la orientación absoluta ni la dirección de la marcha.
- El modelo no incluye imágenes ni anotaciones en el repositorio por motivos de privacidad; no es posible reproducir el entrenamiento con los datos originales.
- Licencia AGPL-3.0: cualquier uso en productos comerciales cerrados obliga a cumplir las obligaciones de apertura de código o a adquirir una licencia empresarial de Ultralytics.
- Uso previsto únicamente para investigación y asistencia; no es apto para escenarios críticos de seguridad.
- Riesgo de falsos positivos y negativos en vehículos parcialmente ocluidos, muy lejanos o con ángulos poco habituales, dado el reducido conjunto de entrenamiento.
- No se documentan sesgos específicos más allá de los derivados de la escena única de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arianaz/parking-vehicle-orientation
- Modelo complementario de tipo de vehículo (car / truck / van): https://huggingface.co/arianaanna/parking-vehicle-type
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
