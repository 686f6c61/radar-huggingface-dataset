# kenantabak/yolo26s-wildfire-smoke-early-detection-tr

## Resumen

El modelo `yolo26s-wildfire-smoke-early-detection-tr` es un detector de objetos de una sola clase (`smoke`) entrenado para la identificacion temprana de columnas de humo asociadas a incendios forestales. Lo desarrolla Kenan Tabak dentro de la plataforma turca EVREN (SSYZ) y se distribuye en Hugging Face con licencia CC BY 4.0. Emplea la arquitectura `yolo26s` (Ultralytics YOLO26 Small), una familia de detectores en tiempo real orientada a despliegue en dispositivos con recursos limitados.

El modelo resuelve un problema operativo concreto: la vigilancia automatica de torres forestales, camaras IP rurales y drones para detectar humo en fase incipiente, antes de que el fuego sea visible o se propague. Con un peso de 18,5 MB y entrada de 640x640 px, esta pensado para inferencia en tiempo real sobre flujos de video, no para analisis por lotes de alta precision.

Es relevante ahora por dos motivos: por un lado, la disponibilidad de pesos en PyTorch, ONNX y TFLite facilita su integracion tanto en servidores como en dispositivos de borde; por otro, el autor declara metricas de validacion de 93,96 % mAP@50 y 90,00 % F1 sobre un conjunto de validacion de una unica clase, lo que lo hace directamente evaluable para pilotos de prevencion de incendios. Conviene senalar que las metricas no estan verificadas de forma independiente y que el mAP@50-95 declarado en el model-index aparece como 0,00, en contradiccion con el 53,05 % que figura en el README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 Small (`yolo26s`, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 px) |
| Tipos de cuantizacion | no especificados por el autor; exportacion a ONNX y TFLite habilitada |
| Idiomas soportados | tr, en (etiquetas y documentacion) |
| Licencia | CC BY 4.0 (pesos); framework Ultralytics AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`best.onnx`), TFLite (`best.tflite`) |
| Clases | 1 (`smoke`) |
| Resolucion de entrada | 640 x 640 px |
| Tamano de pesos | 18,5 MB |
| Epocas de entrenamiento | 50 |
| Coste de entrenamiento | 0,058 GPU-horas (1x NVIDIA H200 / A100) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26 Small, un detector de objetos de la familia Ultralytics que sigue el paradigma de deteccion en una sola etapa: un backbone convolucional extrae caracteristicas multiescala, un neck agrega informacion y una cabeza de deteccion predice cajas y clases directamente en una pasada. La entrada se fija a 640x640 px y la salida es un conjunto de cajas con clase `smoke` y puntuacion de confianza. No se dispone de informacion detallada sobre el numero de capas, el numero de parametros ni las innovaciones especificas de la variante `yolo26s` en la documentacion proporcionada.

El entrenamiento se realizo sobre el conjunto `Orman Yangını Dumanı Tespiti (1 Clase)` (version 1.0) de la plataforma EVREN, catalogado como Grade A (100/100). Se ejecutaron 50 epocas con optimizador automatico, programacion de learning rate coseno y precision mixta (AMP) activada, en 0,058 GPU-horas sobre una NVIDIA H200 o A100. No se documenta el numero de imagenes del dataset, la composicion del mismo, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino desde pesos preentrenados. Tampoco se menciona RLHF ni DPO, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos de una unica clase: identifica columnas de humo (`smoke`) en imagenes y fotogramas de video.
- Inferencia en tiempo real: el tamano reducido (18,5 MB) y la resolucion 640x640 permiten procesar flujos de camara con baja latencia en GPU de consumo.
- Despliegue multiplataforma: exportacion a PyTorch, ONNX y TFLite, lo que habilita ejecucion en servidores, navegadores y dispositivos de borde.
- Integracion con el ecosistema Ultralytics: API Python y CLI estandar (`YOLO(...).predict(...)`), con parametros de confianza, IoU y guardado de resultados.
- Capacidades multilingues limitadas a etiquetas y documentacion en turco e ingles; no procesa texto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision multimodal ni audio. Es exclusivamente un detector visual de una clase.

## Casos de uso

