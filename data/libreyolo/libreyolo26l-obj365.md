# LibreYOLO/LibreYOLO26l-obj365

## Resumen

LibreYOLO26l-obj365 es un detector de objetos en tiempo real de la familia LibreYOLO26, en su variante "large" (l), preentrenado sobre el conjunto de datos Objects365 v2 con 365 clases. Lo desarrolla LibreYOLO, un proyecto comunitario de modelos de visión por computador de código abierto, y se publica bajo licencia Apache 2.0. La entrada del modelo es de 640 x 640 píxeles y su propósito principal es servir como punto de partida para el ajuste fino en datos propios, no tanto como detector final de las 80 clases de COCO.

El modelo forma parte de la versión 1.10.0 o posterior de la librería `libreyolo`, que expone una API similar a la de otros frameworks YOLO para cargar los pesos, entrenar y ejecutar inferencia. Por su tamaño (31,67 millones de parámetros y 96,4 GFLOPs) se sitúa en la gama alta de la familia LibreYOLO26, por debajo únicamente de la variante xl (55,5 M de parámetros y 175,3 GFLOPs). El repositorio ocupa aproximadamente 0,1 GB y el archivo de pesos principal, `LibreYOLO26l-obj365.pt`, pesa 127,5 MB.

Su relevancia actual reside en que cubre un nicho poco habitual: detectores YOLO ajustados a Objects365 (365 categorías) y con licencia permisiva Apache 2.0, lo que facilita su uso comercial y su integración en proyectos de visión por computador sin las restricciones de licencia de otras implementaciones de YOLO. La model card indica que el modelo tiene 215 descargas y 1 like en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 (detalles internos no disponibles) |
| Parametros totales | 31,67 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (vision por computador; resolucion de entrada 640 x 640) |
| Tipos de cuantizacion | No disponible (la model card solo menciona pesos en formato`.pt`) |
| Idiomas soportados | No disponible (salida etiquetada con 365 clases de Objects365) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch / formato de la libreria `libreyolo`) |

## Arquitectura y entrenamiento

LibreYOLO26l-obj365 es un detector de objetos de una sola etapa de la familia LibreYOLO26. La model card no desglosa la arquitectura interna completa, pero sí indica que el backbone es de tipo HGNetv2 y que parte de los pesos iniciales de D-FINE para Objects365 (`dfine_l_obj365.pth`, alojado en el repositorio de Peterande/D-FINE), que a su vez se inicializó a partir de pesos de PaddleClas entrenados en ImageNet. A continuación, el equipo entrenó el detector completo sobre Objects365 v2 con sus 365 clases, a una resolución de entrada de 640 x 640 píxeles. No se especifican en la model card el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un detector de objetos). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, por lo que no hay datos disponibles al respecto.

## Capacidades

