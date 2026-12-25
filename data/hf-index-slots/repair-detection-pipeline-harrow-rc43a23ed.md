# hf-index-slots/repair-detection-pipeline-harrow-rc43a23ed

## Resumen

Harrow Seed Trials es un pipeline de deteccion de marcadores de parcelas de ensayo, distribuido en el repositorio `hf-index-slots/repair-detection-pipeline-harrow-rc43a23ed` bajo el autor `hf-index-slots`. El modelo detecta marcadores pintados en fotografias de parcelas tomadas a mano (control, tratado, muestra de suelo, fila de borde, regado y dano por plagas) y los devuelve como cajas delimitadoras con etiqueta y puntuacion de confianza.

Tecnicamente no es un modelo de lenguaje: es un detector de rejilla (grid detector) de tipo convolutional con zancada 8 sobre una entrada de tamano fijo. Por cada celda de la rejilla predice un logit de objectness, una softmax de clase y un desplazamiento y tamano de caja. El entrenamiento se realiza con `train.py` a partir de un directorio con imagenes, `labels.jsonl` y `classes.json`, y la inferencia con `predict.py`, que escribe un JSONL con una linea por imagen.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el pipeline no esta declarado y no hay licencia, idiomas ni parametros publicados. Su relevancia es acotada: es una utilidad de vision por computador para digitalizar el etiquetado de ensayos agronomicos, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de rejilla convolutional (grid detector), zancada 8 sobre entrada de tamano fijo; salida por celda de objectness, softmax de clase y offsets/tamano de caja |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), acompanado de `config.json` y `classes.json` |

## Arquitectura y entrenamiento

El detector opera sobre una rejilla de zancada 8 a un tamano de entrada fijo definido en `config.json`. Para cada celda emite tres cabezas: un logit de objectness, una distribucion softmax sobre las clases de marcador y una regresion de desplazamiento y tamano de caja. Las imagenes se preprocesan con letterboxing (se preserva la relacion de aspecto y se rellena con el color de fondo de la imagen) hasta el tamano de entrada, y las cajas se reescalan de vuelta a pixeles de la imagen original.

El entrenamiento se lanza con `train.py --data <dir with images/ + labels.jsonl + classes.json> --out <model dir>`, que genera `model.pt`, `config.json` y `classes.json`. No se publican el numero de imagenes de entrenamiento, la composicion del dataset, la funcion de perdida ni si se aplico ajuste fino o aumentado de datos. Tampoco hay informacion sobre inicializacion desde pesos preentrenados.

Las clases de marcador documentadas son: control, tratado, muestra de suelo, fila de borde, regado y dano por plagas. La salida de inferencia es un JSONL con el formato `{"id": <file stem>, "detections": [{"label": ..., "score": ..., "box": [x, y, w, h]}]}`, con las cajas en pixeles de la imagen original y convencion de esquina superior izquierda, igual que en `labels.jsonl`.

## Capacidades

- Deteccion de objetos en imagenes: localiza marcadores de parcela y los devuelve como cajas `[x, y, w, h]`.
- Clasificacion por marcador: etiqueta cada deteccion con una de las clases definidas en `classes.json` (control, tratado, muestra de suelo, fila de borde, regado, dano por plagas).
- Puntuacion de confianza por deteccion mediante el logit de objectness y la softmax de clase.
- Entrenamiento desde cero o reentrenamiento sobre un dataset propio en formato `images/` + `labels.jsonl` + `classes.json`.
- Manejo de relaciones de aspecto arbitrarias mediante letterboxing y remapeo de cajas a la imagen original.
- Procesamiento por lotes de directorios de imagenes `*.png` con salida JSONL.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general fuera de la tarea de deteccion.

## Casos de uso

