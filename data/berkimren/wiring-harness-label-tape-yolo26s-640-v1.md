# berkimren/wiring-harness-label-tape-yolo26s-640-v1

## Resumen

`wiring-harness-label-tape-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para una tarea industrial muy concreta: detectar etiquetas (label) y cinta (tape) en mazos de cables (wiring harness) durante controles de calidad en fabricacion. El modelo parte de pesos preentrenados en COCO, trabaja a una resolucion de entrada de 640 px y se entreno durante un maximo de 100 epocas en una sola GPU.

La relevancia de este modelo es acotada pero clara: resuelve una tarea de vision por computador de dos clases sobre recortes ROI cuadrados, con un rendimiento declarado de 0,98283 de mAP@50 y 0,79289 de mAP@50-95 en validacion. No es un modelo de lenguaje ni un modelo generalista: es un detector especializado para inspeccion visual en linea de produccion, distribuido en formato PyTorch (`.pt`) y con licencia AGPL-3.0.

El dataset de entrenamiento contiene 4.726 recortes ROI cuadrados con 4.231 cajas anotadas (480 de label y 3.751 de tape), con como maximo un objeto por imagen y 495 negativos duros. El modelo se publico en la plataforma EVREN y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las clases son `label` y `tape`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch, cargable con Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de una etapa con backbone y cabeza de deteccion convolucionales, en su variante "S" (small) de la familia YOLO26. Se inicializo desde pesos preentrenados en COCO y se ajusto a 640 px de resolucion de entrada durante un maximo de 100 epocas sobre una unica GPU. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa ni mecanismos de atencion lineal, al tratarse de un detector convolucional estandar.

Los datos de entrenamiento provienen del dataset `berkimren/wiring-harness-label-tape-yolo` (CC BY 4.0, DOI 10.5281/zenodo.22843021), compuesto por 4.726 recortes ROI cuadrados con 4.231 cajas: 480 de la clase `label` y 3.751 de la clase `tape`. Cada imagen contiene como maximo un objeto y se incluyen 495 negativos duros. Se utilizo la version JPEG original del material fuente, no la version con CLAHE, y se respeto la particion por sesion de captura del dataset original (3.307 / 944 / 475). El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes para dos clases especificas: `label` (etiquetas) y `tape` (cinta).
- Localizacion mediante cajas delimitadoras (bounding boxes) a 640 px de resolucion de entrada.
- Inferencia sobre recortes ROI cuadrados, el formato para el que fue entrenado.
- Manejo de negativos duros (imagenes sin objeto) gracias a los 495 negativos incluidos en el dataset.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras modalidades.
- Capacidad de integracion con el ecosistema Ultralytics (`YOLO(...).predict(...)`).

## Casos de uso

- Inspeccion en linea de produccion de mazos de cables: el modelo detecta la presencia y posicion de etiquetas y cinta sobre recortes ROI capturados por una camara fija, permitiendo validar automaticamente cada pieza antes de pasar a la siguiente estacion.
- Control de calidad automatizado en fabricacion: con un mAP@50 declarado del 98,3 % y una precision del 100 % en validacion, el detector puede marcar piezas conformes y no conformes en un flujo de inspeccion visual.
- Verificacion de colocacion de etiquetas: la clase `label` permite comprobar que cada mazo lleva su etiqueta en la posicion esperada, reduciendo la revision manual.
- Deteccion de cinta de fijacion: la clase `tape`, con 3.751 cajas en el dataset de entrenamiento, permite comprobar la presencia y ubicacion de la cinta que agrupa o fija el mazo.
- Pre-filtrado de imagenes para revision humana: el modelo actua como primera etapa que descarta piezas correctas y envia solo las dudosas a un operario, optimizando el tiempo de inspeccion.
- Integracion en pipelines de vision industrial: al cargarse con Ultralytics, puede embeberse en scripts de Python que procesen lotes de imagenes o frames de camara y registren resultados en un sistema MES.
- Analisis de negativos duros: el modelo esta entrenado para distinguir recortes sin objeto, lo que ayuda a reducir falsos positivos en imagenes de fondo o con reflejos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98283 (98,3 %) |
| box mAP@50-95 | 0,79289 (79,3 %) |
| Precision | 100,0 % |
| Recall | 96,0 % |

Rendimiento por clase (datos declarados en la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| tape | 98,7 % | 99,6 % | 97,5 % |

No se han publicado resultados de benchmarks para la clase `label` de forma desglosada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO26S a 640 px, el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la informacion disponible; el entrenamiento se realizo en 1 GPU sin detallar el modelo.
- Compatibilidad con GPU de consumo: si, por el tamano "small" de la variante YOLO26S y la resolucion de 640 px, es apta para GPUs de gama media y consumer.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` via `huggingface_hub` + `YOLO`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiring-harness-label-tape-yolo26s-640-v1 | no disponible (variante S) | 640 px | mAP@50 0,98283; mAP@50-95 0,79289 | AGPL-3.0 | Hugging Face (0 descargas) |
| YOLO26S COCO-pretrained (Ultralytics) | no disponible | 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores YOLO de la misma familia | no disponible | variable | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos con alternativas de la misma tarea (deteccion de etiquetas y cinta en mazos de cables) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo detecta dos clases (`label` y `tape`) en recortes ROI cuadrados de mazos de cables; no es util fuera de ese dominio.
- Entrenado sobre recortes ROI con como maximo un objeto por imagen: el rendimiento puede degradarse en imagenes con multiples objetos simultaneos o encuadres distintos.
- Riesgo de alucinacion / falsos positivos: aunque la precision declarada es del 100 % en validacion, no hay verificacion externa y el conjunto de validacion es limitado (944 imagenes en la particion de validacion del dataset fuente).
- Sesgos conocidos: no documentados; el dataset proviene de una fuente concreta (Time&Space Ukraine) y condiciones de captura especificas, por lo que puede no generalizar a otras lineas de produccion, iluminaciones o tipos de cinta/etiqueta.
- Restriccion de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que su uso requiere atribucion a los autores del dataset.
- No se documentan cuantizaciones ni exportaciones a formatos de despliegue en produccion (ONNX, TensorRT), lo que puede requerir trabajo adicional para integrarlo en sistemas embebidos.
- Resultados de benchmarks no verificados (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/wiring-harness-label-tape-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/wiring-harness-label-tape-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22843021
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/kablo-demeti-kalite-kontrolunde-etiket-ve-ban-yolo26s
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
