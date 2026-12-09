# aloudreader/PP-DocLayoutV4-int8

## Resumen

PP-DocLayoutV4-int8 es una conversión no oficial a ONNX del modelo PaddlePaddle/PP-DocLayoutV4, un detector de layout documental con capacidad de ordenación de lectura. Lo publica el usuario aloudreader y su aportación principal es puramente de empaquetado: reduce el peso de los pesos de 133-137 MB en fp32 a 37,4 MB almacenando como int8 todos los pesos de convolución y matmul con al menos 4096 elementos, con una escala fp16 por cada 32 pesos. No hay reentrenamiento ni cambio de arquitectura; solo cambia el formato de almacenamiento.

El modelo resuelve dos tareas sobre imágenes de página: detección de regiones de layout en 25 clases (títulos, párrafos, tablas, figuras, notas, etc.) y asignación de orden de lectura a esas regiones. Es relevante para pipelines de OCR y document AI porque un único fichero ONNX de 37,4 MB puede ejecutarse en CPU con onnxruntime, sin depender del stack de Paddle, y con una calidad prácticamente idéntica al original según la evaluación del autor.

La conversión se hizo con paddle2onnx 2.1.0 (opset 17), seguida de plegado de constantes y BatchNorm con la optimización básica de ONNX Runtime. El autor reporta que el tiempo de ejecución no mejora (el cómputo sigue en fp32), pero el tamaño de descarga y almacenamiento se reduce aproximadamente a una cuarta parte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de layout documental (object detection) exportado a ONNX; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 800×800) |
| Tipos de cuantizacion | int8 para pesos Conv/MatMul de al menos 4096 elementos, con escala fp16 por cada 32 pesos; resto de pesos en fp32 |
| Idiomas soportados | en, zh, multilingual (segun tags del autor; el modelo opera sobre imagenes, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico PP-DocLayoutV4-int8.onnx, 37,4 MB) |

## Arquitectura y entrenamiento

El modelo es una conversión del PaddlePaddle/PP-DocLayoutV4 original, que detecta regiones de layout en 25 clases y produce su orden de lectura. La model card de esta conversión no describe la arquitectura interna del detector (backbone, cabeza de detección, mecanismo de ordenación); esa información corresponde al modelo base y no está incluida en la información proporcionada. La entrada es una imagen RGB redimensionada cúbicamente a 800×800 sin preservar relación de aspecto, normalizada dividiendo por 255, junto con tensores `im_shape` y `scale_factor`.

No hubo entrenamiento ni ajuste fino en esta conversión: solo se transformó el formato de los pesos. El proceso fue (1) exportación del modelo de inferencia Paddle a ONNX con paddle2onnx 2.1.0 en opset 17, (2) plegado de constantes y BatchNorm con la optimización básica de ONNX Runtime usando solo operadores ONNX estándar, y (3) cuantización de almacenamiento de pesos Conv y MatMul grandes a int8 con escalas fp16, que el grafo des-cuantiza mediante `Cast`/`Mul`/`Reshape` y ONNX Runtime pliega en tiempo de carga. El autor verifica que en las 200 páginas de evaluación la conversión ONNX reproduce las mismas detecciones, clases y orden de lectura que Paddle Inference.

## Capacidades

- Detección de regiones de layout documental en 25 clases sobre imágenes de página.
- Asignación de orden de lectura a las regiones detectadas, con decodificación incluida en el post-procesado.
- Salida estructurada por página: clase, score, caja delimitadora y quad de cuatro puntos por región.
- Procesamiento por lotes (`batch` en la dimensión de entrada) y de ficheros PDF mediante el script incluido (con pymupdf).
- Ejecución en CPU por defecto, con soporte opcional de openvino, cuda, dml, migraphx y rocm mediante `--device`.
- Capacidades multilingües en el sentido de que el detector no depende del idioma del texto de la página (tags en, zh, multilingual).
- No es un modelo generativo: no hace OCR, no transcribe texto, no razona ni soporta tool calling ni agentes.

## Casos de uso

- Digitalización de archivos PDF escaneados: ejecutar el modelo sobre cada página renderizada para obtener la estructura (bloques de texto, tablas, figuras) antes de pasar cada región a un motor de OCR; el orden de lectura permite reconstruir el flujo textual correcto.
- Preprocesado de pipelines RAG sobre documentos: segmentar informes, papers o manuales en regiones con orden de lectura para trocear el texto de forma coherente antes de indexarlo.
- Extracción de tablas y figuras de documentación técnica: identificar y recortar regiones de clase tabla o figura para enviarlas a módulos especializados de reconocimiento de tablas o de captioning.
- Procesamiento de periódicos y revistas: el modelo fue evaluado sobre páginas de OmniDocBench que incluyen periódicos, revistas y libros, por lo que es adecuado para layouts multicolumna donde el orden de lectura no es trivial.
- Despliegue en entornos sin GPU y con recursos limitados: al ser un ONNX de 37,4 MB que corre en CPU (aproximadamente 0,17-0,19 s por página con 12 hilos), encaja en servidores modestos, contenedores ligeros o dispositivos edge donde no se quiere instalar Paddle.
- Integración en aplicaciones de escritorio o servicios serverless: el fichero único y la dependencia mínima (onnxruntime, numpy, opencv-python-headless) simplifican el empaquetado y reducen el tamaño de la imagen de despliegue frente al modelo fp32.
- Evaluación y prototipado de sistemas de document AI: servir como componente de layout en un pipeline propio junto a un OCR externo, con la ventaja de que el formato ONNX facilita cambiar de backend de ejecución (CPU, OpenVINO, CUDA).

