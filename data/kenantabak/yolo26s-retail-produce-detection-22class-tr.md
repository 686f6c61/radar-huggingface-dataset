# kenantabak/yolo26s-retail-produce-detection-22class-tr

## Resumen

yolo26s-retail-produce-detection-22class-tr es un modelo de deteccion de objetos basado en la arquitectura YOLO26S, desarrollado por Kenan Tabak y publicado en la plataforma turca EVREN (SSYZ). Resuelve un problema concreto de vision por computador en el ambito del comercio minorista y la agricultura: la identificacion y el conteo automatico de 22 variedades distintas de fruta y verdura fresca en una sola imagen, preservando el tono de color natural para no confundir especies cromaticamente proximas como melocoton, nectarina, ciruela y citricos.

El modelo se entrena sobre el conjunto de datos "Taze Meyve ve Sebze Cesitleri Cok Sinifli Tespiti (22 Sinif)", calificado como Grade A en la plataforma EVREN, y alcanza un mAP@50 del 98,94 %, un mAP@50-95 del 86,80 % y un F1 del 97,17 % en el conjunto de validacion. Se distribuye con pesos de 19,4 MB y un tamano de repositorio de 0,1 GB, lo que lo hace apto para despliegue en dispositivos de borde y en lineas de caja inteligente.

Su relevancia actual radica en la combinacion de un rendimiento alto en una tarea de clasificacion fina (22 clases con diferencias sutiles de color y forma) con un coste de entrenamiento muy bajo (0,184 horas-GPU) y una licencia permisiva CC BY 4.0 para los pesos, lo que facilita su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (familia Ultralytics YOLO, detector de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Ultralytics; exportacion ONNX mencionada en tags) |
| Idiomas soportados | tr, en (etiquetas de clase y documentacion) |
| Licencia | CC BY 4.0 (pesos); AGPL-3.0 para el componente de framework Ultralytics |
| Formato de pesos | pesos Ultralytics (.pt), ONNX (segun tags) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S, un detector de objetos de una sola etapa de la familia Ultralytics, sucesora de YOLO11. La variante "s" (small) se caracteriza por un equilibrio entre precision y coste computacional, con un tamano de pesos de 19,4 MB. La resolucion de entrada durante el entrenamiento fue de 512x512 pixeles.

El entrenamiento se realizo durante 55 epocas (mejor epoca 54) con batch de 32, paciencia de 18 y programacion de tasa de aprendizaje cosenoidal (cos_lr=True). Se aplicaron aumentos de datos especificos: mosaic=0.75, close_mosaic=12, fliplr=0.5, flipud=0.3, degrees=5.0, scale=0.35, erasing=0.0, hsv_h=0.002, hsv_s=0.15 y hsv_v=0.3. El valor reducido de hsv_h (0.002) es una decision tecnica deliberada para preservar las diferencias de tono entre clases cromaticamente proximas (melocoton, nectarina, ciruela, citricos). El conjunto de datos esta equilibrado: las 22 clases cuentan con al menos 136 cajas anotadas. El coste total de entrenamiento fue de 0,184 horas-GPU (1,84 CR). No se documenta el numero total de imagenes ni de tokens equivalente, ni el uso de RLHF/DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en una sola imagen para 22 clases de fruta y verdura fresca: apple, melon, banana, cherry, orange, coconut, nectarine, pineapple, strawberry, watermelon, pomegranate, honeydew_melon, peach, taiti_lime, plum, kiwi, onion, pear, agata_potato, asterix_potato, grape y cucumber.
- Conteo automatico de instancias multiples por imagen, orientado a caja inteligente y a la separacion de cosecha.
- Preservacion del tono de color natural para discriminar variedades visualmente similares.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (model.predict).
- Exportacion a ONNX segun los tags del repositorio, lo que permite despliegue fuera del ecosistema Python.
- Soporte de umbrales de confianza e IoU configurables en inferencia (conf, iou, imgsz).
- Capacidades multilingues limitadas a las etiquetas de clase y la documentacion (turco e ingles); no es un modelo de lenguaje.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento; es exclusivamente un detector visual.

## Casos de uso

