# dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-3x

## Resumen

Cascade R-CNN R50-FPN 3x sobre BDD100K es un detector de objetos de dos etapas con arquitectura en cascada, entrenado especificamente para escenas de conduccion. Lo desarrolla originalmente el grupo SysCV (ETH Zurich) como parte de su zoo de modelos para BDD100K, y esta ficha corresponde a un espejo publicado por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, ya que el host `dl.cv.ethz.ch` de SysCV esta fuera de linea. El checkpoint contiene 69.232.636 parametros en formato safetensors y detecta 10 clases: peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.

El modelo resuelve el problema de deteccion de objetos en imagenes de trafico real con condiciones heterogeneas (dia, noche, lluvia), empleando la estrategia de cascada de cabeceras propuesta en el paper original de Cascade R-CNN (CVPR 2018). Su relevancia actual radica en que es un baseline reproducible y verificado para BDD100K: el espejo incluye un entorno fijado con versiones concretas de PyTorch 2.0.1, mmcv-full 1.7.2 y mmdetection 2.28.2, ademas de un script de inferencia (`infer.py`) que procesa imagenes, video y webcam.

Frente a los detectores de una sola etapa o a los modelos generativos multimodales, este checkpoint ofrece una alternativa ligera y determinista para pipelines de vision clasica en automocion, con verificacion bit a bit contra las predicciones originales de SysCV. Su licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ResNet-50 y FPN (tres cabeceras en cascada) |
| Parametros totales | 69.232.636 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 1280 x 720 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | BDD100K (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cascade R-CNN, que encadena tres cabeceras de deteccion con umbrales de IoU crecientes (0.5, 0.6, 0.7) para refinar progresivamente las propuestas y mejorar la calidad de las cajas. El backbone es un ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), combinado con una Feature Pyramid Network (FPN) que extrae caracteristicas multiescala. La entrada se procesa a 1280 x 720, el tamano nativo de BDD100K, sin redimensionado, con normalizacion ImageNet (media y desviacion estandar).

