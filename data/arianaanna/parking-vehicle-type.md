# arianaanna/parking-vehicle-type

## Resumen

El modelo `arianaanna/parking-vehicle-type` es un detector de objetos YOLO26 de tres clases (`car`, `truck`, `van`) entrenado específicamente para clasificar tipos de vehículo en imágenes de vigilancia de aparcamientos. Lo desarrolla la usuaria de Hugging Face arianaanna y se distribuye bajo licencia AGPL-3.0 a través de la librería Ultralytics. Resuelve un problema acotado pero recurrente en sistemas de gestión de estacionamientos: distinguir turismos, furgonetas y camiones en capturas de cámaras fijas de 1920×1080.

El modelo parte del checkpoint `yolo26n` (la variante nano de la familia YOLO26 de Ultralytics) y se ha afinado sobre un conjunto de datos muy reducido: 140 imágenes procedentes de 14 cámaras de un único aparcamiento, con 825 cajas anotadas en total. El resultado es un peso de apenas 5 MB que prioriza velocidad (unos 6,9 ms por imagen en una RTX 3090, equivalente a 145 FPS) y que funciona mejor con un tamaño de entrada de 960 píxeles, ya que a 640 pierde precisión en vehículos lejanos.

Es relevante ahora por su valor como ejemplo de destilación de un modelo fundacional de detección a un dominio vertical muy concreto, y por la transparencia con la que el autor documenta sus limitaciones: el conjunto de datos es minúsculo, la clase `truck` está infrarrepresentada (27 cajas en total, 19 en entrenamiento) y el modelo no está validado fuera del aparcamiento de origen. No es un modelo listo para producción, sino una base para experimentación o para reentrenar con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa; variante nano (`yolo26n`) |
| Parametros totales | no disponible (el autor no publica el recuento; el peso `best.pt` ocupa 5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint `best.pt`; no se publican versiones ONNX, TensorRT ni GGUF) |
| Idiomas soportados | zh, en (solo para la documentación; el modelo no procesa texto) |
| Licencia | AGPL-3.0 (con opción de licencia comercial de Ultralytics) |
| Formato de pesos | `.pt` (checkpoint nativo de Ultralytics/PyTorch) |
| Tarea | Detección de objetos (pipeline `object-detection`) |
| Clases | 0 = `car`, 1 = `truck`, 2 = `van` |
| Tamaño de entrada recomendado | 960×960 (`imgsz=960`) |
| Framework | Ultralytics 8.4.161 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en su variante nano, es decir, una red convolucional de una sola etapa que predice cajas delimitadoras y clases directamente sobre la imagen de entrada, sin etapa de propuesta de regiones. La arquitectura concreta de YOLO26 (backbone, cuello y cabeza) no se detalla en la información proporcionada más allá de la referencia al checkpoint base `yolo26n.pt` de Ultralytics. La salida es una caja de vehículo completo más una etiqueta de clase entre las tres definidas.

El entrenamiento se realizó con Ultralytics 8.4.161 sobre una NVIDIA RTX 3090, con 100 épocas, batch de 16, tamaño de entrada 960, optimizador automático, learning rate inicial 0,01, `close_mosaic=10`, precisión mixta (AMP) y semilla 0. El conjunto de datos consta de 140 imágenes de 1920×1080 capturadas por 14 cámaras fijas de un mismo aparcamiento, con 825 cajas anotadas (727 `car`, 27 `truck`, 71 `van`). La partición es estrictamente temporal: las primeras 8 días de cada cámara para entrenamiento (112 imágenes, 678 cajas) y los últimos 2 días para validación (28 imágenes, 147 cajas). El checkpoint publicado (`best.pt`) corresponde a la época 82, la de mayor fitness (mAP50-95) del registro de entrenamiento.

No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de aumento de datos más allá del `mosaic` implícito en el pipeline de Ultralytics. Tampoco se documenta destilación desde un modelo mayor.

## Capacidades

- Detección de vehículos en imágenes de vigilancia con caja delimitadora de vehículo completo y clasificación en tres categorías (`car`, `truck`, `van`).
- Funcionamiento sobre imágenes estáticas de 1920×1080 con vehículos de pocos píxeles en la distancia, siempre que se use `imgsz=960`.
- Inferencia en tiempo real: aproximadamente 6,9 ms por imagen en RTX 3090 (2,3 ms preprocesado, 3,7 ms inferencia, 0,9 ms postprocesado), unos 145 FPS.
- Integración directa con la API de Ultralytics (`YOLO(...).predict(...)`) y con la CLI `yolo predict`.
- Compatibilidad con el ecosistema de exportación de Ultralytics (aunque el autor no publica artefactos exportados).
- No soporta tool calling, agentes, razonamiento multi-paso, visión-lenguaje ni audio: es exclusivamente un detector de objetos.
- Capacidades multilingües: no aplica; el modelo no procesa texto. La model card está en chino y en inglés.

## Casos de uso

