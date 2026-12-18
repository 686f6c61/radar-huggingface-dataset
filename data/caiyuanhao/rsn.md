# CaiYuanhao/RSN

## Resumen

RSN (Residual Steps Network) es un modelo de estimacion de pose 2D multi-persona en imagenes, desarrollado originalmente por Yuanhao Cai y colaboradores y presentado en ECCV 2020, donde gano el COCO Keypoint Challenge 2019. Esta ficha corresponde a la variante publicada en Hugging Face como `CaiYuanhao/RSN`, que combina la arquitectura RSN con el backbone RTMPose-X y anade refinadores de pasos residuales, atencion espacial y confianza condicionada por la propuesta de persona.

El modelo sigue un enfoque top-down: primero se detectan las personas con un detector externo (YOLOX-S en el pipeline de demostracion) y despues se estiman los 17 puntos clave del esqueleto COCO sobre cada recorte individual de persona con una resolucion de entrada de 384 x 288 pixeles. Sobre COCO val2017 alcanza un AP de 79,124, ligeramente por encima del RTMPose-X oficial (78,818).

Es relevante porque ofrece un checkpoint autocontenido de 0,2 GB, con licencia Apache 2.0 y pipeline de `keypoint-detection` en PyTorch, listo para descargar y ejecutar en CPU o GPU mediante un script de linea de comandos o una demo Gradio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top-down multi-persona: RSN + RTMPose-X con refinadores de pasos residuales, atencion espacial y confianza condicionada por propuesta |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`rsn-rtmpose-x.pth`, cargable con `torch.load(..., weights_only=True)`) |
| Resolucion de entrada por persona | 384 x 288 |
| Puntos clave | 17 articulaciones COCO |
| Tamano del repositorio | 0,2 GB |
| Detector de personas en pipeline | YOLOX-S (cacheado) |
| SHA-256 del checkpoint | `942d0be0bf9779c2bbef88d2a91cccb6ba6e122ec5bd7c12b81ff26ce958de04` |

## Arquitectura y entrenamiento

RSN es una red convolucional de estimacion de pose que introduce "residual steps": en lugar de agregar las caracteristicas de forma directa, refina progresivamente las representaciones locales a traves de pasos residuales concatenados, lo que mejora la localizacion fina de articulaciones. En esta variante se integra con el backbone RTMPose-X y se anaden mecanismos de atencion espacial y una cabeza de confianza condicionada por la propuesta de persona generada por el detector, de modo que la prediccion de cada punto clave depende del recorte y de la region propuesta.

El entrenamiento se realiza sobre COCO y MPII mediante el script `RTMPose-X/train.py`. La evaluacion reportada utiliza las 5.000 imagenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision).

## Capacidades

- Estimacion de pose 2D multi-persona en imagenes y videos (pipeline con YOLOX-S para deteccion de personas).
- Prediccion de los 17 puntos clave del esqueleto COCO por persona detectada.
- Entrada por recorte de persona a resolucion 384 x 288, con inferencia con flip y OKS NMS para fusionar detecciones.
- Procesamiento de imagenes individuales y de secuencias de video desde la linea de comandos (`RTMPose-X/pipeline.py`).
- Demo interactiva en Gradio (subida de imagen o video, seleccion de ejemplos deportivos y descarga del resultado).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades de agentes ni procesamiento de audio o lenguaje natural.

## Casos de uso

- Analisis deportivo automatizado: a partir de un video de un partido o entrenamiento, el pipeline detecta a los jugadores con YOLOX-S y estima sus 17 articulaciones por fotograma, lo que permite calcular angulos de articulaciones, posturas y trayectorias para evaluacion tecnica.
- Rehabilitacion y fisioterapia: el modelo puede procesar videos de ejercicios grabados con camara convencional y extraer la posicion de hombros, codos, rodillas y tobillos para medir rangos de movimiento y detectar compensaciones posturales.
- Control de calidad ergonomico en puestos de trabajo: con imagenes o video de una linea de montaje, se estima la postura de los operarios y se identifican posturas forzadas o repetitivas para auditorias ergonomicas.
- Animacion y captura de movimiento sin marcadores: el modelo sirve como etapa de extraccion de keypoints para pipelines de retargeting a esqueletos 3D, aprovechando su precision en articulaciones (AP 79,12 en COCO val2017).
- Seguridad y prevencion de caidas en residencias: integrado en un sistema de vision por computador, el modelo detecta la postura de personas mayores y puede disparar alertas cuando la geometria del esqueleto indica una caida.
- Interaccion persona-ordenador y realidad aumentada: el modelo proporciona keypoints en tiempo real sobre recortes de persona para superponer elementos virtuales o controlar avatares en aplicaciones de escritorio o movil.
- Analisis de multitudes y aforo: combinado con el detector de personas, permite contar individuos y analizar su postura y orientacion en escenas con varias personas, gracias al enfoque top-down que trata cada recorte de forma independiente.

