# LibreYOLO/LibreYOLO26xl-pose

## Resumen
LibreYOLO26xl-pose es un modelo de deteccion de puntos clave (pose estimation) de tipo YOLO, desarrollado por LibreYOLO dentro de la familia LibreYOLO26. Su tarea es localizar personas y los 17 keypoints del esqueleto COCO en cada una, trabajando sobre entradas de 640 x 640 pixeles con un coste de 175,3 GFLOPs y una latencia declarada de 14,09 ms en una GPU Tesla T4. Se trata de la variante extra large (xl) de la tarea pose y alcanza un Keypoint mAP 50:95 de 72,38 en COCO val2017, el resultado mas alto de la familia segun los datos declarados por el autor.

El modelo se obtiene por fine-tuning del detector LibreYOLO26xl (a su vez derivado de un pipeline de preentrenamiento sobre Objects365 v2 y COCO train2017) y se distribuye con pesos en formato PyTorch (.pt) y licencia Apache 2.0. Su relevancia practica radica en un equilibrio extremo entre precision y coste computacional: ofrece precision de keypoints cercana al estado del arte en modelos de un solo disparo, con una latencia lo bastante baja para flujos en tiempo real sobre hardware de inferencia modesto si se compara con backbones de mayor coste. La libreria oficial, libreyolo a partir de la version 1.10.0, permite cargar el modelo con una unica linea y ejecutar inferencia con descarga automatica de pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia LibreYOLO26) para deteccion de keypoints, con backbone HGNetv2 heredado de D-FINE |
| Parametros totales | 59,99 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de 640 x 640 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); archivo `LibreYOLO26xl-pose.pt` de 242,8 MB, SHA-256 `3f24391fd8ea17a66fe6e4f92e0bf23c3120712445a69` |
| Coste computacional | 175,3 GFLOPs |
| Dataset de evaluacion | COCO val2017 |
| Resolucion de entrada | 640 x 640 |
| Repositorio | 0,5 GB en Hugging Face |
| Libreria | libreyolo (>= 1.10.0) |

## Arquitectura y entrenamiento
La arquitectura es un detector de un solo disparo de la familia YOLO, orientado a la tarea de keypoint detection y afinado para predecir 17 puntos clave del esqueleto COCO por instancia de persona sobre imagenes de 640 x 640. El backbone procede de HGNetv2, tomado del checkpoint de D-FINE sobre Objects365 (`dfine_x_obj365.pth`), que a su vez partio de pesos de PaddleClas entrenados en ImageNet. Sobre ese backbone se construye el detector completo y, posteriormente, una cabeza de pose ajustada para la prediccion de keypoints.

La cadena de entrenamiento documentada por el autor tiene cuatro etapas: (1) el backbone HGNetv2 arranca desde el checkpoint de D-FINE en Objects365; (2) el detector completo se entrena sobre Objects365 v2, generando LibreYOLO26xl-obj365; (3) se afina sobre COCO train2017, originando LibreYOLO26xl; y (4) ese detector se afina de nuevo sobre COCO train2017 para la tarea de pose, produciendo este LibreYOLO26xl-pose. El modelo base declarado es LibreYOLO/LibreYOLO26xl con relacion de fine-tuning. No se detallan en la informacion disponible el numero total de tokens ni composicion exacta del dataset mas alla de los identificados, ni el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision). Tampoco se documentan innovaciones especificas como atencion lineal o decodificacion especulativa.

## Capacidades
- Deteccion de personas junto con los 17 keypoints del esqueleto COCO por cada instancia detectada.
- Estimacion de pose en imagenes de 640 x 640 con 175,3 GFLOPs y 59,99 M de parametros.
- Inferencia de baja latencia (14,09 ms en T4) lo que habilita uso en tiempo real.
- Salida orientada a pipeline `keypoint-detection`, compatible con la libreria libreyolo.
- Soporte de API de alto nivel via `LibreYOLO("LibreYOLO26xl-pose.pt")` con llamada directa sobre una imagen y guardado de resultados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni vision general fuera de la tarea de pose; no es un modelo multimodal ni de lenguaje.

