# amirelrefai/shelf-gap-yolo26-baseline

## Resumen

`shelf-gap-yolo26-baseline` es un modelo de deteccion de objetos derivado de YOLO26s (`yolo26s.pt`) y ajustado por el usuario amirelrefai para una tarea muy concreta: detectar huecos vacios en estanterias de retail, es decir, el espacio que queda libre cuando falta un producto. El modelo se entrena sobre el dataset de Roboflow "Empty Spaces Detection in Shelf Data" y produce una unica clase de deteccion, `missing`, que marca cada hueco identificado en la imagen.

Se trata de un modelo de vision pura (deteccion en imagenes), no de un modelo de lenguaje, por lo que no dispone de contexto textual, capacidades conversacionales ni tool calling. Su interes es practico: la deteccion automatica de huecos en lineales es una tarea habitual en operaciones de retail y reposicion, y este baseline demuestra que un detector YOLO ajustado supera ampliamente a un enfoque zero-shot basado en vision-lenguaje sobre el mismo conjunto de prueba.

El repositorio es de tamano practicamente nulo (0.0 GB) y no incluye pesos ni ficha tecnica detallada; la model card aporta unicamente una tabla comparativa de F1 y datos de recall desglosados por tipo de hueco. Debe interpretarse como una linea base experimental sobre un dataset pequeno y etiquetado por la comunidad, no como un benchmark de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia Ultralytics YOLO), ajustado desde `yolo26s.pt` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision sin componente linguistico) |
| Licencia | no disponible en el repositorio; el codigo y pesos base de Ultralytics YOLO son AGPL-3.0, y el dataset es CC BY 4.0 con atribucion obligatoria |
| Formato de pesos | no disponible (el repositorio no contiene pesos; el formato nativo de Ultralytics es `.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `yolo26s.pt`, un detector de la familia YOLO de Ultralytics (version 26, variante "s"), y se ajusta sobre el dataset de Roboflow "Empty Spaces Detection in Shelf Data" para una unica clase, `missing`. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, el numero de epocas, la resolucion de entrada, el tamano de lote ni las tecnicas de aumento de datos empleadas.

Si se detalla el proceso de calibracion del umbral de confianza: el valor 0.3 se ajusto exclusivamente sobre 40 imagenes de validacion, y la evaluacion final se realizo sobre 80 imagenes de prueba. La model card incluye ademas un desglose de recall por tipo de hueco (oscuro frente a no oscuro), lo que sugiere que el autor analizo el comportamiento del detector en funcion de la iluminacion del hueco. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de huecos vacios en estanterias mediante una unica clase de salida, `missing`.
- Localizacion con cajas delimitadoras (bounding boxes) de cada hueco detectado, evaluada con F1 a umbrales de IoU 0.5 y 0.3.
- Mejor recall en huecos oscuros (0.814 sobre 172 instancias) que en huecos no oscuros (0.66 sobre 206 instancias).
- Inferencia sobre imagenes individuales mediante el pipeline estandar de Ultralytics.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode) ni de procesamiento de audio.

## Casos de uso

- Auditoria de reposicion en retail: procesar fotografias de lineales tomadas por personal de tienda para identificar huecos y priorizar las tareas de reposicion; el modelo esta entrenado especificamente para esta clase de objeto.
- Analisis de cumplimiento de planogramas: comparar los huecos detectados con la disposicion esperada de productos para detectar incidencias de stock en lineal.
- Monitorizacion con camaras fijas: aplicar el detector sobre capturas periodicas de estanterias en tienda para generar alertas cuando el numero de huecos supera un umbral.
- Procesamiento por lotes de inventarios fotograficos: ejecutar el modelo sobre grandes volumenes de imagenes archivadas para construir series temporales de ocupacion de estanterias.
- Etiquetado asistido: usar las detecciones como preanotaciones para acelerar el etiquetado manual de nuevos conjuntos de datos de huecos en estanterias.
- Investigacion y comparacion de metodos: servir como linea base reproducible frente a enfoques zero-shot de vision-lenguaje, dado que la model card reporta resultados comparativos sobre las mismas 80 imagenes de prueba.
- Prototipado rapido en robotica de almacen: integrar el detector en un pipeline de percepcion para que un robot o vehiculo identifique huecos antes de colocar producto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre las mismas 80 imagenes de prueba:

| Metodo | F1 @ IoU 0.5 | F1 @ IoU 0.3 |
|---|---|---|
| WeVisOne-VL zero-shot (productos + geometria) | 0.303 | 0.412 |
| yolo26s.pt ajustado | 0.677 | 0.739 |

Recall por tipo de hueco (yolo26s.pt ajustado):

| Tipo de hueco | Recall | Numero de instancias |
|---|---|---|
| Oscuro | 0.814 | 172 |
| No oscuro | 0.66 | 206 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante "s" de YOLO, el consumo es moderado y cabe con holgura en GPU de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada; cualquier GPU compatible con PyTorch y Ultralytics es candidata.
- Cabe en GPU de consumo: si, por la clase de modelo (detector "s"), aunque no se especifican modelos concretos ni requisitos minimos.
- Opciones de despliegue: pipeline de Ultralytics (PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 @ IoU 0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shelf-gap-yolo26-baseline | Detector YOLO26s ajustado | no disponible | no aplica | 0.677 | no disponible (base AGPL-3.0) | Hugging Face |
| WeVisOne-VL zero-shot | Vision-lenguaje zero-shot | no disponible | no disponible | 0.303 | no disponible | referenciado en la model card |
| YOLO26s base (`yolo26s.pt`) | Detector generico | no disponible | no aplica | no evaluado en la model card | AGPL-3.0 | Ultralytics |

La comparativa se limita a los dos metodos evaluados por el autor sobre el mismo conjunto de prueba; no se dispone de datos de otros detectores especializados en huecos de estanteria.

## Limitaciones y advertencias

- Dataset pequeno y etiquetado por la comunidad: el propio autor indica que debe tratarse como una linea base, no como un benchmark.
- Evaluacion sobre solo 80 imagenes de prueba y calibracion del umbral sobre 40 imagenes de validacion, lo que limita la significacion estadistica de los resultados.
- Rendimiento desigual segun iluminacion: el recall cae de 0.814 en huecos oscuros a 0.66 en huecos no oscuros.
- Licencia del modelo no declarada en el repositorio; el codigo y los pesos base de Ultralytics YOLO son AGPL-3.0, lo que exige licencia Enterprise para uso comercial en productos de codigo cerrado.
- El dataset de Roboflow es CC BY 4.0 y exige atribucion, lo que condiciona la redistribucion de modelos derivados.
- El repositorio no contiene pesos (0.0 GB), por lo que no es directamente desplegable sin reentrenar o localizar los artefactos en otro lugar.
- Sin informacion sobre sesgos, robustez ante dominios distintos (iluminacion, angulos, tipos de estanteria) ni comportamiento fuera del dataset de origen.
- No apto para tareas de lenguaje, razonamiento o agentes; su uso esta acotado a deteccion visual de huecos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amirelrefai/shelf-gap-yolo26-baseline
- Dataset de Roboflow "Empty Spaces Detection in Shelf Data": no disponible la URL directa en la informacion proporcionada
- Ultralytics YOLO (repositorio y licencia AGPL-3.0): https://github.com/ultralytics/ultralytics
- Metodo comparativo WeVisOne-VL: no disponible la URL en la informacion proporcionada
