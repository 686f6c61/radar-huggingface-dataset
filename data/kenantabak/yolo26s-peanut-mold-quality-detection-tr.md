# kenantabak/yolo26s-peanut-mold-quality-detection-tr

## Resumen

Yolo26s-peanut-mold-quality-detection-tr es un modelo de deteccion de objetos desarrollado por Kenan Tabak dentro de la plataforma EVREN (SSYZ), entrenado con la arquitectura yolo26s de Ultralytics para inspeccion visual de cacahuetes (yer fıstığı) en lineas de produccion alimentaria. Resuelve un problema concreto de control de calidad industrial: distinguir granos sanos de granos con moho (`with mold` frente a `without mold`) en tiempo real sobre cinta transportadora.

El modelo es un detector de dos clases con resolucion de entrada de 640 x 640 px, pesos de 18,4 MB y un coste de entrenamiento declarado de 0,049 GPU-hora sobre una NVIDIA H200 o A100. Se distribuye en formato PyTorch (`best.pt`), ONNX (`best.onnx`) y TFLite (`best.tflite`), lo que facilita su despliegue tanto en servidores como en dispositivos de borde.

Su relevancia actual es practica: los datos publicados por el autor reportan un mAP@50 del 99,50 % y un F1 del 100,00 % en el conjunto de validacion, si bien estas cifras no estan verificadas de forma independiente y deben interpretarse con cautela por el reducido tamano del conjunto de datos y la simplicidad del problema de dos clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | yolo26s (Ultralytics YOLO26 Small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 x 640 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y TFLite; el autor no documenta cuantizaciones INT8/FP16 explicitas) |
| Idiomas soportados | tr, en (etiquetas y documentacion; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (pesos); el framework Ultralytics yolo26s subyacente es AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`best.onnx`), TFLite (`best.tflite`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura yolo26s de Ultralytics, un detector de objetos de una etapa basado en redes convolucionales con cuello de agregacion multi-escala y cabecera de prediccion densa. La entrada se normaliza a 640 x 640 px y la salida son cajas delimitadoras con clase y puntuacion de confianza para las dos categorias definidas: `with mold` y `without mold`.

El entrenamiento se realizo sobre el conjunto `Yer Fıstığı Küf ve Kalite Kontrol Tespiti (2 Sınıf)` version 1.0, alojado en la plataforma EVREN y clasificado por el autor como Grade A. Se configuro un optimizador automatico con decaimiento de learning rate coseno y precision mixta (AMP) activada, durante 50 epocas, con un coste total de 0,049 GPU-hora en una unica GPU NVIDIA H200 o A100. La mejor epoca reportada fue la 50 de 50, lo que sugiere que el modelo podria no haber convergido del todo o que el problema es trivialmente separable. No se documentan tecnicas de aumento de datos, composicion del dataset ni procesos de destilacion o poda.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: grano con moho (`with mold`) y grano sin moho (`without mold`).
- Inferencia en tiempo real sobre imagenes individuales o flujos de video mediante la API de Ultralytics (`model.predict`).
- Exportacion a ONNX y TFLite para despliegue en servidores, GPUs de borde y microcontroladores compatibles.
- Umbrales de confianza e IoU configurables en inferencia (`conf`, `iou`), lo que permite ajustar el equilibrio entre precision y recall segun la aplicacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de modelos de lenguaje: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision-language, audio ni generacion de texto.

## Casos de uso

- Inspeccion en linea de produccion de cacahuetes: el modelo se integra en una camara industrial sobre la cinta transportadora y clasifica cada grano como apto o contaminado, permitiendo que un actuador neumatico lo retire en milisegundos. La resolucion de 640 px y el tamano de 18,4 MB lo hacen adecuado para inferencia en tiempo real.
- Clasificacion de lotes en almacen: se capturan imagenes de muestras de cada lote y el modelo genera un recuento de granos con moho, sirviendo como criterio objetivo de aceptacion o rechazo antes del envasado.
- Control de calidad en plantas de procesado de frutos secos: el detector puede reentrenarse o adaptarse a otras variedades con la misma arquitectura yolo26s, reutilizando el pipeline de Ultralytics y los formatos ONNX/TFLite ya exportados.
- Despliegue en dispositivos de borde: la version TFLite permite ejecutar el modelo en Raspberry Pi, Jetson Nano o moviles Android para inspecciones portatiles en campo o en pequenas explotaciones sin infraestructura de servidor.
- Auditoria y trazabilidad documental: las detecciones con cajas y puntuaciones pueden registrarse junto a la imagen original para generar informes de calidad por lote, utiles en certificaciones alimentarias.
- Investigacion agronomica: el modelo sirve como linea base para estudiar la incidencia de moho en distintas condiciones de almacenamiento, comparando tasas de deteccion entre lotes y epocas del ano.
- Prototipado rapido de sistemas de vision para agricultura: al estar disponible en ONNX y TFLite y con una licencia CC BY 4.0 sobre los pesos, es un punto de partida de bajo coste para equipos que quieran validar un caso de uso antes de invertir en un dataset propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor declarado | Conjunto |
|---|---:|---|
| mAP@50 (%) | 99,50 | Yer Fıstığı Küf ve Kalite Kontrol Tespiti (2 Clases), validacion |
| mAP@50-95 (%) | 91,25 (tabla de la model card) / 0,00 (model-index) | mismo conjunto |
| Precision (%) | 99,99 | mismo conjunto |
| Recall (%) | 100,00 | mismo conjunto |
| F1 (%) | 100,00 | mismo conjunto |

| Clase | AP@50 (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---:|---:|---:|---:|
| `with mold` | 99,50 | 99,99 | 100,00 | 99,99 |
| `without mold` | 99,50 | 100,00 | 100,00 | 100,00 |

Existe una discrepancia entre el model-index (que declara mAP@50-95 = 0,00) y la tabla de la model card (que declara 91,25 %). Se reproduce aqui tal cual la informacion disponible, sin resolverla. No se han publicado comparaciones con otros detectores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el peso de 18,4 MB; en la practica, el consumo lo domina el runtime (PyTorch, ONNX Runtime o TensorFlow Lite) y el tamano del lote.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en NVIDIA H200 o A100, pero para inferencia basta una GTX 1650, RTX 3050, RTX 4090 o similar.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien en CPU con latencias aceptables para imagenes individuales.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorFlow Lite, TensorRT (previa conversion desde ONNX), y frameworks de servido como Triton o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste de entrenamiento de 0,049 GPU-hora sugiere un modelo ligero, pero no se aportan medidas de latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-peanut-mold-quality-detection-tr | no disponible (pesos 18,4 MB) | imagen 640 x 640 px | mAP@50 99,50 % (declarado, no verificado) | CC BY 4.0 (pesos) / AGPL-3.0 (framework) | Hugging Face, EVREN |
| YOLO11s (Ultralytics, generico) | no disponible | imagen 640 x 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics, Hugging Face |
| YOLOv8s (Ultralytics, generico) | no disponible | imagen 640 x 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics, Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. La diferencia principal es que este modelo esta especializado en dos clases de cacahuete y los otros son detectores genericos de 80 clases COCO.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; el mAP@50-95 aparece como 0,00 en el model-index y como 91,25 % en la tabla de la model card, lo que genera incertidumbre sobre las cifras reales.
- El conjunto de datos es de dos clases y de dominio muy especifico (cacahuetes); el modelo no generaliza a otras tareas de vision sin reentrenamiento.
- No se documenta el tamano del dataset, la composicion de clases, las condiciones de captura (iluminacion, fondo, resolucion de camara) ni el particionado train/val/test, lo que impide evaluar el riesgo de sobreajuste.
- Alcanzar el 100 % de F1 y recall en validacion con solo 50 epocas y 0,049 GPU-hora sugiere un problema facil o un posible solapamiento entre train y validacion; conviene validar con un conjunto externo antes de usarlo en produccion.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el framework Ultralytics yolo26s subyacente es AGPL-3.0, lo que puede imponer obligaciones adicionales de liberacion de codigo si se distribuye el modelo integrado en un producto.
- Riesgo de falsos negativos en granos con moho poco visible o en imagenes con oclusiones, iluminacion deficiente o desenfoque de movimiento; no se reportan pruebas de robustez frente a estas condiciones.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso, y no debe evaluarse con metricas de LLM.
- No se documentan sesgos demograficos (no aplica), pero si posibles sesgos de dominio: el modelo puede fallar en variedades de cacahuete, origenes o condiciones de almacenamiento distintas a las del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-peanut-mold-quality-detection-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/yer-fistigi-kuf-ve-kalite
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/yer-fistigi-kuf-ve-kalite-kontrol-tespiti-2-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Repositorio de Ultralytics (framework yolo26s): https://github.com/ultralytics/ultralytics
