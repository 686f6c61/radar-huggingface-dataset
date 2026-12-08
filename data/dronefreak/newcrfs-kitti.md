# dronefreak/newcrfs-kitti

## Resumen

NeWCRFs (Swin-L) entrenado sobre KITTI (particion de Eigen) es un modelo de estimacion de profundidad monocular. Se trata de un espejo no oficial de los pesos originales publicados por el grupo de Alibaba en el repositorio `aliyun/NeWCRFs`, correspondientes al articulo "NeW CRFs: Neural Window Fully-connected CRFs for Monocular Depth Estimation" presentado en CVPR 2022. El espejo anade una copia de los pesos en formato `safetensors` y un `config.json` con metadatos de arquitectura, dataset y procedencia, pero no modifica los pesos originales.

El modelo resuelve el problema de inferir un mapa de profundidad denso a partir de una unica imagen RGB, una tarea central en percepcion para conduccion autonoma, robotica y reconstruccion 3D. Combina un codificador Swin Transformer de tamano Large con un decodificador basado en campos aleatorios condicionales (CRF) totalmente conectados sobre ventanas neuronales, lo que le permite modelar dependencias de largo alcance entre regiones de la imagen sin la explosion computacional de un CRF global.

Con 270,5 millones de parametros y un peso de repositorio de 2,2 GB, es un modelo de tamano medio-grande orientado a precision mas que a despliegue en dispositivos de bajos recursos. Su relevancia actual radica en que sigue siendo una referencia solida en la literatura de profundidad monocular supervisada y en que este espejo facilita su uso con el ecosistema de Hugging Face y con `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeWCRFs: codificador Swin Transformer (Swin-L) con decodificador de CRF totalmente conectado sobre ventanas neuronales |
| Parametros totales | 270.522.733 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `model_kittieigen.ckpt` (checkpoint original PyTorch) y `model.safetensors` (copia bit-exacta de los tensores del modelo) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno NeWCRFs: un codificador Swin Transformer en variante Large extrae caracteristicas multiescala de la imagen de entrada, y un decodificador basado en CRF neuronales con ventanas locales modela las relaciones entre parches de forma iterativa. La innovacion principal del articulo es sustituir el CRF denso global, cuya complejidad crece de forma cuadratica con el numero de pixeles, por ventanas neuronales no solapadas con conexiones totalmente conectadas dentro de cada ventana, lo que reduce el coste computacional manteniendo la capacidad de modelar contexto amplio.

El modelo esta entrenado de forma supervisada sobre el split de Eigen del dataset KITTI, un conjunto de escenas de conduccion urbana y de carretera con anotaciones de profundidad dispersas obtenidas por LiDAR. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de refinamiento posteriores como RLHF o DPO (no aplicables a esta tarea). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una unica imagen RGB.
- Prediccion de mapas de profundidad con metricas de error absoluto relativo bajas (Abs Rel 0.052 segun los autores).
- Modelado de estructura global de la escena gracias al decodificador CRF sobre ventanas neuronales.
- Capacidad de generalizacion dentro del dominio de conduccion (KITTI), con buen rendimiento en escenas de carretera y entorno urbano.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento explicito, vision adicional, audio ni otras modalidades.

## Casos de uso

- Percepcion para conduccion autonoma: el modelo genera mapas de profundidad densos a partir de camaras monoculares, utiles para estimar distancias a obstaculos y planificacion de trayectorias en vehiculos con sensores limitados.
- Robotica movil: integracion en robots con una sola camara para navegacion y evitacion de obstaculos, aprovechando la precision del modelo en escenas estructuradas.
- Reconstruccion 3D a partir de video: al aplicarse fotograma a fotograma sobre secuencias de camara, permite generar nubes de puntos o mapas de profundidad temporales para modelado de entorno.
- Aumento de datos sinteticos: uso de los mapas de profundidad predichos para generar efectos de desenfoque, oclusion o composicion en pipelines de vision por computador.
- Analisis de escenas de trafico: extraccion de profundidad para tareas de segmentacion, deteccion de objetos o analisis de accesibilidad en imagenes de calle.
- Investigacion en profundidad monocular: linea base reproducible para comparar nuevos metodos de estimacion de profundidad sobre KITTI, gracias a la disponibilidad de pesos y configuracion.
- Prototipado rapido en Hugging Face: carga de pesos con `safetensors` y `config.json` para experimentos sin depender del formato de checkpoint original.

## Benchmarks y rendimiento

Resultados reportados por los autores del articulo sobre KITTI (split de Eigen):

| Metrica | Valor |
|---|---|
| Abs Rel | 0.052 |
| Sq Rel | 0.1482 |
| RMSE | 2.0716 |
| RMSE log | 0.078 |
| delta < 1.25 | 0.975 |
| delta < 1.25^2 | 0.997 |
| delta < 1.25^3 | 0.999 |
| SILog | 6.9859 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros modelos en este espejo; para tablas completas se remite al repositorio oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 270,5 millones de parametros en precision FP32, los pesos ocupan aproximadamente 1,08 GB; con activaciones y buffers de inferencia se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para maxima velocidad; tambien funciona en GPUs de gama media como RTX 3090, RTX 3080 o RTX 4070.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM, incluyendo RTX 3060, RTX 4060 y similares.
- Opciones de despliegue: el modelo se ejecuta con el codigo oficial de `aliyun/NeWCRFs` (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (Abs Rel en KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeWCRFs (Swin-L) | 270,5 M | imagen RGB unica | 0.052 | MIT | Hugging Face (espejo) y repo oficial |
| Alternativas de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de otros modelos comparables (por ejemplo, variantes de MiDaS, Depth Anything o BinsFormer) para esta misma metrica y configuracion, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos a los originales, pero el mantenimiento y soporte dependen del autor del espejo, no de Alibaba.
- Entrenado exclusivamente sobre KITTI (split de Eigen), por lo que su generalizacion a otros dominios (interiores, escenas aereas, imagenes nocturnas) puede degradarse.
- La profundidad es relativa al rango y calibracion de KITTI; no se garantiza precision metrica absoluta fuera de ese dominio.
- Riesgo de artefactos y alucinacion de estructura en regiones con poca textura, superficies reflectantes o iluminacion atipica.
- Sesgos potenciales derivados de la composicion del dataset KITTI (escenas de conduccion en Alemania, condiciones diurnas y climatologia limitada).
- La licencia MIT permite uso comercial, pero las imagenes de KITTI usadas en la demo tienen licencia CC BY-NC-SA 3.0, lo que restringe su uso a fines no comerciales.
- No se documentan cuantizaciones oficiales ni soporte para despliegue en edge; el uso en produccion requiere integrar el codigo oficial.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/newcrfs-kitti
- Repositorio oficial de codigo: https://github.com/aliyun/NeWCRFs
- Articulo (arXiv): https://arxiv.org/abs/2203.01502
- Dataset KITTI: https://www.cvlibs.net/datasets/kitti/
