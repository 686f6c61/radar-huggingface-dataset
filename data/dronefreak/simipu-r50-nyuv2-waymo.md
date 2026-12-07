# dronefreak/simipu-r50-nyuv2-waymo

## Resumen

SimIPU R50 NYUv2 Waymo es un modelo de estimacion de profundidad monocular basado en un encoder ResNet-50 preentrenado con SimIPU sobre el dataset Waymo (una quinta parte) y afinado posteriormente sobre NYUv2. Lo publica el usuario dronefreak como espejo no oficial de los pesos del repositorio Monocular-Depth-Estimation-Toolbox de zhyever, manteniendo los pesos originales sin modificar y anadiendo una copia en `model.safetensors` junto a un `config.json`.

El modelo resuelve la tarea de predecir un mapa de profundidad denso a partir de una unica imagen RGB. Su relevancia es principalmente academica y comparativa: forma parte de un estudio sobre estrategias de inicializacion del encoder (sin preentrenamiento, ImageNet supervisado, SimIPU sobre KITTI y SimIPU sobre Waymo) para estimacion de profundidad monocular, y sirve como referencia reproducible de la variante SimIPU-Waymo.

Con 77,8 millones de parametros y una licencia Apache-2.0, es un modelo ligero orientado a investigacion y a pipelines de vision por computador, no a generacion de texto ni a tareas multimodales generales. No dispone de ventana de contexto en el sentido de los modelos de lenguaje, ya que procesa imagenes individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (encoder) + cabeza de profundidad del Monocular-Depth-Estimation-Toolbox; preentrenamiento SimIPU |
| Parametros totales | 77.823.809 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; procesa una imagen por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `simipu_waymo_50e_nyu.pth` (checkpoint original) y `model.safetensors` (copia bit-exacta de los tensores) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder convolucional ResNet-50 con la cabeza de estimacion de profundidad del Monocular-Depth-Estimation-Toolbox. El encoder se inicializa con pesos preentrenados mediante SimIPU, un metodo de preentrenamiento auto-supervisado que alinea representaciones 2D de imagenes con nubes de puntos 3D para aprender caracteristicas con conciencia espacial. En esta variante el preentrenamiento SimIPU se realizo sobre una quinta parte del dataset Waymo.

Tras el preentrenamiento, el modelo completo se afina sobre NYUv2 durante 24 epocas, en el marco de una comparacion de distintas inicializaciones del encoder (ninguna, ImageNet supervisado, SimIPU sobre KITTI y SimIPU sobre Waymo). No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras de entrenamiento, la composicion del dataset mas alla de NYUv2, ni el uso de RLHF o DPO, que no aplican a esta tarea. La innovacion tecnica destacable es el propio esquema de preentrenamiento SimIPU con supervision 2D-3D.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB.
- Prediccion de mapas de profundidad con metrica AbsRel reportada de 0,166 sobre NYUv2 con aumento por volteo horizontal (+flip).
- Evaluacion con recorte de Eigen (Eigen crop), el protocolo habitual en NYUv2.
- Integracion con el codigo oficial del Monocular-Depth-Estimation-Toolbox para construir la red y cargar los pesos.
- Carga de pesos mediante `safetensors.torch.load_file` o mediante el checkpoint `.pth` original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Investigacion comparativa de preentrenamiento: usar esta variante como referencia SimIPU-Waymo frente a las variantes sin preentrenamiento, ImageNet, SimIPU-KITTI y otras inicializaciones para medir el impacto en AbsRel sobre NYUv2.
- Reproduccion de resultados academicos: cargar el checkpoint con el config correspondiente del toolbox oficial para replicar la tabla de resultados del paper SimIPU y verificar la metrica reportada.
- Prototipado de profundidad en robotica movil: emplear el modelo para obtener mapas de profundidad a partir de una camara monocular en entornos interiores tipo NYUv2, como paso previo a la planificacion de trayectorias.
- Realidad aumentada y reconstruccion 3D: generar mapas de profundidad por fotograma para insertar objetos virtuales con oclusion correcta en escenas interiores.
- Analisis de estrategias de inicializacion: estudiar como el preentrenamiento con nubes de puntos 3D (Waymo) transfiere a la estimacion de profundidad en interiores (NYUv2) frente a preentrenamiento supervisado en ImageNet.
- Docencia y experimentacion con el toolbox: servir como ejemplo practico de carga de pesos, construccion de red y evaluacion con el protocolo de Eigen en cursos de vision por computador.
- Base para fine-tuning en dominios especificos: partir de estos pesos para adaptar el modelo a otros datasets de profundidad, aprovechando que los pesos son ligeros (77,8 M de parametros) y la licencia permite uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Abs Rel (+flip) | 0,166 | NYUv2 |

Los resultados completos y las tablas comparativas entre inicializaciones se encuentran en el repositorio oficial del Monocular-Depth-Estimation-Toolbox. No se han publicado en la informacion disponible mas metricas (RMSE, delta1, etc.) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP32 para el modelo (77,8 M de parametros) mas el espacio para activaciones y la imagen de entrada; en la practica cabe en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo es demasiado pequeno para aprovechar GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el codigo oficial del Monocular-Depth-Estimation-Toolbox (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimIPU R50 NYUv2 Waymo (este) | 77,8 M | no aplica | AbsRel 0,166 (NYUv2, +flip) | Apache-2.0 | Hugging Face (espejo) |
| SimIPU R50 NYUv2 KITTI | no disponible | no aplica | no disponible | Apache-2.0 | Monocular-Depth-Estimation-Toolbox |
| ResNet-50 NYUv2 (ImageNet) | no disponible | no aplica | no disponible | Apache-2.0 | Monocular-Depth-Estimation-Toolbox |
| ResNet-50 NYUv2 (sin preentrenamiento) | no disponible | no aplica | no disponible | Apache-2.0 | Monocular-Depth-Estimation-Toolbox |

Las variantes comparables forman parte del mismo estudio del toolbox oficial; los valores numericos de cada una no estan recogidos en la informacion disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos a los del repositorio original, pero la publicacion no cuenta con el respaldo de los autores.
- El modelo esta especializado en escenas interiores tipo NYUv2; su rendimiento en exteriores, escenas nocturnas o condiciones adversas no esta documentado.
- La metrica AbsRel de 0,166 es relativamente alta en terminos absolutos, lo que refleja un modelo de investigacion mas que un sistema listo para produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre NYUv2 hereda las limitaciones de composicion y diversidad de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la red puede generar mapas de profundidad plausibles pero incorrectos en regiones ambiguas o con oclusiones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda citar el trabajo original de SimIPU y el toolbox.
- No se documentan cuantizaciones ni formatos optimizados, por lo que el despliegue requiere el codigo oficial o una reimplementacion compatible.
- El modelo no procesa texto ni mantiene contexto conversacional; cualquier uso que requiera lenguaje queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/simipu-r50-nyuv2-waymo
- Paper SimIPU (arXiv): https://arxiv.org/abs/2112.04680
- Repositorio oficial Monocular-Depth-Estimation-Toolbox: https://github.com/zhyever/Monocular-Depth-Estimation-Toolbox
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
