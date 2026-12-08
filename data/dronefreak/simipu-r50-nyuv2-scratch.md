# dronefreak/simipu-r50-nyuv2-scratch

## Resumen

SimIPU R50 NYUv2 scratch es un modelo de estimacion de profundidad monocular basado en una red ResNet-50 entrenada desde cero (sin inicializacion ImageNet) y ajustada sobre el dataset NYUv2 durante 24 epocas. Lo desarrolla el equipo de Zhenyu Li en el marco del proyecto SimIPU (AAAI 2022) y se distribuye a traves del Monocular-Depth-Estimation-Toolbox. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que anade un `config.json` y una copia de solo pesos en `model.safetensors`, manteniendo los pesos bit a bit identicos al checkpoint original.

El modelo resuelve la tarea de estimacion de profundidad densa a partir de una unica imagen RGB, devolviendo un mapa de profundidad por pixel. Su relevancia es fundamentalmente comparativa: forma parte de un conjunto de variantes del mismo backbone con distintas inicializaciones (desde cero, ImageNet supervisado, SimIPU sobre KITTI, SimIPU sobre Waymo) que permiten aislar el efecto del preentrenamiento auto-supervisado espacial en la calidad final de la profundidad.

Con 77,8 millones de parametros, arquitectura ResNet-50 y una licencia Apache-2.0, es un modelo ligero y adecuado para experimentacion en investigacion y para pipelines de profundidad en entornos con recursos limitados. No es un modelo de lenguaje y no dispone de capacidades generativas ni de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (encoder) + depth head del Monocular-Depth-Estimation-Toolbox; variante SimIPU |
| Parametros totales | 77.823.809 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; compatible con cuantizacion estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`scratch_nyu.pth`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de tipo ResNet-50 que actua como encoder de una cabeza de estimacion de profundidad del Monocular-Depth-Estimation-Toolbox. En esta variante concreta, el encoder se inicializa desde cero (sin pesos ImageNet ni SimIPU) y se entrena de forma supervisada junto con la cabeza sobre NYUv2 durante 24 epocas. El objetivo es servir como linea base de comparacion frente a las variantes con preentrenamiento supervisado (ImageNet) y auto-supervisado espacial (SimIPU sobre KITTI y sobre Waymo).

El trabajo original SimIPU propone un preentrenamiento no supervisado que combina imagenes 2D con nubes de puntos 3D para aprender representaciones con conciencia espacial. En este repositorio, sin embargo, la variante "scratch" no aplica dicho preentrenamiento: precisamente cuantifica el rendimiento sin el. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset mas alla de NYUv2, ni si se emplearon tecnicas de aumento o regularizacion especificas.

## Capacidades

- Estimacion de profundidad monocular densa por pixel a partir de una imagen RGB.
- Prediccion de mapas de profundidad evaluables con la metrica AbsRel en el recorte de Eigen.
- Evaluacion con aumento por flip horizontal (+flip), segun los resultados reportados.
- Uso como linea base en estudios comparativos de estrategias de preentrenamiento de encoder.
- Integracion con el codigo oficial del Monocular-Depth-Estimation-Toolbox para entrenamiento y evaluacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la entrada de imagen para profundidad.

## Casos de uso

- Linea base en investigacion sobre preentrenamiento: sirve para medir cuanto aporta el preentrenamiento SimIPU o ImageNet frente a entrenar desde cero, comparando el AbsRel de 0.205 con las otras variantes del mismo backbone.
- Reconstruccion 3D de interiores: al estar entrenado en NYUv2 (escenas de interior), es adecuado para generar mapas de profundidad en habitaciones y alimentar pipelines de reconstruccion o realidad aumentada en interiores.
- Robotica movil en espacios cerrados: la profundidad monocular permite estimar distancias relativas con una sola camara, util en robots de bajo coste que no llevan LiDAR.
- Navegacion asistida: estimacion de obstaculos y distancia a superficies en tiempo real en entornos domesticos, con un modelo de 77,8 M de parametros que cabe en GPU de consumo.
- Benchmarking de encoders: comparar la variante scratch con las variantes SimIPU-KITTI y SimIPU-Waymo para decidir la inicializacion mas rentable en un proyecto propio.
- Prototipado academico y docencia: modelo ligero y con licencia permisiva para practicas de estimacion de profundidad con el toolbox oficial.
- Preprocesado en pipelines de vision: generar mapas de profundidad como caracteristica adicional para tareas posteriores de segmentacion o deteccion en interiores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Abs Rel (NYUv2, +flip) | 0.205 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es un modelo de lenguaje. Tampoco se aportan tablas comparativas completas con las otras variantes; el autor remite al repositorio oficial para las tablas completas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB solo para pesos (77,8 M de parametros), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es muy ligero y no requiere hardware de gama alta.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo con el codigo del Monocular-Depth-Estimation-Toolbox; carga de pesos via `safetensors.torch.load_file` o del checkpoint `.pth`. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AbsRel NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimIPU R50 NYUv2 scratch (este) | 77,8 M | no aplica | 0.205 (+flip) | Apache-2.0 | Hugging Face (espejo) |
| SimIPU R50 NYUv2 con preentrenamiento SimIPU (KITTI/Waymo) | ~77,8 M | no aplica | no disponible en esta ficha | Apache-2.0 | Repositorio oficial |
| SimIPU R50 NYUv2 con preentrenamiento ImageNet | ~77,8 M | no aplica | no disponible en esta ficha | Apache-2.0 | Repositorio oficial |
| Otros modelos de profundidad monocular (p. ej. MiDaS, Depth Anything) | variable | no aplica | no disponible | variable | Hugging Face |

La comparativa detallada con las variantes del mismo backbone requiere consultar las tablas del repositorio oficial, que no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos al original, pero la distribucion no la realiza el autor del modelo.
- Entrenado exclusivamente en NYUv2 (interiores), por lo que su generalizacion a escenas exteriores o dominios distintos no esta garantizada.
- El AbsRel de 0.205 es relativamente alto frente a modelos de profundidad mas recientes; es una linea base, no un modelo de produccion de alta precision.
- No se documentan sesgos especificos, pero al entrenarse en un dataset acotado puede heredar los sesgos de composicion y de sensores de NYUv2.
- Riesgo de error en superficies reflectantes, transparentes o con poca textura, habitual en estimacion de profundidad monocular.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene citar el trabajo original y revisar los terminos del repositorio oficial.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- La carga de pesos requiere el codigo del toolbox oficial o reconstruir la arquitectura a partir de `config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/simipu-r50-nyuv2-scratch
- Paper SimIPU (arXiv 2112.04680): https://arxiv.org/abs/2112.04680
- Repositorio oficial Monocular-Depth-Estimation-Toolbox: https://github.com/zhyever/Monocular-Depth-Estimation-Toolbox
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
