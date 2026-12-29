# MaxLinggg/so101-act-diffusion-smolvla

## Resumen

`MaxLinggg/so101-act-diffusion-smolvla` es un repositorio de experimentos y checkpoints de politicas de imitacion para el brazo robotico SO-101, desarrollado por MaxLinggg con la libreria LeRobot v3. El repositorio alberga principalmente el checkpoint de Diffusion Policy entrenado durante 30.000 pasos (`diff_so101_eraser_v1_trimmed`), que alcanza un 100 % de exito (6/6) en la tarea de recoger un borrador rosa de una cuadricula 2x3 y colocarlo en una caja, junto con una comparativa de 8 modelos entrenados sobre ACT, Diffusion Policy y SmolVLA.

El problema que aborda es el entrenamiento de politicas de imitacion en hardware de consumo: todo se entreno y evaluo en un MacBook con Apple Silicon y 64 GB de memoria unificada (dispositivo MPS), con un brazo seguidor SO-101 de 12 V y otro lider de 5 V, servos Feetech STS3215 y dos camaras USB (vista cenital a 640x480 y 60 FPS, y vista de muneca a 30 FPS). El interes practico del repositorio radica en la documentacion de fallos concretos y medibles: desde un 0/5 con ACT hasta el 100 % con Diffusion Policy, pasando por el analisis de atascos de MPS, deriva de camaras, sobreajuste y el "fixed-point trap" causado por el tiempo muerto inicial de las grabaciones.

