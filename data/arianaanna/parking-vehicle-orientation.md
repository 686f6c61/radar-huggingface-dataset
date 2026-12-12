# arianaanna/parking-vehicle-orientation

## Resumen

El modelo `parking-vehicle-orientation` es un detector de objetos de dos clases basado en la arquitectura YOLO26 de Ultralytics, desarrollado por el usuario arianaanna. Su tarea concreta es determinar, en imágenes de vigilancia de aparcamientos, si cada vehículo presenta su parte delantera (clase `front`) o trasera (clase `rear`) a la cámara. Devuelve la caja delimitadora del vehículo completo junto con la etiqueta de orientación, no recortes parciales de la carrocería.

El modelo se distribuye en dos variantes entrenadas sobre los mismos datos: `yolo26n` (unos 5,4 MB en formato PyTorch, 9,6 MB en ONNX), designada como opción de producción por su bajo coste de despliegue, y `yolo26s` (unos 20,3 MB), que ofrece una mejora marginal de aproximadamente 0,5 puntos de mAP50-95. Ambas se entrenaron con entrada de 960 píxeles y 100 épocas sobre una NVIDIA RTX 3090.

La relevancia del modelo es acotada y muy específica: resuelve un subproblema de orientación vehicular útil para pipelines de análisis de aparcamientos (ocupación, control de accesos, auditoría de plazas) donde ya existe un detector de vehículos y se necesita saber hacia dónde mira cada coche. Su principal restricción es la escala de los datos: solo 140 imágenes de un único aparcamiento con 14 cámaras fijas, lo que limita seriamente su capacidad de generalización a otros entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 PyTorch y ONNX; no se documentan cuantizaciones INT8/FP16) |
| Idiomas soportados | zh, en (solo etiquetas de clase y documentación; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, entrada 960×960) |
| Tarea | Detección de objetos (2 clases: `front`, `rear`) |
| Resolución de entrada recomendada | 960×960 |
| Tamaño de pesos | yolo26n: 5,4 MB (ONNX 9,6 MB); yolo26s: 20,3 MB |
| Framework de entrenamiento | Ultralytics 8.4.161 |
| Hardware de entrenamiento | NVIDIA RTX 3090 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26, la generación más reciente de la familia YOLO de Ultralytics, que sigue el paradigma de detección en una sola etapa con extracción de características tipo backbone CNN y cabezas de predicción densas. No se dispone de detalles publicados sobre el número de parámetros, la composición exacta del backbone ni innovaciones internas de la arquitectura YOLO26 en la información proporcionada.

El entrenamiento se realizó con Ultralytics 8.4.161 sobre 140 imágenes de 1920×1080 procedentes de 14 cámaras fijas de un mismo aparcamiento, con 898 cajas anotadas en total (558 `front` y 340 `rear`). La partición es temporal: las primeras 8 jornadas de cada cámara para entrenamiento (112 imágenes, 722 cajas) y las 2 últimas para validación (28 imágenes, 176 cajas), evitando fugas entre fotogramas adyacentes. Se usaron 100 épocas, batch de 16, paciencia de 30, learning rate inicial de 0,01, `close_mosaic=10`, AMP y semilla 0. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un detector visual. La mejora de `yolo26s` sobre `yolo26n` es de solo 0,005 en mAP50-95, sin validación cruzada ni múltiples semillas, por lo que la diferencia no debe sobreinterpretarse.

## Capacidades

