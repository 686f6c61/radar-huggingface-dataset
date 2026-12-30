# momererkoc/FabricVision

## Resumen

FabricVision es un modelo de segmentacion de instancias basado en YOLO26n que detecta y delimita con mascaras cinco tipos de defectos en imagenes de tejidos: marcas de aguja, hilo faltante, manchas de suciedad, manchas de aceite y agujeros. Lo desarrolla el usuario de Hugging Face momererkoc como fine-tuning del modelo Ultralytics/YOLO26 y se publica en formato PyTorch nativo para su carga directa con la libreria Ultralytics.

El modelo resuelve una tarea concreta de inspeccion automatica de calidad textil: no solo localiza una caja alrededor del defecto, sino que aporta la region exacta (mascara de segmentacion) para cada defecto detectado. Con un backbone de la familia YOLO26 en variante nano, esta pensado para inferencia ligera y despliegue en entornos con recursos limitados, aunque sus propios autores lo presentan como prototipo no validado para calidad en produccion.

Su relevancia actual es acotada: es un modelo muy reciente (publicado el 29 de diciembre de 2026), con cero descargas y cero likes, entrenado con una unica ejecucion sobre un unico dataset (FDSD). Es util como referencia de partida para proyectos de vision industrial y para replicar el pipeline de entrenamiento, pero no aporta datos sobre arquitectura interna ni sobre el modelo base YOLO26 mas alla de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics/YOLO26), tarea de segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrenamiento a 512 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan formatos ONNX/TensorRT/GGUF) |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (Python/PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura declarada es Ultralytics YOLO26 en variante nano (`yolo26n-seg.pt`), orientada a segmentacion de instancias con salida de mascaras y cajas. La model card no detalla el numero de parametros, las capas ni innovaciones concretas del backbone, por lo que la descripcion tecnica interna no esta disponible. Los pesos se distribuyen como un unico archivo `best.pt` cargable con `ultralytics.YOLO`.

El entrenamiento parti de `yolo26n-seg.pt` y se ejecuto durante 100 epocas con tamaño de imagen 512, batch 16, paciencia de parada temprana de 30 epocas, semilla 42 y cambios de aumento de datos `degrees=10` y `flipud=0.5`. Se documento con Ultralytics 8.4.38 y PyTorch 2.9.1. Los datos proceden del Fabric Defect Segmentation Dataset (FDSD), dividido en 929 imagenes de entrenamiento, 197 de validacion y 204 de test; el dataset no se incluye en el repositorio. No se documentan datos sobre pretraining adicional, tecnicas de RLHF/DPO (no aplicables a un modelo de vision) ni innovaciones tecnicas propias mas alla del fine-tuning.

## Capacidades

- Segmentacion de instancias sobre imagenes de tejido con cinco clases: `needle_mark` (marca de aguja), `yarn_missing` (hilo faltante), `dirty_spot` (mancha de suciedad), `oil_mark` (mancha de aceite) y `hole` (agujero).
- Deteccion con cajas delimitadoras (`result.boxes`) y salida de mascaras por instancia (`retina_masks=True` en el ejemplo de uso).
- Salida con puntuacion de confianza por deteccion, filtrable mediante el parametro `conf` (el ejemplo usa 0.25).
- Exportacion de la prediccion anotada a imagen mediante `result.save(...)`.
- Inferencia configurable en tamaño de entrada (`imgsz`), con 512 px como valor de entrenamiento.
- No se documentan capacidades de texto, razonamiento, agentes, tool calling, audio ni vision multimodal generativa: el modelo se limita a la tarea de segmentacion de defectos textiles.

## Casos de uso

- Inspeccion automatica en linea de produccion textil: integracion del `best.pt` en un pipeline que recibe fotogramas de camara y ejecuta `model.predict` a 512 px para detectar y segmentar agujeros, hilado faltante o manchas por metro de tejido.
- Clasificacion por gravedad de defectos: el modelo devuelve la clase (`hole`, `oil_mark`, `dirty_spot`, `yarn_missing`, `needle_mark`) y la confianza, permitiendo umbralizar y derivar la pieza a rechazo o revision humana segun la clase detectada.
- Medicion de area defectuosa: al disponer de mascaras de instancia, la union de mascaras permite calcular el porcentaje de superficie afectada por pieza, un dato que las cajas delimitadoras no aportan.
- Investigacion y prototipado en vision industrial: el modelo sirve como punto de partida para comparar backbone/tamaño de entrada o para reentrenar con otros tejidos, reutilizando el pipeline descrito en el repositorio de GitHub.
- Herramienta de anotacion asistida en procesos de etiquetado: las mascaras propuestas por el modelo pueden revisarse manualmente para acelerar la creacion de nuevos datasets de defectos.
- Demo docente o de laboratorio: el autor publica una aplicacion de demostracion y un notebook que permiten ejecutar el modelo sobre imagenes concretas sin montar infraestructura propia.
- Control de calidad en pequenos talleres: al ser un modelo nano, puede ejecutarse en una GPU de gama media o en un portatil con GPU, lo que lo hace viable para cubrir camaras en instalaciones pequenas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al split de test del dataset FDSD y son unicamente los del propio modelo, sin comparativas con otros modelos en la model card.

| Metrica | Precision | Recall | F1 | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| Mascara | 0.881 | 0.873 | 0.875 | 0.901 | 0.520 |
| Caja | 0.828 | 0.837 | 0.831 | 0.849 | 0.546 |

| Clase | Mask mAP50 | Mask mAP50-95 | Pixel IoU | Pixel Dice |
|---|---|---|---|---|
| `needle_mark` | 0.662 | 0.157 | 0.394 | 0.557 |
| `yarn_missing` | 0.929 | 0.563 | 0.699 | 0.785 |
| `dirty_spot` | 0.947 | 0.650 | 0.784 | 0.851 |
| `oil_mark` | 0.981 | 0.765 | 0.871 | 0.925 |
| `hole` | 0.987 | 0.466 | 0.717 | 0.827 |
| Overall | 0.901 | 0.520 | 0.703 | 0.796 |

Observacion: la diferencia entre mAP50 (0.901 en mascara) y mAP50-95 (0.520) indica que la localizacion a alta exigencia de IoU es debil, especialmente en `needle_mark` (0.157) y `hole` (0.466), pese a que `hole` obtiene el mejor mAP50 (0.987).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un YOLO26n-seg a 512 px, el requisito es bajo, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible; al ser variante nano, cualquier GPU con soporte CUDA es adecuada, incluidas tarjetas de consumo como RTX 3060, RTX 4070 o RTX 4090, pero el autor no documenta cifras concretas.
- Compatibilidad con GPU de consumo: previsible por el tamaño nano del modelo, sin datos de VRAM ni de consumo medidos.
- Opciones de despliegue: la unica documentada es la libreria Ultralytics con PyTorch (`ultralytics`, `huggingface_hub`); no se mencionan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, llama.cpp ni Ollama (no aplicables estos ultimos a un modelo de vision).
- Latencia y throughput: no disponibles; no se publican FPS ni tiempos por imagen.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo base declarado es Ultralytics/YOLO26 (`yolo26n-seg.pt`), pero no se ofrecen metricas de ese modelo base sobre el mismo dataset ni de alternativas como YOLOv8-seg o YOLO11-seg, por lo que no es posible construir una tabla comparativa con datos verificables.

| Modelo | Tamano | Contexto/entrada | Rendimiento en FDSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FabricVision | nano (YOLO26n-seg) | 512 px | mAP50 mascara 0.901; mAP50-95 0.520 | AGPL-3.0 | Hugging Face, 0 descargas |
| Ultralytics/YOLO26 | no disponible | no disponible | no disponible | AGPL-3.0 | repositorio Ultralytics |
| Alternativas YOLO-seg | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- `needle_mark` es la clase mas debil: mAP50 de mascara 0.662 y pixel IoU 0.394, con mAP50-95 de 0.157; conviene tratarla con umbrales mas estrictos o revision humana.
- Las metricas provienen de una unica ejecucion de entrenamiento sobre un unico dataset (FDSD); el autor advierte de que la calidad sera inferior con otros tejidos, camaras e iluminacion.
- El modelo se declara explicitamente como prototipo y no ha sido validado para control de calidad en produccion.
- No hay datos sobre sesgos en la informacion disponible, aunque el dominio de aplicacion es muy acotado (defectos textiles bajo condiciones de dataset).
- Riesgo de alucinacion/falsos positivos no documentado; con `conf=0.25` en el ejemplo de uso es previsible obtener detecciones espurias, pero no se publican tasas de falsos positivos.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a distribuir el codigo cumpliente bajo la misma licencia; es un caveat importante frente a licencias permisivas tipo MIT o Apache.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que puede indicar que los pesos no estan subidos o que el contenido es minimo; conviene verificar la disponibilidad real de `best.pt` antes de integrar.
- El dataset FDSD no esta incluido, por lo que no se puede reproducir el entrenamiento solo con el repositorio.
- No hay informacion sobre idiomas, cuantizacion ni exportacion a formatos de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momererkoc/FabricVision
- Codigo, demo app y notebook: https://github.com/momererkoc/FabricVision
- Modelo base: Ultralytics/YOLO26 (referenciado en los tags del modelo)
- Dataset Fabric Defect Segmentation Dataset (FDSD): https://doi.org/10.21227/bfz8-ks22
- Libreria de inferencia: https://github.com/ultralytics/ultralytics
