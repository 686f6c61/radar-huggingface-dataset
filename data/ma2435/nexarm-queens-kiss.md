# ma2435/nexarm-queens-kiss

## Resumen

NexArm Queens Kiss es un conjunto de políticas de aprendizaje por refuerzo (RL) para un brazo robótico NexArm, entrenadas para resolver una tarea concreta de ajedrez: la dama blanca situada en d5 empuja al rey negro en e5 hasta tumbarlo, se coloca de pie en esa casilla y, a continuación, el brazo recoge el rey caído y lo lanza a una caja roja. Lo desarrolla el usuario ma2435 y se publica como un repositorio de Hugging Face con pipeline `robotics`, sin pesos en formato estándar de transformers ni lerobot: los ficheros `.pt` solo funcionan con el código del repositorio GitHub asociado.

El paquete incluye dos políticas de control (una para empujar y colocar la dama, otra para recoger y lanzar el rey), un detector neuronal de la posición del rey a partir de la cámara del tablero y un fichero JSON de calibración de cámara. Las políticas se basan en Residual-SAC sobre trayectorias de demostración, con variantes de Behavior Cloning y BC seguido de SAC como líneas base en simulación MuJoCo. El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Es relevante como ejemplo de flujo sim2real para manipulación robótica de precisión con objetos pequeños, donde se combinan demostraciones, RL residual y percepción visual, y donde el autor documenta explícitamente las limitaciones de transferencia al brazo real (correcciones manuales necesarias y ausencia de tasa de éxito medida en hardware).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de control neuronal (Residual-SAC y Behavior Cloning) más un detector de rey basado en red neuronal; no se especifica la topología interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precisión de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | alemán (documentación y etiquetas); el modelo no procesa lenguaje |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), cargados únicamente con el código del repositorio `marius788/BlackForestLabFluxAction3`; no compatible con `lerobot` ni `transformers` |

## Arquitectura y entrenamiento

El sistema se compone de cuatro artefactos en la carpeta `robot_ready_2026-12-23/`: `model1_queen_push_and_place.pt` (Residual-SAC entrenado sobre trayectorias de demostración con observaciones de cámara, encargado de tumbar al rey y colocar la dama), `king_detector.pt` (red neuronal que estima la posición del rey desde la cámara del tablero), `model2_king_pick_and_toss.pt` (Residual-SAC sobre una trayectoria planificada que usa la posición medida del rey para agarrarlo y lanzarlo) y `scene_camera_calibration.json` (calibración de la cámara del tablero fechada el 23 de diciembre de 2026). El entrenamiento de RL se realizó en una simulación MuJoCo del montaje físico.

La carpeta `simulation_baselines/` compara tres enfoques entrenados para resolver la tarea completa de forma autónoma, evaluados sobre 200 escenas nuevas con variaciones aleatorias: Behavior Cloning (`full_task_vision_bc_seed2.pt`, 60,5 % de éxito en la tarea completa y 81 % solo en la fase 1), BC seguido de SAC (`full_task_bc_to_sac_seed1.pt`, 86,0 % y 92 %) y Residual-SAC (`full_task_residual_sac_seed4.pt`, 76,0 % y 87 %). Se reporta el mejor seed de cada método, no la media; todos los seeds están en el repositorio GitHub bajo `nexarm-f3a/policies/queens_kiss_v2/`. La carpeta `preview_sim2real/` contiene un checkpoint intermedio (paso 50 000 de 600 000) de un reentrenamiento con imágenes de cámara más realistas, que en simulación resuelve la fase 1 en el 88 % de 50 escenas más difíciles que las de la tabla anterior; el autor indica explícitamente que no debe usarse en el brazo real.

## Capacidades

- Control robótico de manipulación: empujar una pieza hasta tumbarla, colocarla de pie en una casilla concreta, agarrar una pieza caída y lanzarla a una caja.
- Percepción visual específica: detección de la posición del rey mediante `king_detector.pt` a partir de la cámara del tablero.
- Aprendizaje por refuerzo residual sobre trayectorias de demostración (Residual-SAC) y Behavior Cloning como alternativa.
- Ejecución en simulación MuJoCo mediante `rl/qk_view_policy.py` con el proyecto `plugin`.
- Ejecución en el brazo físico mediante `run-queens-kiss.cmd -Live` con puerto serie configurable (`F3A_FOLLOWER_PORT`).
- No procesa lenguaje natural, no tiene modo de razonamiento y no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Automatización de tareas de tablero en laboratorio: el paquete resuelve una secuencia completa de manipulación (empujar, colocar, agarrar, lanzar) sobre un tablero de ajedrez real, útil como banco de pruebas de pipelines sim2real con objetos pequeños y precisos.
- Investigación en RL residual: `full_task_residual_sac_seed4.pt` y los seeds del repositorio GitHub permiten reproducir la comparación entre Behavior Cloning, BC+SAC y Residual-SAC sobre 200 escenas aleatorias, con métricas separadas para la tarea completa y para la fase 1.
- Desarrollo de percepción para robótica de mesa: `king_detector.pt` más `scene_camera_calibration.json` sirven como base para estimar la pose de una pieza desde una cámara fija, reutilizable en otras tareas de pick-and-place.
- Validación de flujos de calibración cámara-brazo: el JSON de calibración y el script de ejecución documentan el procedimiento, que debe repetirse si cambia la posición de la cámara o del tablero.
- Docencia y demostraciones de sim2real: la simulación MuJoCo con `qk_view_policy.py` permite visualizar políticas entrenadas sin hardware, con tres episodios por invocación.
- Prototipado de control con correcciones manuales: el script de arranque incluye por defecto `--qk-push-steps 62,70` y `--qk-place-shift 17,22`, un ejemplo práctico de ajuste de política aprendida en hardware real.

