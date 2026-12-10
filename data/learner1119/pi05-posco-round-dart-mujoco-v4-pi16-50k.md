# learner1119/pi05-posco-round-dart-mujoco-v4-pi16-50k

## Resumen

pi05-posco-round-dart-mujoco-v4-pi16-50k es un ajuste fino del modelo base `lerobot/pi05_base` (Pi0.5, version 0.4.4 de LeRobot), un modelo de politica visuomotora orientado a control robotico de proposito general. El autor, identificado en Hugging Face como learner1119, lo ha entrenado para una tarea concreta de manipulacion bimanual: colocar dos tipos de saggar (cuadrado y redondo) en sus bandejas correspondientes dentro de un entorno simulado en MuJoCo.

El modelo parte de Pi0.5, la arquitectura de vision-language-action (VLA) de Physical Intelligence que combina un backbone vision-language con un cabezal de acciones por difusion. En este ajuste se ha reducido la dimensionalidad de estado y accion a 16 dimensiones (14 para los dos brazos mas una dimension de cierre por mano, proyectada desde 20 articulaciones de dedos sobre su primer eje principal). El entrenamiento se realizo sobre 150 episodios de datos de planificacion de movimiento generados con DART A en MuJoCo, con perturbaciones deliberadas de la trayectoria del comando del brazo.

El resultado es un checkpoint de investigacion para reproducir una tarea de pick-and-place bimanual en simulacion, no un modelo de lenguaje general. Su relevancia es acotada: sirve como referencia de ajuste de Pi0.5 con datos sinteticos de planificacion y como artefacto reproducible (semilla fija, hiperparametros documentados), pero no dispone de model card con metricas de exito ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (Pi0.5, LeRobot 0.4.4 `pi05`), backbone VLM con cabezal de acciones por difusion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de accion de 30 pasos, 3 s a 10 fps) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16 por el entrenamiento) |
| Idiomas soportados | no disponible (entrada de lenguaje: texto de la tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot: pesos, config y pre/post-procesadores) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del checkpoint `lerobot/pi05_base`, es decir, Pi0.5 en la implementacion de LeRobot 0.4.4. La dimensionalidad de estado y accion se fija en 16 (ambos brazos, 14 dimensiones, mas un valor de cierre por mano obtenido proyectando las 20 articulaciones de los dedos sobre su primer eje principal segun `hand_basis.json`, con q = media + eje * c). Las dimensiones maximas de estado y accion se mantienen en 32, conservando las proyecciones preentrenadas. La entrada visual son tres camaras a 224 x 224 (cam_head, cam_wrist_left, cam_wrist_right) mas el texto de la tarea como instruccion de lenguaje. El chunk de accion es de 30 pasos (n_action_steps = chunk_size = 30, equivalentes a 3 s a 10 fps) y se aplica normalizacion por cuantiles a estado y accion.

El entrenamiento usa 150 episodios del dataset simulado `learner1119/posco_square_round_tray_mp_dart_mujoco_v4` (75 por tarea), generados con planificacion de movimiento DART A en MuJoCo e incluyendo 2-3 empujones de la trayectoria del comando del brazo por episodio como aumento de datos. La configuracion es: semilla 42, 50.000 pasos, batch 32, AdamW con lr 2.5e-5, warm-up de 1.000 pasos y decaimiento coseno hasta 2.5e-6, precision bf16 y una unica NVIDIA B200. Se guardan checkpoints cada 10.000 pasos. No se documenta el numero de tokens ni si hubo RLHF o DPO; al ser un ajuste de politica, el entrenamiento es de imitacion supervisada sobre pares estado-accion.

## Capacidades

- Control visuomotor bimanual en simulacion: genera chunks de 30 acciones a partir de tres vistas de camara y el texto de la tarea.
- Ejecucion de dos tareas de pick-and-place: saggar cuadrado a la bandeja derecha con la mano derecha y saggar redondo a la bandeja izquierda con la mano izquierda.
- Seguimiento de instrucciones en lenguaje natural para seleccionar la tarea (texto de la tarea como condicionamiento).
- Robustez parcial ante perturbaciones de trayectoria, entrenado con 2-3 empujones por episodio sobre el comando del brazo.
- Representacion compacta de la mano: una unica dimension de cierre por mano en lugar de 20 articulaciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking; es un modelo de politica, no un asistente conversacional.
- Capacidades multilingues: no disponibles; el condicionamiento de lenguaje se limita al texto de la tarea usado en el dataset.

