# berkimren/sem-nanoparticles-yolo11s-seg-640-v1

## Resumen

sem-nanoparticles-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para detectar y segmentar nanoparticulas en imagenes de microscopia electronica de barrido (SEM). El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas sobre una unica GPU, resolviendo una tarea binaria de una sola clase: identificar cada nanoparticula como instancia individual.

El problema que aborda es el analisis cuantitativo de muestras de materiales: contar y medir particulas en micrografias SEM requiere segmentacion por instancia, no solo deteccion por caja. El modelo se distribuye con la libreria ultralytics y ofrece pesos en formato PyTorch (.pt), con resultados de validacion declarados por el autor sobre un dataset propio disponible en Hugging Face.

Su relevancia radica en que es un baseline reproducible y ligeramente entrenado (la variante "s" de YOLO11, adecuada para GPU de gama media) para una tarea especifica de ciencia de materiales, acompanado de un dataset abierto con 295 imagenes y 46.835 poligonos, lo que facilita su evaluacion y posible reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, deteccion y segmentacion de instancias) |
| Parametros totales | No disponible (variante "s" de YOLO11-SEG; el autor no declara el numero exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada de entrenamiento 640 px |
| Tipos de cuantizacion | No disponible (se distribuyen pesos .pt; no se declaran exportaciones a ONNX, TensorRT ni cuantizaciones) |
| Idiomas soportados | No aplica (modelo de vision; sin idiomas declarados) |
| Licencia | AGPL-3.0 (pesos); uso comercial requiere licencia Enterprise de Ultralytics. Dataset de entrenamiento: CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, archivo `best.pt`), cargado via Ultralytics |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11S-SEG, la variante pequena de la familia de segmentacion de instancias de Ultralytics. Se trata de una arquitectura convolucional de deteccion y segmentacion en una sola etapa que predice simultaneamente cajas delimitadoras y mascaras de instancia por objeto. El entrenamiento parte de pesos preentrenados en COCO y se ajusta con entrada de 640 px durante hasta 100 epocas en una sola GPU.

Los datos provienen del dataset berkimren/sem-nanoparticles-yoloseg (CC BY 4.0), con 295 imagenes de 1024x768 px y 46.835 poligonos. Las imagenes proceden de la coleccion SEM de Aversa et al. (2018). De ellas, 153 tienen anotacion expert-verified (doble anotacion ciega con adjudicacion) y en 142 se corrigieron predicciones de modelo en una unica pasada manual. Las mascaras de instancia de 16 bits se convirtieron a poligonos, excluyendo 14 particulas demasiado pequenas para poligono. La division train/val/test se hizo aleatoriamente sobre las imagenes expert-verified con 233 / 31 / 31, tal como recomienda la fuente original (que no tiene split fijo). La tarea tiene una sola clase: nanoparticle. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de nanoparticulas en imagenes SEM, devolviendo mascaras y cajas delimitadoras por particula.
- Deteccion en una unica clase ("nanoparticle").
- Inferencia de una sola pasada (single-stage), apta para procesamiento por lotes de micrografias.
- Exportacion potencial a otros formatos de Ultralytics (no declarada en la model card).
- No soporta tool calling, agentes, razonamiento de multiples pasos ni capacidades multilingues; es un modelo puramente de vision.
- No tiene modo thinking ni capacidades de audio o texto.

## Casos de uso

- Conteo automatico de nanoparticulas en micrografias SEM: el modelo segmenta cada particula como instancia, permitiendo extraer numero de particulas por imagen de forma automatizada frente al conteo manual.
- Medicion de distribucion de tamanos: a partir de las mascaras de instancia se puede calcular area, diametro equivalente y forma de cada particula para estudios de sintesis de materiales.
- Control de calidad en produccion de nanomateriales: procesar lotes de imagenes SEM para detectar cambios en densidad o aglomeracion de particulas entre muestras.
- Analisis de cobertura superficial: la segmentacion por instancia permite estimar la fraccion de superficie ocupada por nanoparticulas en el sustrato.
- Preetiquetado asistido para nuevos datasets SEM: usar las predicciones como punto de partida para anotacion humana y acelerar la creacion de conjuntos de datos.
- Investigacion reproducible en ciencia de materiales: el modelo y el dataset asociado permiten comparar resultados con un baseline publico y documentado.
- Integracion en pipelines de analisis de imagen: al ser un modelo Ultralytics en PyTorch, se puede encadenar con scripts de analisis morfologico y visualizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el editor):

| Metrica | Caja (Box) | Mascara (Mask) |
|---|---|---|
| mAP@50 | 64.7% (0.64676) | 47.0% |
| mAP@50-95 | 42.3% (0.42345) | 20.6% |
| Precision | 91.9% | 68.9% |
| Recall | 55.1% | 41.6% |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nanoparticle | 64.5% | 92.7% | 55.3% |

El model-index oficial solo declara box mAP@50 = 0.64676 y box mAP@50-95 = 0.42345. Las metricas de mascara y por clase provienen de la tabla de la model card. No se han publicado comparaciones frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada por el autor. Para un modelo YOLO11s-seg a 640 px, la inferencia cabe holgadamente en GPU de 4-8 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible (el entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar modelo).
- Cabe en GPU de consumo: probablemente si para la variante YOLO11s-seg, pero no hay dato explicito del autor.
- Opciones de despliegue: carga via Ultralytics (`YOLO(...)` + `model.predict(imgsz=640)`); no se declaran exportaciones a TensorRT, ONNX ni despliegue con vLLM/TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada, ni de resultados de terceros para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto/Resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sem-nanoparticles-yolo11s-seg-640-v1 | No disponible (variante s) | 640 px | box mAP@50 64.7%; mask mAP@50 47.0% | AGPL-3.0 | Hugging Face |
| Alternativas (YOLOv8-SEG, Mask R-CNN, SAM) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Esto es un caveat importante para produccion.
- El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores (Possart et al., 2026) si se usa el modelo o los datos.
- El recall es bajo (55.1% en cajas, 41.6% en mascaras), lo que implica particulas no detectadas; el modelo tiene alta precision pero tiende a omitir instancias dificiles.
- La segmentacion de mascaras es sensiblemente peor que la deteccion por caja (mAP@50-95 de mascara 20.6% frente a 42.3% en cajas).
- Entrenado con una unica clase y sobre un dominio muy especifico (micrografias SEM de una coleccion concreta); puede no generalizar a otros microscopios, aumentos o tipos de particulas.
- El dataset tiene solo 295 imagenes, con 31 de validacion y 31 de test, por lo que las metricas tienen alta varianza.
- 142 de las 153 imagenes expert-verified tuvieron correcciones de predicciones de modelo en una sola pasada, lo que puede introducir sesgo hacia las predicciones originales del modelo.
- Se excluyeron 14 particulas demasiado pequenas para poligono, por lo que el modelo no esta disenado para detectar particulas por debajo de ese umbral.
- No se han publicado resultados de benchmarks externos ni verificacion independiente de las metricas.
- Riesgo de alucinacion en el sentido de falsos positivos o mascaras imprecisas en imagenes fuera de distribucion; el autor reporta alta precision, pero no hay evaluacion de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sem-nanoparticles-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/sem-nanoparticles-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23770920
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/sem-goruntulerinde-nanoparcacik-bolutleme-uzm-yolo11s-seg
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
