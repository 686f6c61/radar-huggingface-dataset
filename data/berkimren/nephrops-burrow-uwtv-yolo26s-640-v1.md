# berkimren/nephrops-burrow-uwtv-yolo26s-640-v1

## Resumen

nephrops-burrow-uwtv-yolo26s-640-v1 es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, entrenado por el usuario berkimren para detectar madrigueras de cigala (*Nephrops norvegicus*) en imagenes de video submarino (UWTV, underwater TV) procedentes de campanas de muestreo irlandesas. El modelo resuelve un problema concreto de evaluacion pesquera: contar automaticamente madrigueras en transectos de fondo marino para estimar poblaciones de cigala sin depender de anotacion manual.

Se trata de un modelo de vision por computador especializado, no de un modelo de lenguaje: no tiene parametros en el sentido de un LLM ni una ventana de contexto textual. Se entrena a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento en una sola GPU. Su relevancia radica en que automatiza una tarea de seguimiento pesquero que tradicionalmente requiere revision humana de horas de video submarino, y lo hace con dos clases: `nephrops_burrow` y `gatekept_burrow`.

El modelo se publica con licencia AGPL-3.0 (heredada de Ultralytics) y un conjunto de datos asociado bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |
| Resolucion de entrenamiento | 640 px |
| Numero de clases | 2 (`nephrops_burrow`, `gatekept_burrow`) |
| Libreria | ultralytics |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa que predice cajas delimitadoras y clases directamente sobre la imagen de entrada. Se inicializa desde pesos preentrenados en COCO y se ajusta fino durante hasta 100 epocas en una unica GPU, con imagenes redimensionadas a 640 px. La model card no detalla la composicion exacta de la arquitectura (backbone, neck, cabeza) ni hiperparametros de aumento de datos.

El entrenamiento se realizo sobre el conjunto `berkimren/nephrops-burrow-uwtv-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24286317), que contiene 995 imagenes de fondo marino y 2.192 cajas: 2.126 de `nephrops_burrow` y 66 de `gatekept_burrow`. Las anotaciones originales estaban en Pascal VOC XML y se convirtieron a formato YOLO; 10 cajas rotadas de CVAT se transformaron en sus cajas delimitadoras axis-aligned. El conjunto original no tenia particion, por lo que se hizo una division aleatoria agrupada por estacion (semilla 42): 796 imagenes de entrenamiento y 199 de validacion. 58 imagenes no tienen ninguna madriguera marcada. Se excluyeron 170 imagenes "vacias" del conjunto fuente porque, segun la model card, contenian madrigueras pero sin etiquetas. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes de fondo marino con dos clases: `nephrops_burrow` y `gatekept_burrow`.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por clase.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Capacidad de procesar fotogramas de video submarino si se aplica frame a frame (no hay soporte nativo de tracking en la model card).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generalista, tool calling, agentes ni capacidades multilingues.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- **Estimacion automatica de poblaciones de cigala en campanas UWTV**: el modelo detecta madrigueras en fotogramas de transectos submarinos, permitiendo contar y georreferenciar madrigueras sin revision manual de horas de video. Es adecuado porque esta entrenado especificamente sobre el dominio de fondo marino irlandes y las dos clases de madriguera relevantes.
- **Preanotacion asistida para nuevos conjuntos de datos**: usar las detecciones como propuesta inicial en herramientas de etiquetado (CVAT, Label Studio) para acelerar la creacion de nuevos datasets de madrigueras; la clase `nephrops_burrow` alcanza un AP@50 del 84,1 %, lo que la hace util como filtro previo.
- **Control de calidad en pipelines de video submarino**: ejecutar el modelo sobre lotes de fotogramas para marcar segmentos con presencia de madrigueras y priorizar la revision humana en los tramos con mayor densidad.
- **Monitorizacion de habitats bentonicos**: aunque el modelo solo detecta madrigueras, su salida por fotograma puede agregarse para construir mapas de densidad a lo largo de transectos y comparar estaciones o campanas.
- **Investigacion academica en pesquerias**: el modelo y el dataset asociado permiten reproducir experimentos de deteccion de madrigueras con una linea base YOLO26S documentada (mAP@50 66,7 %, mAP@50-95 34,9 %).
- **Prototipado de sistemas de camara remota**: integrar el detector en un sistema de camara arrastrada o ROV para obtener conteos en tiempo casi real, siempre que la latencia del hardware lo permita.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,66718 |
| box mAP@50-95 | 0,3494 |
| Precision (global) | 65,9 % |
| Recall (global) | 70,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nephrops_burrow | 84,1 % | 77,9 % | 79,7 % |
| gatekept_burrow | 60,5 % | 80,3 % | 55,6 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Como referencia general de la familia YOLO26S a 640 px, la inferencia suele caber en GPUs consumer de gama media, pero el dato concreto no esta publicado.
- **GPU recomendadas**: no disponible. El entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar el modelo.
- **Compatibilidad con GPU consumer**: no confirmada en la model card; por el tamano tipico de un YOLO26S, es previsible que quepa en GPUs consumer, pero no hay dato verificado.
- **Opciones de despliegue**: la model card solo documenta el uso mediante la libreria `ultralytics` con `best.pt`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp u Ollama (no aplicables a un detector de objetos).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia de categoria, este modelo es un YOLO26S especializado en dos clases de madrigueras de cigala; alternativas genericas de deteccion (por ejemplo, YOLOv8 o YOLO11 de Ultralytics) requeririan reentrenamiento sobre el mismo dataset para ser comparables, y no hay datos de rendimiento de esas alternativas en la informacion proporcionada.

| Modelo | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| nephrops-burrow-uwtv-yolo26s-640-v1 | no disponible | 2 (madrigueras) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Dataset pequeno y desbalanceado**: 995 imagenes y solo 66 cajas de `gatekept_burrow` frente a 2.126 de `nephrops_burrow`; el recall de la clase minoritaria es del 55,6 %, lo que indica deteccion poco fiable de esa clase.
- **Rendimiento moderado en localizacion estricta**: mAP@50-95 de 0,3494, sensiblemente inferior al mAP@50, lo que sugiere cajas delimitadoras poco precisas.
- **Datos de validacion no verificados**: las metricas declaradas tienen `verified: false` en el model-index.
- **Sesgo de dominio**: entrenado exclusivamente con imagenes de campanas UWTV irlandesas; su generalizacion a otras regiones, condiciones de iluminacion, turbidez o tipos de fondo no esta documentada.
- **Imagenes "vacias" excluidas**: se dejaron fuera 170 imagenes sin etiquetas que supuestamente contenian madrigueras, lo que puede introducir sesgo en la distribucion de entrenamiento.
- **Riesgo de alucinacion**: como todo detector, puede producir falsos positivos en fondos con texturas similares a madrigueras; no se han publicado tasas de falsos positivos fuera del conjunto de validacion.
- **Restricciones de licencia**: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores.
- **Modelo muy poco utilizado**: 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- **Sin soporte de tracking ni video nativo**: la model card no documenta seguimiento temporal; el conteo en video requiere procesar fotogramas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nephrops-burrow-uwtv-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/nephrops-burrow-uwtv-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24286317
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/norvec-istakozu-yuva-girisi-tespiti-irlanda-s-yolo26s
- Cita del dataset: Linehan, E., Doyle, J., Joyce, H., Smyth, D., Aristegui, M., Ryan, G., & O'Connor, S. (2026). Nephrops Irish UWTV training data for machine learning. Zenodo. https://doi.org/10.5281/zenodo.24286317 (CC BY 4.0).