## Benchmarks y rendimiento

Evaluación del autor sobre 200 páginas de OmniDocBench muestreadas con semilla fija, contra las anotaciones humanas (3.745 regiones):

| Modelo | Tamano | F1 por grupo de clase @IoU 0.5 | F1 ignorando clase @0.5 | Orden de lectura (Kendall tau) |
|---|---|---|---|---|
| fp32 (oficial) | 133-137 MB | 0.7654 | 0.8306 | 0.9870 |
| PP-DocLayoutV4-int8 | 37,4 MB | 0.7651 | 0.8306 | 0.9867 |

Comparación contra el fp32 como referencia (5.538 regiones del fp32):

| Metrica | Valor |
|---|---|
| F1 @IoU 0.5 frente a fp32 | 0.9955 |
| F1 @IoU 0.75 frente a fp32 | 0.9951 |
| Regiones que cambian de clase | 5 |
| Páginas con orden de lectura idéntico | 195 de 200 |
| Páginas totalmente idénticas | 162 de 200 |
| Regiones discrepantes con score inferior a 0.55 | 41 de 50 |

El autor advierte que los valores absolutos de F1 dependen de un mapeo grueso de las 25 clases del modelo a las categorías de OmniDocBench y deben compararse entre las dos filas, no con otros benchmarks. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no se especifica; el modelo corre por defecto en CPU y el cómputo es fp32, por lo que el consumo de memoria es el del modelo fp32 equivalente, no el de un modelo int8 real.
- GPU recomendadas: no disponibles en la información proporcionada; el script acepta `--device cuda`, `dml`, `rocm`, `openvino` y `migraphx`, pero no se detallan GPUs concretas.
- GPU de consumo: no hay datos específicos; dado el tamaño reducido del modelo y su ejecución en CPU, es razonable esperar que quepa en cualquier GPU de consumo, pero no está verificado en la información disponible.
- Despliegue: onnxruntime (CPU por defecto), con backends opcionales OpenVINO, CUDA, DirectML, MIGraphX y ROCm; el runner `v4_layout.py` requiere onnxruntime, numpy, opencv-python-headless y pymupdf para PDFs.
- Latencia: aproximadamente 0,17-0,19 s por página en CPU de 12 hilos; el autor indica que la velocidad es la misma que la del modelo fp32 porque el cómputo sigue en fp32.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4-int8 (este) | no disponible | imagen 800×800 | F1 0.7651 @IoU 0.5 (OmniDocBench, mapeo propio) | Apache-2.0 | ONNX, 37,4 MB |
| PaddlePaddle/PP-DocLayoutV4 (fp32) | no disponible | imagen 800×800 | F1 0.7654 @IoU 0.5 (misma evaluación) | Apache-2.0 | Paddle Inference, 133-137 MB |
| Otros detectores de layout (p. ej. variantes de DocLayout-YOLO, LayoutLMv3) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información proporcionada es frente al modelo base fp32, que es prácticamente equivalente en calidad con un tamaño aproximadamente 3,6 veces menor. No se dispone de datos de benchmarks de otros detectores de layout en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial, no avalada por PaddlePaddle; para producción conviene validar el comportamiento frente al modelo oficial.
- Toda la evaluación se hizo sobre OmniDocBench, usado solo para evaluación; el comportamiento en otros tipos de documento no se midió por separado del modelo oficial.
- Los valores absolutos de F1 dependen del mapeo de clases a las categorías de OmniDocBench; no son comparables con resultados de otros benchmarks.
- El modelo no hace OCR ni transcribe texto: solo detecta regiones y su orden; cualquier extracción de contenido requiere un motor adicional.
- El cómputo sigue en fp32, por lo que no hay mejora de velocidad ni de memoria de ejecución frente al fp32; solo se reduce el tamaño de descarga y almacenamiento.
- Riesgo de sesgos y modos de fallo del modelo base: se remite a la model card oficial, no detallada en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el fichero NOTICE incluye atribuciones y la lista de cambios que deben conservarse; `v4_layout.py` es de OmniDoc y partes siguen PaddleX, ambos Apache-2.0.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El redimensionado a 800×800 no preserva la relación de aspecto, lo que puede afectar a documentos con proporciones extremas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloudreader/PP-DocLayoutV4-int8
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4
- Repositorio con scripts y resultados completos: https://github.com/vacuum-in/pp-doclayoutv4-int8
- Runner original: https://github.com/omnidocai/PP-DocLayoutV4
- OmniDocBench (benchmark de evaluación): no disponible en la información proporcionada