- Detección de vehículos en imágenes de vigilancia con caja delimitadora del vehículo completo.
- Clasificación binaria de orientación relativa a la cámara: `front` (se ven parrilla, faros, parachoques delantero) y `rear` (se ven pilotos traseros, luneta, marco de matrícula).
- Inferencia en tiempo casi real: aproximadamente 7 ms por imagen en RTX 3090 con `imgsz=960` (unos 140 FPS), desglosados en 2,5 ms de preprocesado, 3,5 ms de inferencia y 1,0 ms de postprocesado.
- Exportación a ONNX para despliegue con onnxruntime u otros runtimes compatibles.
- Integración con el ecosistema Ultralytics (API Python `YOLO`, CLI `yolo predict`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, modo thinking, visión general, audio ni generación de texto. Es exclusivamente un detector visual de dos clases.

## Casos de uso

- Gestión de ocupación en aparcamientos: combinado con un detector de vehículos, el modelo permite registrar qué plazas están ocupadas y en qué sentido está estacionado cada coche, útil para auditoría de normas de estacionamiento (por ejemplo, marcha atrás obligatoria).
- Control de accesos y sentido de circulación: en cámaras de entrada o salida, la orientación `front`/`rear` ayuda a inferir si un vehículo entra o sale, siempre que la geometría de la cámara sea fija y conocida.
- Emparejamiento con el modelo de tipo de vehículo del mismo autor (`parking-vehicle-type`): ejecutando ambos detectores y emparejando cajas por IoU ≥ 0,5 se obtiene una ficha combinada de tipo y orientación por vehículo.
- Análisis de flujos en aparcamientos: agregando las detecciones por cámara y franja horaria se pueden estimar patrones de entrada y salida y detectar anomalías (vehículos que circulan en sentido contrario).
- Sistemas de vigilancia con post-procesado ligero: al ser un modelo de 5,4 MB con inferencia de 7 ms en RTX 3090, encaja en despliegues de borde o en servidores modestos que procesan varias cámaras en paralelo.
- Prototipado e investigación en visión aplicada a aparcamientos: sirve como punto de partida para transfer learning sobre nuevas ubicaciones, dado que el propio autor advierte que la generalización no está validada.
- Verificación de estacionamiento en flotas o recintos privados: permite auditar si los vehículos están aparcados de morro o de culata según la política del recinto, con revisión humana de las detecciones de baja confianza.

## Benchmarks y rendimiento

Los datos proceden del `results.csv` de cada entrenamiento y de una revalidación del peso `yolo26n` subido al repositorio (RTX 3090, `imgsz=960`, Ultralytics 8.4.161). No se han publicado comparaciones con otros modelos en la información disponible.

| Version | Epoca | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| yolo26n (mejor, ep. 85) | 85 | 0,938 | 0,937 | 0,958 | 0,890 |
| yolo26n (ep. 100) | 100 | no disponible | no disponible | 0,937 | 0,868 |
| yolo26s (mejor, ep. 82) | 82 | 0,915 | 0,896 | 0,957 | 0,895 |
| yolo26s (ep. 100) | 100 | no disponible | no disponible | 0,946 | 0,875 |

Métricas por clase de `yolo26n` (revalidación del peso subido, 176 instancias):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 176 | 0,938 | 0,937 | 0,959 | 0,890 |
| front | 120 | 0,962 | 0,933 | 0,976 | 0,917 |
| rear | 56 | 0,913 | 0,940 | 0,941 | 0,863 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (5,4 MB en `yolo26n`, 20,3 MB en `yolo26s`) el modelo cabe holgadamente en cualquier GPU con 4 GB o más, incluso con resolución de entrada 960×960.
- GPU recomendadas: RTX 3090 es la referencia medida (7 ms por imagen, unos 140 FPS). Cualquier GPU consumer moderna (RTX 3060 en adelante) debería ejecutarlo sin problemas; no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño de los pesos.
- Opciones de despliegue: Ultralytics (Python y CLI), ONNX Runtime mediante el `best.onnx` exportado (entrada 960×960), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector visual.
- Latencia y throughput: aproximadamente 7 ms por imagen en RTX 3090 a `imgsz=960` (2,5 ms preprocesado, 3,5 ms inferencia, 1,0 ms postprocesado), equivalente a unos 140 FPS. No se midió la velocidad de `yolo26s`.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros detectores de orientación vehicular en la información proporcionada. Como referencia cualitativa dentro de la propia familia:

| Modelo | Parametros | Contexto | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parking-vehicle-orientation (yolo26n) | no disponible | no aplica | 0,890 | AGPL-3.0 | Hugging Face |
| parking-vehicle-orientation (yolo26s) | no disponible | no aplica | 0,895 | AGPL-3.0 | Hugging Face |
| parking-vehicle-type (mismo autor) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| YOLO26 base (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | Ultralytics |

La comparación con detectores genéricos de vehículos (YOLO26 preentrenado en COCO, por ejemplo) no es directa: este modelo resuelve una clasificación de orientación de dos clases, no la detección de la clase `car` de COCO.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento proviene de un único aparcamiento con 14 cámaras fijas; no se ha validado la generalización a otras ubicaciones, ángulos de cámara, iluminación o climatología.
- Riesgo de alucinación y falsos positivos: con solo 140 imágenes de entrenamiento y 28 de validación, las métricas presentan fluctuaciones entre épocas (por ejemplo, `yolo26n` baja de 0,890 a 0,868 en mAP50-95 entre la época 85 y la 100). Las detecciones en escenas distintas a la de entrenamiento deben tratarse con cautela.
- Limitaciones de contexto e idioma: el modelo no procesa texto; las etiquetas de idioma (`zh`, `en`) se refieren únicamente a la documentación. La orientación `front`/`rear` es relativa a la cámara, no una dirección absoluta ni una brújula.
- Restricciones de licencia: AGPL-3.0. El uso en productos de código cerrado o comerciales sin asumir las obligaciones de copyleft requiere una licencia Enterprise de Ultralytics.
- Caveat de producción: el autor lo declara apto solo para investigación y uso auxiliar, no para escenarios de seguridad crítica. La resolución de entrada debe mantenerse en 960; bajar a 640 degrada notablemente la detección de vehículos lejanos de pocos píxeles.
- Privacidad: el repositorio no incluye imágenes, vídeos ni anotaciones; solo curvas agregadas y matrices de confusión. Cualquier reentrenamiento con datos propios debe gestionar el tratamiento de matrículas y datos personales conforme al RGPD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-orientation
- Modelo complementario de tipo de vehículo: https://huggingface.co/arianaanna/parking-vehicle-type
- Ultralytics (framework y licencia Enterprise): https://www.ultralytics.com
- Documentación de Ultralytics: https://docs.ultralytics.com
- Repositorio de Ultralytics en GitHub: https://github.com/ultralytics/ultralytics
