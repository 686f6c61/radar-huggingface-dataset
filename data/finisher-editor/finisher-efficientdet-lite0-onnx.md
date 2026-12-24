# finisher-editor/finisher-efficientdet-lite0-onnx

## Resumen

`finisher-editor/finisher-efficientdet-lite0-onnx` es una conversión no oficial a ONNX (fp32, opset 17) del detector de objetos EfficientDet-Lite0 de Google publicado en el repositorio `litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0`. Lo mantiene el usuario `finisher-editor` para el plugin `@finisher/reframe`, que utiliza la clase `person` para mantener a las personas dentro del encuadre cuando un vídeo cambia de formato.

El modelo devuelve detecciones sobre 90 clases (las 80 de COCO más etiquetas auxiliares) a partir de una imagen RGB de 320x320 píxeles, mediante dos tensores de salida: `scores` con forma `[1, 19206, 90]` y `boxes` con forma `[1, 19206, 4]`. Los pesos no se han modificado respecto al `.tflite` original de 13.836.895 bytes; solo se ha cambiado el formato, se han renombrado las entradas y salidas y se ha explicitado el tamaño de cada etapa de upsampling.

Su relevancia es acotada pero práctica: oferece un detector ligerísimo (~13,4 MB en fp32) ejecutable con ONNX Runtime en CPU, útil en pipelines de vídeo donde se necesita un filtro de personas de baja latencia y no se quiere depender del runtime de TensorFlow Lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite0 (detector de una etapa con feature pyramid y anchors), exportado a ONNX |
| Parametros totales | no disponible (el fichero `model.onnx` ocupa 13.418.609 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija `[1, 320, 320, 3]`) |
| Tipos de cuantizacion | fp32 unicamente en este repositorio; el modelo base es la variante `quantized` de `litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0` |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 17); origen TensorFlow Lite fp32 |

## Arquitectura y entrenamiento

EfficientDet-Lite0 es un detector de objetos de una etapa con backbone ligero y red de pirámide de características (feature pyramid), diseñado por Google para ejecutarse en dispositivos móviles dentro de MediaPipe. La entrada es una imagen RGB normalizada con `(v - 127.5) / 127.5`, manteniendo la relación de aspecto original y rellenando con la media hasta 320x320. La salida se organiza sobre 19.206 anchors generados en rejillas de 40, 20, 10, 5 y 3 celdas por lado, con tres escalas por celda (2^0, 2^(1/3), 2^(2/3)) y tres relaciones de aspecto (1:1, 2:1, 1:2). Los `scores` ya incluyen la sigmoide y la clase 0 corresponde a `person`; las `boxes` se expresan como centro (y, x) y tamaño (alto, ancho) en escala logarítmica respecto al tamaño del anchor.

El entrenamiento original proviene de COCO, según indica la model card del repositorio upstream. No hay datos de número de tokens, composición exacta del dataset ni detalles de RLHF/DPO, que no aplican a un detector. La conversión se realizó con `tf2onnx` 1.17.0 sobre el fichero `efficientdet_lite0_float32.tflite` (SHA-256 `40338edf5ec70d43e318b0a716a84d4564cd1802759a7a07170c7e43796dbf58`), verificado por tamaño y hash, con reproducibilidad comprobada: dos ejecuciones en procesos separados produjeron los mismos bytes. La model card documenta diferencias máximas absolutas frente al original en TFLite: en `boxes` (en píxeles de una imagen de 480 de ancho) el máximo observado es 0,0179 frente a un límite de 2; en `scores` el máximo es 2,18e-05 frente a un límite de 0,001.

## Capacidades

- Detección de objetos en imágenes RGB con 90 clases de salida (las 80 de COCO, incluida `person` como clase 0, más etiquetas auxiliares).
- Localización mediante cajas delimitadoras expresadas como centro y tamaño en espacio logarítmico.
- Inferencia sobre CPU con ONNX Runtime, sin dependencia de TensorFlow Lite.
- Entrada de tamaño fijo 320x320 con relleno por la media, pensada para mantener la relación de aspecto.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües.
- No incluye en el grafo la decodificación de anchors ni la supresión de no máximos (NMS): deben implementarse en el código del consumidor.

## Casos de uso