Los metadatos del Hub indican 277.839.366 parametros en los pesos completos y un tamano de repositorio de 1,2 GB. No hay informacion sobre licencia, idiomas ni benchmarks estandar publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (checkpoint alojado); el repositorio compara tambien ACT y SmolVLA |
| Parametros totales | 277.839.366 (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (politica de imitacion); horizonte de accion de Diffusion Policy: 16 pasos (0,53 s a 30 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica; SmolVLA evaluado es condicionado por lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint principal es una Diffusion Policy para control de robot manipulador, entrenada con LeRobot v3 (`lerobot-record`, `lerobot-train`, `lerobot-rollout`, `lerobot-edit-dataset`). Recibe observaciones de dos camaras (vista cenital fijada a 60 FPS y camara de muneca a 30 FPS) y estado de las articulaciones, y predice secuencias de acciones con horizonte de 16 pasos. El entrenamiento se realizo durante 30.000 pasos en Apple Silicon MPS con 64 GB de memoria unificada.

Datos de entrenamiento: `MaxLinggg/so101_eraser_v1_trimmed`, con 72 episodios (45.011 fotogramas tras recortar el tiempo muerto inicial), cubriendo una cuadricula 2x3 (B1..B3 fila lejana, A1..A3 fila cercana) por 4 orientaciones (0, 45, 90 y 135 grados) con 3 repeticiones, pinzando siempre el borde corto con giro continuo de muneca de -20 a +48,5 grados y sin discontinuidades de 180 grados. El otro dataset del repositorio, `MaxLinggg/so101_two_erasers_v1_trimmed`, tiene 48 episodios contrastivos (24 rosas y 24 grises, 26.073 fotogramas) usado para tareas condicionadas por lenguaje con SmolVLA.

Innovaciones y hallazgos tecnicos documentados: (1) con ACT y `n_action_steps=100` aparecian pausas de 150-215 ms en MPS al reanudar inferencia tras inactividad; la solucion fue usar `n_action_steps=1` con `temporal_ensemble_coeff=0.01`, obteniendo 16,6 ms de media y 22,1 ms en el peor caso, con 0 de 594 ticks fuera de presupuesto; (2) la deriva de la camara cenital (~15-20 % horizontal) junto a `image_transforms.enable=false` degradaba el rendimiento; (3) el MAE offline bajo de 4,16 a 1,37 grados entre 4.000 y 40.000 pasos; (4) el "fixed-point trap": con 2,9 s de inactividad inicial en las grabaciones y un `chunk_size=50` de 1,67 s en ACT, el modelo predice quedarse quieto en casa, algo que no ocurre con el horizonte de 0,53 s de Diffusion Policy.

## Capacidades

- Generacion de trayectorias de accion para manipulacion robotica (pinzamiento, desplazamiento y colocacion de objetos).
- Control basado en vision con dos vistas simultaneas (cenital y de muneca) a 640x480.
- Poliza de imitacion entrenada sobre demostraciones teleoperadas con brazos SO-101.
- Diffusion Policy condicionada por estado y observaciones visuales; el repositorio tambien incluye pruebas con ACT y SmolVLA.
- SmolVLA (450M) evaluado en tareas condicionadas por lenguaje con uno y dos objetos (borrador rosa y gris).
- No soporta tool calling, function calling, agentes ni razonamiento multilingue: no es un modelo de lenguaje.
- No hay modo "thinking", vision generativa ni audio.

## Casos de uso

- Automatizacion de tareas de pick-and-place de laboratorio: el checkpoint de Diffusion Policy ejecuta de forma autonoma la recogida de un borrador de una cuadricula 2x3 y su deposito en una caja, con 6/6 de exito en la evaluacion documentada.
- Reciclaje de configuraciones de bajo coste: sirve de plantilla para entrenar politicas de imitacion en un MacBook con Apple Silicon y un unico par de brazos SO-101, sin GPU dedicada.
- Investigacion reproducible en politicas de imitacion: los datasets LeRobot v3.0 publicados y la documentacion de fallos permiten replicar comparativas entre ACT, Diffusion Policy y SmolVLA.
- Clasificacion y separacion de objetos por color: el dataset `so101_two_erasers_v1_trimmed` (24 episodios rosas, 24 grises) sirve para evaluar politicas condicionadas por lenguaje con SmolVLA en tareas de discriminacion.
- Diagnostico de latencia en inferencia MPS: las mediciones de `SyncInferenceEngine` (16,6 ms de media con `n_action_steps=1` y ensemble temporal) son utiles para dimensionar bucles de control a 30 Hz en hardware Apple.
- Formacion y transferencia a otros brazos SO-101: el repositorio agrupa scripts de LeRobot v3 y checkpoints que se pueden adaptar a tareas similares con objetos de alta friccion como el borrador de caucho.
- Prototipado de entornos de evaluacion: la cuadricula 2x3 con puntuacion de progreso en 5 etapas (s=1,0; p=0,75; g=0,5; r=0,25; f=0,0) puede reutilizarse como protocolo de medida en laboratorios con SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan resultados de evaluacion robótica propios:

| Modelo y tarea | Resultado | Contexto |
|---|---|---|
| ACT sobre caja de hilo dental (40 episodios) | 0/5 (0 %, progreso 0,25) | 12.000 y 40.000 pasos; MAE 4,16 -> 1,37 grados |
| Diffusion Policy sobre borrador rosa | 6/6 (100 %) + 2/2 con distractores OOD | Checkpoint de 30.000 pasos alojado en el repo |
| ACT sobre borrador rosa | Bloqueo en posicion inicial | `chunk_size=50`, 30.000 pasos, L1 = 0,083 |
| SmolVLA (450M) sobre uno y dos objetos | Evaluado en tareas condicionadas por lenguaje | Sin cifras concretas en la informacion disponible |
| Latencia MPS de ACT con `n_action_steps=1` | 16,6 ms media, 22,1 ms peor caso, 0/594 ticks fuera de presupuesto | Frente a 150-215 ms de pausa con `n_action_steps=100` |

## Requisitos de hardware

- Entrenamiento: MacBook con Apple Silicon y 64 GB de memoria unificada (dispositivo MPS); no se indica uso de GPU NVIDIA.
- Inferencia: el checkpoint Diffusion Policy se ejecuto en el mismo MacBook; no se publica VRAM estimada para GPU dedicada.
- Hardware robotico: brazo seguidor SO-101 de 12 V, brazo lider SO-101 de 5 V, servos Feetech STS3215, camara cenital USB a 60 FPS y camara de muneca a 30 FPS (640x480).
- Cabe en GPU de consumo: no disponible (el autor no reporta resultados en GPU de consumo).
- Opciones de despliegue: LeRobot v3 (`lerobot-rollout`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia: 16,6 ms de media y 22,1 ms en el peor caso en MPS con ACT y ensemble temporal; no se reporta latencia del checkpoint Diffusion Policy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Policy (este repo) | 277.839.366 (metadatos Hub) | Horizonte de 16 pasos (0,53 s a 30 Hz) | 6/6 (100 %) + 2/2 OOD | No disponible | Hugging Face, LeRobot v3 |
| ACT (mismo repo) | No disponible | `chunk_size` 50-100 | 0/5 en caja de hilo dental; bloqueo en borrador | No disponible | Documentado en la model card |
| SmolVLA (450M, mismo repo) | 450M | No disponible | Evaluado en uno y dos objetos; sin cifras | No disponible | Documentado en la model card |
| Sherry Chen, ACT sobre SO-101 | No disponible | No disponible | No disponible | No disponible | Blog de Hugging Face referenciado |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los checkpoints sin consultar al autor.
- Rendimiento muy sensible a la puesta en escena: el autor documento que la deriva de la camara cenital (~15-20 %) y la desactivacion de `image_transforms` degradan el resultado, y que la iluminacion fija es necesaria (la camara de 60 FPS cae a brillo 2/255 con las luces apagadas).
- El "fixed-point trap" con tiempo muerto inicial en las grabaciones puede hacer que politicas con `chunk_size=50` (1,67 s) permanezcan quietas hasta 3 s; Diffusion Policy con horizonte de 0,53 s mitiga el problema, pero conviene recortar el tiempo muerto de los datos (`so101_eraser_v1_trimmed`).
- Fisica sensible: cajas de plastico redondeado sobre pinzas PLA impresas en 3D pueden saltar o volcarse con errores de pinzamiento de 3-5 mm; el borrador de caucho fue elegido por su friccion natural.
- Requiere hardware especifico (SO-101, servos Feetech STS3215, dos camaras USB); no es un modelo de proposito general.
- SmolVLA (450M) fue evaluado en dos datasets contrastivos, pero no se publican metricas cuantitativas del resultado final; la comparativa con ACT y Diffusion Policy es parcial.
- No hay datos de sesgos, idiomas ni alucinacion por tratarse de un modelo de robotica; los riesgos son de ejecucion fisica (colisiones, fallos de agarre) y de reproducibilidad bajo cambios de iluminacion, camara o disposicion del escenario.

## Enlaces

- Hugging Face: https://huggingface.co/MaxLinggg/so101-act-diffusion-smolvla
- Dataset `so101_eraser_v1_trimmed`: https://huggingface.co/datasets/MaxLinggg/so101_eraser_v1_trimmed
- Dataset `so101_two_erasers_v1_trimmed`: https://huggingface.co/datasets/MaxLinggg/so101_two_erasers_v1_trimmed
- Demo en video: https://huggingface.co/MaxLinggg/so101-act-diffusion-smolvla/resolve/main/media/diff_eraser_demo.mp4
- Blog de referencia sobre ACT y SO-101: https://huggingface.co/blog/sherryxychen/train-act-on-so-101
