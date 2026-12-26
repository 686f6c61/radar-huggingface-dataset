# chieneg/vietnamese-cccd-4corner-detector

## Resumen

El modelo `chieneg/vietnamese-cccd-4corner-detector` es un detector de puntos clave (keypoint detection) desarrollado por el usuario chieneg, orientado específicamente a la localización de las cuatro esquinas y a la clasificación de anverso y reverso de las tarjetas de identidad ciudadana vietnamita (CCCD, Căn cước công dân). Su propósito es servir como paso previo a un pipeline de OCR: detecta las esquinas de la tarjeta deformada por la perspectiva y permite aplicar una transformación de perspectiva (`perspective transform`) para rectificar la imagen antes del reconocimiento de texto.

Se trata de un modelo compacto (en torno a 10,5 MB en formato ONNX) derivado de la arquitectura `YOLO11n-pose` de Ultralytics, exportado a ONNX `opset 17` con entrada fija de 640x640 píxeles. La salida combina caja delimitadora, dos puntuaciones de clase (`cccd_front` / `cccd_back`) y ocho coordenadas de los cuatro vértices en orden horario. Por su tamaño reducido y su nature de modelo específico de documento, está pensado para ejecutarse en CPU o en hardware modesto dentro de aplicaciones móviles, web o servicios de digitalización.

Es relevante ahora porque la digitalización automatizada de documentos de identidad en contextos de alta demanda (verificación KYC, banca, administración) necesita modelos ligeros, rápidos y especializados que funcionen en dispositivos con pocos recursos. El modelo se publica con licencia Apache 2.0, aunque la arquitectura subyacente de Ultralytics tiene restricciones propias (AGPL-3.0 o licencia Enterprise) que conviene verificar para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-pose (Ultralytics), exportado a ONNX opset 17, `dynamic=False` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX sin cuantizar; el tamaño es ~10,5 MB) |
| Idiomas soportados | no disponible (modelo de vision; el dominio es la tarjeta CCCD vietnamita) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 17), mas `config.json` e `inference.py` en el repositorio |

## Arquitectura y entrenamiento

El modelo es un detector de puntos clave basado en `YOLO11n-pose` de Ultralytics. La entrada se procesa en formato `(1, 3, 640, 640)` NCHW, RGB, con normalización `[0, 1]` y redimensionado `letterbox` con relleno de valor 114. La salida es un tensor `output0` de forma `(1, 18, 8400)` donde las posiciones `0..3` corresponden a la caja delimitadora (`cx, cy, w, h`), las posiciones `4..5` a las puntuaciones de las clases `cccd_front` y `cccd_back`, y las posiciones `6..17` a cuatro puntos clave (esquina superior izquierda, superior derecha, inferior derecha e inferior izquierda), cada uno con `(x, y, confianza)`.

No se documenta en la información disponible el número de parámetros, el volumen de datos de entrenamiento ni el uso de técnicas de alineación como RLHF o DPO (no aplicables a un modelo de visión). La model card indica que el entrenamiento se realizó con datos simulados y recopilados internamente, específicamente para la tarjeta CCCD vietnamita con proporción ID-1 (`85,60 x 53,98 mm`). No se publican detalles sobre composición del dataset, aumentos de datos ni esquema de pérdidas.

## Capacidades

- Detección de las cuatro esquinas de una tarjeta CCCD en imágenes con perspectiva y rotación moderada.
- Clasificación de cara del documento: anverso (`cccd_front`) y reverso (`cccd_back`).
- Estimación de confianza por esquina (`x, y, confianza`) y por clase, lo que permite filtrar detecciones débiles.
- Salida directamente compatible con `cv2.getPerspectiveTransform` y `cv2.warpPerspective` para rectificación a proporción ID-1.
- Preprocesado estandarizado (letterbox, normalización) documentado para inferencia con ONNX Runtime.
- Ejecución en CPU mediante `onnxruntime` con `CPUExecutionProvider`; no requiere GPU.
- No dispone de capacidades de generación de texto, razonamiento, código, visión generalista, tool calling ni agentes.

## Casos de uso

