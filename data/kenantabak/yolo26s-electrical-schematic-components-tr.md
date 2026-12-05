# kenantabak/yolo26s-electrical-schematic-components-tr

## Resumen

El modelo `yolo26s-electrical-schematic-components-tr` es un detector de objetos basado en la arquitectura YOLO26S (variante small, 19,4 MB de pesos) desarrollado por Kenan Tabak dentro de la plataforma turca EVREN (SSYZ). Su proposito concreto es localizar simbolos y componentes en esquemas electricos y diagramas de circuitos: resistencias, condensadores, fuentes y nodos de conexion, entre otras clases. Resuelve el problema de la digitalizacion semiautomatica de documentacion tecnica en papel o PDF, un cuello de botella habitual en ingenieria electrica y CAD.

El modelo se ha entrenado sobre el conjunto "Elektrik Devre Şeması Bileşenleri Tespiti" (7 clases nominales, de las que se conservan 6 activas tras eliminar dos clases con solo 1 y 12 cajas). Alcanza un mAP@50 del 97,87 % y un mAP@50-95 del 69,73 % en validacion, con F1 del 95,126 %. Es relevante porque cubre un nicho poco atendido (vision por computador aplicada a esquemas electricos en turco e ingles) y porque se distribuye con licencia CC BY 4.0, lo que facilita su reutilizacion comercial con atribucion.

La ventana de contexto no aplica: es un detector de objetos, no un modelo generativo. Trabaja a resolucion de entrada de 768x768 durante el entrenamiento, aunque la inferencia de ejemplo usa 640 px. El repositorio ocupa 0,1 GB y esta disponible en formato Ultralytics `.pt` y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (detector de objetos de la familia Ultralytics YOLO, variante small) |
| Parametros totales | no disponible (pesos de 19,4 MB, tamano small de la familia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no generativo) |
| Tipos de cuantizacion | no disponible; exportacion a ONNX mencionada en tags |
| Idiomas soportados | tr, en (etiquetas y documentacion) |
| Licencia | CC BY 4.0 (el componente de framework Ultralytics queda bajo AGPL-3.0) |
| Formato de pesos | `.pt` (Ultralytics) y ONNX |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S, es decir, una red convolucional de deteccion de una sola etapa con la cabeza y el pipeline de entrenamiento de Ultralytics. La variante S corresponde al escalado small de la familia, con pesos de 19,4 MB. El entrenamiento se realizo con `imgsz=768`, `epochs=60`, `batch=16`, `patience=20` y `cos_lr=True`, alcanzando el mejor epoch en el 35 de 55. El coste total fue de 0,111 horas-GPU (1,11 creditos), lo que indica un conjunto de datos pequeno y un entrenamiento ligero.

La innovacion tecnica principal esta en la estrategia de aumento de datos, adaptada al dominio: se desactivan `fliplr`, `flipud` y `degrees` (rotaciones y volteos) porque los simbolos electricos son direccionales y su inversion rompe la semantica; se reduce `mosaic` a 0,6 con `close_mosaic=12`, y se mantiene un `scale=0,35` moderado. Tambien se eliminan las clases con muy pocas instancias (1 y 12 cajas) para evitar ruido en la perdida. No se menciona RLHF ni ajuste por preferencias, logicamente por ser un modelo discriminativo.

## Capacidades

- Deteccion de objetos en imagenes de esquemas electricos y diagramas de circuitos, con 6 clases activas (identificadas como 0, 2, 3, 4, 6 y 7 en la model card).
- Localizacion de resistencias, condensadores, fuentes y nodos de conexion en alta resolucion (entrada recomendada 768 px).
- Salida de cajas delimitadoras con puntuacion de confianza y clase, integrable en pipelines de digitalizacion.
- Exportacion a ONNX para despliegue en entornos no Python o acelerado por hardware.
- Capacidades multilingues limitadas a turco e ingles en etiquetas y documentacion; el modelo en si no procesa texto.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni audio: es exclusivamente un detector.

## Casos de uso

