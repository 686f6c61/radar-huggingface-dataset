# dronefreak/gwhd-rfdetr-nano

## Resumen
dronefreak/gwhd-rfdetr-nano es un modelo de deteccion de objetos especializado en espigas de trigo, obtenido por ajuste fino de Roboflow/rf-detr-nano sobre el Global Wheat Head Dataset (GWHD). Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una coleccion de modelos de deteccion entrenados con la misma receta sobre ese mismo conjunto de datos para facilitar comparativas homogeneas.

El modelo resuelve un problema de deteccion densa en un unico clase (wheat_head): las imagenes contienen de media unas 45 espigas y hasta 129 en un mismo fotograma, con solapamientos frecuentes y cajas muy pequenas. El ajuste fino parte de una arquitectura RF-DETR Nano con 30,5 millones de parametros, lo que da un coste de inferencia muy bajo (1,21 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, 829 FPS) para agricultura de precision, fenotipado y conteo automatizado en campo.

Es relevante porque ofrece, bajo licencia Apache 2.0 y con pesos publicados en el repositorio, un punto de referencia rapido para quien necesite deteccion densa de bajo coste, aunque su precision quede por detras de las variantes Small y Medium del mismo zoo y de los modelos YOLO evaluados en el mismo banco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector DETR con backbone y mecanismo de consulta de RF-DETR) |
| Parametros totales | 30,5 M (recuento declarado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; la medicion de latencia se hizo con TensorRT bf16 |
| Idiomas soportados | no disponibles (entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repositorio; checkpoint_best_total.pth para carga con la libreria rfdetr |

## Arquitectura y entrenamiento
RF-DETR es un detector de la familia DETR: predice cajas y puntuaciones directamente sin necesidad de recursos de NMS en postproceso, tal como se indica en la model card ("no NMS needed"). Los parametros declarados son 30,5 M y los FLOPs se marcan como no disponibles. El modelo se evalua a una resolucion de 384 px, inferior a los 640 px de los YOLO con los que se compara en el mismo zoo.

El ajuste fino se realizo con la receta de DetectionBench: 500 epocas planificadas, detenidas en la epoca 111 por paciencia 100, batch de 7 imagenes, resolucion de 384 px, optimizador AdamW con learning rate 1e-4 y semilla 42. Los datos provienen del Global Wheat Head Dataset, compuesto por imagenes RGB de campo de varios paises e instituciones con genotipos, fases de crecimiento y condiciones de captura distintas; aproximadamente el 1,4% de las imagenes de entrenamiento no contienen ninguna espiga y se conservan con etiquetado vacio siguiendo la convencion del lanzamiento oficial. Conviene senalar que el checkpoint publicado conserva la extension .pth, mientras que las etiquetas del repositorio indican safetensors.

## Capacidades
- Deteccion de objetos en imagen de una unica clase: todas las cajas pertenecen a wheat_head.
- Deteccion densa, disenada para escenas de campo con decenas de espigas por imagen y oclusiones severas entre vecinos.
- Inferencia en un solo paso con salida de cajas y puntuaciones sin postproceso NMS.
- Entrada a 384 px, lo que reduce el coste de computo y mantiene la latencia en milisegundos por imagen.
- Integracion con la libreria Python rfdetr mediante un ejemplo minimo de cuatro lineas.
- No soporta tool calling, agentes, texto ni dialogos: su ambito es exclusivamente vision por computador.

## Casos de uso
- Conteo de espigas en campanas de fenotipado: el modelo devuelve una caja por espiga y permite estimar densidad de espigas por unidad de superficie combinando con la densidad de siembra conocida y la altura de vuelo del drone; la latencia de 1,21 ms por imagen hace viable procesar miles de fotogramas por vuelo.
- Agricultura de precision con drones: al ser de 30,5 M de parametros y 1,21 ms en TensorRT bf16, el modelo puede embarcarse en un sistema de recogida de imagen a bordo o en un nodo de borde y filtrar por calidad imágenes de deteccion densa antes de subirlas a la nube.
- Seguimiento de fases de crecimiento: bajo la convencion de detectar solo wheat_head, la variacion de densidad de detecciones entre fechas de captura sirve como senal indirecta del estado fenologico, útil para programar el momento de muestreo o de tratamiento.
- Elemento rapido de comparacion en bancos de deteccion: al compartir receta y evaluacion con el resto del zoo de GWHD, sirve como linea base de muy bajo coste para medir el margen de mejora que ofrecen RF-DETR Small o Medium y los modelos YOLO.
- Prototipado academico sobre deteccion densa: el repositorio permite reproducir el ajuste fino en horas con un dataset unico y dominado por cajas pequenas (cerca del 54% de las cajas cubren menos del 0,5% del area de la imagen), lo que lo convierte en un banco util para investigar metodos de densidad, oclusion y perdidas de asignacion.
- Monitorizacion de coberturas o superficie de la parcela: integrando las cajas detectadas con la georreferencia de la imagen se puede estimar la densidad de espigas por metro cuadrado y detectar zonas con menor presencia, aunque la precision del modelo es limitada para segmentar zonas concretas.
- Filtrado previo en pipelines de etiquetado: las detecciones de esta variante Nano pueden preanotar imágenes de campo densas y servir como primer borrador para un etiquetador humano, dada su velocidad y baja huella de recursos.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (split de test a 384 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). El campo verified de los resultados del model-index es false:

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| RF-DETR Medium | 67,10 | 27,11 | 78,60 | 65,66 | 2,22 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,30 | 0,44 |
| RF-DETR Small | 64,51 | 26,12 | 77,60 | 63,61 | 1,63 |
| **RF-DETR Nano (este modelo)** | **53,82** | **19,65** | **72,52** | **53,64** | **1,21** |

Desglose por pais en el mismo split de test (mAP@50 / mAP@50-95 / imagenes de test):

| Pais | mAP@50 (%) | mAP@50-95 (%) | Imagenes de test |
|---|---:|---:|---:|
| Australia | 35,40 | 10,86 | 281 |
| China | 79,78 | 33,58 | 200 |
| Japon | 61,07 | 30,42 | 60 |
| Mexico | 54,51 | 19,27 | 205 |
| Sudan | 61,42 | 24,15 | 30 |
| EE. UU. | 58,70 | 20,90 | 605 |

Notas de medicion de la model card: la latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER y solo la red (sin NMS); la precision se midio en PyTorch y no sobre el motor bf16; los YOLO se evaluaron a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La unica clase es wheat_head, por lo que el desglose por clase coincide con la fila global.

## Requisitos de hardware
- VRAM no disponible de forma explicita: el recuento de parametros (30,5 M) figura como "sin verificar" y la model card no publica memoria de inferencia.
- GPU recomendadas: el fabricante del benchmark usa una RTX 4070 SUPER como referencia de latencia (1,21 ms, 829 FPS con TensorRT bf16, batch 1). No hay datos publicados para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: el modelo de 30,5 M de parametros y una unica clase esta en el rango habitual de los detectores pequenos, apto para tarjetas de gama media, aunque la model card no aporta mediciones de VRAM.
- Opciones de despliegue: la model card documenta la carga con la libreria rfdetr en Python y la exportacion a TensorRT bf16 para maximizar el rendimiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 1,21 ms por imagen (829 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red.

## Comparativa con modelos similares
Dentro del mismo banco de GWHD (misma receta, mismo split de test):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia |
|---|---:|---:|---:|---|
| YOLO11x | 74,25 | 34,92 | 4,32 | no disponible en la informacion proporcionada |
| YOLO26m | 71,58 | 33,48 | 1,73 | no disponible en la informacion proporcionada |
| YOLOv8m | 69,55 | 29,34 | 1,94 | no disponible en la informacion proporcionada |
| RF-DETR Medium | 67,10 | 27,11 | 2,22 | no disponible en la informacion proporcionada |
| YOLOv8n | 66,19 | 28,21 | 0,44 | no disponible en la informacion proporcionada |
| RF-DETR Small | 64,51 | 26,12 | 1,63 | no disponible en la informacion proporcionada |
| RF-DETR Nano (este modelo) | 53,82 | 19,65 | 1,21 | Apache 2.0 |

Frente a las alternativas del zoo, esta variante Nano es la menos precisa y solo supera en velocidad a YOLO26s (0,86 ms), YOLOv8n (0,44 ms) y YOLOv8s (0,80 ms). Las licencias de los modelos comparativos no se detallan en la informacion disponible.

## Limitaciones y advertencias
- Precision muy inferior a las demas variantes del zoo: 53,82 de mAP@50 frente a 64,51 de RF-DETR Small y 67,10 de RF-DETR Medium; el recall del 53,64% implica que se pierden aproximadamente la mitad de las espigas reales.
- Una sola clase (wheat_head): el modelo no distingue estados de desarrollo, variedades, enfermedades ni otros elementos del cultivo.
- Rendimiento muy desigual por pais: Australia es el caso peor (35,4 de mAP@50 y 10,86 de mAP@50-95 sobre 281 imagenes), lo que sugiere baja generalizacion a condiciones de captura o genotipos no representados en el entrenamiento.
- Validacion parcial: los resultados del model-index figuran con verified en false, son declarados por el autor y la precision se midio en PyTorch, no sobre el motor TensorRT bf16 con el que se midio la latencia.
- Inferencia a 384 px: los modelos YOLO comparados se evaluaron a 640 px, por lo que la comparativa es valida solo bajo las condiciones declaradas en la model card.
- Densidad y oclusion: cerca del 54% de las cajas cubren menos del 0,5% del area de la imagen y el solapamiento entre espigas contiguas es frecuente; las oclusiones extremas son el principal origen de falsos negativos.
- Datos etiquetados de forma parcial: un 1,4% de las imagenes de entrenamiento no contiene espigas y se mantiene con etiquetado vacio, lo que puede introducir ruido en el ajuste.
- Licencia Apache 2.0 con requisitos de atribucion: se debe conservar el aviso de copyright y el texto de la licencia; el conjunto de datos GWHD se distribuye aparte bajo CC BY 4.0, que exige citar la fuente.
- Descargas y madurez: 81 descargas y 1 me gusta en el momento de redactar la ficha; el modelo no cuenta con validacion independiente publicada.
- No aplica a tareas fuera de deteccion de espigas: no tiene capacidades de texto, razonamiento, dialogo ni tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-nano
- Conjunto de datos GWHD: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Roboflow/rf-detr-nano: https://huggingface.co/Roboflow/rf-detr-nano
- Global Wheat Head Dataset 2021 (Plant Phenomics): https://doi.org/10.34133/2021/9846158
- Referencias arXiv declaradas en las etiquetas del repositorio: arxiv:2511.09554 y arxiv:2304.07193