- Digitalización de tarjetas de identidad en aplicaciones KYC: el modelo detecta las esquinas de la tarjeta y la clasifica como anverso o reverso; a partir de los puntos se rectifica la imagen y se pasa al motor de OCR para extraer datos personales y del número de identidad.
- Escaneo desde móvil en aplicaciones de banca o administración pública: la imagen capturada por la cámara del usuario puede presentar inclinación y perspectiva; el modelo permite obtener una versión plana y normalizada antes de procesarla.
- Pipeline previo a OCR en producción: integrado como primer nodo de un servicio de extracción documental, la salida `corners` se usa para aplicar `warpPerspective` a `1280 x 807` (proporción ID-1), reduciendo los errores de reconocimiento que provocan imágenes deformadas.
- Automatización de archivos documentales en organismos con valija física: fotografiar lotes de tarjetas CCCD sobre una superficie y rectificar cada una para almacenarlas normalizadas.
- Verificación de calidad de imagen en formularios: el modelo puede rechazar imágenes en las que no se detectan las cuatro esquinas con confianza suficiente, evitando procesar capturas inválidas.
- Sistemas de escaneo embebidos en dispositivos de bajo consumo: al ser un modelo ONNX de ~10,5 MB y ejecutarse en CPU, puede desplegarse en Raspberry Pi o portátiles sin GPU como paso de un flujo de digitalización local.
- Clasificación anverso/reverso en procesos de doble cara: al devolver la clase `cccd_front` o `cccd_back`, un flujo puede pedir automáticamente la cara complementaria si el usuario solo ha subido una.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ONNX pesa aproximadamente 10,5 MB y funciona en CPU; en GPU el consumo de memoria es muy bajo (inferior a 1 GB en la mayoría de configuraciones), aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponibles en la documentación; por tamaño y naturaleza del modelo, puede ejecutarse en cualquier GPU con soporte CUDA mediante el proveedor `CUDAExecutionProvider` de ONNX Runtime, así como en GPUs integradas.
- ¿Cabe en GPU de consumo? Sí; el modelo está pensado para entornos CPU y puede ejecutarse en portátiles, móviles y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` o `CUDAExecutionProvider`), integración en servidores con Python y `onnxruntime`, uso dentro de aplicaciones con OpenCV; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector de visión).
- Latencia y throughput: no disponibles; la documentación no incluye mediciones. Dado el tamaño del modelo (~10,5 MB) y la entrada fija de 640x640, se espera baja latencia en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / parámetros | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| `chieneg/vietnamese-cccd-4corner-detector` | Detector de 4 esquinas + clasificación frontal/trasera para CCCD vietnamita | ~10,5 MB ONNX; parámetros no disponibles | 640x640 fija | apache-2.0 (con caveat Ultralytics) | Específico de tarjeta CCCD; no disponible información de alternativas equivalentes |
| Modelos YOLO-pose genéricos de Ultralytics | Detección de puntos clave general | Disponible en varias escalas (n, s, m, l, x) | Configurable | AGPL-3.0 / Enterprise | No están especializados en esquinas de tarjeta CCCD |
| Detectores de esquinas de documentos genéricos (p. ej. docTR, docTR-style) | Detección de bordes y esquinas documentales | No disponible en esta búsqueda | No disponible | Diversas | No disponibles en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con alternativas específicas en tareas de detección de esquinas de CCCD vietnamita.

## Limitaciones y advertencias

- Precisión reducida si alguna de las cuatro esquinas está total o parcialmente oculta (dedo, objeto) o si el fondo comparte color con el borde de la tarjeta.
- Entrenado exclusivamente para tarjetas CCCD vietnamitas con proporción ID-1 (`85,60 x 53,98 mm`) y sobre datos simulados e internos; no se garantiza su funcionamiento en otros documentos como facturas, CMND antiguo o páginas A4.
- La arquitectura base es `YOLO11n-pose` de Ultralytics; aunque el modelo se publica con Apache 2.0, deben revisarse las condiciones de Ultralytics (AGPL-3.0 o licencia Enterprise) antes de un despliegue comercial.
- No se dispone de métricas públicas de precisión, recall, latencia ni de rendimiento en benchmarks; cualquier uso en producción debe validarse con datos propios.
- Posible sesgo hacia las condiciones de captura del dataset de entrenamiento (ángulos, iluminación, resolución); no se documenta el rango de condiciones cubiertas.
- El modelo es un componente de visión; no genera texto ni interpreta el contenido del documento. La calidad del resultado final depende del OCR posterior.
- No hay información sobre idiomas soportados, aunque el dominio de aplicación está orientado a documentos en vietnamita.

## Enlaces

- Hugging Face: https://huggingface.co/chieneg/vietnamese-cccd-4corner-detector
- Repositorio referenciado en la model card para descarga de pesos: `chieneg/vietnamese-ocr-cccd` (tal como aparece en el fragmento de `hf_hub_download` de la model card)
- Script de inferencia incluido en el repositorio: `inference.py`
- Configuración del modelo incluida en el repositorio: `config.json`
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos en línea.