## Benchmarks y rendimiento

Resultados en simulación MuJoCo sobre 200 escenas nuevas con variaciones aleatorias (mejor seed de cada método, no media):

| Modelo | Método | Tarea completa | Solo fase 1 |
|---|---|---|---|
| `full_task_vision_bc_seed2.pt` | Behavior Cloning | 60,5 % | 81 % |
| `full_task_bc_to_sac_seed1.pt` | BC, luego SAC | 86,0 % | 92 % |
| `full_task_residual_sac_seed4.pt` | Residual-SAC | 76,0 % | 87 % |

Checkpoint intermedio `preview_sim2real/model1_queen_push_and_place_step050000.pt`: 88 % de éxito en fase 1 sobre 50 escenas más difíciles que las de la tabla anterior; las cifras no son comparables entre sí. No se ha medido tasa de éxito en el brazo real a lo largo de muchos episodios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el tamaño de los pesos; el repositorio ocupa 0,0 GB, lo que sugiere modelos pequeños, pero no se confirma).
- GPU recomendadas: no disponible; el flujo documentado usa `uv`/`uvx` y MuJoCo, sin requisitos de GPU especificados.
- Ejecución en GPU de consumo: no disponible.
- Despliegue: no se usa vLLM, llama.cpp, Ollama ni TGI; la inferencia se realiza con el código del repositorio `marius788/BlackForestLabFluxAction3` (carpeta `nexarm-f3a`), en simulación con `uv run --project plugin --with mujoco python rl/qk_view_policy.py` y en hardware con `run-queens-kiss.cmd -Live` y puerto serie (`F3A_FOLLOWER_PORT`, por ejemplo `COM28`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (políticas RL para brazos robóticos con tarea específica) en la información proporcionada. La única comparación interna disponible es entre los tres métodos del propio repositorio:

| Modelo | Método | Tarea completa | Fase 1 | Licencia |
|---|---|---|---|---|
| `full_task_vision_bc_seed2.pt` | Behavior Cloning | 60,5 % | 81 % | no disponible |
| `full_task_bc_to_sac_seed1.pt` | BC, luego SAC | 86,0 % | 92 % | no disponible |
| `full_task_residual_sac_seed4.pt` | Residual-SAC | 76,0 % | 87 % | no disponible |

## Limitaciones y advertencias

- La calibración de cámara (`scene_camera_calibration.json`) solo es válida para el montaje del autor; con otra cámara o posición del tablero hay que recalibrar.
- En el brazo real, el modelo 1 requiere dos correcciones manuales (empuje más profundo con `--qk-push-steps 62,70` y colocación desplazada con `--qk-place-shift 17,22`), preconfiguradas en el script de arranque.
- No se ha medido la tasa de éxito en hardware real a lo largo de muchos episodios; las cifras de éxito son de simulación y corresponden al mejor seed, no a la media.
- El brazo agarra incluso cuando la detección es insegura: el autor recomienda mantener la mano en el interruptor de emergencia en el primer arranque.
- Los ficheros `.pt` pueden ejecutar código al cargarse; solo deben cargarse desde fuentes de confianza.
- El checkpoint de `preview_sim2real/` no debe usarse en el brazo real.
- Los ficheros no funcionan con `lerobot` ni `transformers`; requieren el código del repositorio GitHub.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo; la etiqueta de idioma `de` se refiere a la documentación.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual de modelos generativos; el riesgo principal es de generalización limitada fuera de las condiciones de entrenamiento (posición de cámara, iluminación, variaciones del montaje).

## Enlaces

- Hugging Face: https://huggingface.co/ma2435/nexarm-queens-kiss
- Repositorio GitHub con código, simulación y guía: https://github.com/marius788/BlackForestLabFluxAction3
- Dataset de demostraciones: https://huggingface.co/datasets/ma2435/nexarm_queenskiss_v1
- Documentación sim2real en el repositorio: `nexarm-f3a/docs/qk_sim2real.md`
- Políticas y seeds en el repositorio: `nexarm-f3a/policies/queens_kiss_v2/`