- Digitalizacion de esquemas electricos en papel o PDF: el modelo detecta simbolos y componentes en cada pagina escaneada, permitiendo reconstruir un grafo de circuito o alimentar un editor CAD. Es adecuado por su mAP@50 cercano al 98 % en las clases mayoritarias.
- Auditoria de documentacion tecnica: procesar lotes de planos para verificar que todos los componentes declarados aparecen representados, usando la salida del detector como comprobacion cruzada.
- Asistencia a ingenieros en revision de planos: resaltar sobre la imagen los componentes detectados (resistencias, condensadores, fuentes) para acelerar la lectura manual de esquemas complejos.
- Extraccion de inventario de componentes: contar y clasificar simbolos por tipo en un diagrama para generar listas de materiales (BOM) preliminares.
- Preprocesado para OCR tecnico: localizar primero los simbolos y despues aplicar OCR solo en las regiones relevantes, reduciendo falsos positivos en la lectura de etiquetas.
- Control de calidad en fabricacion de cuadros electricos: comparar el esquema de diseno con la deteccion sobre el plano final para detectar omisiones antes de la produccion.
- Formacion y docencia: generar ejercicios interactivos donde el alumno debe identificar componentes y el modelo valida la respuesta sobre la imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente) sobre el conjunto "Elektrik Devre Şeması Bileşenleri Tespiti (7 clases)":

| Metrica | Valor |
|---|---|
| mAP@50 | 97,87 % |
| mAP@50-95 | 69,73 % |
| F1 | 95,126 % |
| Precision | 96,30 % |
| Recall | 96,85 % |
| Mejor epoch / total | 35 / 55 |
| Coste de entrenamiento | 0,111 horas-GPU |

Desglose por clase declarado por el autor:

| Clase | mAP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| 3 | 99,50 % | 99,44 % | 100,00 % | 99,72 % |
| 4 | 98,77 % | 96,57 % | 98,25 % | 97,40 % |
| 6 | 98,73 % | 98,126 % | 98,70 % | 98,76 % |
| 0 | 98,32 % | 94,52 % | 100,00 % | 97,18 % |
| 7 | 96,05 % | 95,26 % | 94,87 % | 95,07 % |
| 2 | 85,61 % | 87,73 % | 86,00 % | 86,86 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para el modelo de 19,4 MB con entrada de 640-768 px; en la practica cabe en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes; tambien funciona en CPU para inferencia puntual, aunque con mayor latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en iGPU y dispositivos edge.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime, TensorRT, OpenVINO y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-electrical-schematic-components-tr | 19,4 MB (small) | no aplica | mAP@50 97,87 % en su dataset | CC BY 4.0 (framework AGPL-3.0) | Hugging Face y EVREN |
| YOLO11s (generico) | ~19 MB aprox. | no aplica | no evaluado en este dominio | AGPL-3.0 | Ultralytics |
| YOLOv8s (generico) | ~22 MB aprox. | no aplica | no evaluado en este dominio | AGPL-3.0 | Ultralytics |
| Detectores especializados en esquemas electricos | no disponible | no aplica | no disponible | variable | no disponible |

La comparativa con modelos genericos no es directa porque este modelo esta ajustado a un dominio concreto y las cifras de mAP no son trasladables a COCO. No se dispone de datos publicos de otros detectores especializados en esquemas electricos para comparar.

## Limitaciones y advertencias

- El modelo se ha entrenado con solo 6 clases activas tras eliminar dos clases con muy pocas instancias (1 y 12 cajas); su cobertura de simbolos es, por tanto, limitada y no cubre todos los componentes posibles de un esquema electrico.
- La clase 2 presenta un rendimiento claramente inferior (mAP@50 85,61 %, F1 86,86 %), por lo que las predicciones sobre esa categoria son menos fiables.
- El conjunto de datos es pequeno (entrenamiento de 0,111 horas-GPU), lo que aumenta el riesgo de sobreajuste y de baja generalizacion a estilos de dibujo, fabricantes o resoluciones distintos a los del dataset original.
- Los simbolos electricos son direccionales; el modelo se entreno sin volteos ni rotaciones, por lo que puede fallar ante esquemas rotados o espejados.
- Riesgo de alucinacion en sentido amplio: puede detectar componentes inexistentes en imagenes ruidosas o con lineas que se parezcan a simbolos; se recomienda umbral de confianza y revision humana.
- Licencia CC BY 4.0 para los pesos, pero el framework Ultralytics subyacente esta bajo AGPL-3.0, lo que impone obligaciones adicionales si se redistribuye el codigo o se ofrece como servicio.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El modelo no procesa texto ni lenguaje natural; las capacidades linguisticas se limitan a las etiquetas en turco e ingles.
- No hay informacion publica sobre sesgos demograficos (no aplica) ni sobre robustez frente a imagenes de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-electrical-schematic-components-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/elektrik-devre-semasi-sembol-ve-bilesen-tespiti-6-sinif
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/elektrik-devre-semasi-bilesenleri-tespiti-7-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Framework Ultralytics: https://github.com/ultralytics/ultralytics
