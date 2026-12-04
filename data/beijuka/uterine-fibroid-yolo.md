# Beijuka/uterine-fibroid-yolo

## Resumen

El modelo Beijuka/uterine-fibroid-yolo es un detector de objetos basado en YOLO, desarrollado por el usuario Beijuka, especializado en la deteccion de fibromas uterinos en imagenes de ecografia. Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje, entrenado sobre el conjunto de datos Beijuka/uterine-fibroid-ultrasound-yolo, cuyos datos originales provienen del trabajo de Yang (2023) depositado en Mendeley Data.

El modelo parte de los pesos preentrenados yolo26s.pt (variante small de la familia YOLO de Ultralytics) y se ajusta a una unica clase de deteccion (fibroma uterino) con imagenes redimensionadas a 640 pixeles. Resuelve el problema de localizar y delimitar fibromas en ecografias, una tarea de cribado asistido que en la practica clinica depende de la lectura manual del sonografista. Su relevancia es acotada: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, pensado para uso exclusivamente investigador.

La informacion disponible es notablemente detallada en cuanto a metricas de evaluacion (AP, FROC, calibracion, desglose por tamano y resolucion), pero escasa en cuanto a arquitectura interna, composicion del dataset y datos de entrenamiento mas alla de los hiperparametros de ajuste. El repositorio tiene un tamano de 0.0 GB y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics), base yolo26s.pt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en model.pt) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, libreria ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en la arquitectura YOLO de Ultralytics, inicializado desde el checkpoint yolo26s.pt. Se entrena sobre un unico split definido en data.yaml, con imagenes a 640 pixeles, semilla 42 y una unica clase (fibroma uterino). El ajuste se ejecuto durante 44 epocas de las 150 solicitadas, con un tiempo total de entrenamiento de 4.407 minutos sobre una GPU NVIDIA RTX PRO 4000 Blackwell, usando ultralytics 8.4.227 y torch 2.8.0+cu129. No se documenta el numero de tokens ni composicion del dataset mas alla de la referencia al conjunto Beijuka/uterine-fibroid-ultrasound-yolo, cuyo origen es Yang 2023 (Mendeley Data, DOI 10.17632/n2zcmcypgb.2, CC BY 4.0).

No se describe ninguna innovacion arquitectonica propia: el modelo es un ajuste fino estandar de YOLO. La unica decision de diseno relevante documentada es la eleccion del umbral de confianza operativo (0.370) a partir del mejor F1 en validacion, aplicado sin cambios al conjunto de test. El conjunto de validacion tiene 132 imagenes con 131 cajas de referencia y el de test 134 imagenes con 132 cajas. No se mencionan tecnicas de aumento de datos, RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Deteccion de objetos de una sola clase: localiza fibromas uterinos en ecografias mediante cajas delimitadoras.
- Salida de confianza por deteccion, calibrada (ECE de 0.060 en test), lo que permite umbrales operativos informados.
- Localizacion precisa: IoU medio de 0.812 en las detecciones encontradas, con el 100 % de las coincidencias por encima de IoU 0.5 y el 81 % por encima de IoU 0.75.
- Rendimiento por tamano de caja: AP50 de 0.993 en fibromas grandes, 0.976 en medianos y 1.000 en pequenos (aunque estos ultimos solo con 5 cajas).
- Inferencia rapida: 2.100 ms por imagen en inferencia, 1.243 ms de preprocesado y 0.589 ms de postprocesado sobre RTX PRO 4000 Blackwell.
- Integracion con la API Myoma MAL mediante la variable de entorno MAL_DETECTOR_WEIGHTS.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo de pensamiento: es exclusivamente un detector de imagenes medicas.

## Casos de uso

- Cribado asistido en investigacion clinica: el modelo puede prelocalizar candidatos a fibroma en lotes de ecografias para que un investigador revise solo las regiones marcadas, reduciendo el tiempo de anotacion manual. Es adecuado por su recall de 0.955 y su bajo numero de falsos positivos por imagen (0.037).
- Anotacion semiautomatica de nuevos datasets: con un umbral de confianza de 0.370 y una calibracion razonable, las detecciones pueden servir como propuestas iniciales que un experto corrige, acelerando la creacion de conjuntos etiquetados.
- Analisis retrospectivo de cohortes: aplicar el detector sobre archivos historicos de ecografias para medir prevalencia o tamano de fibromas en estudios poblacionales, siempre con validacion humana.
- Control de calidad de anotaciones: comparar las detecciones del modelo con las etiquetas existentes para detectar cajas mal dibujadas o fibromas omitidos, dado su IoU medio de 0.812.
- Integracion en pipelines de investigacion via la API Myoma MAL: desplegar el detector como componente de un sistema mayor de analisis de miomas, leyendo imgsz y confianza desde deploy.json.
- Evaluacion comparativa de detectores medicos: usar sus metricas detalladas (AP por umbral de IoU, FROC, calibracion) como referencia para comparar otros modelos de deteccion de fibromas en el mismo conjunto de datos.
- Demostracion docente: ilustrar en cursos de vision artificial aplicada a medicina el flujo completo de ajuste de YOLO, evaluacion con pycocotools y analisis de calibracion.