## Benchmarks y rendimiento

| Modelo | COCO val2017 AP |
|---|---|
| RTMPose-X oficial | 78,818237 |
| RSN + RTMPose-X | 79,124422 |

La evaluacion usa las 5.000 imagenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS. El pipeline interactivo emplea YOLOX-S para la deteccion de personas, por lo que el tiempo extremo a extremo y las predicciones dependen del fotograma y del numero de personas. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, MPII o CrowdPose) ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB y el checkpoint es un unico archivo `.pth`, por lo que la huella en memoria es moderada y cabe en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el autor ofrece instrucciones de configuracion para CUDA y una demo local para CPU.
- Compatibilidad con GPU de consumo: si, el tamano del checkpoint (0,2 GB) y la resolucion de entrada (384 x 288) son compatibles con tarjetas de gama media y de consumo; no se detalla el modelo minimo.
- Opciones de despliegue: script de linea de comandos `RTMPose-X/pipeline.py` para imagen y video, demo Gradio local (`app.py`) y demo alojada en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles; dependen del fotograma, del numero de personas y del hardware.

## Comparativa con modelos similares

| Modelo | Enfoque | Puntos clave | COCO val2017 AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSN + RTMPose-X (esta ficha) | Top-down, RSN + RTMPose-X | 17 COCO | 79,124 | Apache 2.0 | Hugging Face y GitHub |
| RTMPose-X oficial | Top-down, RTMPose-X | 17 COCO | 78,818 | Apache 2.0 (segun el proyecto RTMPose) | Repositorio RTMPose |
| RSN original (ECCV 2020) | Top-down, RSN | 17 COCO | No disponible en esta informacion | Apache 2.0 (segun la model card) | GitHub del autor |

No se dispone en la informacion proporcionada de datos comparativos con otros estimadores de pose como HRNet, ViTPose o YOLO-Pose; se indica "no disponible" para esos modelos.

## Limitaciones y advertencias

- Es un modelo de vision para estimacion de pose: no procesa texto ni mantiene conversaciones, por lo que las etiquetas de idioma o de pipeline de lenguaje no aplican.
- El enfoque top-down depende del detector de personas (YOLOX-S en el pipeline): si el detector falla o no propone una persona, el modelo no puede estimar su pose.
- El rendimiento extremo a extremo depende del fotograma y del numero de personas; en escenas con muchas personas el coste crece con cada recorte.
- La evaluacion reportada usa 56 propuestas de persona, flip y OKS NMS; los resultados pueden variar con otra configuracion de inferencia.
- Riesgo de alucinacion en el sentido de keypoints espurios en oclusiones severas, recortes parciales o personas muy pequenas; no se documentan umbrales de confianza recomendados.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre COCO y MPII, puede verse afectado por los sesgos de esos datasets en cuanto a distribucion de posturas, iluminacion y demografia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (COCO, MPII) y del detector YOLOX-S empleado en el pipeline.
- No se dispone de informacion sobre cuantizacion, latencia ni requisitos minimos de hardware, lo que dificulta planificar despliegues en produccion sin medir en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaiYuanhao/RSN
- Demo Gradio en Hugging Face Spaces: https://huggingface.co/spaces/CaiYuanhao/RSN
- Repositorio GitHub: https://github.com/caiyuanhao1998/RSN
- Pagina del proyecto: https://caiyuanhao1998.github.io/RSN-Project/
- Paper en arXiv: https://arxiv.org/abs/2003.04030
- Resultados COCO 2019 Keypoints (leaderboard): https://caiyuanhao1998.github.io/RSN-Project/coco-leaderboard-2019.html
- Articulo de interpretacion en Zhihu: https://zhuanlan.zhihu.com/p/112297707
- Checkpoint: https://huggingface.co/CaiYuanhao/RSN/resolve/main/rsn-rtmpose-x.pth
- Manifiesto de configuracion: https://huggingface.co/CaiYuanhao/RSN/blob/main/config.json