- Detección de objetos en tiempo real a 640 x 640 con 365 clases preestablecidas de Objects365 v2.
- Punto de partida para ajuste fino en dominios propios mediante `model.train(data="dataset.yaml", epochs=100)`.
- Compatibilidad con la librería `libreyolo` (versión 1.10.0 o superior) mediante la clase `LibreYOLO`.
- No se documentan capacidades de segmentación, pose, orientación ni clasificación para esta variante concreta (esas tareas corresponden a otros modelos de la familia, como `LibreYOLO26l-seg`, `-pose`, `-obb` o `-cls`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, ya que no aplica a un detector de visión.
- No se documentan modos especiales (thinking mode, visión-a-texto, audio) en la información disponible.

## Casos de uso

- **Ajuste fino para detección en dominio propio**: el modelo se puede usar como inicialización para entrenar un detector con clases específicas (por ejemplo, piezas industriales, cultivos o productos), aprovechando que las 365 clases de Objects365 ofrecen un preentrenamiento más amplio que COCO. Es adecuado porque el coste de ajuste sobre 31,67 M de parámetros es asumible en una GPU de consumo.
- **Detección en tiempo real en dispositivos de borde con cuantización posterior**: aunque no se documentan formatos cuantizados, el tamaño (127,5 MB en `.pt`) permite exportar y comprimir para ejecución en hardware limitado. Conviene validar el rendimiento tras la cuantización, ya que no hay datos oficiales.
- **Preprocesado de pipelines de visión**: filtrado y etiquetado de imágenes en almacenes de datos, clasificación de contenido visual o generación de recortes para etapas posteriores (OCR, reconocimiento de productos, etc.), aprovechando las 365 categorías disponibles sin necesidad de reentrenar.
- **Vigilancia y análisis de aforo en vídeo**: detección de personas y objetos (vehículos, mobiliario, señalética) en flujos de vídeo, siempre que las clases relevantes estén cubiertas por Objects365 y se acepte la resolución de 640 x 640.
- **Investigación en detección de un solo paso**: uso como baseline para comparar técnicas de entrenamiento o de aumento de datos sobre Objects365, dado que la familia publica métricas coherentes por tamaño (n, s, m, l, xl) y el código es abierto.
- **Generación de datos sintéticos y etiquetado asistido**: como detector previo en herramientas de autoetiquetado sobre nuevas imágenes, acelerando la creación de datasets propios que después servirán para reentrenar el propio modelo.
- **Integración en aplicaciones de robótica o automatización**: detección de objetos para tareas de manipulación o navegación asistida, con la advertencia de que la latencia y el throughput reales no están publicados y deben medirse en el hardware objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en el conjunto de validación de Objects365 v2:

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| **LibreYOLO26l-obj365** | **37,54** | **48,4** | **31,67** | **96,4** |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

La model card advierte explícitamente de que estas puntuaciones corresponden a las imágenes de validación de Objects365 v2 y no son comparables directamente con puntuaciones de COCO. No se publican resultados de benchmarks adicionales (por ejemplo, en velocidad de inferencia) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no hay una cifra oficial publicada. Con 31,67 M de parámetros y pesos en precisión de 32 bits (archivo de 127,5 MB), la inferencia en FP32 requiere, además de los pesos, la memoria de las activaciones para una entrada de 640 x 640; no se dispone de mediciones oficiales.
- **GPU recomendadas**: no se especifican en la model card. Por tamaño de modelo, es razonable esperar ejecución en GPUs de consumo, pero debe validarse empíricamente al no haber datos publicados.
- **Compatibilidad con GPU de consumo**: no disponible en la información proporcionada.
- **Opciones de despliegue**: la única ruta documentada es mediante la librería `libreyolo` (`pip install -U libreyolo`). No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI en la model card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos en la información proporcionada. Dentro de la propia familia, la tabla de benchmarks anterior muestra las variantes por tamaño (n, s, m, l, xl), todas preentrenadas en Objects365 con la misma licencia Apache 2.0. Otras alternativas como variantes de YOLO con licencias distintas o modelos específicos de Objects365 no aparecen en la model card, por lo que la comparativa con ellos queda como no disponible.

| Modelo | Parametros (M) | FLOPs (G) | Box mAP 50:95 | Licencia |
|---|---:|---:|---:|---|
| LibreYOLO26m-obj365 | 12,53 | 39,6 | 32,9 | Apache 2.0 |
| **LibreYOLO26l-obj365** | **31,67** | **96,4** | **37,54** | **Apache 2.0** |
| LibreYOLO26xl-obj365 | 55,50 | 175,3 | 40,6 | Apache 2.0 |

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos en la model card; el conjunto Objects365 v2 condiciona las categorías y su distribución, que pueden no reflejar dominios de aplicación concretos.
- **Riesgo de alucinación**: en detección de objetos se traduce en falsos positivos o detecciones con confianza mal calibrada; no hay datos oficiales sobre calibración.
- **Limitaciones de contexto o resolución**: la entrada está fijada a 640 x 640 píxeles, lo que puede penalizar objetos muy pequeños o muy grandes.
- **Restricciones de licencia**: los pesos se distribuyen bajo Apache 2.0, lo que permite uso comercial y modificación; las atribuciones a trabajos previos figuran en el archivo `NOTICE`.
- **Advertencia sobre el benchmark**: las puntuaciones de la model card (mAP 37,54) son de Objects365 v2 y no son comparables con las de COCO. Además, el autor las marca como no verificadas (`verified: false`).
- **Propósito del modelo**: está pensado como punto de partida para ajuste fino; su uso directo sobre las 80 clases de COCO no es el recomendado (para ello existe `LibreYOLO26l`).
- **Requisito de versión**: la model card indica que el modelo está disponible a partir de LibreYOLO 1.10.0; versiones anteriores no lo cargan.
- **Falta de datos de producción**: no se publican latencia, throughput, requisitos de VRAM ni rutas de exportación para inferencia en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Repositorio principal de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio de paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentación de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo equivalente para COCO 80 clases: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Pesos base D-FINE para Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Cita del proyecto (Zenodo): doi.org/10.5281/zenodo.25725781