- Reencuadre automático de vídeo vertical/horizontal: el plugin `@finisher/reframe` filtra las detecciones de la clase `person` y ajusta el recorte para mantener a las personas dentro del encuadre cuando cambia la relación de aspecto.
- Detección de personas en tiempo real en aplicaciones de escritorio: al ejecutarse con ONNX Runtime en CPU y con un fichero de ~13,4 MB, es viable procesar fotogramas a baja frecuencia (por ejemplo, cada 200-500 ms) sin GPU dedicada.
- Moderación básica de contenido visual: permite comprobar la presencia de personas u objetos de COCO en imágenes subidas antes de aplicar reglas adicionales, aunque no sustituye a un clasificador específico de contenido sensible.
- Etiquetado asistido de conjuntos de datos: generar cajas preliminares para revisión humana en imágenes con objetos grandes y despejados, acelerando la anotación posterior.
- Automatización de galerías de imágenes: ordenar o agrupar imágenes según la presencia de personas u objetos de COCO para construir vistas previas o filtros de búsqueda.
- Pipelines de visión en el borde (edge): desplegar en dispositivos con recursos limitados usando ONNX Runtime o conversiones derivadas, ya que el modelo no requiere las bibliotecas de TensorFlow.
- Análisis de aforo aproximado en escenas controladas: contar detecciones de `person` por fotograma cuando las personas son grandes, visibles y sin oclusiones, siempre fuera de contextos de vigilancia crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos números publicados en la model card son las diferencias de conversión frente al modelo original en TensorFlow Lite (`maxAbsDiff` por imagen de prueba, ver sección de arquitectura); no son métricas de precisión (mAP) sino de equivalencia numérica de la conversión.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo fp32 (~13,4 MB de pesos) y las activaciones de 320x320 caben sobradamente en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna; no se requiere A100, H100 ni RTX 4090. Incluso GPUs de gama baja como GTX 1650 o integradas pueden ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y en muchas integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript), así como cualquier runtime compatible con ONNX (por ejemplo, conversión posterior a TensorRT o a OpenVINO).
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño de ~13,4 MB y la entrada de 320x320 apuntan a decenas de milisegundos por imagen en CPU, pero no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `finisher-editor/finisher-efficientdet-lite0-onnx` | 13,4 MB en fp32 (ONNX) | Imagen 320x320, 90 clases | Apache-2.0 | ONNX, repo propio |
| `litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0` (modelo base) | 13,8 MB en fp32 (TFLite) | Imagen 320x320, 90 clases | Apache-2.0 | TFLite, MediaPipe |
| EfficientDet-Lite1 / Lite2 (familia MediaPipe) | Mayores que Lite0 (no disponible en detalle) | Imagen 320x320 / 448x448 según variante | Apache-2.0 | TFLite, MediaPipe |
| YOLOv5n / YOLOv8n (Ultralytics) | ~4-6 MB cuantizados (no confirmado en esta ficha) | Entrada configurable, 80 clases COCO | GPL-3.0 (AGPL) | PyTorch, ONNX, TFLite |

La comparación con YOLOv5n/YOLOv8n se incluye como referencia de categoría (detectores ligeros de COCO), pero los datos exactos de esos modelos no están en la información proporcionada y deben verificarse antes de usarse en producción.

## Limitaciones y advertencias

- Personas pequeñas, ocultas o borrosas, así como ángulos de cámara poco habituales, se detectan con menor frecuencia, según la propia model card.
- No está diseñado para usos críticos de seguridad ni para vigilancia; Google no publica evaluación de sesgos ni de equidad del modelo.
- La decodificación de anchors y la unión de cajas solapadas (NMS) no están en el grafo ONNX; el consumidor debe implementarlas y su resultado puede diferir del de MediaPipe.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de atribución y cambios; el repositorio incluye un `LICENSE` con la licencia, aunque el repositorio upstream no tenía ficheros `LICENSE` ni `NOTICE` propios.
- Es una conversión no oficial: Google no la ha revisado ni la respalda.
- Las imágenes de COCO proceden de Flickr bajo licencias diversas, incluidas no comerciales; ninguna está incluida en el repositorio, pero conviene revisar los términos si se redistribuye el modelo junto con material derivado.
- La entrada es fija a 320x320 con relleno por la media; imágenes con relaciones de aspecto extremas pueden degradar la detección.
- Riesgo de alucinación de objetos y falsos positivos en escenas con ruido o texturas complejas (la model card reporta diferencias de `scores` en imágenes de ruido, pero no métricas de precisión).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finisher-editor/finisher-efficientdet-lite0-onnx
- Modelo base: https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0
- Commit de referencia del modelo base: `2c3b3e2fc45b9fddf8ef8ad03a63ca874458add6`
- Documentación de MediaPipe Object Detector: no disponible en la información proporcionada
- Artículo original de EfficientDet: no disponible en la información proporcionada
