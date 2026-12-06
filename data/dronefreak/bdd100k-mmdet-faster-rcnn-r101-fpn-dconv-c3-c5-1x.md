# dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-dconv-c3-c5-1x

## Resumen

Faster R-CNN con backbone ResNet-101, FPN y convoluciones deformables en las etapas c3-c5, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un checkpoint de vision por computador publicado originalmente en 2020 como baseline oficial del benchmark BDD100K (10 clases) en el servidor de Berkeley, y ahora replicado en Hugging Face por el usuario dronefreak con un entorno fijado y un script de inferencia.

El modelo resuelve la deteccion de diez categorias relevantes para conduccion autonoma (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren) sobre imagenes de dashcam en condiciones de dia y noche. Su relevancia actual es como referencia historica reproducible: permite comparar pipelines modernos contra el baseline de 2020 con pesos verificados bit a bit frente a las predicciones originales de los autores.

Con 61,8 millones de parametros y un peso de repo de 0,9 GB, es un modelo compacto y bien documentado, pero con un mAP@50:95 de 30,8 en validacion, lo que lo situa lejos de los detectores actuales. Su interes es academico y de investigacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con ResNet-101 + FPN + convoluciones deformables (DCN) en c3-c5 |
| Parametros totales | 61.777.950 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el .pth original); config.json y original_config.py incluidos |
| Libreria | mmdetection 2.28.2 (entorno fijado: torch 2.0.1, mmcv-full 1.7.2, Python 3.10) |
| Entrada | fit a 1333 x 800 con keep ratio (1280 x 720 pasa a 1333 x 750) |
| Post-proceso | umbral de score 0.05, NMS con IoU 0.5, maximo 100 cajas por imagen |
| Clases | 10: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas con backbone ResNet-101 preentrenado en ImageNet (via torchvision) e inicializacion de las capas de deteccion desde cero. Sobre el backbone se anade un FPN y se sustituyen las convoluciones 3x3 de las etapas c3, c4 y c5 por convoluciones deformables (DCN), lo que mejora la adaptacion a objetos con geometrias variables tipicas de escenas de trafico. La cabeza RPN y la cabeza RoI siguen el diseno estandar de mmdetection 2.x.

