# dronefreak/newcrfs-nyuv2

## Resumen

NeWCRFs (Swin-L) es un modelo de estimacion de profundidad monocular, es decir, predice un mapa de profundidad denso a partir de una unica imagen RGB. Lo desarrollan Weihao Yuan, Xiaodong Gu, Zuozhuo Dai, Siyu Zhu y Ping Tan (Alibaba Group), y se publico en CVPR 2022. La version que nos ocupa es un espejo no oficial en Hugging Face creado por el usuario dronefreak, que redistribuye los pesos originales sin modificarlos y anade una copia en safetensors junto con un `config.json`.

El modelo combina un codificador Swin Transformer de tamano Large con un decodificador basado en campos aleatorios condicionales (CRF) totalmente conectados sobre ventanas neuronales, de ahi el nombre Neural Window Fully-connected CRFs. Con 270,5 millones de parametros y entrenado sobre el dataset NYUv2 (interiores), su relevancia actual esta en que sirve como referencia academica solida para tareas de profundidad en escenas interiores, con metricas publicadas y pesos faciles de cargar.

La licencia MIT y el formato safetensors facilitan su integracion en pipelines de investigacion y prototipos. No obstante, es un modelo especializado en un unico dataset y tarea, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeWCRFs: codificador Swin Transformer (Swin-L) + decodificador neural-window fully-connected CRF |
| Parametros totales | 270.522.733 (270,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa una imagen por inferencia) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos en FP32 en `.ckpt` y `.safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `model_nyu.ckpt` (checkpoint original PyTorch) y `model.safetensors` (solo pesos, copia bit-exacta) |

## Arquitectura y entrenamiento

NeWCRFs emplea un codificador Swin Transformer Large que extrae caracteristicas multiescala de la imagen de entrada. Sobre esas caracteristicas, el decodificador aplica un modulo CRF totalmente conectado en ventanas neuronales: en lugar de una convolucion o un bloque de atencion convencional, modela dependencias de largo alcance entre parches mediante un mecanismo de ventanas con conexiones completas, lo que permite refinar la profundidad de forma global sin un coste cuadratico sobre toda la imagen.

El entrenamiento se realizo sobre NYUv2, un dataset de escenas interiores con mapas de profundidad densos capturados con sensores RGB-D. La model card no detalla el numero de tokens de entrenamiento ni si hubo etapas de ajuste fino adicionales mas alla del entrenamiento supervisado con la perdida reportada en el paper. Tampoco se documentan tecnicas como decodificacion especulativa, ya que no es un modelo autoregresivo. La innovacion principal es el propio decodificador CRF sobre ventanas neuronales, que sustituye a los bloques de refinamiento habituales en estimacion de profundidad.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB.
- Prediccion de mapas de profundidad con escala metrica aproximada en el dominio de NYUv2 (escenas interiores).
- Extraccion de caracteristicas visuales multiescala mediante Swin-L.
- Refinamiento global de la profundidad mediante el decodificador CRF en ventanas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la entrada de imagen.

## Casos de uso

- Reconstruccion 3D de interiores: a partir de una foto de una habitacion se obtiene un mapa de profundidad que puede proyectarse a nube de puntos para modelado o realidad aumentada, aprovechando que el modelo esta entrenado especificamente en NYUv2.
- Robotica de interior y navegacion: un robot con una camara monocular puede estimar distancias relativas a obstaculos en pasillos y habitaciones, usando el modelo como modulo de percepcion de bajo coste.
- Ayuda a la accesibilidad: generar descripciones de profundidad o alertas de obstaculos para personas con discapacidad visual a partir de la camara del movil.
- Preprocesado para segmentacion o deteccion: el mapa de profundidad sirve como canal adicional en pipelines de vision por computador que operan en interiores.
- Benchmark academico: referencia para comparar nuevos metodos de profundidad monocular en NYUv2 con las metricas AbsRel, RMSE y delta publicadas.
- Prototipado en investigacion: cargar los pesos con el codigo oficial o via safetensors para experimentar con el decodificador CRF en ventanas.
- Escaneo de espacios para inmobiliaria o interiorismo: estimacion rapida de la geometria de una estancia a partir de fotografias.

## Benchmarks y rendimiento

Resultados reportados por los autores en NYUv2 (segun la model card):

| Metrica | Valor |
|---|---|
| Abs Rel | 0.0952 |
| Sq Rel | 0.0443 |
| RMSE | 0.331 |
| RMSE log | 0.1185 |
| delta < 1.25 | 0.923 |
| delta < 1.25^2 | 0.992 |
| delta < 1.25^3 | 0.998 |
| SILog | 9.1023 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en forma de tabla; los valores anteriores son los del propio NeWCRFs (Swin-L) en NYUv2.

## Requisitos de hardware

- VRAM estimada para inferencia: los 270,5 M de parametros en FP32 ocupan aproximadamente 1,1 GB solo en pesos; con activaciones y el codificador Swin-L, se recomienda al menos 4-6 GB de VRAM para una imagen de resolucion tipica de NYUv2.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para lotes grandes o alta resolucion; una RTX 3090 o RTX 4080 es suficiente para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 2070). En cuantizacion no documentada no hay datos; habria que convertir manualmente.
- Opciones de despliegue: el repo esta pensado para PyTorch con el codigo oficial de aliyun/NeWCRFs; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeWCRFs (Swin-L) | 270,4 M | imagen RGB unica | NYUv2 | MIT | Hugging Face (espejo) y repo oficial |
| Depth Anything (variantes) | no disponible en esta ficha | imagen RGB unica | datasets mixtos | no disponible | Hugging Face |
| MiDaS (variantes) | no disponible en esta ficha | imagen RGB unica | datasets mixtos | no disponible | Hugging Face |

No se dispone de datos verificados en la informacion proporcionada para comparar parametros, contexto o rendimiento de NeWCRFs frente a MiDaS o Depth Anything; la comparativa anterior es orientativa y los campos no confirmados se marcan como no disponibles.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son los originales, pero el repositorio no esta mantenido por los autores y podria desaparecer o cambiar.
- Entrenado exclusivamente en NYUv2 (interiores); el rendimiento fuera de ese dominio (exteriores, escenas nocturnas, objetos no vistos) puede degradarse.
- La profundidad predicha es relativa o de escala aproximada; no se garantiza precision metrica absoluta sin calibracion.
- Riesgo de artefactos en superficies reflectantes, transparentes o con poca textura.
- No es un modelo generativo: no produce texto ni razonamiento, por lo que no debe usarse para tareas linguisticas.
- Licencia MIT permite uso comercial, pero conviene citar el trabajo original y revisar los terminos del codigo oficial de aliyun/NeWCRFs.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de NYUv2.
- El repo incluye un video de demo y assets que aumentan el tamano del repositorio (2,2 GB), algo a tener en cuenta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/newcrfs-nyuv2
- Paper (arXiv): https://arxiv.org/abs/2203.01502
- Codigo oficial: https://github.com/aliyun/NeWCRFs
- Dataset mirror NYUv2: https://huggingface.co/datasets/dronefreak/NYUv2