- Caja inteligente en supermercado: el modelo detecta y cuenta cada pieza de fruta o verdura colocada en el area de pesaje, permitiendo facturacion automatica sin intervencion del cajero. Es adecuado por su mAP@50 del 98,94 % y su capacidad de distinguir variedades como agata_potato frente a asterix_potato.
- Control de calidad en linea de envasado: integrado en una camara industrial, clasifica y cuenta piezas por tipo para detectar mezclas o errores de surtido antes del empaquetado, gracias a su F1 del 97,17 %.
- Separacion de cosecha en explotaciones agricolas: montado sobre un brazo robotico o una cinta transportadora, identifica la variedad de cada fruto para dirigirlo al canal correcto, con inferencia a 512x512 apta para hardware de borde.
- Inventario automatico de mostrador: un sistema de vision periodicamente fotografia el expositor y el modelo genera el recuento por clase, facilitando la reposicion y la deteccion de faltantes.
- Analisis de mermas: combinando detecciones en distintos momentos, se estima el consumo por variedad y se identifican las que rotan peor, usando la precision por clase publicada para priorizar acciones.
- Asistencia a la trazabilidad: en camaras de frio o almacenes, el modelo etiqueta cajas o lotes por tipo de producto para alimentar sistemas de trazabilidad, aprovechando la exportacion ONNX para integrarse en pipelines existentes.
- Educacion y demostraciones de vision artificial: por su tamano reducido (19,4 MB) y su licencia CC BY 4.0, sirve como ejemplo reproducible en cursos de deteccion de objetos con Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 98,94 % |
| mAP@50-95 | 86,80 % |
| Precision | 97,93 % |
| Recall | 96,68 % |
| F1 | 97,17 % |
| Mejor epoca / total | 54 / 55 |

Rendimiento por clase (seleccion de las mas relevantes):

| Clase | mAP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| apple | 99,50 % | 100,00 % | 99,70 % | 99,85 % |
| nectarine | 99,50 % | 99,91 % | 100,00 % | 99,95 % |
| watermelon | 99,50 % | 99,62 % | 100,00 % | 99,81 % |
| strawberry | 99,50 % | 99,08 % | 100,00 % | 99,54 % |
| peach | 99,49 % | 99,38 % | 99,65 % | 99,51 % |
| taiti_lime | 99,46 % | 99,00 % | 97,37 % | 98,18 % |
| plum | 99,33 % | 99,07 % | 95,71 % | 97,36 % |
| kiwi | 99,29 % | 97,97 % | 100,00 % | 98,98 % |
| onion | 98,59 % | 95,96 % | 92,23 % | 94,06 % |
| pear | 98,53 % | 98,64 % | 97,93 % | 98,29 % |
| agata_potato | 98,35 % | 98,52 % | 93,56 % | 95,97 % |
| asterix_potato | 97,35 % | 98,42 % | 87,64 % | 92,72 % |
| grape | 96,17 % | 99,68 % | 80,00 % | 88,76 % |
| cucumber | 96,13 % | 99,23 % | 85,00 % | 91,57 % |

Las clases con peor recall son grape (80,00 %) y cucumber (85,00 %), lo que indica que el modelo tiende a omitir instancias de estas dos variedades con mas frecuencia que en el resto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 19,4 MB y entrada de 512x512, el modelo cabe holgadamente en cualquier GPU con al menos 2 GB de VRAM en precision FP32, y en menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para produccion de alta concurrencia se recomienda A100, H100 o L4.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos diez anos, asi como en dispositivos de borde con acelerador (Jetson Orin, Coral, etc.) mediante exportacion ONNX.
- Opciones de despliegue: Ultralytics Python API (nativa), ONNX Runtime (segun tags), TensorRT mediante exportacion desde Ultralytics, y despliegue en CPU para cargas ligeras.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-retail-produce-detection-22class-tr | no disponible (pesos 19,4 MB) | 512x512 | mAP@50 98,94 %; mAP@50-95 86,80 %; F1 97,17 % | CC BY 4.0 (pesos) / AGPL-3.0 (framework) | Hugging Face, EVREN |
| YOLO11s (generico COCO) | no disponible | 640x640 | no disponible para esta tarea | AGPL-3.0 | Ultralytics |
| YOLO26s (generico, sin fine-tuning) | no disponible | variable | no disponible para esta tarea | AGPL-3.0 | Ultralytics |

No se dispone de datos publicados de benchmarks de modelos comparables especificamente entrenados para esta tarea de 22 clases de fruta y verdura, por lo que la comparativa cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- El modelo esta especializado en 22 clases concretas; cualquier fruta o verdura fuera de ese conjunto no sera reconocida correctamente y puede asignarse a una clase erronea.
- Recall bajo en grape (80,00 %) y cucumber (85,00 %): riesgo de omitir instancias de estas variedades en produccion.
- El conjunto de datos de entrenamiento no se detalla en cuanto a numero de imagenes, condiciones de iluminacion, fondos o variedad de camaras, por lo que el rendimiento fuera del dominio de entrenamiento (por ejemplo, iluminacion exterior, oclusiones severas o angulos no vistos) es incierto.
- Riesgo de confusion entre variedades cromaticamente proximas si las condiciones de iluminacion difieren de las del entrenamiento; el ajuste hsv_h=0.002 reduce la robustez frente a cambios de tono.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el framework Ultralytics subyacente esta bajo AGPL-3.0, lo que impone obligaciones adicionales si se distribuye el software que lo incorpora.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; no debe evaluarse con criterios de LLM.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a adversariales.
- El modelo fue creado en 2026 y su mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26s-retail-produce-detection-22class-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/perakende-ve-manav-taze-meyve-sebze-tespiti-22-sinif
- Conjunto de datos en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/taze-meyve-ve-sebze-cesitleri-cok-sinifli-tespiti-22-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
