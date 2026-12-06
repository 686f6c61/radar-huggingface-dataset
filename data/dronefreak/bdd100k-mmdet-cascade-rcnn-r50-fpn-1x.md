# dronefreak/bdd100k-mmdet-cascade-rcnn-r50-fpn-1x

## Resumen

Cascade R-CNN R50-FPN 1x sobre BDD100K es un detector de objetos de dos etapas (Cascade R-CNN con tres cabezas en cascada) con backbone ResNet-50 y cuello FPN, entrenado para la deteccion de 10 clases de escenas de conduccion del dataset BDD100K (person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train). Lo publica el usuario de Hugging Face dronefreak como espejo de un checkpoint de referencia de 2020 que el equipo de BDD100K distribuyo sin documentacion en su servidor de Berkeley, ahora deprecado. El repositorio anade una configuracion fijada, un script `infer.py` y verificaciones de reproducibilidad que el original no incluia.

El modelo tiene 69.232.636 parametros y un tamano de repositorio de 1,0 GB. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que localiza y clasifica objetos en imagenes y video. Su relevancia actual es la de una linea base solida y reproducible para deteccion en conduccion autonoma, util para comparar arquitecturas modernas o como componente de perception en prototipos.

La informacion disponible no incluye contexto de texto, cuantizaciones ni soporte multilingue, porque no aplican a la tarea. La ficha se centra por tanto en la arquitectura de deteccion, los resultados declarados y los requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN de 3 etapas con backbone ResNet-50 y FPN |
| Parametros totales | 69.232.636 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (pesos en precision original) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (tambien `.pth` original con los mismos tensores) |
| Clases detectadas | 10: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train |
| Libreria | mmdetection |
| Entrada | fit a 1333 x 800, keep ratio (1280 x 720 pasa a 1333 x 750) |
| Test | umbral de score 0,05, NMS IoU 0,5, maximo 100 cajas por imagen |

## Arquitectura y entrenamiento

Cascade R-CNN es un detector de dos etapas que encadena tres cabezas de clasificacion y regresion con umbrales de IoU crecientes, de modo que cada etapa refina las propuestas de la anterior y mejora la localizacion de objetos. El backbone es una ResNet-50 inicializada con pesos ImageNet de torchvision, y el cuello FPN agrega caracteristicas multiescala para detectar objetos de distinto tamano, algo critico en escenas de conduccion con peatones lejanos y vehiculos grandes.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 12 epocas (esquema 1x), con SGD a learning rate 0,02, decaimiento en los pasos 8 y 11, batch de 8 (4 GPUs TITAN Xp con 2 imagenes cada una) y un total de 104.796 iteraciones, el 8 de octubre de 2020. Se uso PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3 y mmdetection 2.4.0. El repositorio fija un entorno moderno (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) porque los kernels originales no funcionan en GPUs actuales; los pesos se cargan con `torch.load(weights_only=True)`.

## Capacidades

- Deteccion de objetos en imagenes con 10 clases propias de escenas de conduccion urbana e interurbana.
- Deteccion sobre video, procesando fotograma a fotograma, con salida en formato BDD100K mediante la opcion `--json`.
- Inferencia desde webcam en tiempo real con el script incluido (`infer.py 0 --show`).
- Localizacion precisa de objetos pequenos gracias a la cascada de tres etapas y al FPN (APs de 13,8 en el conjunto de validacion).
- Salida con cajas, etiquetas de clase y puntuaciones de confianza, filtrables por umbral (`--score-thr`, por defecto 0,3).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Prototipado de percepcion en conduccion autonoma: el modelo detecta vehiculos, peatones, senales y semaforos en fotogramas de camara frontal, y sirve como linea base antes de adoptar arquitecturas mas recientes.
- Analisis de video de trafico: procesando grabaciones con `infer.py drive.mov`, se obtienen detecciones por fotograma exportables a JSON para estudiar flujos de vehiculos y peatones en intersecciones.
- Etiquetado asistido de datasets: las detecciones con umbral bajo (0,05 en test) pueden preanotar imagenes nuevas de escenas de conduccion, reduciendo el trabajo manual de anotadores.
- Sistemas de alerta en tiempo real: con 0,10 s por imagen en una RTX 4070 SUPER, el modelo puede integrarse en un bucle de captura de webcam para avisar de peatones o vehiculos en el campo de vision.
- Investigacion comparativa de detectores: al ser un checkpoint verificado y con metricas publicadas, permite medir la mejora de arquitecturas modernas (por ejemplo, detectores basados en transformer) frente a esta linea base de 2020.
- Educacion y docencia en vision artificial: el repositorio incluye entorno fijado, configuracion original y script de inferencia, lo que facilita reproducir el entrenamiento y la evaluacion en un curso o taller.
- Validacion de pipelines de despliegue: su formato safetensors y su integracion con mmdetection permiten probar cadenas de exportacion, servidores de inferencia y monitorizacion antes de pasar a modelos en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 31,0 |
| AP50 | 54,9 |
| AP75 | 29,7 |
| APs (objetos pequenos) | 13,8 |
| APm (objetos medianos) | 36,5 |
| APl (objetos grandes) | 52,4 |