El entrenamiento se realizo sobre las 70.000 imagenes del split de entrenamiento de BDD100K durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0.04, weight decay 0.0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPU x 4) y aumento de datos multiescala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica un umbral de score de 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: peatón, rider, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json out.json`, con umbral de score configurable (por defecto 0.3).
- Deteccion multiescala gracias a la FPN, con rendimiento desglosado por tamano de objeto (APs, APm, APl).
- Inferencia en GPU y CPU con resultados identicos verificados.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision generativa, audio ni modo thinking: es un detector puro.

## Casos de uso

- Anotacion asistida de datasets de conduccion: el modelo puede preetiquetar imagenes de BDD100K o de dominios similares con las 10 clases del benchmark, acelerando el etiquetado manual y sirviendo como punto de partida para fine-tuning.
- Analisis de trafico urbano: procesar grabaciones de camaras fijas o de vehiculo para contar peatones, ciclistas y vehiculos por fotograma, con la ventaja de que el modelo funciona a 0.08 s/imagen en una RTX 4070 SUPER.
- Monitorizacion nocturna: el checkpoint fue entrenado con el dataset completo de BDD100K, que incluye escenas nocturnas y con mal tiempo, y la demo del autor muestra detecciones sobre clips diurnos y nocturnos.
- Validacion de pipelines de percepcion: al estar verificado bit a bit contra las predicciones de SysCV, sirve como referencia reproducible para comprobar que un entorno de despliegue (CUDA, mmcv, mmdet) produce los resultados esperados.
- Investigacion en deteccion de objetos: baseline para comparar nuevas arquitecturas o estrategias de aumento de datos sobre BDD100K, con resultados publicos de AP, AP50, AP75 y desglose por clase.
- Sistemas de alerta en vehiculo (prototipos): deteccion de peatones y senales de trafico en tiempo real sobre webcam o video, adecuada para pruebas de concepto en entornos controlados.
- Analisis forense de video de trafico: extraccion de objetos y cajas en formato JSON para auditoria posterior de grabaciones, con la ventaja de que el modelo corre en CPU a 2,5 s/imagen si no hay GPU disponible.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K reportados por SysCV y recogidos en la model card:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,7 | 58,0 | 33,1 | 16,2 | 39,0 | 55,2 |
| test | 33,1 | 55,7 | 33,5 | 16,9 | 40,0 | 49,6 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 37,2 |
| rider | 27,5 |
| car | 53,3 |
| truck | 47,9 |
| bus | 49,8 |
| train | 0,0 |
| motorcycle | 27,7 |
| bicycle | 27,2 |
| traffic light | 25,9 |
| traffic sign | 40,8 |

Rendimiento de inferencia declarado por el autor: 0,08 s/imagen en una RTX 4070 SUPER y 2,5 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 69,2 M de parametros en precision completa (unos 277 MB de pesos) y una entrada de 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y al menos 4-6 GB de VRAM deberia ser suficiente. Para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 sobre PyTorch 2.0.1 y Python 3.10 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); el repositorio incluye `infer.py` para imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (aproximadamente 12,5 imagenes/s) y 2,5 s/imagen en 8 hilos de CPU (aproximadamente 0,4 imagenes/s).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN R50-FPN 3x (este) | 69,2 M | 1280 x 720 | 33,7 | BDD100K (solo investigacion) | Hugging Face (espejo) |
| Faster R-CNN R50-FPN (SysCV) | no disponible en la informacion | 1280 x 720 | no disponible en la informacion | BDD100K | SysCV model zoo (host offline) |
| YOLOv8/YOLO11 (Ultralytics) | variable (3-68 M) | 640 x 640 por defecto | no disponible para BDD100K en la informacion | AGPL-3.0 o comercial | GitHub y pesos publicos |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada solo incluye los resultados de este checkpoint. SysCV publica otros detectores en su zoo (Faster R-CNN, RetinaNet, entre otros) bajo el mismo protocolo de evaluacion, pero sus metricas no se detallan aqui. Los modelos YOLO de Ultralytics son la alternativa practica mas habitual por su licencia permisiva y su velocidad, aunque no se dispone de sus cifras en BDD100K en esta ficha.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K permite uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere evaluacion juridica aparte. La config de SysCV es Apache-2.0, pero los pesos derivados del dataset quedan sujetos a la licencia BDD100K.
- Clase `train` con AP 0.0 en validacion: el modelo no detecta trenes de forma fiable, probablemente por su escasa representacion en el dataset.
- Rendimiento bajo en objetos pequenos (APs 16,2 en val): semaforos, senales y peatones lejanos se detectan con dificultad.
- Dependencia de un stack antiguo: mmdetection 2.x y mmcv-full 1.7.2 con PyTorch 2.0.1; la migracion a versiones actuales de mmdetection 3.x requiere conversion de configuracion.
- Origen de los pesos: recuperados de la Wayback Machine (captura del 19 de febrero de 2025) porque el host original esta offline; aunque el MD5 coincide con el archivo de SysCV, la cadena de custodia depende de esa captura.
- Sin capacidades generativas ni de lenguaje: no admite tool calling, agentes ni razonamiento; cualquier tarea de descripcion o VQA requiere un modelo adicional.
- Sesgos del dataset: BDD100K esta sesgado hacia escenas de conduccion en entornos urbanos y condiciones de camara de salpicadero; el rendimiento puede degradarse en otros dominios (drones, camaras de vigilancia, paises no representados).
- Riesgo de falsos positivos y negativos en condiciones adversas (lluvia intensa, noche cerrada) no cuantificado en la model card; conviene validar sobre el dominio objetivo antes de produccion.
- Sin datos de cuantizacion: no se ofrecen variantes INT8 ni FP16 verificadas, por lo que el despliegue en hardware limitado requiere conversion manual y revalidacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-3x
- Repositorio SysCV BDD100K models (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_r50_fpn_3x_det_bdd100k.py
- Paper Cascade R-CNN (CVPR 2018): https://arxiv.org/abs/1712.00726
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
