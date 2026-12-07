# dronefreak/emsanet-r34-nbt1d-sunrgbd

## Resumen

EMSANet (ResNet34-NBt1D) es una red neuronal convolucional multitarea disenada para el analisis de escenas interiores a partir de imagenes RGB-D. La desarrolla el grupo de Neuroinformatica y Robotica Cognitiva de la TU Ilmenau (Daniel Seichter et al.) y se publico en el congreso IJCNN 2022. Resuelve simultaneamente segmentacion semantica, segmentacion de instancias, segmentacion panoptica, estimacion de orientacion de instancias y clasificacion de escena, todo con un unico modelo y una unica pasada hacia delante.

El checkpoint que nos ocupa es un espejo no oficial alojado en Hugging Face por el usuario dronefreak, que redistribuye los pesos originales (publicados en Google Drive por los autores) en formato safetensors y anade un `config.json`. Los pesos son identicos bit a bit a los originales. El modelo tiene 64,3 millones de parametros y esta entrenado sobre el dataset SUN RGB-D con 37 clases semanticas.

La relevancia de este modelo radica en su eficiencia: consigue resultados competitivos en multiples tareas de comprension de escena interior con un coste computacional contenido, lo que lo hace adecuado para robotica movil y sistemas embebidos donde el presupuesto de computo es limitado. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMSANet: dos codificadores ResNet34-NBt1D (RGB y profundidad) con fusion basada en atencion y cabezas multitarea |
| Parametros totales | 64.305.658 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser PyTorch estandar admite FP16/INT8 via herramientas genericas) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` y `r34_NBt1D.pth` (checkpoint original con `state_dict`) |

## Arquitectura y entrenamiento

EMSANet emplea una arquitectura de dos ramas: un codificador ResNet34-NBt1D para la modalidad RGB y otro identico para la modalidad de profundidad. Las caracteristicas de ambas ramas se combinan mediante un mecanismo de fusion basado en atencion que permite al modelo ponderar dinamicamente la informacion visual y la geometrica segun la region de la imagen. Sobre la representacion fusionada se montan cabezas especificas para cada tarea: segmentacion semantica, instancias, panoptica, orientacion de instancias y clasificacion de escena.

Los codificadores se inicializan con pesos preentrenados en ImageNet (incluidos en el repositorio como `pretrained/imagenet_r34_NBt1D.pth`) y el modelo completo se entrena sobre SUN RGB-D con 37 clases semanticas. La model card no detalla el numero exacto de tokens ni la composicion del dataset mas alla de la referencia a SUN RGB-D, ni menciona el uso de RLHF o DPO (tecnicas no aplicables a este tipo de modelo). La innovacion principal es la eficiencia multitarea: un solo backbone compartido resuelve cinco tareas con un coste cercano al de un modelo de una sola tarea.

## Capacidades

- Segmentacion semantica de escenas interiores con 37 clases (suelo, pared, mesa, silla, cama, etc.).
- Segmentacion de instancias y segmentacion panoptica (combinacion de semantica e instancias).
- Estimacion de orientacion de instancias (angulo de rotacion de objetos).
- Clasificacion de escena global (tipo de habitacion).
- Procesamiento conjunto de RGB y profundidad con fusion por atencion.
- Ejecucion multitarea en una sola pasada (no requiere un modelo por tarea).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision.

## Casos de uso

- Robotica movil de interior: el modelo permite a un robot identificar suelo transitable, obstaculos y tipos de habitacion en tiempo real a partir de su camara RGB-D, con un coste de 64M de parametros que cabe en plataformas embebidas.
- Navegacion asistida para personas con discapacidad visual: la segmentacion semantica y la orientacion de instancias permiten describir el entorno (posicion de muebles, puertas, obstaculos) con informacion geometrica util.
- Digitalizacion y modelado 3D de interiores: la salida panoptica y de orientacion facilita la construccion de mapas semanticos de viviendas para aplicaciones de realidad aumentada o inmobiliarias.
- Automatizacion de inventario en entornos domesticos: la deteccion de instancias con orientacion permite localizar y clasificar objetos sobre superficies (mesas, estanterias) en imagenes capturadas por camaras domesticas.
- Analisis de accesibilidad de espacios: la clasificacion de escena y la segmentacion permiten evaluar automaticamente si una habitacion cumple criterios de anchura de paso, presencia de obstaculos o tipo de mobiliario.
- Investigacion en comprension de escena: sirve como linea base reproducible (pesos y codigo publicos) para comparar nuevas arquitecturas multitarea sobre SUN RGB-D.
- Sistemas de vigilancia o monitorizacion de interiores: la deteccion semantica de personas y mobiliario en imagenes RGB-D permite generar alertas sobre cambios en la escena.

## Benchmarks y rendimiento

Resultados reportados por los autores en SUN RGB-D:

| Metrica | Valor |
|---|---|
| mIoU (segmentacion semantica) | 48,39 |
| PQ (calidad panoptica) | 50,15 |
| RQ (calidad de reconocimiento) | 58,14 |
| SQ (calidad de segmentacion) | 84,85 |
| MAAE de orientacion | 14,24 |
| bAcc de clasificacion de escena | 61,83 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP32 para los 64,3M de parametros, mas el coste de activaciones de las dos ramas ResNet34; en la practica cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch y requiere el codigo oficial de EMSANet (TUI-NICR/EMSANet) para construir la red. No hay soporte nativo en vLLM, llama.cpp u Ollama (no es un modelo de lenguaje). Se puede exportar a ONNX o TensorRT con herramientas genericas.
- Latencia y throughput: no disponibles en la informacion proporcionada; el README oficial remite a las tablas de velocidades de inferencia del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMSANet R34-NBt1D (este) | 64,3M | Semantica, instancias, panoptica, orientacion, escena | SUN RGB-D | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| EMSANet R50-NBt1D | no disponible en esta ficha | Las mismas | SUN RGB-D / NYUv2 | Apache-2.0 | GitHub oficial |
| Modelos especificos por tarea (p. ej. Mask R-CNN, DeepLab) | variable | Una sola tarea | COCO / ADE20K | variable | Amplia |

No se dispone de datos de rendimiento comparativo directo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente en escenas interiores de SUN RGB-D; el rendimiento puede degradarse en exteriores, iluminacion extrema u objetos no representados en las 37 clases.
- Requiere entrada RGB-D: necesita imagen de color y mapa de profundidad alineados; sin profundidad el modelo no opera en su configuracion prevista.
- Riesgo de error en clases poco frecuentes: el bAcc de escena (61,83) y el mIoU (48,39) indican margen de error notable en escenas complejas o desordenadas.
- Es un espejo no oficial: aunque los pesos son identicos a los originales, la procedencia y el mantenimiento dependen del usuario que lo aloja; para produccion conviene verificar contra el repositorio oficial.
- Licencia Apache-2.0: permite uso comercial, pero se debe citar el paper original segun solicitud de los autores.
- No es un modelo generativo ni linguistico: no admite prompts de texto ni razonamiento; cualquier caso de uso debe integrarlo en un pipeline de vision.
- Sin garantias de soporte: al ser un espejo comunitario, no hay canal oficial de soporte para esta copia concreta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/emsanet-r34-nbt1d-sunrgbd
- Repositorio oficial de codigo: https://github.com/TUI-NICR/EMSANet
- Paper (IJCNN 2022): https://arxiv.org/abs/2207.04526
- DOI del paper: https://doi.org/10.1109/IJCNN55064.2022.9892852
- Dataset SUN RGB-D (espejo en el Hub): https://huggingface.co/datasets/dronefreak/SUN-RGBD
- Tablas de resultados y pesos oficiales: https://github.com/TUI-NICR/EMSANet#results--weights