## Casos de uso
- Analisis de video deportivo en tiempo real: el modelo estima las 17 articulaciones COCO por persona a 640 x 640 y 14,09 ms por imagen en T4, lo que permite procesar flujos de video y calcularmetricas de movimiento o postura sin GPU de gama alta.
- Fitness y rehabilitacion con seguimiento postural: a partir de los keypoints detectados se pueden medir angulos articulares y detectar posturas incorrectas en sesiones guiadas; la precision de 72,38 mAP de keypoints da margen para seguimiento fiable de posiciones corporales.
- Robótica y brazos colaborativos: la salida de puntos clave del esqueleto permite inferir la postura de operarios en el entorno de trabajo y activar paradas de seguridad; la baja latencia en T4 hace viable el bucle de control en tiempo real.
- Interaccion persona-computadora: control gestual o seguimiento de pose sin marcadores para aplicaciones de escritorio y kioscos, cargando el modelo una sola vez con libreyolo y ejecutando inferencia por frame.
- Analisis forense y de seguridad: deteccion y reconstruccion de posturas en grabaciones, con el respaldo de una licencia Apache 2.0 que permite su integracion en productos comerciales sin obligacion de compartir codigo propietario.
- Automatizacion de etiquetado de datasets de pose: usar el modelo como preanotador para generar esqueletos iniciales sobre imagenes propias, reduciendo el coste manual antes de reentrenar o afinar variantes mas pequenas de la familia (n-pose, s-pose, m-pose, l-pose).
- Monitorizacion de espacios publicos (contaje y postura): combinando la deteccion de personas y sus 17 keypoints se pueden construir contadores y analiticas de ocupacion con un modelo de 59,99 M de parametros.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados) sobre COCO val2017 en la tarea de keypoint-detection. Se comparan las cinco variantes de la familia LibreYOLO26-pose.

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,38 (declarado 72,4) | 59,99 | 175,3 | 14,09 |

No se han publicado resultados de benchmarks en la informacion disponible para otras metricas (por ejemplo mAP de deteccion de personas, OKS por articulacion o latencia en GPU distintas de T4).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en los 59,99 M de parametros y el archivo de 242,8 MB en .pt, el modelo es pequeno para los estandares actuales de vision, pero no se publica una cifra oficial de VRAM.
- GPU recomendadas por el autor: Tesla T4, con latencia declarada de 14,09 ms por inferencia a 640 x 640. No se publican mediciones para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: si, dado el numero de parametros (59,99 M) y el archivo de pesos de 242,8 MB; no se detalla el consumo exacto en modelos concretos de consumo.
- Opciones de despliegue documentadas: libreria libreyolo (pip install -U libreyolo, version >= 1.10.0) con carga directa del archivo .pt y descarga automatica de pesos al primer uso. No se documentan en la informacion disponible despliegues con vLLM, llama.cpp, Ollama, TGI ni motores equivalentes.
- Latencia y throughput: 14,09 ms por imagen en T4 (metricas del autor, no verificadas). No se publica throughput en imagenes por segundo para otras GPU.

## Comparativa con modelos similares
No se ha proporcionado informacion sobre modelos externos comparables (por ejemplo variantes de pose detection de otras familias YOLO). La comparativa disponible se limita a las variantes de la propia familia LibreYOLO26-pose:

| Modelo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 | Apache 2.0 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 | Apache 2.0 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 | Apache 2.0 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 | Apache 2.0 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 | Apache 2.0 |

Frente a n-pose, xl-pose mejora 15,48 puntos de mAP de keypoints a cambio de multiplicar por aproximadamente 13,7 los parametros y por 18 los FLOPs. Frente a l-pose, la ganancia es de 1,28 puntos de mAP a cambio de un 65 % mas de parametros y un 76,7 % mas de FLOPs y de tiempo por imagen en T4 (de 8,82 a 14,09 ms). Estos intercambios son los datos que permiten situar xl-pose como la variante orientada a precision maxima dentro de la familia. Comparativas con modelos de otras familias: no disponible.

## Limitaciones y advertencias
- Modelo de vision especializado en pose humana: no procesa texto, no razona ni genera codigo; no debe emplearse fuera de la tarea de deteccion de keypoints.
- Los resultados de mAP 50:95 (72,38) estan declarados por el autor en el model-index con `verified: false`; conviene reproducirlos antes de basar decisiones de produccion en ellos.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar entrenado sobre COCO train2017 (datos con distribucion y anotacion sesgadas hacia escenas y poses frecuentes en el dataset), cabe esperar peor precision en poses atipicas, oclusiones severas, personas pequenas o dominios visuales alejados de COCO.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero la deteccion de keypoints en poses ambiguas u ocluidas puede producir predicciones con confianza artificialmente alta; se recomienda umbralizacion y validacion especifica.
- Limitaciones de idioma: no aplica; el modelo no procesa idioma.
- Restriccion de licencia: pesos bajo Apache 2.0, uso comercial permitido con atribucion y cumplimiento de la licencia; las atribuciones a trabajos previos estan en el archivo NOTICE del repositorio.
- Entrada fija a 640 x 640: los resultados declarados corresponden a esa resolucion; el rendimiento con otras resoluciones no esta documentado.
- No se publican cifras de consumo de VRAM, throughput ni soporte de motores de despliegue como vLLM o llama.cpp; cualquier estimacion para produccion debe medirse en el hardware objetivo.
- Aviso de la model card: el contenido textual y los enlaces de la card son material informativo del autor y no deben interpretarse como instrucciones para el lector.

## Enlaces
- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint de backbone D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Licencia Apache 2.0: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose/blob/main/LICENSE
- Variantes de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose, https://huggingface.co/LibreYOLO/LibreYOLO26s-pose, https://huggingface.co/LibreYOLO/LibreYOLO26m-pose, https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