AP por clase:

| Clase | AP |
|---|---|
| person | 34,2 |
| rider | 23,5 |
| car | 49,6 |
| bus | 47,9 |
| truck | 45,9 |
| bike | 24,7 |
| motor | 22,3 |
| traffic light | 23,9 |
| traffic sign | 38,0 |
| train | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 69,2 millones de parametros en precision FP32 el modelo ocupa unos 0,28 GB en pesos, mas el consumo de activaciones, que para entradas de 1333 x 800 suele situarse en el rango de 2 a 4 GB en GPUs de consumo.
- GPU recomendadas: el autor reporta 0,10 s por imagen en una RTX 4070 SUPER; cualquier GPU con al menos 8 GB de VRAM deberia ejecutarlo, y modelos de datacenter como A100 o H100 lo aceleran sin problema.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4070 o superiores, siempre que se disponga de suficiente memoria para las activaciones.
- CPU: 2,6 s por imagen con 8 hilos, segun el autor; viable para procesamiento por lotes no interactivo.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en el repositorio); el script `infer.py` cubre imagen, carpeta, video y webcam; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque son herramientas para modelos de lenguaje.
- Latencia y throughput: 0,10 s/imagen en RTX 4070 SUPER (unas 10 imagenes por segundo) y 2,6 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria con los que contrastar parametros, contexto y rendimiento. Como referencia cualitativa, esta linea base de 2020 puede compararse con detectores mas recientes del ecosistema mmdetection (por ejemplo, familias YOLO o DETR) y con otras lineas base de BDD100K, pero no se dispone de sus cifras en esta ficha.

| Modelo | Parametros | Contexto | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN R50-FPN 1x (este) | 69.232.636 | no aplica | 31,0 | bdd100k (uso educativo/investigacion) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- El modelo solo detecta 10 clases; no reconoce peatones en bicicleta como categoria propia, senales especificas ni otros objetos relevantes en conduccion.
- La clase train obtiene AP 0,0 en validacion, por lo que no es fiable para detectar trenes.
- El rendimiento en objetos pequenos es bajo (APs de 13,8), lo que limita su uso en escenas con objetos lejanos o de pequeno tamano.
- Es un modelo de 2020: arquitecturas mas recientes superan ampliamente su AP en BDD100K, por lo que no se recomienda como solucion de produccion sin evaluacion previa.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No dispone de capacidades de texto, razonamiento ni agentes; cualquier caso de uso conversacional queda fuera de su alcance.
- El checkpoint original requeria un stack antiguo (PyTorch 1.6, CUDA 10.2); el repositorio ofrece un entorno moderno, pero cambios en versiones futuras de mmdetection pueden romper la compatibilidad.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion, lluvia o desenfoque, habituales en BDD100K; el autor incluye un video de demostracion nocturno, pero no publica metricas desagregadas por condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-r50-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Repositorio de mmdetection: https://github.com/open-mmlab/mmdetection
- Paper de Cascade R-CNN: https://arxiv.org/abs/1712.00726
