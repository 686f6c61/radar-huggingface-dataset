# dronefreak/simipu-r50-nyuv2-imagenet

## Resumen

SimIPU R50 NYUv2 ImageNet es un modelo de estimacion de profundidad monocular basado en una red ResNet-50 con una cabeza de profundidad del Monocular-Depth-Estimation-Toolbox, afinado sobre el dataset NYUv2 durante 24 epocas. Lo desarrolla el equipo de Zhenyu Li et al. en el contexto del paper SimIPU (AAAI 2022), que propone un preentrenamiento no supervisado que combina imagenes 2D y nubes de puntos 3D para aprender representaciones visuales con conciencia espacial. Este repositorio concreto es un espejo no oficial (community-mirror) publicado por el usuario dronefreak que redistribuye los pesos oficiales sin modificarlos, anadiendo una copia en safetensors y un config.json.

El modelo resuelve la tarea de estimacion de profundidad densa a partir de una unica imagen RGB, prediciendo un mapa de profundidad por pixel. Su relevancia es fundamentalmente comparativa: forma parte de una ablacion del paper original que contrasta distintas inicializaciones del encoder (sin preentrenamiento, ImageNet supervisado, SimIPU sobre KITTI y SimIPU sobre Waymo) manteniendo fija la cabeza de profundidad. Esta variante corresponde a la inicializacion ImageNet supervisada.

Con 77,8 millones de parametros y un tamano de repositorio de 1,2 GB, es un modelo compacto orientado a investigacion y a pipelines de vision por computador, no a generacion de texto. No es un modelo de lenguaje: no procesa ni genera lenguaje natural, y sus capacidades se limitan a la prediccion de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (encoder) + cabeza de profundidad del Monocular-Depth-Estimation-Toolbox |
| Parametros totales | 77.823.809 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch original (super_imagenet_nyu.pth) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional de tipo ResNet-50 como encoder, acoplada a una cabeza de estimacion de profundidad implementada en el Monocular-Depth-Estimation-Toolbox. El encoder parte de una inicializacion con preentrenamiento supervisado en ImageNet, y el conjunto completo se afina sobre NYUv2 durante 24 epocas. El modelo predice profundidad densa por pixel a partir de una imagen RGB, con evaluacion sobre el recorte de Eigen y aumento por flip horizontal.

El trabajo original SimIPU propone un preentrenamiento no supervisado que alinea representaciones de imagenes 2D con nubes de puntos 3D para inducir sensibilidad espacial en el encoder. Este repositorio concreto no aplica ese preentrenamiento: es la variante de control con inicializacion ImageNet supervisada, incluida en la ablacion comparativa del paper. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras de entrenamiento, la composicion del dataset NYUv2 empleada mas alla de su identificacion, ni el uso de tecnicas de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Estimacion de profundidad monocular densa: genera un mapa de profundidad por pixel a partir de una imagen RGB.
- Evaluacion comparativa de estrategias de preentrenamiento: sirve como referencia de control (ImageNet supervisado) frente a inicializaciones SimIPU.
- Inferencia sobre escenas interiores: el modelo esta afinado sobre NYUv2, un dataset de escenas de interior.
- Integracion con el Monocular-Depth-Estimation-Toolbox para carga de pesos y evaluacion estandarizada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Investigacion en estimacion de profundidad: usar este checkpoint como linea base ImageNet supervisada para comparar con variantes SimIPU sobre KITTI y Waymo en experimentos de ablacion de preentrenamiento.
- Reconstruccion 3D de interiores: a partir de la profundidad predicha por imagen se pueden generar nubes de puntos o mapas de disparidad para escenas de interior, aprovechando el afinado sobre NYUv2.
- Robotica de interior y navegacion: el modelo puede proporcionar una senal de profundidad densa a bajo coste computacional (77,8 M de parametros) para tareas de evitacion de obstaculos en entornos domesticos.
- Realidad aumentada y efectos de desenfoque: la profundidad por pixel permite segmentar primer plano y fondo para aplicar desenfoque selectivo o insertar objetos virtuales de forma coherente.
- Pipelines de vision por computador en produccion: al ser un modelo compacto con licencia Apache-2.0, puede desplegarse en GPUs de consumo para preprocesar imagenes antes de etapas posteriores (deteccion, segmentacion).
- Reproducibilidad y auditoria: el repositorio incluye el checkpoint original y una copia bit-exacta en safetensors, lo que facilita la verificacion de resultados publicados en el paper.
- Docencia y formacion: sirve como ejemplo practico de carga de pesos con safetensors y de evaluacion con el toolbox oficial en cursos de vision por computador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Abs Rel (NYUv2, +flip) | 0.143 |

Este es el unico resultado reportado por los autores en la informacion disponible para esta variante. No se han publicado en la informacion proporcionada resultados de otros benchmarks (RMSE, delta1, etc.) ni comparaciones numericas con las variantes SimIPU.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision FP32, aproximadamente 0,3 GB para los pesos (77,8 M de parametros); con activaciones y lotes pequenos, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha el rendimiento de las GPU de gama alta por su tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: el modelo se carga con el Monocular-Depth-Estimation-Toolbox oficial o mediante safetensors.torch.load_file; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimIPU R50 NYUv2 ImageNet (este) | 77,8 M | imagen RGB | Abs Rel 0.143 (NYUv2) | Apache-2.0 | Hugging Face (espejo) |
| SimIPU R50 NYUv2 (variante SimIPU KITTI) | 77,8 M (misma arquitectura) | imagen RGB | no disponible en la informacion | Apache-2.0 | repositorio oficial |
| SimIPU R50 NYUv2 (variante SimIPU Waymo) | 77,8 M (misma arquitectura) | imagen RGB | no disponible en la informacion | Apache-2.0 | repositorio oficial |
| ResNet-50 NYUv2 sin preentrenamiento | 77,8 M (misma arquitectura) | imagen RGB | no disponible en la informacion | Apache-2.0 | repositorio oficial |

Las tres variantes adicionales pertenecen a la misma ablacion del paper y comparten arquitectura y tamano; la informacion disponible no incluye sus metricas numericas, por lo que no es posible una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Es un espejo no oficial: no cuenta con el respaldo de los autores originales y podria cambiar o retirarse a peticion de estos.
- Dominio limitado: el afinado se realiza sobre NYUv2 (escenas de interior), por lo que el rendimiento en exteriores o escenas muy distintas puede degradarse.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento, codigo ni tool calling.
- Precision limitada: el Abs Rel de 0.143 es razonable para la tarea pero no representa el estado del arte actual en estimacion de profundidad monocular.
- Riesgo de predicciones erroneas en superficies reflectantes, transparentes o con poca textura, habitual en estimacion de profundidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene citar el trabajo original y verificar los terminos del repositorio oficial.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.
- La carga requiere el codigo oficial del toolbox; no hay integracion directa con frameworks de inferencia de alto nivel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/simipu-r50-nyuv2-imagenet
- Paper SimIPU (arXiv 2112.04680): https://arxiv.org/abs/2112.04680
- Repositorio oficial Monocular-Depth-Estimation-Toolbox: https://github.com/zhyever/Monocular-Depth-Estimation-Toolbox
- Dataset NYUv2 (espejo en el Hub): https://huggingface.co/datasets/dronefreak/NYUv2
