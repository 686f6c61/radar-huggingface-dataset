# htoomyattun/BurVision-BookLayout-RTDETR-v0.1

## Resumen

BurVision-BookLayout-RTDETR-v0.1 es un detector de maquetacion de documentos basado en RT-DETR-L, ajustado especificamente para libros y manuales en birmano (Myanmar). Lo desarrolla Htoo Myat Tun (htoomyattun) y se publica bajo licencia AGPL-3.0 con pesos en ONNX FP32 (131,8 MB) y PyTorch (66,3 MB).

El modelo resuelve la deteccion de 9 regiones tipicas de pagina (cuerpo de texto, titulos, cabeceras, pies, numeros de pagina, marcas de agua, tablas, figuras y leyendas) como paso previo a un pipeline de OCR. Es relevante porque el birmano tiene poca cobertura en herramientas de analisis de maquetacion y este detector se integra con PP-OCRv5 y BurVision-SVTR-v0.1 en la aplicacion de escritorio BurVision OCR Studio.

La entrada se procesa a 800x800 en RGB normalizado a [0, 1] y la salida son hasta 300 detecciones con centro, tamano, confianza y clase. El repositorio ocupa 0,2 GB e incluye scripts de inferencia y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (detector transformer end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32 y checkpoint PyTorch; no se documentan cuantizaciones INT8/FP16 |
| Idiomas soportados | birmano (my) e ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (best.onnx) y PyTorch (best.pt) |
| Entrada | Imagen 800x800, RGB, escala /255.0 |
| Clases detectadas | 9 (body, heading, header, footer, page_number, watermark, table, figure, caption) |
| Libreria | onnxruntime |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `rtdetr-l.pt` y se entreno con Ultralytics 8.4.239. RT-DETR-L es un detector basado en transformer con decodificacion end-to-end que produce cajas directamente sin necesidad de supresion de no maximos (NMS), lo que simplifica el despliegue en produccion. La tarea es deteccion de objetos con 9 clases de maquetacion de pagina.

No se documentan en la model card el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumentacion especificas. Las metricas de validacion almacenadas en `best.pt` son: precision 0,836, recall 0,952, mAP50 0,939 y mAP50-95 0,787. La salida del modelo ONNX tiene forma `[300, 6]` con columnas cx, cy, bw, bh, confianza e id de clase.

## Capacidades

- Deteccion de 9 clases de regiones de pagina en libros y manuales: body, heading, header, footer, page_number, watermark, table, figure y caption.
- Salida end-to-end sin NMS, adecuada para pipelines de preprocesado OCR.
- Inferencia sobre CPU y GPU CUDA mediante ONNX Runtime.
- Integracion directa con BurVision OCR Studio, que combina este detector con PP-OCRv5 (deteccion de lineas) y BurVision-SVTR-v0.1 (reconocimiento de texto).
- Soporte para imagenes de pagina completa a resolucion de entrada 800x800.
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agentes ni vision generativa.

## Casos de uso

- Digitalizacion masiva de libros birmanos: el modelo segmenta primero las regiones de cada pagina para que el OCR de lineas y el reconocimiento de texto actuen solo sobre las zonas relevantes, evitando ruido de cabeceras, pies y marcas de agua.
- Extraccion de tablas en manuales tecnicos: la deteccion de la clase `table` permite aislar la region y derivarla a un modulo de extraccion de tabla posterior.
- Recuperacion de contenido de libros escaneados para busqueda full-text: al clasificar body, heading y caption se conserva la jerarquia documental en el texto extraido.
- Pipeline de OCR en escritorio sin codigo: mediante BurVision OCR Studio el modelo funciona como primer eslabon sobre PDFs propios del usuario en Windows, macOS y Linux.
- Aislamiento de figuras y leyendas para catalogacion: las clases `figure` y `caption` permiten recortar ilustraciones y asociar sus pies de foto en bases de datos de archivo.
- Filtrado de elementos no textuales antes de OCR: descartar `watermark`, `header` y `footer` reduce falsos positivos de reconocimiento en paginas con fondos o numeracion repetida.
- Prototipado de herramientas de analisis documental en birmano: el script `infer_layout.py` y la salida ONNX facilitan pruebas rapidas con umbral de confianza configurable (`--conf`).
- Preprocesado en pipelines de indexacion institucional: el modelo ONNX puede ejecutarse en CPU o CUDA dentro de un servicio de digitalizacion de bibliotecas.

## Benchmarks y rendimiento

Metricas de validacion indicadas en la model card:

| Metrica | Valor |
|---|---:|
| Precision | 0,836 |
| Recall | 0,952 |
| mAP50 | 0,939 |
| mAP50-95 | 0,787 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos ONNX FP32 de 131,8 MB y entrada 800x800 el consumo de memoria es moderado y cabe en GPU consumer.
- GPU recomendadas: no se indican en la model card; la ejecucion esta soportada con `CUDAExecutionProvider` o `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU consumer: si, la carga de pesos FP32 (131,8 MB) y la resolucion de entrada 800x800 son compatibles con GPUs de gama media.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA) con `best.onnx`; PyTorch con `best.pt`; integracion en BurVision OCR Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Formatos | Disponibilidad |
|---|---|---:|---|---|---|
| BurVision-BookLayout-RTDETR-v0.1 | RT-DETR-L | 9 | AGPL-3.0 | ONNX, PyTorch | Hugging Face |
| RT-DETR-L base (Ultralytics) | RT-DETR-L | deteccion generica (COCO) | AGPL-3.0 | PyTorch, ONNX | Ultralytics |
| PP-OCRv5 line detector | Deteccion de lineas de texto | lineas | Apache-2.0 | modelo Paddle | PaddleOCR |
| BurVision-SVTR-v0.1 | Reconocimiento de texto | n/a | no disponible | no disponible | Hugging Face |

La comparativa con detectores de maquetacion genericos no esta disponible en la informacion proporcionada. Frente a PP-OCRv5 y BurVision-SVTR-v0.1, este modelo cumple una funcion complementaria (deteccion de regiones de pagina frente a lineas y reconocimiento).

## Limitaciones y advertencias

- Entrenado para libros y manuales en birmano; el rendimiento en otros idiomas o tipos documentales no esta documentado.
- Riesgo de alucinacion de cajas o clasificaciones erroneas en paginas con maquetacion atipica; la precision (0,836) es inferior al recall (0,952), lo que sugiere falsos positivos.
- No se documentan sesgos especificos ni evaluacion en dominios distintos al de entrenamiento.
- Licencia AGPL-3.0: impone obligaciones de copyleft en servicios en red; para uso comercial cerrado conviene revisar la compatibilidad o solicitar permisos.
- Los pesos PyTorch y ONNX heredan la licencia AGPL-3.0 de Ultralytics.
- No se especifican requisitos minimos de hardware ni tiempos de inferencia.
- La ventana de contexto y capacidades linguisticas generativas no aplican a este modelo (es un detector, no un modelo de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/htoomyattun/BurVision-BookLayout-RTDETR-v0.1
- BurVision OCR Studio (GitHub): https://github.com/marventun/burvision-ocr-studio
