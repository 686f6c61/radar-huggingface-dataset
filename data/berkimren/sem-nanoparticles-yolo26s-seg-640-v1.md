# berkimren/sem-nanoparticles-yolo26s-seg-640-v1

## Resumen

sem-nanoparticles-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, afinado por el usuario berkimren para detectar y segmentar nanoparticulas en imagenes de microscopia electronica de barrido (SEM). Resuelve un problema especifico de ciencia de materiales: obtener poligonos por particula en imagenes de 1024x768 px con una unica clase ("nanoparticle"), tarea que habitualmente requiere anotacion manual experta.

El modelo parte de pesos preentrenados en COCO y se entrena a 640 px durante hasta 100 epocas en una sola GPU sobre el dataset berkimren/sem-nanoparticles-yoloseg (295 imagenes, 46.835 poligonos). Es relevante ahora porque publica una linea base reproducible y con licencia de pesos AGPL-3.0 para un dominio cientifico donde escasean modelos publicos de segmentacion de instancias, y porque el dataset de origen incluye 153 imagenes verificadas por expertos con doble anotacion ciega.

La arquitectura es una red neuronal convolucional YOLO de la familia YOLO26 en variante "S" (small) con rama de segmentacion; el tamano exacto de parametros, la longitud de contexto (no aplica) y los formatos de cuantizacion no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (variante small con rama de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato .pt) |
| Idiomas soportados | no disponible (modelo de vision, sin idiomas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch .pt (Ultralytics), archivo best.pt |

## Arquitectura y entrenamiento

Se trata de una red de deteccion y segmentacion de instancias de la familia YOLO26 de Ultralytics, en variante small ("S"), con resolucion de entrenamiento de 640 px. El modelo se inicializa desde pesos preentrenados en COCO y se afinado hasta 100 epocas en una unica GPU, con una sola clase objetivo ("nanoparticle"). No se documenta en la informacion proporcionada el numero exacto de tokens (no aplica) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

El dataset de entrenamiento, berkimren/sem-nanoparticles-yoloseg, contiene 295 imagenes de 1024x768 px con 46.835 poligonos, procedentes de la coleccion SEM de Aversa et al. (2018). De esas 295 imagenes, 153 estan verificadas por expertos mediante doble anotacion ciega con adjudicacion, y en 142 imagenes las predicciones del modelo se corrigieron en una unica pasada manual. Las mascaras de instancia de 16 bits se convirtieron a poligonos; 14 particulas demasiado pequenas para un poligono se excluyeron. El reparto train/val/test es 233 / 31 / 31, con val y test extraidos aleatoriamente solo de las imagenes verificadas por expertos. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de nanoparticulas en imagenes SEM con una unica clase ("nanoparticle"), devolviendo cajas y mascaras poligonales.
- Deteccion de objetos con puntuaciones de confianza, util para filtrar particulas por umbral.
- Inferencia a 640 px con el pipeline estandar de Ultralytics (`model.predict(..., imgsz=640)`).
- Integracion directa en Python mediante `huggingface_hub` y la libreria `ultralytics`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general fuera del dominio SEM, tool calling, agentes ni capacidades multilingues; es un modelo puramente de vision para segmentacion.
- No se documenta modo de razonamiento ni capacidades multimodales adicionales.

## Casos de uso

- Caracterizacion automatica de muestras SEM: contar y medir area, perimetro y distribucion de tamanos de nanoparticulas a partir de las mascaras generadas, sustituyendo el conteo manual en laboratorios de materiales.
- Control de calidad en sintesis de nanoparticulas: usar el recuento y la segmentacion por imagen para detectar lotes con aglomeracion o tamanos fuera de especificacion.
- Pre-etiquetado de nuevos datasets: emplear las predicciones del modelo como punto de partida y corregirlas en una sola pasada manual, tal como se hizo en 142 de las 295 imagenes del dataset.
- Analisis de series temporales de microscopia: procesar lotes de imagenes de 1024x768 px con la misma configuracion de inferencia (640 px) para comparar evolucion de muestras.
- Integracion en pipelines de investigacion reproducibles: el script de carga con `hf_hub_download` y `YOLO(...)` permite incrustar el modelo en notebooks y flujos de analisis de ciencia de materiales.
- Filtrado y priorizacion de imagenes: usar las puntuaciones de confianza (precision de caja del 93,1 %) para seleccionar imagenes con detecciones fiables antes de revision experta.
- Docencia y benchmarking de segmentacion de instancias en microscopia: servir como linea base YOLO26S-SEG reproducible con metricas publicadas para comparar con otros enfoques.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Metrica | Caja (box) | Mascara |
|---|---|---|
| mAP@50 | 66,4 % (0,66377) | 48,8 % |
| mAP@50-95 | 43,5 % (0,43502) | 20,8 % |
| Precision | 93,1 % | 72,5 % |
| Recall | 55,2 % | 42,5 % |

Por clase (nanoparticle):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nanoparticle | 66,7 % | 93,4 % | 55,6 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tratarse de un YOLO26S-SEG a 640 px, es esperable que quepa en GPU consumer, pero no se confirma con datos del autor.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar modelo.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria `ultralytics` en Python mediante `YOLO(...)` y `model.predict()`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni exportaciones a ONNX/TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de segmentacion de nanoparticulas en SEM con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad. No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Possart et al., 2026, DOI 10.5281/zenodo.23770920).
- El recall es bajo (55,2 % en cajas y 42,5 % en mascaras), por lo que el modelo omite una proporcion significativa de nanoparticulas; conviene no usarlo como unico metodo de conteo en contextos criticos.
- mAP@50-95 de mascara de 20,8 %: la calidad de los contornos poligonales es limitada, especialmente con umbrales de IoU estrictos.
- Se entrenó con una unica clase y sobre imagenes SEM de 1024x768 px de una coleccion concreta; la generalizacion a otros microscopios, aumentos o morfologias no esta evaluada.
- El dataset excluyo 14 particulas demasiado pequenas para poligono, por lo que el modelo no representa particulas de tamano minimo.
- El modelo no es verificado en benchmarks por terceros; las metricas son declaradas por el autor.
- Riesgo de alucinacion no aplica en sentido textual, pero si existe riesgo de falsos positivos y de segmentaciones imprecisas en imagenes fuera de dominio.
- No se documentan sesgos especificos ni limitaciones de idioma (modelo de vision).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sem-nanoparticles-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/sem-nanoparticles-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23770920
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sem-goruntulerinde-nanoparcacik-bolutleme-uzm-yolo26s-seg