- Conteo y clasificación de ocupación en aparcamientos: el modelo detecta cada vehículo y lo etiqueta como turismo, furgoneta o camión, lo que permite calcular ocupación por tipo de plaza. Es adecuado porque trabaja a 145 FPS en una GPU de gama alta y procesa cámaras fijas de 1920×1080 con `imgsz=960`.
- Auditoría de accesos restringidos: en aparcamientos con plazas reservadas a turismos, el detector puede marcar la entrada de camiones o furgonetas para revisión manual. Requiere reentrenamiento previo, dado que la clase `truck` no es fiable en el checkpoint actual.
- Generación de estadísticas de flota por franja horaria: combinando las detecciones con marcas de tiempo de las cámaras se obtienen series temporales de presencia por tipo de vehículo, útiles para dimensionar plazas.
- Prototipo de sistema de tarificación por categoría: la clasificación `car`/`van`/`truck` puede alimentar una tarifa diferenciada, siempre que se valide con datos del aparcamiento objetivo y se revise la clase `truck`.
- Base para reentrenamiento con datos propios: al ser un YOLO26 nano de 5 MB y licencia AGPL-3.0, sirve como punto de partida para afinar con un conjunto de datos mayor y corregir el desequilibrio de clases.
- Investigación sobre detección en dominios de vigilancia: el modelo y sus métricas documentadas (incluidas las curvas y matrices de confusión agregadas) permiten reproducir experimentos de ajuste fino con pocos datos y evaluar el impacto del desequilibrio de clases.
- Emparejamiento con el modelo de orientación del mismo autor (`parking-vehicle-orientation`): ejecutando ambos detectores y asociando cajas por IoU ≥ 0,5 se obtiene tipo de vehículo y orientación (frontal/trasera) en una misma pasada.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor (RTX 3090, `imgsz=960`, Ultralytics 8.4.161, 28 imágenes y 147 instancias):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 147 | 0,797 | 0,852 | 0,865 | 0,799 |
| car | 128 | 0,821 | 0,961 | 0,920 | 0,873 |
| truck | 8 | 0,814 | 0,750 | 0,764 | 0,638 |
| van | 11 | 0,755 | 0,844 | 0,911 | 0,887 |

Rendimiento de inferencia (RTX 3090, `imgsz=960`, por imagen): 2,3 ms preprocesado, 3,7 ms inferencia, 0,9 ms postprocesado, 6,9 ms total (aproximadamente 145 FPS).

No se han publicado comparaciones con otros modelos en la información disponible. Las métricas de `truck` se basan en solo 8 instancias de validación y el autor advierte explícitamente de que son ruidosas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del peso (5 MB) y la variante nano, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso en CPU para lotes pequeños.
- GPU recomendadas: RTX 3090 (la usada por el autor, 145 FPS), RTX 4090, A100 o H100 para despliegues de alta concurrencia; cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente para un flujo de vídeo.
- Cabe en GPU consumer: sí, sin problema, al tratarse de un modelo nano de 5 MB.
- Opciones de despliegue: Ultralytics (Python o CLI), exportación a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics (el autor no publica artefactos exportados). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 6,9 ms por imagen en RTX 3090 a `imgsz=960`, aproximadamente 145 FPS. No se publican cifras para otras GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de detectores YOLO nano de una etapa, comparable en tamaño y latencia a otras variantes nano de la familia YOLO de Ultralytics, pero no se han publicado métricas cruzadas que permitan una comparación numérica fiable. Los datos de la tabla siguiente reflejan solo lo documentado para este modelo.

| Modelo | Parametros | Contexto | mAP50-95 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parking-vehicle-type (este) | no disponible (peso de 5 MB) | no aplica | 0,799 | AGPL-3.0 | Hugging Face |
| Alternativas YOLO nano de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | Repositorio Ultralytics |
| Otros detectores de vehículos | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- La clase `truck` está gravemente infrarrepresentada: 27 cajas en total, 19 en entrenamiento y 8 en validación. El autor advierte de que la detección de camiones no es fiable y no debe usarse en producción. Recomienda al menos 150-300 cajas para corregirlo.
- El conjunto de datos es minúsculo (140 imágenes) y procede de un único aparcamiento con 14 cámaras fijas. No hay validación de la generalización a otras ubicaciones, ángulos de cámara o condiciones de iluminación.
- Las métricas de validación presentan fluctuación entre épocas: la época 100 registra mAP50 0,777 y mAP50-95 0,712, frente a 0,865 y 0,799 del checkpoint publicado (época 82).
- Existe confusión entre clases en la frontera `van`/`car`/`truck`, que el propio autor reconoce como subjetiva y que se refleja en la matriz de confusión.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí de falsos positivos y clasificaciones erróneas en escenas distintas a las de entrenamiento.
- Licencia AGPL-3.0: el uso en productos de código cerrado o comerciales exige cumplir las obligaciones de copyleft o adquirir una licencia Enterprise de Ultralytics. Es un caveat relevante para integraciones en producción.
- El modelo está declarado solo para investigación y uso auxiliar; no es apto para escenarios de seguridad crítica.
- No se publican imágenes, vídeos ni anotaciones por privacidad; solo curvas y matrices agregadas, lo que limita la reproducibilidad exacta del conjunto de datos.
- El orden de los identificadores de clase debe respetarse tal cual (`0 = car`, `1 = truck`, `2 = van`); reordenarlos rompe la correspondencia con las anotaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-type
- Modelo de orientación de vehículo del mismo autor: https://huggingface.co/arianaanna/parking-vehicle-orientation
- Ultralytics (framework y licencia Enterprise): https://www.ultralytics.com
- Repositorio de Ultralytics en GitHub: https://github.com/ultralytics/ultralytics
