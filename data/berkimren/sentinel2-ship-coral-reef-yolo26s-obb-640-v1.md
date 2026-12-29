# berkimren/sentinel2-ship-coral-reef-yolo26s-obb-640-v1

## Resumen

sentinel2-ship-coral-reef-yolo26s-obb-640-v1 es un detector de objetos basado en Ultralytics YOLO26S-OBB, en su variante con cajas orientadas (oriented bounding boxes), entrenado para localizar barcos en imagenes Sentinel-2 de zonas de arrecifes de coral. Lo publica el usuario berkimren en Hugging Face como linea base ("baseline") de una sola clase ("ship"), partiendo de pesos preentrenados en COCO y entrenado hasta 100 epocas a 640 px sobre una unica GPU.

El modelo resuelve la localizacion de embarcaciones de muy pocos pixeles en imagenes satelitales multiespectrales de resolucion moderada, un escenario dificil por la escala del objeto y por la variabilidad del fondo marino. Es relevante como referencia reproducible: el autor incluye el dataset asociado, el split agrupado por localizacion y las metricas de validacion, de modo que cualquier mejora posterior puede medirse contra este punto de partida.

Los resultados publicados son bajos de forma explicita: mAP@50 de 23,43 % y mAP@50-95 de 6,01 %. La model card advierte de que debe tratarse como modelo base y no como un detector terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-OBB (Ultralytics YOLO26, variante small, cabezal de cajas orientadas OBB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (Ultralytics, PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 de Ultralytics en su variante S con cabezal OBB, que predice cajas delimitadoras rotadas en lugar de rectangulares, adecuado para embarcaciones cuya orientacion no coincide con los ejes de la imagen. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una sola GPU. No se informa de tecnicas adicionales como decodificacion especulativa ni de stages de alineamiento tipo RLHF, propios de modelos de lenguaje y no aplicables aqui.

Los datos de entrenamiento provienen del dataset berkimren/sentinel2-ship-coral-reef-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.19680213): 719 tiles Sentinel-2 en color verdadero, en su mayoria de 512x512 px, con 2.269 poligonos y una unica clase (ship). El autor fusiono los tiles RGB de entrenamiento y validacion del trabajo original con el primer conjunto de test, excluyendo las copias en falso color de las mismas ubicaciones, y genero un split nuevo que mantiene juntos todos los tiles de una misma localizacion (527 / 87 / 105). Por ese motivo los resultados no son directamente comparables con los del articulo original. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos con cajas orientadas (OBB) sobre imagenes satelitales Sentinel-2 en color verdadero.
- Una unica clase detectada: embarcaciones ("ship").
- Salida compatible con la API de Ultralytics (`model.predict`), con visualizacion mediante `results[0].show()`.
- Entrada de imagen fija con `imgsz=640` segun el ejemplo de uso publicado.
- No se documentan capacidades de segmentacion de instancias, vision-lenguaje, tool calling, agentes ni multilingues: es un detector puro.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Linea base de investigacion en deteccion de barcos: sirve como punto de referencia reproducible (mAP@50 de 23,4 %) para medir mejoras con el mismo split agrupado por localizacion.
- Monitorizacion maritima en areas protegidas: aplicar el modelo sobre tiles Sentinel-2 de arrecifes para localizar embarcaciones y priorizar revisiones humanas en zonas sensibles.
- Filtrado previo (pre-screening) de escenas: usar las detecciones, aunque ruidosas, para reducir el numero de imagenes que un analista debe inspeccionar manualmente.
- Prototipado de pipelines geoespaciales: integrar el `.pt` en scripts con la libreria Ultralytics para validar el flujo de descarga del repositorio, inferencia a 640 px y exportacion de detecciones a formatos SIG.
- Deteccion de trafico maritimo en series temporales: procesar mosaicos repetidos de una misma zona y comparar detecciones entre fechas para detectar presencia persistente de embarcaciones.
- Apoyo a tareas de defensa y vigilancia costera: el modelo esta etiquetado con la etiqueta "defense"; puede emplearse como componente experimental de sistemas de alerta, siempre con validacion humana y respetando la licencia.
- Evaluacion de la utilidad de bandas espectrales: al derivar del estudio sobre bandas Sentinel-2 en entornos de arrecife, permite replicar experimentos con distintos preprocesados de imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset "Ship segmentation in Sentinel-2 imagery around coral reefs (1 class)":

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,23433 (23,4 %) |
| box mAP@50-95 | 0,06005 (6,0 %) |
| Precision | 41,1 % |
| Recall | 27,2 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| ship | 23,5 % | 41,1 % | 27,3 % |

No se han publicado otros resultados de benchmarks en la informacion disponible, ni comparativas con modelos alternativos por parte del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el tamano de la variante S y la resolucion de 640 px, es un modelo ligero; el autor indica que el entrenamiento se hizo en una unica GPU, sin detallar el modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento y la inferencia a 640 px son compatibles con GPU consumer de gama media-alta, aunque no se documenta ningun modelo concreto.
- Cabe en GPU consumer: previsiblemente si, al tratarse de YOLO26S y una unica GPU de entrenamiento, pero el dato no esta confirmado en la model card.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `hf_hub_download` y `YOLO(...).predict(...)`. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos alternativos en la informacion disponible. La model card no incluye comparativa con otros detectores de barcos en Sentinel-2 ni con el trabajo original de Hong (2026), cuyos resultados no son directamente comparables por el cambio de split.

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentinel2-ship-coral-reef-yolo26s-obb-640-v1 | no disponible | 640 px | mAP@50 23,4 % | AGPL-3.0 | Hugging Face (berkimren) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: mAP@50 de 23,4 % y mAP@50-95 de 6,0 %, con recall del 27,2 %. El propio autor lo califica como baseline y no como detector terminado.
- Los barcos ocupan solo unos pocos pixeles en Sentinel-2; la model card recomienda entrenamiento a mayor resolucion para mejorar.
- El split agrupado por localizacion (527 / 87 / 105) impide comparar directamente con las cifras del articulo original.
- Entrenado solo con tiles RGB en color verdadero; no se incluyen las imagenes en falso color, por lo que no hay evidencia de comportamiento con otras combinaciones de bandas.
- Una unica clase y un unico dominio (arrecifes de coral en Sentinel-2): no esta validado en otros entornos maritimos ni en otras misiones de satelite.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Hong, X., 2026, Zenodo DOI 10.5281/zenodo.19680213).
- Metricas marcadas como no verificadas en el model-index; no hay validacion independiente.
- Repositorio recien creado (29 de diciembre de 2026), con 0 descargas y 0 likes: sin evidencia de uso en produccion.
- No se documentan sesgos, comportamiento fuera de dominio ni riesgos de alucinacion (no aplica a un detector), pero la tasa de falsos positivos derivada de una precision del 41,1 % exige revision humana en cualquier aplicacion sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sentinel2-ship-coral-reef-yolo26s-obb-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sentinel2-ship-coral-reef-yoloseg
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.19680213
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sentinel-2-uydu-goruntulerinde-gemi-bolutleme-yolo26s-obb