## Casos de uso

- Reproduccion de experimentos de VLA en simulacion: cargar el checkpoint con `PI05Policy.from_pretrained(path)` y los procesadores via `make_pre_post_processors` para replicar el ajuste con semilla e hiperparametros fijos.
- Generacion de datos sinteticos de manipulacion: el pipeline DART A + MuJoCo documentado sirve como plantilla para crear datasets de planificacion de movimiento con perturbaciones controladas.
- Estudio de reduccion de dimensionalidad en acciones: la proyeccion de 20 articulaciones de dedos a una dimension de cierre por mano es un caso concreto para evaluar el impacto de comprimir el espacio de accion en el aprendizaje por imitacion.
- Evaluacion de robustez ante ruido en el comando: los empujones de trayectoria por episodio permiten medir la tolerancia del modelo a desviaciones del plan nominal.
- Benchmark interno de ajuste fino de Pi0.5: comparar checkpoints cada 10.000 pasos (10k, 20k, 30k, 40k, 50k) sobre la misma tarea para estudiar curvas de aprendizaje.
- Base para transferencia a un gemelo digital de celda de bandejas: el escenario de dos saggar y dos bandejas es un banco de pruebas acotado antes de portar la politica a un robot real.
- Docencia y divulgacion: ejemplo completo y reproducible de un pipeline VLA (datos, entrenamiento, procesadores) con un unico artefacto de 7,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, error de posicion ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 7,5 GB en safetensors, por lo que en bf16 se necesita al menos ese orden de magnitud mas el overhead de activaciones y las tres camaras a 224 x 224.
- GPU de entrenamiento documentada: una NVIDIA B200 (bf16, batch 32, 50.000 pasos).
- GPU recomendadas para inferencia: no documentadas; por tamano del artefacto, una GPU con 16-24 GB o mas es un punto de partida razonable, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (7,5 GB) sugiere que podria caber en tarjetas de 16 GB o superiores en bf16, sin datos oficiales.
- Opciones de despliegue: LeRobot (`PI05Policy.from_pretrained` + `make_pre_post_processors`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-round-dart-mujoco-v4-pi16-50k | no disponible | chunk de 30 acciones (3 s a 10 fps) | Pick-and-place bimanual en MuJoCo (2 tareas) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Politica VLA de proposito general | no disponible | Hugging Face (modelo base) |
| Otros ajustes de Pi0.5 en LeRobot | no disponible | variable | Segun dataset | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (MuJoCo): no hay evidencia de transferencia a robot real ni de robustez ante la brecha sim-a-real.
- Dominio muy estrecho: solo dos tareas de colocacion de saggar en bandejas; fuera de ese escenario no se puede esperar un comportamiento valido.
- Sin metricas de exito publicadas: no se puede afirmar que el checkpoint de 50.000 pasos sea el mejor de la serie; conviene evaluar los checkpoints intermedios.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni condiciones de redistribucion; debe tratarse como artefacto de investigacion hasta aclararlo con el autor.
- Riesgo de sobreajuste al dataset sintetico de 150 episodios y a la politica de planificacion DART A concreta.
- Dependencia estricta de los pre/post-procesadores: la model card advierte de usar siempre `make_pre_post_processors`; saltarse la normalizacion por cuantiles invalida las acciones.
- Sin informacion sobre sesgos, idiomas ni alucinacion en el sentido de modelos de lenguaje; el riesgo relevante es la ejecucion de acciones fisicas incorrectas.
- Sin pipeline declarado en Hugging Face y con 0 descargas y 0 likes: no hay validacion de la comunidad.
- Fecha de creacion registrada en 2026-12-10, posterior a la fecha habitual de referencia; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-round-dart-mujoco-v4-pi16-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de simulacion: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco_v4
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