- Vigilancia en torres forestales: el modelo se integra en el circuito de camaras de una torre y dispara alertas cuando la confianza de deteccion de humo supera un umbral (por ejemplo, 0,25), permitiendo revision humana temprana antes de que el fuego se propague.
- Monitorizacion con drones: al ser un modelo pequeno exportable a ONNX o TFLite, puede ejecutarse a bordo de un dron o en una estacion base para analizar fotogramas en vuelo y geolocalizar la columna de humo.
- Camaras IP rurales de bajo coste: la version TFLite permite desplegar el detector en dispositivos con recursos limitados (Raspberry Pi con acelerador, moviles) para vigilancia continua sin depender de la nube.
- Pre-filtrado en pipelines de emergencias: el modelo actua como primera etapa que descarta el 99 % de fotogramas sin humo, reduciendo el coste de modelos mas pesados o de la revision humana en un centro de coordinacion.
- Investigacion en vision artificial aplicada a desastres: sirve como linea base reproducible (pesos, dataset y configuracion publicados) para comparar detectores de humo y para estudiar tecnicas de aumento de datos en escenarios de baja prevalencia.
- Generacion de alertas tempranas en sistemas de proteccion civil: combinado con reglas de negocio (persistencia de la deteccion durante N fotogramas, zona geografica, hora del dia), puede alimentar un sistema de notificacion a brigadas forestales.
- Analisis forense posterior: procesamiento por lotes de grabaciones de camaras para localizar el primer fotograma con humo y reconstruir la evolucion del incidente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). El model-index oficial solo incluye mAP@50, mAP@50-95 y F1; el resto de metricas proviene de la tabla del README.

| Metrica | Valor declarado |
|---|---|
| mAP@50 | 93,96 % |
| mAP@50-95 | 53,05 % (README) / 0,00 % (model-index) |
| Precision | 89,84 % |
| Recall | 90,22 % |
| F1 | 90,00 % |
| AP@50 clase `smoke` | 93,99 % |
| Precision clase `smoke` | 89,126 % |
| Recall clase `smoke` | 90,17 % |
| Mejor epoca | 50 / 50 |

No se han publicado comparaciones con otros detectores de humo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos a 640x640; el peso del modelo es de 18,5 MB, por lo que la mayor parte del consumo proviene de las activaciones intermedias.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Para entrenamiento o ajuste fino, el autor uso una NVIDIA H200 o A100, aunque el coste declarado (0,058 GPU-horas) sugiere que una RTX 4090 o incluso una RTX 3060 serian suficientes para reentrenar.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en aceleradores integrados tipo Apple Silicon (via Core ML, no documentado por el autor).
- Despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorFlow Lite, y previsiblemente TensorRT y OpenVINO mediante exportacion estandar de Ultralytics. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles. La model card no publica mediciones de FPS ni de latencia por fotograma.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor frente a otros detectores de humo. Como referencia cualitativa de la familia:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo26s-wildfire-smoke-early-detection-tr | no disponible | 640x640 px | CC BY 4.0 (pesos) / AGPL-3.0 (framework) | Hugging Face |
| YOLO11s (Ultralytics, generico) | no disponible en la informacion | 640x640 px | AGPL-3.0 | GitHub / Ultralytics |
| Detectores de humo academicos (p. ej. basados en Faster R-CNN) | no disponible | variable | variable | variable |

La comparativa detallada con alternativas de la misma categoria (detectores especializados en humo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Metricas no verificadas: el autor marca explicitamente `verified: false` en el model-index y existe una discrepancia entre el mAP@50-95 del model-index (0,00) y el del README (53,05). Cualquier evaluacion en produccion debe realizarse con un conjunto de validacion propio.
- Una sola clase: el modelo solo detecta `smoke`; no distingue humo de incendio forestal de otras fuentes de humo (industriales, niebla, nubes bajas, polvo), lo que puede generar falsos positivos en escenarios reales.
- Dataset no documentado: no se especifica el numero de imagenes, la procedencia geografica, las condiciones de iluminacion ni la diversidad de escenarios. El rendimiento fuera de la distribucion de entrenamiento (nocturno, lluvia, angulos cenitales de dron) es desconocido.
- Riesgo de alucinacion: como todo detector, puede producir cajas espurias con alta confianza en texturas que se parecen al humo (vegetacion, sombras, artefactos de compresion). Se recomienda umbral de confianza conservador y validacion por persistencia temporal.
- Licencia: los pesos son CC BY 4.0, lo que permite uso comercial con atribucion. Sin embargo, el framework Ultralytics es AGPL-3.0, lo que puede imponer obligaciones adicionales si se redistribuye el codigo de inferencia o se ofrece como servicio. Revisar con asesoria legal antes de un despliegue comercial cerrado.
- Idiomas: la documentacion esta en turco e ingles; las etiquetas de clase estan en turco (`smoke` como nombre de clase). No hay soporte para otros idiomas en la interfaz.
- Sin garantias de produccion: no se documentan pruebas de robustez, adversarios, ni monitorizacion de deriva. Para uso critico (proteccion civil) debe acompanarse de validacion humana y de un plan de contingencia.
- Fecha de creacion futura: el repositorio figura creado en 2026-11-21, lo que sugiere que los metadatos pueden ser inconsistentes o que se trata de un modelo reciente con poca validacion externa (195 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26s-wildfire-smoke-early-detection-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/orman-yangini-dumani-tespiti
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/orman-yangini-dumani-tespiti-1-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision de EVREN en Hugging Face: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
