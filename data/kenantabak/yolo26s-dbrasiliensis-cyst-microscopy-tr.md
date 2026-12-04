# kenantabak/yolo26s-dbrasiliensis-cyst-microscopy-tr

## Resumen

YOLO26s-dbrasiliensis-cyst-microscopy-tr es un modelo de deteccion de objetos basado en la arquitectura YOLO26s, entrenado especificamente para localizar y contar estructuras quisticas de *Diplostomum brasiliensis* en preparaciones de microscopia biomedica. Lo desarrolla el autor independiente kenantabak sobre la plataforma EVREN, utilizando una unica GPU NVIDIA H200 durante 55 epocas, y se distribuye en formato ONNX para inferencia en CPU mediante ONNX Runtime.

El modelo resuelve una tarea acotada pero critica en el ambito de la parasitologia y el diagnostico por imagen: la deteccion automatizada de quistes en frotis o cortes microscopicos, que habitualmente requiere revision manual y es propensa a errores por fatiga. Con una unica clase (`cyst`), el modelo alcanza un mAP@50 del 99,28% y un recall del 99,26% sobre su conjunto de validacion, lo que lo situa como una herramienta de precribado util en entornos de investigacion.

Su relevancia actual radica en que demuestra un flujo de trabajo completo y reproducible: entrenamiento en la nube (EVREN), exportacion a ONNX, validacion en CPU con NMS implementado en NumPy puro y publicacion de pesos junto con un dataset Parquet emparejado. El tamano del repositorio es de 0,1 GB, con pesos `best.pt` de 18,46 MB y `best.onnx` de 36,29 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia YOLO, variante "s") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 dentro del ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | tr, en (etiquetas de idioma del repositorio; la tarea es de vision) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (`best.pt`, 18,46 MB) y ONNX (`best.onnx`, 36,29 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s, un detector de objetos de una sola etapa perteneciente a la familia YOLO. La entrada del grafo ONNX tiene forma `['batch', 3, 'height', 'width']` y la salida cruda es `['batch', 5, 'anchors']`, lo que corresponde a una unica clase mas las cuatro coordenadas de caja por ancla; sobre esta salida se aplica un postprocesado NMS con umbral de confianza 0,25 e IoU 0,45. El ejemplo de la model card asume una resolucion de entrada de 640x640, con una salida de `[1, 5, 8400]`.

El entrenamiento se realizo en la plataforma EVREN con una GPU NVIDIA H200 durante 55 epocas, siendo la mejor la epoca 54. No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. La validacion se llevo a cabo sobre un conjunto de 36 imagenes (13 con quistes positivos y 23 negativas de fondo), con verificacion visual GT vs Pred y medicion de latencia en CPU Intel Xeon. El modelo se publica junto a un dataset Parquet emparejado en Hugging Face.

## Capacidades

- Deteccion y localizacion de estructuras quisticas (`cyst`) de *Diplostomum brasiliensis* en imagenes de microscopia.
- Conteo automatizado de quistes por imagen, gracias al postprocesado NMS que filtra detecciones solapadas.
- Inferencia en CPU sin GPU mediante ONNX Runtime, con NMS implementado en NumPy puro.
- Discriminacion de fondos sin quistes (negativos dificiles): 21 de 23 imagenes sin falsos positivos.
- Entrada RGB redimensionada a 640x640 (segun el ejemplo de uso de la model card).
- Salida estructurada de cajas delimitadoras con puntuacion de confianza, apta para pipelines de conteo y analisis.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de los modelos de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Precribado en laboratorios de parasitologia: el modelo procesa lotes de imagenes microscopicas y marca las que contienen quistes, reduciendo el tiempo de revision manual antes de la confirmacion por un especialista.
- Conteo automatizado en estudios epidemiologicos: permite cuantificar la carga de quistes por campo visual de forma consistente, con un recall del 99,26% que minimiza los falsos negativos en series grandes.
- Control de calidad en captura de imagenes: al detectar fondos sin quistes (21 de 23 negativos correctos), sirve para descartar imagenes invalidas o mal enfocadas antes de su analisis.
- Despliegue en equipos sin GPU: la inferencia en CPU con una mediana de 162,3 ms por imagen (n=36) hace viable su uso en portatiles de laboratorio o servidores modestos.
- Integracion en pipelines de investigacion reproducibles: el ONNX y el dataset Parquet publicados permiten reentrenar o validar el modelo en otros entornos con el mismo flujo.
- Herramienta docente y de formacion: la salida GT vs Pred de `sample_predictions.png` facilita comparar detecciones con anotaciones reales en cursos de imagen biomedica.
- Analisis retrospectivo de archivos historicos de microscopia: al ser un modelo ligero (36 MB en ONNX), puede ejecutarse sobre grandes volumenes de imagenes almacenadas sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (plataforma EVREN, 1x NVIDIA H200, 55 epocas):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,28% |
| mAP@50-95 | 75,00% |
| Precision | 96,55% |
| Recall | 99,26% |
| F1 | 97,90% |
| Clases | 1 (`cyst`) |

Rendimiento en CPU (Intel Xeon, conjunto completo de validacion, n=36):

| Metrica | Valor |
|---|---|
| Imagenes positivas con deteccion | 13/13 (100%) |
| Cajas reales vs detecciones tras NMS | 407 reales / 451 detectadas |
| Negativos sin falsos positivos | 21/23 |
| Latencia mediana CPU | 162,3 ms/imagen |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del ONNX (36,29 MB) y la resolucion de entrada 640x640, el consumo es bajo y cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200; para inferencia basta una GPU consumer (RTX 3060, RTX 4060, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: ONNX Runtime (probado en CPU con `CPUExecutionProvider`), y por el formato `.pt` tambien es compatible con el ecosistema Ultralytics/PyTorch. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput estimados: 162,3 ms por imagen en CPU Intel Xeon (mediana, n=36), equivalente a unos 6,2 imagenes por segundo en ese hardware. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con otros detectores (por ejemplo, variantes de YOLO de proposito general u otros modelos de deteccion en microscopia). Los datos disponibles solo permiten caracterizar este modelo de forma aislada.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s-dbrasiliensis-cyst-microscopy-tr | no disponible | no aplica | 99,28% | cc-by-4.0 | Hugging Face (ONNX + PyTorch) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica que no sustituye el diagnostico clinico directo.
- Validacion limitada: el conjunto de validacion consta de solo 36 imagenes (13 positivas y 23 negativas), por lo que las metricas pueden no generalizar a otras condiciones.
- Sensibilidad a condiciones de captura: el autor recomienda revalidar ante cambios de aumento del microscopio, iluminacion o hardware.
- Falsos positivos residuales: 2 de 23 imagenes negativas presentaron falsos positivos de baja confianza.
- Unica clase: solo detecta `cyst`; no distingue especies, estadios ni otras estructuras.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset acotado, es probable un sesgo hacia las condiciones de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de los modelos de lenguaje, pero si existe riesgo de detecciones espurias en imagenes fuera de distribucion.
- Licencia cc-by-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos antes de integrarlo en productos.
- Idiomas: las etiquetas tr/en son metadatos del repositorio; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-dbrasiliensis-cyst-microscopy-tr
- Dataset Parquet emparejado: https://huggingface.co/datasets/kenantabak/evren-dbrasiliensis-cyst-microscopy-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/biyomedikal-mikroskopide-kist-d-brasiliensis-tespiti-3
- Portafolio GitHub del autor: https://github.com/kenantabak