- Inventario de ensayos agronomicos: procesar lotes de fotografias tomadas a mano con `predict.py` y obtener un JSONL con las cajas y etiquetas de cada marcador, util para reconstruir el mapa de parcelas sin anotacion manual.
- Control de calidad del etiquetado fisico: contrastar las detecciones sobre las clases esperadas para detectar parcelas sin marcador visible o con marcador de clase incorrecta antes de la campana.
- Digitalizacion de cuadernos de campo historicos: aplicar el detector a archivos de fotos archivadas y poblar una base de datos con clase, posicion y confianza por parcela.
- Monitorizacion de daño por plagas: usar la clase de dano por plagas y su score para priorizar visualmente que parcelas requieren inspeccion humana.
- Segmentacion en campo de tratamientos: separar en la imagen las parcelas tratadas, control, regadas y filas de borde para generar recortes por tratamiento que alimenten etapas posteriores de analisis.
- Reentrenamiento con clases propias: sustituir `classes.json` y `labels.jsonl` para adaptar el detector a nuevos codigos de marcador o a otros cultivos, reutilizando el pipeline `train.py`/`predict.py`.
- Integracion en aplicaciones moviles: el formato de salida JSONL y el peso unico `model.pt` facilitan el despliegue en un servicio de inferencia que reciba imagenes de la app de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del `input_size` y de la anchura de las capas, no publicados en `config.json` ni en la model card.
- GPU recomendadas: no disponible. Al tratarse de un detector de rejilla con cabeza densa por celda, es esperable que funcione en GPU consumer de gama media, pero no hay datos para confirmarlo.
- Compatibilidad con GPU consumer: no disponible; no se indica si soporta ejecucion en CPU.
- Opciones de despliegue: inferencia nativa con `predict.py` sobre PyTorch (`model.pt`); no se documenta exportacion a ONNX, TensorRT, GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI (son herramientas de LLM y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harrow Seed Trials marker detector | Detector de rejilla (grid detector) | no disponible | Tamano fijo configurable | no disponible | Solo `train.py` / `predict.py` en el repositorio |
| YOLOv8 / YOLO11 (detector generico) | Detector de una etapa con anclas libres | 3M-68M segun variante | 640x640 tipico | AGPL-3.0 / licencia comercial Ultralytics | Paquetes y pesos publicos |
| Faster R-CNN (detector generico) | Detector de dos etapas | ~41M (ResNet-50 FPN) | Variable | Apache-2.0 en implementaciones de referencia | Pesos publicos |
| DETR / RT-DETR | Transformer de deteccion | 22M-200M | 640x640 tipico | Apache-2.0 en las versiones de referencia | Pesos publicos |

Nota: la comparativa se ofrece por categoria de tarea, porque no se han publicado los parametros, el dataset ni metricas del detector de Harrow Seed Trials que permitan una comparacion numerica. Los modelos genericos son alternativas de la misma tarea de deteccion, no modelos intercambiables sin reentrenamiento.

## Limitaciones y advertencias

- No hay licencia declarada en el repositorio, por lo que no se puede asumir permiso de uso comercial ni de redistribucion de `model.pt`.
- No se publican parametros, tamano de entrada, dataset de entrenamiento ni metricas (mAP, precision, recall), lo que impide evaluar su calidad antes de entrenar y validar.
- El detector asume fotos tomadas a mano con marcadores pintados de las clases declaradas en `classes.json`; fuera de ese dominio (otras vistas, otros marcadores, condiciones de luz distintas) no hay garantia de funcionamiento.
- Al ser un detector de rejilla de zancada 8, los objetos muy pequenos o solapados son propensos a no detectarse o a fusionarse; no se documenta NMS ni umbrales por defecto.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas ni soporte del pipeline en el Hub: con 0 descargas y 0 likes y el campo Pipeline vacio, el repositorio no ha sido validado por terceros.
- El preprocesado con letterboxing rellena con el color de fondo de la imagen; si el fondo no es uniforme puede introducir artefactos en los bordes.
- La salida depende de que `classes.json` acompane al modelo; cargar `model.pt` con un `classes.json` distinto invalida las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/repair-detection-pipeline-harrow-rc43a23ed
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
