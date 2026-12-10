# learner1119/pi05-posco-round-dart-mujoco-v4-pi54-50k

## Resumen

pi05-posco-round-dart-mujoco-v4-pi54-50k es un ajuste fino del modelo de politica robotica Pi0.5 (implementacion `pi05` de LeRobot 0.4.4, partiendo de `lerobot/pi05_base`) realizado por el usuario learner1119. El modelo resuelve una tarea de manipulacion bimanual concreta: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un saggar redondo en la bandeja izquierda con la mano izquierda, dentro de un entorno simulado de MuJoCo correspondiente a las tareas POSCO (FFW SH5).

El ajuste se ha entrenado sobre un dataset simulado generado con planificacion de movimiento DART A en MuJoCo, compuesto por 150 episodios (75 por tarea) con perturbaciones deliberadas de 2-3 empujones por episodio sobre la trayectoria del brazo. El modelo opera con representacion de estado y accion de 54 dimensiones (articulaciones de ambos brazos y dedos de ambas manos como objetivos absolutos), tres camaras a 224x224 y chunking de 30 acciones (3 segundos a 10 fps).

Se trata de un artefacto de investigacion muy especifico, con cero descargas y cero likes en el momento de la consulta, sin model card con resultados de evaluacion ni licencia declarada. Su interes es acotado: sirve como referencia de un pipeline de entrenamiento Pi0.5 sobre datos sinteticos de planificacion de movimiento para tareas bimanuales de pick-and-place.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (`pi05` de LeRobot 0.4.4), vision-language-action derivada de `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | tokenizer_max_length 300 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16 por el entrenamiento) |
| Idiomas soportados | no disponible (instrucciones de tarea en texto; idioma no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot con pesos, config y pre/post-procesadores) |

Otros parametros relevantes:

| Parametro | Valor |
|---|---|
| Dimension de estado | 54 (arm_l/r_joint1..7 + finger_l/r_joint1..20) |
| Dimension de accion | 54 (objetivos absolutos de articulacion) |
| max_state_dim / max_action_dim | 64 / 64 |
| Camaras | cam_head, cam_wrist_left, cam_wrist_right (224x224) |
| chunk_size / n_action_steps | 30 / 30 (3 s a 10 fps) |
| Normalizacion | cuantilica de estado y accion |
| Tamano del repo | 7.5 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementacion Pi0.5 de LeRobot, un modelo vision-language-action que combina un backbone de lenguaje preentrenado con proyecciones de estado y accion y codificadores visuales para las camaras. En este ajuste, las dimensiones de estado y accion se elevan a 54 (articulaciones de ambos brazos y 20 articulaciones por mano), manteniendo `max_state_dim` y `max_action_dim` en 64: las proyecciones de entrada y salida conservan las 32 columnas preentrenadas y el resto se inicializa a cero. La longitud maxima de tokens es 300.

El entrenamiento se realizo sobre el dataset simulado `learner1119/posco_square_round_tray_mp_dart_mujoco_v4`, con 150 episodios (75 por tarea) generados mediante planificacion de movimiento DART A en MuJoCo, incluyendo 2-3 empujones por episodio que desplazan el comando del brazo fuera de la trayectoria planificada. La configuracion fue: semilla 42, 50.000 pasos, batch 32, AdamW con lr 2.5e-5, warm-up de 1.000 pasos, decaimiento coseno hasta 2.5e-6, precision bf16 y una unica NVIDIA B200. Se guardan checkpoints cada 10.000 pasos. El uso previsto pasa por `PI05Policy.from_pretrained(path)` y `make_pre_post_processors(policy.config, pretrained_path=path)`, canalizando siempre la inferencia a traves de los procesadores para aplicar las estadisticas de normalizacion.

## Capacidades

- Generacion de acciones de control bimanual de 54 dimensiones (articulaciones de brazos y dedos) a partir de observaciones visuales y texto de tarea.
- Percepcion visual multi-camara: cabeza y dos munecas a 224x224.
- Ejecucion de tareas de pick-and-place con dos objetos (saggar cuadrado y redondo) en dos bandejas.
- Prediccion de chunks de 30 acciones (3 segundos a 10 fps) para control a frecuencia reducida.
- Seguimiento de instrucciones en lenguaje natural para definir la tarea.
- Robustez parcial ante perturbaciones: el dataset incluye empujones deliberados sobre la trayectoria del brazo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Investigacion en aprendizaje por imitacion bimanual: el modelo sirve como punto de partida o referencia para reproducir el pipeline de ajuste de Pi0.5 sobre datos sinteticos de MuJoCo con planificacion DART.
- Generacion de datos sinteticos y evaluacion de robustez: permite comparar el comportamiento del modelo ante trayectorias planificadas frente a trayectorias perturbadas, ya que el entrenamiento incluye empujones controlados.
- Benchmark de politicas VLA en simulacion: util como baseline en entornos MuJoCo de tareas de bandejas para medir tasas de exito de pick-and-place bimanual.
- Desarrollo de pipelines LeRobot: ejemplo funcional de integracion de `PI05Policy`, pre/post-procesadores y checkpoints intermedios cada 10.000 pasos para estudiar la evolucion del entrenamiento.
- Estudio de representaciones de accion de alta dimension: el uso de 54 dimensiones con proyecciones parcialmente inicializadas a cero permite analizar el efecto de ampliar el espacio de acciones sobre un modelo preentrenado.
- Prototipado de control bimanual en laboratorio simulado: base para transferir o comparar estrategias de coordinacion de dos brazos y dos manos en tareas de clasificacion de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 7.5 GB, lo que sugiere que los pesos en bf16 caben en GPUs con al menos 16-24 GB, pero no se confirma en la model card.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por tamano de pesos, una RTX 4090 (24 GB) o A100/H100 serian candidatas, sin confirmacion del autor.
- Cabe en GPU consumer: probablemente si, en funcion del peso real de los pesos y del backend, pero no confirmado.
- Opciones de despliegue: LeRobot (`PI05Policy.from_pretrained` con `make_pre_post_processors`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no son adecuados para este tipo de politica VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-round-dart-mujoco-v4-pi54-50k | no disponible | 300 tokens | Pick-and-place bimanual en MuJoCo (POSCO) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Base VLA generalista para robotica | no disponible en la informacion | Hugging Face (modelo base) |
| Otros ajustes Pi0.5 de terceros | no disponible | no disponible | Variables | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre las dos tareas POSCO de colocacion de saggares en bandejas; no es un modelo generalista.
- Entrenado exclusivamente en simulacion (MuJoCo); no hay evidencia de transferencia a robot real.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier uso en produccion.
- Sin resultados de evaluacion publicados: se desconoce la tasa de exito real en la tarea.
- Riesgo de sobreajuste al dataset sintetico de 150 episodios y a las condiciones concretas de las camaras y del entorno simulado.
- Dependencia estricta de los pre/post-procesadores y de las estadisticas de normalizacion; usos sin ellos produciran acciones incorrectas.
- Las proyecciones de accion y estado ampliadas se inicializan a cero en las columnas nuevas, lo que puede limitar la expresividad aprendida en esas dimensiones.
- No se documentan sesgos, comportamiento multilingue ni capacidades de razonamiento general; no debe evaluarse como modelo de lenguaje.
- Artefacto con cero descargas y cero likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-round-dart-mujoco-v4-pi54-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco_v4
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- MuJoCo: https://mujoco.org
- DART (Dynamic Animation and Robotics Toolkit): https://dart.dev
