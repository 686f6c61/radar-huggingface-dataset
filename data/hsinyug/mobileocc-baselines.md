# HsinyuG/MobileOcc-Baselines

## Resumen

MobileOcc-Baselines es una coleccion de checkpoints de referencia (baselines) publicados junto al articulo "MobileOcc: A Human-Aware Semantic Occupancy Dataset for Mobile Robots" (ECCV 2026), desarrollado por Junseo Kim, Guido Dumont, Xinyu Gao, Gang Chen, Holger Caesar y Javier Alonso-Mora. No es un modelo de lenguaje, sino un conjunto de modelos de percepcion 3D para robotica movil: predicen ocupacion semantica del entorno y deteccion de peatones a partir de imagenes estereo de una camara frontal.

El paquete incluye cuatro arquitecturas distintas (VoxFormer, BEVDet4D, FlashOcc y Panoptic-FlashOcc) entrenadas sobre el dataset MobileOcc, capturado con la plataforma CODa. Todos los modelos usan la camara estereo-izquierda frontal y se evaluan sobre el split de validacion (secuencias 5, 6, 15, 18 y 21) a 5 Hz, lo que refleja el regimen tipico de un robot movil en interiores y entornos urbanos peatonales.

Su relevancia reside en que proporciona puntos de partida reproducibles para investigacion en percepcion 3D orientada a robots moviles con conciencia de personas, un nicho menos cubierto que la conduccion autonoma. El repositorio ocupa 1,6 GB y las licencias son mixtas: VoxFormer bajo NVIDIA Source Code License-NC y el resto bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: VoxFormer (transformer con query proposals), BEVDet4D (ResNet-50 + depth), FlashOcc (R50 depth4d), Panoptic-FlashOcc (R50 depth4d) |
| Parametros totales | No disponible (no se publica el conteo por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal de 8 fotogramas (8f) en BEVDet4D y FlashOcc |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | Mixta: VoxFormer bajo NVIDIA Source Code License-NC; BEVDet y FlashOcc bajo Apache 2.0; etiquetas MobileOcc bajo CC BY-NC-SA 4.0 |
| Formato de pesos | .pth (PyTorch) |

## Arquitectura y entrenamiento

El repositorio agrupa varios baselines independientes. VoxFormer-T es un transformer que genera propuestas de consulta (query proposals) para reconstruir ocupacion semantica en 3D; incluye un checkpoint de etapa 1 (QPN) y otro de modelo completo. BEVDet4D emplea un backbone ResNet-50 con prediccion de profundidad y agregacion temporal de 8 fotogramas (y una variante de 1 fotograma usada para inicializar los modelos FlashOcc). FlashOcc y Panoptic-FlashOcc usan tambien ResNet-50 con profundidad 4D y 8 fotogramas; la variante panoptica anade segmentacion de instancias y la variante "vel" estima velocidad de peatones.

Todos los modelos se entrenan sobre el dataset MobileOcc, derivado de la plataforma CODa (UT Austin), con etiquetas de ocupacion semantica y anotaciones de peatones. La evaluacion se realiza a 5 Hz sobre cinco secuencias de validacion. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF/DPO (no aplica en percepcion 3D). La innovacion principal es el propio dataset con conciencia de personas y la publicacion de baselines reproducibles con configuraciones y comandos de evaluacion.

## Capacidades

- Ocupacion semantica 3D a partir de una camara estereo frontal (VoxFormer-T, FlashOcc).
- Deteccion de peatones en vista BEV (BEVDet4D 8f).
- Ocupacion panoptica con instancias y clases (Panoptic-FlashOcc).
- Estimacion de velocidad de peatones (Panoptic-FlashOcc-vel: AVE-T, AVE-D, AVE-O).
- Agregacion temporal multi-fotograma (8f) para mejorar la coherencia espacio-temporal.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de percepcion, no un LLM.
- Capacidades multilingues no aplicables; el modelo procesa imagenes, no texto.

## Casos de uso

- Navegacion segura de robots moviles en entornos con peatones: FlashOcc y Panoptic-FlashOcc predicen ocupacion semantica y presencia de personas, lo que permite a un planificador de trayectorias evitar colisiones en tiempo real a 5 Hz.
- Deteccion y seguimiento de peatones en interiores: BEVDet4D 8f ofrece deteccion BEV con AP 41.7, adecuada para sistemas de avoidance en robots de servicio.
- Estimacion de velocidad de peatones para prediccion de trayectorias: Panoptic-FlashOcc-vel proporciona AVE-T 0.97 y AVE-D 0.39, util para anticipar movimientos en pasillos y zonas concurridas.
- Investigacion en percepcion 3D para robotica: los checkpoints sirven como linea base reproducible para comparar nuevas arquitecturas sobre MobileOcc.
- Prototipado rapido con una sola camara estereo: al usar solo la camara estereo-izquierda frontal, reduce el coste de sensorizacion frente a configuraciones multi-camara.
- Benchmarking de ocupacion panoptica: Panoptic-FlashOcc permite evaluar PQ y PQ_Ped (42.5) en escenarios con personas, un caso poco cubierto por datasets de conduccion.
- Reproduccion de resultados del paper: los comandos de evaluacion y configuraciones publicadas permiten replicar las metricas reportadas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validacion de MobileOcc (secuencias 5, 6, 15, 18, 21) a 5 Hz:

| Modelo | Tarea | Metricas |
|---|---|---|
| VoxFormer-T | Ocupacion semantica | IoU 57.81, mIoU 24.89 |
| BEVDet4D 8f | Deteccion de peatones | AP 41.7, AVE-D 0.36, AVE-T 1.00 |
| FlashOcc 8f | Ocupacion semantica | IoU 57.71, mIoU 27.18 |
| Panoptic-FlashOcc 8f | Ocupacion panoptica | IoU 57.83, mIoU 26.64, PQ 19.9, PQ_Ped 42.5, AP 45.5 |
| Panoptic-FlashOcc-vel 8f | Ocupacion panoptica + velocidad | mIoU 26.00, AVE-T 0.97, AVE-D 0.39, AVE-O 0.67 |

No se han publicado en la informacion disponible comparaciones con otros modelos fuera del propio conjunto de baselines.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repo (1,6 GB) y el uso de ResNet-50, se espera un consumo moderado, pero no se confirma.
- GPU recomendadas: no especificadas; el codigo se basa en PyTorch y configuraciones tipo MMDetection3D, por lo que se requieren GPUs compatibles con CUDA.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: scripts de evaluacion `tools/test.py` de cada baseline (BEVDet, FlashOcc, VoxFormer); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; la evaluacion se realiza a 5 Hz, lo que sugiere que el pipeline debe sostener al menos esa frecuencia, pero no se reportan tiempos por fotograma.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxFormer-T (MobileOcc) | Ocupacion semantica | No disponible | No aplica | NVIDIA Source Code License-NC | Checkpoint publico |
| FlashOcc (MobileOcc) | Ocupacion semantica | No disponible | 8 fotogramas | Apache 2.0 | Checkpoint publico |
| Panoptic-FlashOcc (MobileOcc) | Ocupacion panoptica | No disponible | 8 fotogramas | Apache 2.0 | Checkpoint publico |
| BEVDet4D (MobileOcc) | Deteccion de peatones | No disponible | 8 fotogramas | Apache 2.0 | Checkpoint publico |

No se dispone de datos comparativos con baselines externos al paper en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: VoxFormer esta bajo NVIDIA Source Code License-NC, que prohibe uso comercial; las etiquetas MobileOcc son CC BY-NC-SA 4.0 (no comercial).
- Dependencia de una unica camara estereo-izquierda frontal: no aprovecha configuraciones multi-sensor y puede degradarse en oclusiones o condiciones de iluminacion adversas.
- Evaluacion limitada a cinco secuencias de validacion del dataset MobileOcc; la generalizacion a otros dominios no esta garantizada.
- Metricas de ocupacion panoptica relativamente bajas (PQ 19.9), lo que limita su uso directo en produccion sin ajuste fino.
- Riesgo de falsos negativos en deteccion de peatones (AP 41.7 en BEVDet4D), critico en aplicaciones de seguridad.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; las etiquetas de razonamiento no aplican.
- No se documentan sesgos especificos ni analisis de robustez en la informacion disponible.
- Frecuencia de evaluacion de 5 Hz; no se confirma que el modelo alcance mayores regimenes en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/HsinyuG/MobileOcc-Baselines
- Paper (arXiv): https://arxiv.org/abs/2511.16949
- Codigo: https://github.com/JunseoKim19/Occupancy-Dataset/tree/main/baselines
- Dataset: https://huggingface.co/datasets/HsinyuG/MobileOcc-Baselines-Data
- Project page: https://autonomousrobots.nl/paper_websites/mobileocc
- Plataforma CODa: https://amrl.cs.utexas.edu/coda/
- Licencia VoxFormer: https://github.com/NVlabs/VoxFormer/blob/main/LICENSE
- Licencia BEVDet: https://github.com/HuangJunJie2017/BEVDet/blob/dev2.1/LICENSE
