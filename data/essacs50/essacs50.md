# Essacs50/Essacs50

## Resumen

Essacs50/Essacs50 es un detector de objetos YOLO11s especializado en identificar daños en carrocerías de automóviles. Lo desarrolla el usuario Essacs50 (equipo de cuatro personas) como proyecto de fin de grado (DEPI Round 5) y se distribuye como un único archivo ONNX de unos 19 MB pensado para inferencia en navegador con ONNX Runtime Web. El modelo detecta siete clases de daño: `broken_lamp`, `missing_part`, `dent`, `torn`, `puncture`, `scratch` y `broken_glass`.

El modelo parte del checkpoint `yolo11s` de Ultralytics, reentrenado sobre un conjunto de aproximadamente 13.680 imágenes con 35.410 cajas anotadas, procedentes de un dataset público con nombres de clase en vietnamita traducidos al inglés. Se entrenó durante 50 épocas a resolución 640x640 en una única GPU T4 de Colab, y se exportó a ONNX para permitir inferencia en el cliente sin backend.

Es relevante como ejemplo práctico de despliegue de un detector YOLO en el navegador mediante ONNX Runtime Web, y como referencia de un caso de uso vertical (peritaje visual de daños) con métricas publicadas de validación y test. No es un modelo de propósito general ni un modelo de lenguaje: es un detector de objetos de una sola etapa, con licencia no especificada y sin soporte multilingüe declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (las etiquetas de clase están en inglés) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`, ~19 MB) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s, un detector de objetos de una etapa basado en CNN con cabeza de detección densa. La entrada es una imagen RGB redimensionada con letterbox a 640x640, con relleno gris (114, 114, 114), normalizada a rango 0-1 y dispuesta en formato NCHW float32. La salida es el tensor crudo de YOLO con forma `[1, 4 + 7, N]`: las cuatro primeras canales codifican centro x, centro y, ancho y alto en píxeles de la entrada 640x640, y las siete restantes son las puntuaciones por clase. El postprocesado requiere umbral de confianza y NMS consciente de clase.

El entrenamiento se realizó sobre aproximadamente 13.9k imágenes de origen con unas 36k regiones poligonales, con nombres de clase en vietnamita mapeados al inglés. Los polígonos se convirtieron a cajas y se eliminaron duplicados, quedando 13.680 imágenes y 35.410 cajas. El split fue estratificado y consciente de duplicados en proporción 70/15/15: 9.576 imágenes de entrenamiento, 2.050 de validación y 2.054 de test. La distribución de clases presenta un desbalanceo de 6,8x, con `scratch` representando el 40,6% de las cajas y `broken_glass` el 6,0%. Se entrenó con tamaño de imagen 640, batch 16 y 50 épocas en una sola GPU T4 de Colab durante unas 3 horas. El mejor checkpoint se seleccionó únicamente por mAP@50-95 en validación, y el test se evaluó una sola vez. No se documenta RLHF, DPO ni técnicas de aumentación específicas más allá del pipeline estándar de Ultralytics.

## Capacidades

- Detección de daños en carrocerías de automóvil en siete clases: `broken_lamp`, `missing_part`, `dent`, `torn`, `puncture`, `scratch` y `broken_glass`.
- Salida de cajas delimitadoras con puntuación de confianza por clase, apta para postprocesado con NMS.
- Inferencia en navegador mediante ONNX Runtime Web, sin necesidad de backend.
- Inferencia en CPU y GPU a través de ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, etc.).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la detección de objetos sobre imagen RGB.

## Casos de uso

- Peritaje preliminar de daños en taller: el modelo detecta y localiza abolladuras, arañazos, cristales rotos y piezas faltantes en una foto del vehículo, lo que permite al taller clasificar la gravedad aparente antes de la inspección manual. Es adecuado por su bajo coste computacional (unos 6,5 ms por imagen en T4) y su salida estructurada por clase.
- Demo web de análisis de siniestros: al ejecutarse en el navegador con ONNX Runtime Web, permite subir una foto y obtener las detecciones sin enviar la imagen a un servidor, lo que reduce latencia y mejora la privacidad del usuario.
- Triaje en aplicaciones de seguros: integrado en un formulario móvil, el modelo puede preclasificar el tipo de daño declarado y priorizar los casos que requieren perito humano, usando las puntuaciones de confianza por clase.
- Preprocesado para pipelines de visión: las cajas detectadas pueden alimentar un segundo modelo (por ejemplo, un clasificador de severidad o un estimador de coste) que reciba los recortes de las regiones dañadas.
- Control de calidad en flotas de alquiler o leasing: análisis automático de fotos de devolución para detectar daños nuevos respecto a un estado previo, con revisión humana de las detecciones de baja confianza.
- Investigación y docencia en visión por computador: sirve como ejemplo reproducible de entrenamiento YOLO11s, exportación ONNX y despliegue en navegador, con métricas de validación y test publicadas y un repositorio de código asociado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Conjunto | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| Validación (2.050 imágenes) | 0,489 | 0,306 | 0,575 | 0,483 |
| Test (2.054 imágenes) | 0,478 | 0,291 | 0,577 | 0,463 |

Resultados por clase en validación:

| Clase | mAP@50 | mAP@50-95 | Recall |
|---|---|---|---|
| broken_glass | 0,832 | 0,634 | 0,812 |
| missing_part | 0,668 | 0,466 | 0,639 |
| puncture | 0,543 | 0,312 | 0,567 |
| broken_lamp | 0,501 | 0,279 | 0,511 |
| torn | 0,308 | 0,171 | 0,315 |
| dent | 0,287 | 0,132 | 0,258 |
| scratch | 0,284 | 0,150 | 0,276 |

Velocidad declarada: aproximadamente 6,5 ms por imagen en GPU T4 y aproximadamente 293 ms en 2 núcleos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX pesa unos 19 MB, por lo que la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta 6,5 ms por imagen en una T4; cualquier GPU con soporte CUDA y ONNX Runtime (T4, A100, H100, RTX 4090, RTX 3060, etc.) es suficiente. En CPU funciona con 2 núcleos a unos 293 ms por imagen.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo (~19 MB en ONNX).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider), ONNX Runtime Web para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: ~6,5 ms/imagen en T4 (~154 imágenes/s teóricas en cómputo puro, sin contar pre/postprocesado); ~293 ms/imagen en 2 núcleos de CPU (~3,4 imágenes/s).

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | mAP@50-95 (test) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Essacs50/Essacs50 | YOLO11s | 640x640 | 7 (daños) | 0,291 | no disponible | ONNX |
| YOLO11s (Ultralytics, COCO) | YOLO11s | 640x640 | 80 (COCO) | no disponible en la información | AGPL-3.0 / comercial | PyTorch, ONNX, etc. |
| YOLOv8s (Ultralytics, COCO) | YOLOv8s | 640x640 | 80 (COCO) | no disponible en la información | AGPL-3.0 / comercial | PyTorch, ONNX, etc. |

La comparación directa con los checkpoints originales de Ultralytics no es posible con los datos disponibles: este modelo está reentrenado sobre un dataset vertical de daños y las métricas publicadas corresponden a ese dominio, no a COCO. No se dispone de otros detectores de daños comparables en la información proporcionada.

## Limitaciones y advertencias

- `scratch` y `dent` son las clases más débiles (mAP@50-95 de 0,150 y 0,132 en validación), precisamente las más frecuentes en daños reales.
- El conjunto de entrenamiento está desbalanceado hacia `scratch` (40,6% de las cajas) y `broken_glass` solo representa el 6,0%, lo que puede sesgar el comportamiento entre clases.
- El entrenamiento usó un único dataset público; fotos fuera de esa distribución (noche, lluvia intensa, primeros planos) serán menos fiables.
- El modelo es un detector de daños, no una estimación de coste de reparación ni de severidad; no debe usarse para valoraciones económicas sin revisión humana.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos demográficos ni geográficos más allá de la procedencia del dataset; la clasificación de daños puede variar según el tipo de vehículo y las condiciones de captura.
- Riesgo de falsos positivos y negativos en clases con recall bajo (`dent` 0,258, `scratch` 0,276 en validación), por lo que en producción conviene un umbral de confianza conservador y revisión humana.
- El modelo no procesa texto ni mantiene contexto conversacional; cualquier uso en un pipeline debe gestionar el preprocesado (letterbox, normalización) y el postprocesado (NMS) de forma explícita.

## Enlaces

- Hugging Face: https://huggingface.co/Essacs50/Essacs50
- Demo en vivo: https://huggingface.co/spaces/Essacs50/car-crash-analyst
- Código fuente: https://github.com/Essacs50/car-crash-analyst
