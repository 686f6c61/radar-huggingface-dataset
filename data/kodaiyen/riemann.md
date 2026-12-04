# kodaiyen/RiEMann

## Resumen

RiEMann es un modelo de aprendizaje para manipulacion robotica que predice directamente la pose objetivo del efector final (posicion y rotacion en SE(3)) a partir de una nube de puntos de la escena, sin necesidad de segmentar previamente la nube. Lo desarrolla el grupo PKU-EPIC (Chongkai Gao y colaboradores) y se describe en el articulo arXiv:2403.19460. El repositorio de Hugging Face que nos ocupa, kodaiyen/RiEMann, contiene checkpoints reentrenados por un tercero con el codigo original, no los pesos oficiales de los autores.

La arquitectura es equivariante a SE(3) y se compone de dos redes: SE3SegNet, invariante a SE(3), que genera un mapa de saliencia por punto y un punto de referencia ponderado; y SE3ManiNet, que recorta la nube alrededor de esa referencia y predice la posicion (heatmap de tipo 0) y la orientacion (tres vectores de tipo 1 ortonormalizados en inferencia). El modelo trabaja sobre nubes de puntos con coordenadas xyz y color rgb, con voxel de 0,01 m y hasta 8192 puntos por frame.

Es relevante porque evita el paso de segmentacion, historicamente un cuello de botella en pipelines de manipulacion, y porque ofrece checkpoints funcionales para cuatro tareas concretas (pick y place de una taza y de un plano) con datos reales e Isaac Sim. No es un modelo de lenguaje: es un modelo de robotica de proposito especifico, con licencia MIT y dependencias de PyTorch, DGL, PyG y e3nn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante a SE(3) sobre nube de puntos; dos modulos (SE3SegNet invariante + SE3ManiNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 8192 puntos por frame (hasta 2500 tras downsample) |
| Tipos de cuantizacion | no disponible (checkpoints en float32, `.pth`) |
| Idiomas soportados | no aplica (modelo de robotica, sin procesamiento de lenguaje) |
| Licencia | MIT (© 2023 PKU-EPIC) |
| Formato de pesos | PyTorch `state_dict` (`.pth`), cargados con `torch.load` + `load_state_dict` |

## Arquitectura y entrenamiento

La arquitectura combina dos redes. SE3SegNet es invariante a SE(3): recibe la nube completa y produce un heatmap de saliencia por punto y un punto de referencia ponderado por ese heatmap. SE3ManiNet recorta la nube alrededor del punto de referencia (radio `distance_threshold` de 0,16 m para mug pick y 0,2 m para el resto) y predice la posicion mediante un heatmap de tipo 0 y la orientacion mediante tres vectores de tipo 1 que se ortonormalizan en inferencia. Ambas redes usan `voxel_size` de 0,01 m y se apoyan en e3nn para las operaciones equivariantes, con DGL y PyG para el procesamiento de grafos y nubes.

El entrenamiento de estos checkpoints (reentrenamiento por kodaiyen, no los pesos oficiales) usa 10 demos por tarea, cada una con 20 frames de 8192 puntos. Mug pick y plane pick se entrenan con datos reales; mug place y plane place con 10 demos generadas en Isaac Sim 5.1. SegNet se entrena 200 epocas y ManiNet 500 epocas con `ref_point: "gt"`. El preprocesado `downsample_table` elimina puntos de mesa por color fijo (`[0.1176, 0.4392, 0.4078]`) y reduce la nube a 2500 puntos. No se documenta uso de RLHF ni DPO (no aplica al dominio).

## Capacidades

- Prediccion de pose SE(3) completa (posicion y orientacion) del efector final a partir de nube de puntos xyz+rgb.
- Manipulacion pick-and-place sin segmentacion previa de la nube.
- Generalizacion a nuevas poses de objeto y a escenas con distractores (evaluado en Isaac Sim).
- Inferencia casi en tiempo real (el titulo del articulo lo indica; no se aportan cifras de latencia en la informacion disponible).
- Cuatro tareas entrenadas: mug pick, mug place (en estante), plane pick y plane place (en balda).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de robotica de proposito especifico.

## Casos de uso

- Pick-and-place de objetos rigidos en laboratorio: usar los checkpoints de mug pick/place para probar el pipeline RiEMann sobre un brazo real, aprovechando que predice la pose directamente sin segmentar.
- Investigacion en equivariancia SE(3): servir de base reproducible para comparar arquitecturas equivariantes frente a alternativas no equivariantes en tareas de manipulacion.
- Generacion de datos sinteticos con Isaac Sim: reutilizar la receta de 10 demos y el calibrado de color para entrenar nuevas tareas place en simulacion antes de trasladarlas a robot.
- Evaluacion de robustez ante distractores: el checkpoint de mug place mantiene 99,0 % de exito en el setting `distracting`, util para estudiar sensibilidad a objetos no relevantes.
- Prototipado rapido de tareas de colocacion: la configuracion `ref_point: "gt"` y los radios documentados permiten montar una tarea nueva en pocas horas de entrenamiento.
- Docencia y divulgacion: ejemplo autocontenido de manipulacion equivariante con dependencias claras (PyTorch 2.0.1, DGL 1.1.2, e3nn) y pesos descargables con un solo comando.

## Benchmarks y rendimiento

Resultados de los checkpoints place en escenas Isaac Sim retenidas (5 settings x 20 escenas, 10 inferencias por escena; exito si el objeto reposa en el objetivo; para el plano, dentro de 1,2 cm y 8°). Medias sobre las 10 ejecuciones:

| Tarea | Setting | Exito | Error posicion mediana (cm) | Error rotacion mediano (°) |
|---|---|---|---|---|
| Mug place | training | 100% | 0,10 | 0,39 |
| Mug place | newpose | 100% | 0,10 | 0,37 |
| Mug place | instance | 100% | 0,09 | 0,42 |
| Mug place | distracting | 99,0% | 0,08 | 0,41 |
| Mug place | all | 98,5% | 0,09 | 0,48 |
| Plane place | training | 100% | 0,05 | 0,59 |
| Plane place | newpose | 61,5% | 0,07 | 3,30 |
| Plane place | instance | 100% | 0,04 | 0,57 |
| Plane place | distracting | 98,5% | 0,04 | 0,78 |
| Plane place | all | 49,0% | 0,04 | 20,88 |

Los checkpoints pick se entrenaron con datos reales y no tienen conjunto de evaluacion con ground truth, por lo que no hay resultados cuantitativos. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria (los configs fijan `device: "cuda:0"`; ajustable en maquinas multi-GPU).
- VRAM estimada: no disponible; el modelo opera sobre nubes de hasta 8192 puntos y dos redes ligeras, por lo que cabe con holgura en GPUs consumer, aunque no se publica cifra.
- GPUs recomendadas: no disponible; cualquier GPU CUDA compatible con PyTorch 2.0.1, DGL 1.1.2 y e3nn deberia servir.
- Despliegue: inferencia via `scripts/testing/infer.py` del repositorio de codigo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia cualitativa del mismo dominio cabe citar el propio RiEMann oficial (pesos de los autores, no incluidos aqui) y otras aproximaciones de manipulacion equivariante, pero sin cifras verificables no es posible establecer una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RiEMann (estos checkpoints) | no disponible | 8192 puntos/frame | MIT | Hugging Face (kodaiyen/RiEMann) |
| RiEMann oficial (autores) | no disponible | no disponible | MIT (codigo) | no disponible en esta busqueda |
| Alternativas equivariantes SE(3) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Plane place se degrada con nuevas poses: 61,5 % en `newpose` y 49,0 % en `all`, con errores de rotacion medios de 60-80° (plano volcado o mal orientado).
- Plane pick: la mesa de los datos reales no tiene el color de referencia; `downsample_table` solo elimina unos 1800 de unos 6500 puntos de mesa, de modo que cerca del 76 % de la entrada es mesa.
- Mug pick: la trayectoria 7 del `demo.npz` real tiene etiqueta degenerada (`seg_center = 0`, `axes = I`) y el loader de entrenamiento no la filtra.
- Los checkpoints de simulacion se entrenaron con renderizados calibrados al color de los datos reales y no se han probado en un robot real.
- El preprocesado depende de un color de mesa fijo; escenas con otro color requieren ajustar `downsample_table`.
- No son los pesos oficiales de los autores: fueron reentrenados por un tercero, lo que limita su trazabilidad frente a los originales.
- Riesgo de sobreajuste a las cuatro tareas entrenadas (mug/plane, pick/place); no hay evidencia de generalizacion a otros objetos.
- Licencia MIT permite uso comercial, pero el codigo base esta sujeto a su propio `LICENSE.txt` (© 2023 PKU-EPIC); conviene revisarlo antes de produccion.
- Sin datos de sesgo, alucinacion ni multilingue: no aplican al dominio, pero tampoco se documentan evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kodaiyen/RiEMann
- Articulo: https://arxiv.org/abs/2403.19460
- Pagina del proyecto: https://riemann-web.github.io/
- Repositorio de codigo: no disponible en la informacion proporcionada (la model card remite al repositorio RiEMann, sin URL explicita)
- Cita: Gao, Chongkai; Xue, Zhengrong; Deng, Shuying; Liang, Tianhai; Yang, Siqi; Zhu, Yuke. "RiEMann: Near Real-Time SE(3)-Equivariant Robot Manipulation without Point Cloud Segmentation". arXiv:2403.19460, 2024.
