# berkimren/guava-psyllid-damage-yolo11s-640-v1

## Resumen

`guava-psyllid-damage-yolo11s-640-v1` es un modelo de deteccion de objetos basado en YOLO11S (Ultralytics) especializado en identificar dano por psilido en hojas de guayaba. Lo publica el usuario `berkimren` en Hugging Face y se entrena a partir de pesos preentrenados en COCO, a resolucion de 640 px y durante un maximo de 100 epocas sobre una unica GPU en la plataforma EVREN.

El modelo resuelve una tarea de vision muy concreta: localizar mediante cajas delimitadoras (una sola clase, `psyllid_damage`) las zonas de hoja danadas por psilido, una plaga relevante en cultivos de guayaba. Con 261 imagenes de 50 arboles y 402 cajas etiquetadas, es un ejemplo de ajuste fino de un detector pequeno y ligero para un nicho agricola, disenado para caber en GPUs de consumo y en dispositivos de borde.

Su relevancia actual es practica: demuestra un flujo reproducible de extremo a extremo (dataset publico en Zenodo, pesos AGPL-3.0, inferencia en una linea con `ultralytics`) para monitorizacion fitosanitaria automatizada. No es un modelo de proposito general ni multilingue: sus capacidades se limitan a la deteccion visual de una clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en su variante pequena (`s`), de la familia Ultralytics. YOLO11 es una arquitectura convolutional de una etapa que predice simultaneamente cajas delimitadoras y clases en una pasada, con un backbone y un cuello de agregacion de caracteristicas orientados a un buen compromiso entre precision y coste computacional. El modelo se inicializa desde pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una sola GPU.

El conjunto de entrenamiento es `berkimren/guava-psyllid-damage-yolo`, derivado del dataset publico "Psyllid Attacks in Guava" (DOI `10.5281/zenodo.13953629`, CC BY 4.0). Contiene 261 imagenes de 640x640 px procedentes de 50 arboles y 402 cajas etiquetadas alrededor de hojas danadas. El autor indica que reemplazo el split aleatorio original por uno agrupado en 31 bloques de fotos consecutivas (191 / 40 / 30 para entrenamiento, validacion y prueba) y advierte de dos limitaciones de etiquetado: la fuente no indica de que arbol proviene cada foto (un mismo arbol puede aparecer en varios splits) y algunas hojas danadas no estan etiquetadas. No se documenta uso de RLHF, DPO ni tecnicas de aumento especificas.

## Capacidades

- Deteccion de objetos de una sola clase (`psyllid_damage`) en imagenes de hojas de guayaba.
- Localizacion mediante cajas delimitadoras (salida estandar de Ultralytics con `predict`).
- Inferencia a 640 px con el pipeline de `ultralytics` (`YOLO(...).predict(..., imgsz=640)`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo ni matematicas.
- No tiene capacidades multilingues ni de vision-lenguaje: no genera descripciones, solo cajas y etiquetas.
- No dispone de modo de razonamiento ni de cualquier otra capacidad adicional documentada.

## Casos de uso

- Monitorizacion fitosanitaria en campo: integrado en una app movil o en un dron con camara, el modelo permite fotografiar hojas de guayaba y obtener al instante las cajas de las zonas con dano por psilido, gracias a su tamano `s` y a la resolucion de 640 px adecuada para capturas de camara.
- Inspeccion en viveros y huertos comerciales: un operario puede revisar lotes de plantas y registrar automaticamente la superficie afectada por imagen, sustituyendo el conteo manual y reduciendo el tiempo por muestra.
- Sistemas de alerta temprana: procesando periodicamente imagenes de los mismos arboles y contando detecciones, se puede estimar la evolucion de la plaga y generar avisos antes de que se extienda.
- Agricultura de precision y pulverizacion selectiva: la salida en cajas puede enviarse a un controlador que dirija el tratamiento solo a las zonas marcadas, reduciendo el uso de fitosanitarios.
- Investigacion agronomica y replicacion de estudios: al estar entrenado sobre un dataset publico con DOI y citacion, sirve como linea base reproducible para comparar nuevas tecnicas de deteccion en el mismo dominio.
- Prototipado en GPUs de consumo o en el borde: al ser un YOLO11 `s` con pesos `best.pt`, se puede ejecutar en portatiles con GPU, en Raspberry Pi o en dispositivos con aceleracion, para demos y validacion de campo.
- Clasificacion previa en pipelines de vision: usar las detecciones como paso para recortar y reenviar zonas danadas a un clasificador de severidad o a un modelo de segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,92749 (92,7 %) |
| mAP@50-95 (box) | 0,69416 (69,4 %) |
| Precision (box) | 87,6 % |
| Recall (box) | 93,4 % |
| AP@50 clase `psyllid_damage` | 92,8 % |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (YOLO11S, variante pequena de Ultralytics) es esperable que quepa en GPUs de consumo de 4-8 GB a 640 px, pero no hay medicion publicada en la informacion.
- GPU recomendadas: no se indican; por la escala del modelo, cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, T4, L4, A100, H100) deberia ser suficiente, aunque no hay datos del autor.
- Cabe en GPU de consumo: si, por la variante `s` y la entrada de 640 px, aunque no consta una cifra de VRAM.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion estandar de YOLO a ONNX, TensorRT, OpenVINO o TFLite via `model.export()` (no documentadas en la ficha del modelo); el uso de llama.cpp, vLLM o TGI no aplica al ser un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia de categoria, se trata de una variante `s` de YOLO11 ajustada a un dominio muy especifico; no se dispone de resultados de otros detectores (YOLOv8, YOLO11m, Faster R-CNN, RT-DETR) sobre el mismo dataset para comparar parametros, contexto (en este caso resolucion de entrada), rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Dataset muy pequeno (261 imagenes, 402 cajas, una sola clase) y procedente de 50 arboles: el riesgo de sobreajuste y de mala generalizacion a otras variedades, condiciones de luz o camaras es alto.
- El autor advierte que un mismo arbol puede aparecer en varios splits porque la fuente no identifica el arbol de cada foto, lo que puede inflar las metricas de validacion.
- Algunas hojas danadas no estan etiquetadas, de modo que el modelo puede penalizarse por falsos positivos en casos correctos y el recall real puede diferir del reportado.
- Riesgo de alucinacion en el sentido de falsos positivos y cajas imprecisas en imagenes con oclusion, desenfoque o danos similares de otras causas.
- No es un modelo linguistico ni multimodal: no responde preguntas, no genera texto y no puede usarse para tareas fuera de la deteccion de objetos.
- Licencia AGPL-3.0 en los pesos (por haberse producido con Ultralytics YOLO): el uso comercial requiere una licencia Enterprise de Ultralytics, lo que es un caveat importante para produccion.
- Los datos de entrenamiento tienen una discrepancia de licencia documentada: el fichero de Roboflow en el archivo indica MIT y el registro de Zenodo CC BY 4.0; el autor pide citar a los autores originales (Iago Magalhaes de Mesquita, Larissa Ferreira Rodrigues Moreira, Rhuan da Silva Nunes e Ialis Cavalcante de Paula Junior, 2024).
- Las metricas son declaradas por el autor y no estan verificadas por terceros (`verified: false`).
- No se documentan sesgos de otro tipo ni evaluaciones fuera del dominio de guayaba; su uso en otros cultivos no esta respaldado por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/guava-psyllid-damage-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/guava-psyllid-damage-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.13953629
- Ficha de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/guava-yapraginda-psillid-zarari-tespiti-yolo11s
