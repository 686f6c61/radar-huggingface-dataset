# berkimren/concealed-handgun-thermal-yolo11s-640-v1

## Resumen

`concealed-handgun-thermal-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11 en su variante small (sufijo "s"), entrenado especificamente para detectar armas de fuego ocultas y personas en imagenes termicas. Lo publica el usuario berkimren en Hugging Face como baseline reproducible de dos clases (person y handgun) a una resolucion de entrada de 640 px.

El modelo se ha entrenado durante un maximo de 100 epocas a partir de pesos preentrenados en COCO, sobre un unico conjunto de datos termico (911 fotogramas de 750x1000 px extraidos de 60 videos cortos, con 1.573 cajas etiquetadas). El autor declara metricas de validacion de 98,4 % de mAP@50 y 83,3 % de mAP@50-95.

Es relevante porque ilustra el uso de la familia YOLO11 de Ultralytics en el dominio de vigilancia y seguridad con camaras termicas, un campo donde los modelos genericos de vision rara vez alcanzan precision util por la ausencia de datos etiquetados. No obstante, las cifras estan medidas sobre un dataset muy pequeno y con escenarios repetidos (un unico entorno interior), por lo que no son extrapolables a produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (red de deteccion de objetos de un solo paso, familia Ultralytics YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, ventana de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; el autor no documenta variantes exportadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, via Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en tamanio "s" (small), una red convolucional de deteccion en una sola etapa que predice cajas y clases directamente en una pasada. El modelo parte de pesos preentrenados en COCO y se reentrena ("baseline") a 640 px de resolucion durante hasta 100 epocas en una unica GPU, mediante la libreria `ultralytics`.

Los datos provienen del conjunto `berkimren/concealed-handgun-thermal-yolo`, publicado por el mismo autor con licencia CC BY 4.0 y derivado del dataset "Thermal Image Dataset for Concealed Handgun Detection" (UCLM, Zenodo DOI 10.5281/zenodo.15387432). Contiene 911 fotogramas termicos (750x1000 px) extraidos de 60 videos cortos tomando uno de cada ocho fotogramas, con 1.573 cajas: 787 de `handgun` y 786 de `person`; 102 fotogramas no tienen etiqueta. El split (652 / 137 / 122) se hizo agrupando todos los fotogramas de un mismo video en el mismo subconjunto. No se documenta uso de RLHF, DPO ni tecnicas especulativas.

## Capacidades

- Deteccion de objetos en imagenes termicas en dos clases: `person` y `handgun`.
- Inferencia en una sola pasada sobre imagenes de 640 px con la API `ultralytics.YOLO.predict()`.
- Capacidad de reentrenamiento/ajuste fino sobre nuevos datos termicos mediante el flujo estandar de Ultralytics.
- Exportacion a formatos de despliegue habituales de Ultralytics (ONNX, TensorRT, etc.) no documentada explicitamente en la model card; debe asumirse que es posible pero requiere validacion por parte del usuario.
- No soporta tool calling, agentes, capacidades multilingues, audio ni modo "thinking"; no es un modelo de texto ni multimodal general.

## Casos de uso

- **Vigilancia con camara termica en interiores**: el modelo detecta personas y armas ocultas en el mismo paso, adecuado para alimentar un sistema de alertas en tiempo real si se combina con una logica de confirmacion temporal (varios fotogramas consecutivos con deteccion de `handgun`).
- **Punto de partida para reentrenamiento en un entorno concreto**: por ser un baseline con pesos publicados y licencia AGPL-3.0, un equipo puede hacer fine-tuning sobre imagenes termicas propias de sus instalaciones para adaptar el dominio.
- **Investigacion academica en vision termica**: sirve como referencia reproducible para comparar arquitecturas YOLO en la tarea de deteccion de armas ocultas junto con el dataset UCLM.
- **Prototipado rapido en Python**: al usar `ultralytics.YOLO` y un unico archivo `best.pt`, se puede integrar en un cuaderno o script en pocas lineas para evaluaciones de concepto.
- **Analisis offline de videos grabados**: el modelo puede pasar fotograma a fotograma un video termico ya grabado para generar etiquetas preliminares y luego revisarlas manualmente.
- **Pipeline de anotacion asistida**: usar las detecciones del modelo para preetiquetar nuevos fotogramas termicos con `person` y `handgun` y acelerar la creacion de nuevos datasets propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| mAP@50 | 0,98425 | No |
| mAP@50-95 | 0,83256 | No |

Metricas de validacion adicionales publicadas en la model card:

| Metric | Box |
|---|---|
| mAP@50 | 98,4 % |
| mAP@50-95 | 83,3 % |
| Precision | 98,1 % |
| Recall | 97,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| person | 99,5 % | 98,8 % | 100,0 % |
| handgun | 97,4 % | 96,5 % | 94,9 % |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Un YOLO11S a 640 px es un modelo ligero (decenas de MB en `.pt`) y, en la practica, cabe holgadamente en GPU consumer; la cifra exacta debe medirse en el entorno de destino.
- GPU recomendadas publicadas por el autor: no disponible. Se indica que el entrenamiento se hizo en una unica GPU sin especificar modelo.
- Compatibilidad con GPU consumer: previsible por el tamanio de la variante "s", pero no confirmada en la documentacion del modelo.
- Opciones de despliegue: libreria `ultralytics` (inferencia Python), y, aunque no estan documentadas en la model card, la familia YOLO11 suele exportarse a ONNX, TensorRT y similares; verificar compatibilidad antes de usar en produccion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Se puede citar, a modo de referencia externa, que existe la familia YOLO11 completa (n, s, m, l, x) del mismo autor de la libreria Ultralytics, pero no se dispone de cifras de este modelo frente a otras variantes en el dominio termico.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| concealed-handgun-thermal-yolo11s-640-v1 | no disponible | 640 px | mAP@50 0,984 (validacion propia, no verificada) | AGPL-3.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El dataset tiene solo 911 fotogramas de un entorno interior y pocos sujetos; los fondos son muy parecidos entre los splits, por lo que las metricas de validacion pueden no reflejar el rendimiento real en otros escenarios.
- No hay resultados de benchmark publicados ni verificados por terceros; las cifras provienen unicamente del autor.
- La licencia AGPL-3.0 implica obligaciones de copyleft: cualquier uso comercial o distribuido exige, segun el autor, una licencia enterprise de Ultralytics.
- Los pesos solo se publican en formato `.pt` (PyTorch/Ultralytics); no hay variantes cuantizadas ni ONNX oficiales, lo que anade pasos adicionales para despliegue en dispositivos restringidos.
- No se documentan sesgos, riesgos de alucinacion (no aplica en deteccion, pero si falsos positivos y falsos negativos) ni pruebas de robustez frente a cambios de temperatura ambiente, oclusiones o angulos no vistos.
- No se especifican los parametros totales del modelo ni los requisitos de hardware exactos.
- Al tratarse de 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/concealed-handgun-thermal-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/concealed-handgun-thermal-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.15387432
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/termal-kamerada-gizlenmis-tabanca-tespiti-ucl-yolo11s
