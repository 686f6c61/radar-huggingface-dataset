# berkimren/diif-logend-yolo26s-640-v1

## Resumen

`diif-logend-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado para detectar caras de troncos (log ends) en pilas de madera apilada. Lo publica el usuario berkimren en Hugging Face y resuelve una tarea industrial concreta: localizar cada extremo de tronco visible para facilitar el recuento automatizado en entornos forestales y de procesamiento de madera.

El modelo parte de pesos preentrenados en COCO y se ha afinado durante 100 epocas a una resolucion de 640 px sobre el dataset DIIF (Log-End Image Dataset), con una unica clase (`logend`). El entrenamiento se realizo en una sola GPU y la validacion reporta un mAP@50 del 94,0 % y un mAP@50-95 del 69,9 %, aunque el propio autor advierte que el conjunto de validacion tiene solo 12 imagenes, por lo que las metricas tienen una incertidumbre alta.

Es relevante como punto de partida reproducible para pipelines de inventario maderero, ya que el dataset de origen y el codigo son publicos (CC BY 4.0), y el modelo se distribuye en formato Ultralytics listo para inferencia con la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Resolucion de entrada | 640 px |
| Numero de clases | 1 (`logend`) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa basada en red convolucional con cabeza de prediccion de cajas y clases. Se inicializo desde pesos preentrenados en COCO y se ajusto durante 100 epocas a 640 px en una unica GPU. No se especifica en la informacion disponible si se aplicaron tecnicas adicionales como data augmentation, mosaic o decodificacion especulativa.

Los datos de entrenamiento provienen del dataset DIIF - Log-End Image Dataset and Reproducibility Code (v1.0.0), con licencia CC BY 4.0 y DOI 10.5281/zenodo.22894169, publicado por Adopticum, Bomark y Holmlund (2026). Se mantuvieron las particiones originales del dataset: 130 imagenes de entrenamiento, 12 de validacion y 4 de test. El dataset contiene una unica clase, `logend`, correspondiente a las caras de los troncos. El entrenamiento se preparo y ejecuto en la plataforma EVREN (evren.ssyz.org.tr).

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica caras de troncos (`logend`) en pilas de madera apilada.
- Deteccion de una unica clase, orientada a recuento de troncos.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras y puntuaciones de confianza por deteccion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de vision generativa, audio ni thinking mode; es exclusivamente un detector.

## Casos de uso

- Recuento automatizado de troncos en pilas: el modelo detecta cada cara de tronco visible y permite contar el numero de piezas mediante el numero de cajas devueltas, sustituyendo el conteo manual en inventarios forestales.
- Control de inventario en aserraderos: integrado en una camara fija sobre la linea de apilado, permite estimar el volumen de madera acumulada a partir del numero y tamano de las caras detectadas.
- Verificacion de cargamentos en transporte: analizando fotografias de la carga antes y despues del transporte se puede comprobar la cantidad de troncos y detectar faltas.
- Automatizacion de auditorias forestales: procesando lotes de imagenes capturadas en campo con drones o camaras portatiles se obtiene un recuento preliminar que luego se revisa manualmente.
- Base para modelos especializados: al estar entrenado sobre un dataset publico y reproducible, sirve como punto de partida para afinar con datos propios de una especie, condicion de iluminacion o tipo de apilado concreto.
- Clasificacion previa en pipelines de vision industrial: las cajas detectadas pueden alimentar etapas posteriores de medicion de diametro, estimacion de calidad o segmentacion de la madera.
- Investigacion en vision forestal: permite reproducir los resultados del dataset DIIF y comparar variantes de YOLO u otros detectores bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de validacion de 12 imagenes; el autor advierte que la incertidumbre es alta):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,94038 (94,0 %) |
| box mAP@50-95 | 0,69872 (69,9 %) |
| Precision | 80,4 % |
| Recall | 85,2 % |
| F1 | 81,3 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| logend | 92,0 % | 85,6 % | 77,4 % |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S de YOLO26 y la resolucion de 640 px, es esperable que quepa en GPUs consumer de gama media, aunque no se proporciona una cifra concreta.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en una sola GPU sin especificar el modelo.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de la variante S, pero no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `ultralytics` (PyTorch). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otras.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia YOLO26 de Ultralytics y comparte licencia AGPL-3.0 con el resto de pesos derivados de esa libreria; no se dispone de metricas de otras variantes (n, m, l, x) ni de detectores alternativos evaluados sobre el mismo dataset DIIF.

## Limitaciones y advertencias

- El conjunto de validacion tiene solo 12 imagenes, por lo que las metricas reportadas tienen una incertidumbre alta y pueden no generalizar a condiciones reales diversas.
- El conjunto de test es de solo 4 imagenes; no hay evaluacion independiente publicada.
- Modelo de una unica clase (`logend`): no distingue especies, calidad de la madera ni otros objetos presentes en la escena.
- Riesgo de falsos positivos y falsos negativos en condiciones de iluminacion adversa, oclusion parcial o apilados densos, no cuantificado en la informacion disponible.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Adopticum, Bomark y Holmlund, 2026) si se utiliza el modelo.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplica, es un modelo de vision).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/diif-logend-yolo26s-640-v1
- Dataset DIIF (Zenodo, DOI): https://doi.org/10.5281/zenodo.22894169
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/diif-logend-yolo26s-640-v1
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