El entrenamiento uso el split train de BDD100K (70.000 imagenes) durante 12 epocas (protocolo 1x), con SGD de learning rate 0.02, decaimiento en las epocas 8 y 11, batch de 8 (4 GPUs Tesla P100 de 16 GB x 2 imagenes) y 104.796 iteraciones en total. La fecha de entrenamiento documentada es el 19 de octubre de 2020. No se menciona RLHF, DPO ni tecnicas de alineacion, por tratarse de un detector supervisado. La innovacion destacable es la verificacion del espejo: el autor confirma que los pesos producen exactamente las mismas 609 cajas y scores que las predicciones de test originales de los autores (con la correccion de 1 px en x2/y2 que aplica su export), tanto en GPU (RTX 4070 SUPER, TF32 desactivado) como en CPU, y publica el SHA-256 del checkpoint.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en las 10 clases de BDD100K.
- Deteccion en video: el script `infer.py` acepta ficheros de video y webcam en directo.
- Salida en formato BDD100K mediante `--json`, ademas de cajas y scores.
- Umbral de score configurable (`--score-thr`, por defecto 0.3) y NMS con IoU 0.5.
- Funciona en GPU CUDA 11.8 y en CPU (entorno alternativo `requirements-cpu.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector puro.
- No tiene modo thinking, vision multimodal ni audio.

## Casos de uso

- Reproduccion de baselines academicos: sirve como referencia exacta del baseline BDD100K de 2020 para comparar nuevos detectores con las mismas metricas y el mismo protocolo de evaluacion.
- Validacion de pipelines de mmdetection: al estar fijado a mmdetection 2.28.2, torch 2.0.1 y mmcv-full 1.7.2, permite comprobar que un entorno moderno reproduce los resultados historicos sin desviaciones.
- Prototipado de sistemas ADAS: deteccion de coches, peatones, semaforos y senales en imagenes de dashcam para experimentos de percepcion en entornos controlados.
- Analisis offline de video de trafico: procesar grabaciones con `infer.py` y exportar detecciones en JSON para estudios de conteo o densidad de trafico.
- Docencia en vision por computador: ejemplo completo de Faster R-CNN con FPN y DCN, con pesos verificados y script de inferencia listo para usar.
- Pruebas de integracion en CPU: con 4,9 s/imagen en 8 hilos de CPU, es viable para lotes pequenos o entornos sin GPU.
- Demo en webcam: `python infer.py 0 --show` permite visualizar detecciones en tiempo real sobre una camara conectada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente por el mirror; el autor indica que las predicciones coinciden con las originales). Box AP en el split de validacion de BDD100K:

| Metrica | Valor |
|---|---|
| mAP@50:95 | 30,8 |
| mAP@50 | 56,3 |
| mAP@75 | 28,7 |
| AP small (APs) | 13,6 |
| AP medium (APm) | 36,2 |
| AP large (APl) | 52,2 |

AP por clase:

| Clase | AP |
|---|---|
| person | 33,4 |
| rider | 24,4 |
| car | 48,3 |
| bus | 48,0 |
| truck | 46,0 |
| bike | 25,3 |
| motor | 23,2 |
| traffic light | 22,8 |
| traffic sign | 36,5 |
| train | 0,0 |

Rendimiento de inferencia documentado: 0,09 s/imagen en una RTX 4070 SUPER y 4,9 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 61,8 millones de parametros y entrada de 1333 x 800, el checkpoint cabe holgadamente en GPUs de consumo (8 GB o menos), aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor valida en RTX 4070 SUPER. El entrenamiento original uso Tesla P100 de 16 GB.
- Cabe en GPU de consumo: si, por el tamano del modelo; el autor lo ejecuta en una RTX 4070 SUPER.
- Despliegue: mmdetection 2.28.2 con torch 2.0.1 y mmcv-full 1.7.2; tambien en CPU con `requirements-cpu.txt`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia: 0,09 s/imagen en RTX 4070 SUPER; 4,9 s/imagen en CPU con 8 hilos. Throughput no publicado.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros detectores en la informacion proporcionada. Como referencia contextual, el propio autor cita el baseline original de 2020 como el mismo modelo; no se incluyen resultados de alternativas como YOLO, DETR o RetinaNet en BDD100K dentro de la informacion disponible.

| Modelo | Parametros | Contexto/entrada | mAP@50:95 (BDD100K val) | Licencia |
|---|---|---|---|---|
| Este modelo (Faster R-CNN R101-FPN DCN 1x) | 61,8 M | 1333 x 800 | 30,8 | BDD100K (no comercial) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido y requiere atencion a los terminos del dataset.
- Rendimiento bajo en clases minoritarias: train con AP 0,0 y traffic light con 22,8, lo que limita su uso en escenarios que dependan de esas categorias.
- AP small de 13,6: los objetos pequenos (senales lejanas, peatones a distancia) se detectan con dificultad.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja iluminacion; el autor solo demuestra cualitativamente clips de dia y noche, sin metricas desglosadas.
- Entorno de ejecucion obsoleto: el entrenamiento original uso mmdetection 2.4.0 y torch 1.6.0, sin kernels para GPUs actuales; el mirror fija mmdetection 2.28.2, pero la compatibilidad futura no esta garantizada.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es un error de uso.
- El mirror no esta verificado de forma independiente por un tercero; la verificacion la aporta el autor del espejo (SHA-256 y comparacion de cajas).
- Sesgos del dataset BDD100K: geografia limitada (principalmente Estados Unidos) y condiciones de captura concretas, lo que puede reducir la generalizacion a otras regiones.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-dconv-c3-c5-1x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-dconv-c3-c5-1x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de Berkeley (checkpoints BDD100K): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
