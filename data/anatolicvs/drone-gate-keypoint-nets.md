# anatolicvs/drone-gate-keypoint-nets

## Resumen

`anatolicvs/drone-gate-keypoint-nets` es una coleccion de redes neuronales de deteccion de puntos clave (keypoints) basadas en ResNet-18, entrenadas especificamente para localizar las esquinas de puertas de drones (drone gates) en entornos simulados con MuJoCo. El modelo lo desarrolla el autor `anatolicvs` como parte de un estudio sobre el efecto del tamano del conjunto de datos en tareas de percepcion para robots, dentro de un proyecto de vision artificial aplicada a drones.

El repositorio contiene exclusivamente ejecuciones entrenadas desde pesos aleatorios (random weights), organizadas por numero de imagenes de entrenamiento y semilla. Las ejecuciones inicializadas con pesos de ImageNet se mantienen privadas por las restricciones de licencia no comercial de dicho dataset. El modelo resuelve un problema concreto de percepcion visual: estimar la posicion de las esquinas de una puerta en imagenes renderizadas, lo que resulta relevante para navegacion autonoma de drones en circuitos de carreras o entornos controlados.

La relevancia actual radica en que ejemplifica un flujo de trabajo reproducible y de codigo abierto para entrenar modelos de percepcion especificos de dominio desde cero, con datos sinteticos generados en MuJoCo, y con trazabilidad completa de los experimentos (SHA-256 de cada archivo, configuracion de Slurm y codigo fuente publico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red convolucional para deteccion de keypoints) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; formato exacto de los checkpoints no disponible) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ResNet-18 adaptada a la tarea de deteccion de keypoints, es decir, una red convolucional residual que procesa imagenes y predice las coordenadas de las esquinas de las puertas de drones. El entrenamiento se realizo desde pesos inicializados aleatoriamente, sin preentrenamiento en ImageNet, lo que permite distribuir los pesos bajo licencia Apache-2.0 sin las restricciones no comerciales del dataset de ImageNet.

Los datos de entrenamiento provienen del dataset `anatolicvs/drone-gate-keypoints-mujoco`, compuesto por renders propios generados en MuJoCo (con el modelo Skydio X2 de MuJoCo Menagerie, Apache-2.0). El estudio evalua el efecto del tamano del conjunto de datos: los nombres de los archivos indican el numero de imagenes de entrenamiento y la semilla utilizada. El repositorio incluye tres ejecuciones identificadas por job de Slurm (`26187205`, `26188121`, `26188284`), con 30 archivos en total y un tamano de 1.5 GB. El archivo `backup.json` contiene el SHA-256 de cada archivo para verificar integridad. No se dispone de informacion sobre el numero total de tokens, composicion exacta del dataset, ni sobre tecnicas de RLHF/DPO (no aplicables a un modelo de vision). El codigo de entrenamiento esta publicado en el repositorio `intelligentmachinevision`, en la ruta `integrations/drone_mujoco/perception`, con configuracion `slurms/drone_perception.sh`.

## Capacidades

- Deteccion de puntos clave (keypoints) en imagenes: localizacion de las esquinas de puertas de drones.
- Percepcion visual para robotica aerea en entornos simulados con MuJoCo.
- Inferencia sobre imagenes renderizadas sinteticamente.
- No soporta generacion de texto, razonamiento, codigo ni matematicas (es un modelo de vision).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Navegacion autonoma de drones en circuitos: el modelo estima las esquinas de las puertas en cada frame, permitiendo al controlador calcular la pose relativa de la puerta y planificar la trayectoria de paso.
- Validacion de pipelines de percepcion en simulacion: al estar entrenado sobre renders de MuJoCo, sirve como referencia para comparar algoritmos de deteccion de keypoints antes de transferirlos a hardware real.
- Estudio de escalado de datos: las ejecuciones con distinto numero de imagenes permiten analizar como varia la precision de deteccion segun el volumen de datos de entrenamiento, util para disenar estrategias de recoleccion de datos sinteticos.
- Reproduccion de experimentos academicos: el repositorio incluye SHA-256 de cada archivo, configuracion de Slurm y codigo fuente, lo que facilita reproducir exactamente los resultados del estudio.
- Base para fine-tuning en tareas de percepcion de drones: al estar bajo Apache-2.0 y entrenado desde pesos aleatorios, puede reutilizarse como punto de partida para otras tareas de deteccion de keypoints sin restricciones de licencia no comercial.
- Integracion en pipelines de vision por computador: el modelo se carga con PyTorch y puede integrarse en sistemas de inferencia existentes para deteccion de puntos clave en imagenes de puertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una ResNet-18 (arquitectura convolucional ligera), la inferencia es viable en GPU consumer, aunque el tamano exacto de los checkpoints no se detalla.
- GPU recomendadas: no disponible; por la arquitectura ResNet-18, es esperable que funcione en GPUs consumer como RTX 3060/4090, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de la arquitectura, aunque no se confirma en la documentacion.
- Opciones de despliegue: PyTorch (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de keypoints para puertas de drones ni resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders sinteticos de MuJoCo; el rendimiento en imagenes reales de camaras de drones no esta validado en la informacion disponible.
- Las ejecuciones inicializadas con pesos de ImageNet no se publican por restricciones de licencia no comercial de ImageNet; solo estan disponibles los modelos entrenados desde pesos aleatorios.
- No se proporcionan metricas de precision, recall ni error de localizacion de keypoints.
- El modelo esta especializado en puertas de drones; no es generalizable a otras tareas de deteccion de keypoints sin reentrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datos de entrenamiento (renders propios Apache-2.0 y modelo Skydio X2 de MuJoCo Menagerie Apache-2.0).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplicable a un modelo de vision) ni limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/drone-gate-keypoint-nets
- Dataset de entrenamiento: https://huggingface.co/datasets/anatolicvs/drone-gate-keypoints-mujoco
- Codigo fuente: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/drone_mujoco/perception
- MuJoCo Menagerie (Skydio X2): https://github.com/google-deepmind/mujoco_menagerie
