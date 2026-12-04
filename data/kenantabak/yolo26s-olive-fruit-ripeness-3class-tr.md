# kenantabak/yolo26s-olive-fruit-ripeness-3class-tr

## Resumen

YOLO26s olive fruit ripeness 3class tr es un modelo de deteccion de objetos derivado de la arquitectura YOLO26s, especializado en identificar el estado de maduracion de la aceituna en tres clases: verde (vert), enrojecida (rouge) y negra (noire). Lo desarrolla el usuario kenantabak y se ha entrenado sobre la plataforma EVREN con una unica GPU NVIDIA H200 durante 55 epocas. El modelo resuelve un problema agronomico concreto: automatizar la clasificacion del punto de maduracion del fruto para planificar la cosecha y estimar la calidad del aceite.

El modelo se distribuye en dos formatos de pesos, `best.pt` (18,47 MB) para el ecosistema Ultralytics y `best.onnx` (36,29 MB) para inferencia portable con ONNX Runtime, y esta pensado para despliegue en produccion tanto en GPU como en CPU. La model card reporta metricas muy altas en validacion (mAP@50 de 99,50 % y mAP@50-95 de 87,82 %) y una latencia mediana de 121,7 ms por imagen en CPU Intel Xeon.

Es relevante porque cubre un nicho de vision por computador agricola con licencia Apache 2.0, pesos ONNX listos para usar y un dataset Parquet publicado en Hugging Face, lo que facilita su reproduccion y su integracion en pipelines de inspeccion de cultivos sin depender de frameworks propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia YOLO, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se publican pesos FP32 en `.pt` y `.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | tr, en (etiquetas y documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, 18,47 MB) y ONNX (`.onnx`, 36,29 MB) |
| Entrada | tensor `[batch, 3, height, width]`, RGB normalizado a [0,1], redimensionado a 640x640 en el ejemplo |
| Salida | tensor `[batch, Concatoutput0_dim_1, anchors]` |
| Clases | vert, noire, rouge (3 clases) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de YOLO26s, un detector de objetos de una etapa basado en una red troncal convolucional con cuello de agregacion multi-escala y cabecera de prediccion densa, tipico de la familia YOLO. La variante "s" corresponde al tamano small de la familia, lo que explica el peso contenido de los artefactos (18,47 MB en PyTorch y 36,29 MB en ONNX). No se detallan en la informacion disponible el numero de parametros, la composicion exacta del dataset ni el numero de imagenes de entrenamiento.

El entrenamiento se realizo en la plataforma EVREN sobre una GPU NVIDIA H200 durante 55 epocas. La model card no especifica si se aplicaron tecnicas de aumento de datos, balanceo de clases, destilacion ni ajuste fino desde pesos preentrenados de YOLO26s; tampoco documenta el uso de RLHF ni de optimizacion preferencial, algo por otra parte ajeno a un detector de objetos. La validacion se hizo en CPU con ONNX Runtime sobre 15 imagenes, obteniendo 136 detecciones con umbral de confianza >= 0,25.

## Capacidades

- Deteccion de objetos en imagenes RGB con tres clases de maduracion de aceituna: verde (vert), enrojecida (rouge) y negra (noire).
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, apta para conteo y localizacion de frutos.
- Inferencia portable mediante ONNX Runtime, con soporte de ejecucion en CPU y, presumiblemente, en GPU mediante los proveedores de ejecucion estandar de ONNX Runtime.
- Entrada redimensionable (`height`, `width` dinamicos en la firma ONNX), aunque el ejemplo de uso emplea 640x640.
- Capacidades multilingues limitadas a la documentacion y etiquetas en turco e ingles; no procesa texto.
- No dispone de tool calling, razonamiento multi-paso, modo thinking ni capacidades de audio o lenguaje, al ser un modelo puramente de vision.

## Casos de uso

- Planificacion de cosecha en explotaciones olivareras: el modelo permite estimar la proporcion de frutos verdes, enrojecidos y negros por arbol o parcela a partir de fotografias, lo que ayuda a decidir el momento optimo de recoleccion segun el destino del fruto (aceite o mesa).
- Control de calidad en almazara: clasificar lotes de aceituna por estado de maduracion antes de la molienda para correlacionar el grado de madurez con el rendimiento graso y el perfil organoleptico del aceite.
- Monitorizacion con drones o robots agricolas: al ser un modelo ONNX ligero (36,29 MB) y con latencia de 121,7 ms en CPU, puede embarcarse en dispositivos de borde o en estaciones de campo para inspeccion periodica de parcelas.
- Investigacion agronomica y fenologia: cuantificar la evolucion de la maduracion a lo largo de la campana mediante conteos automatizados, sustituyendo la inspeccion visual manual y reduciendo el sesgo del observador.
- Segmentacion de la maduracion por zonas de una misma finca: procesar imagenes georreferenciadas para detectar diferencias de madurez entre parcelas y ajustar el calendario de recoleccion de forma diferencial.
- Integracion en aplicaciones moviles o web de asesoramiento agricola: el formato ONNX y la licencia Apache 2.0 permiten incorporar el modelo en apps de campo que envien una foto y devuelvan el recuento por clase de maduracion.
- Generacion de datasets anotados asistida: usar las detecciones como preanotaciones para revisar y ampliar el dataset Parquet publicado, acelerando el etiquetado de nuevas imagenes.

## Benchmarks y rendimiento

Metricas de validacion reportadas por el autor en la plataforma EVREN con 1x NVIDIA H200:

| Metrica | Valor |
|---|---|
| mAP@50 | 99,50 % |
| mAP@50-95 | 87,82 % |
| Precision | 99,22 % |
| Recall | 100,00 % |
| F1 | 99,63 % |
| Epocas | 55 |

Validacion de inferencia en CPU Intel Xeon con ONNX Runtime:

| Metrica | Valor |
|---|---|
| Imagenes validadas | 15/15 |
| Detecciones totales (conf >= 0,25) | 136 |
| Latencia mediana | 121,7 ms por imagen |

No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (18,47 MB en PyTorch, 36,29 MB en ONNX) el consumo de memoria es muy bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200, pero para inferencia basta con GPUs de gama media o incluso integradas; una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Compatibilidad con GPU consumer: si, el modelo cabe en cualquier GPU consumer actual e incluso en dispositivos de borde.
- Despliegue en CPU: validado con ONNX Runtime y `CPUExecutionProvider` a 121,7 ms por imagen en un Intel Xeon.
- Opciones de despliegue: ONNX Runtime (validado por el autor), Ultralytics a partir de `best.pt`, y potencialmente TensorRT, OpenVINO o TFLite previa conversion, aunque estas ultimas no estan documentadas.
- Latencia y throughput: 121,7 ms por imagen en CPU Xeon (equivalente a unas 8 imagenes por segundo en un solo hilo de ejecucion); no se reporta throughput en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con otros detectores de maduracion de frutos ni con variantes de la familia YOLO26 (n, m, l, x). Como referencia estructural, se puede situar frente a otras variantes de la propia familia, pero sin datos de rendimiento publicados no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Tarea | Clases | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| YOLO26s olive fruit ripeness (este modelo) | Deteccion de maduracion de aceituna | 3 | Apache 2.0 | `.pt`, `.onnx` | mAP@50 99,50 % (validacion propia) |
| Otras variantes YOLO26 (n, m, l, x) | Deteccion generica | no disponible | no disponible | no disponible | no disponible |
| Detectores genericos COCO (YOLOv8, YOLO11, etc.) | Deteccion generica | 80 | AGPL-3.0 o similar | `.pt`, `.onnx` | no comparable directamente (clases distintas) |

## Limitaciones y advertencias

- Las metricas reportadas (mAP@50 de 99,50 %, recall de 100 %) proceden de una validacion propia con un conjunto no documentado; no se especifica el tamano del conjunto de test ni si es independiente del de entrenamiento, por lo que pueden estar sobreestimadas.
- El modelo solo reconoce tres clases de maduracion de aceituna; no detecta otras especies, variedades ni estados intermedios, y puede fallar ante frutos ocultos, solapados o en condiciones de iluminacion adversas.
- No se documentan sesgos conocidos, pero al entrenarse presumiblemente con un dataset limitado a una region o variedad concreta, la generalizacion a otras zonas geograficas, variedades de olivo o condiciones de captura no esta garantizada.
- La validacion en CPU se realizo sobre solo 15 imagenes, lo que es una muestra muy reducida para extraer conclusiones robustas sobre latencia y precision en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento; se recomienda validar con datos propios antes de desplegar.
- No se documentan procesos de cuantizacion ni versiones optimizadas para movil, por lo que el despliegue en dispositivos muy limitados requerira conversion adicional.
- El modelo no procesa lenguaje ni texto; las etiquetas de clase estan en turco (vert, rouge, noire) y deben mapearse correctamente en la aplicacion final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-olive-fruit-ripeness-3class-tr
- Dataset Parquet asociado: https://huggingface.co/datasets/kenantabak/evren-olive-fruit-ripeness-3class-tr
- Pagina del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u19979974710e/zeytin-meyvesi-olgunluk-asamasi-siniflandirma-tespiti-3-sinif-yolo26s
- Portafolio GitHub del autor: https://github.com/kenantabak