## Benchmarks y rendimiento

Metricas principales sobre el conjunto de test (134 imagenes, 132 cajas de referencia), con umbral de confianza 0.370 elegido en validacion:

| Metrica | Validacion | Test |
|---|---|---|
| AP50 | 0.977 | 0.978 |
| AP75 | 0.648 | 0.689 |
| AP50-95 | 0.591 | 0.589 |
| Precision | 0.985 | 0.962 |
| Recall (sensibilidad) | 0.977 | 0.955 |
| F1 | 0.981 | 0.958 |
| Falsos positivos por imagen | 0.015 | 0.037 |
| FROC CPM | 0.988 | 0.987 |
| AUROC a nivel de imagen | 0.252 | 0.708 |
| IoU medio de fibromas encontrados | 0.818 | 0.812 |
| Error de calibracion (ECE) | 0.063 | 0.060 |

Metricas COCO en test (pycocotools):

| Metrica | Valor |
|---|---|
| AP50-95 | 0.589 |
| AP50 | 0.978 |
| AP75 | 0.689 |
| AP_small | 0.457 |
| AP_medium | 0.565 |
| AP_large | 0.653 |
| AR1 | 0.654 |
| AR10 | 0.664 |
| AR100 | 0.667 |

Recuento de detecciones en test a confianza 0.370: 126 verdaderos positivos, 6 falsos negativos, 5 falsos positivos sobre 134 imagenes.

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del checkpoint (variante small de YOLO, repositorio de 0.0 GB) es previsible que quepa en GPUs de consumo, pero no hay dato confirmado.
- GPU empleada en entrenamiento y evaluacion: NVIDIA RTX PRO 4000 Blackwell.
- Cabida en GPU de consumo: no confirmado; la variante small de YOLO sugiere que si, pero no se aporta medicion.
- Opciones de despliegue: libreria ultralytics (PyTorch), con carga mediante hf_hub_download y la clase YOLO; integracion con la API Myoma MAL a traves de MAL_DETECTOR_WEIGHTS. No se documentan exportaciones a ONNX, TensorRT, GGUF ni otros formatos.
- Latencia medida: 1.243 ms de preprocesado, 2.100 ms de inferencia y 0.589 ms de postprocesado por imagen a 640 pixeles en RTX PRO 4000 Blackwell (aproximadamente 3.9 ms totales).
- Throughput: no disponible de forma explicita.

## Comparativa con modelos similares

No se dispone de datos de otros detectores de fibromas uterinos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa de la misma categoria (detectores YOLO ajustados a una clase medica):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Beijuka/uterine-fibroid-yolo | no disponible (base yolo26s) | no aplica | AGPL-3.0 | Hugging Face, 0 descargas |
| Otros detectores de fibromas | no disponible | no aplica | no disponible | no disponible |
| YOLO base (yolo26s.pt) | no disponible | no aplica | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la propia model card lo declara como research use only; no esta validado para uso clinico ni diagnostico.
- Sesgo de dominio grave: las imagenes de test provienen del mismo hospital que las de entrenamiento y llevan calipers de sonografista incrustados en la imagen, por lo que las metricas son optimistas para ecografias sin calipers. El rendimiento en otros centros o equipos es desconocido.
- Especificidad no fiable: el calculo de especificidad se apoya en solo 2 imagenes de fondo, con 0 verdaderos negativos y 0 % de especificidad; el AUROC a nivel de imagen en validacion es de 0.252, lo que indica que la pregunta "hay fibroma?" no esta bien resuelta.
- Umbrales de IoU altos poco significativos: las anotaciones duplicadas del dataset coinciden a IoU 0.92-0.95, de modo que los AP por encima de 0.9 reflejan el limite de precision de las etiquetas, no del modelo.
- Una sola clase y una sola tarea: no distingue tipos de fibroma, no mide volumen ni caracteriza tejido; solo dibuja cajas.
- Conjunto de evaluacion pequeno: 134 imagenes de test, lo que produce intervalos de confianza amplios (por ejemplo, AP50-95 en test con IC del 95 % de 0.557 a 0.636).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados requiere analisis legal y, en la practica, liberar el codigo bajo la misma licencia.
- Riesgo de alucinacion en sentido figurado: puede generar falsos positivos (0.037 por imagen en test) y, mas relevante, omitir fibromas (6 falsos negativos en test), por lo que nunca debe sustituir la lectura de un profesional.
- Sin datos de sesgo demografico, etnico ni por tipo de ecografo; se desconoce su comportamiento en poblaciones distintas a la del conjunto original.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso independiente ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beijuka/uterine-fibroid-yolo
- Dataset: https://huggingface.co/datasets/Beijuka/uterine-fibroid-ultrasound-yolo
- Fuente de datos original (Yang 2023, Mendeley Data): DOI 10.17632/n2zcmcypgb.2
- Ultralytics (libreria y familia YOLO): https://github.com/ultralytics/ultralytics
