# leolin65/act_r3_outer2x_a1_te

## Resumen

`leolin65/act_r3_outer2x_a1_te` es un checkpoint de una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.4.4 para una tarea robótica concreta: apilar una taza azul sobre una taza rosa con un brazo Franka en el simulador Isaac Sim. Lo publica el usuario `leolin65` como entrega de un proyecto de curso (TAICA Physical AI, nivel Entry, Cup Stacking) y forma parte de una familia de checkpoints comparados en el repositorio `leolin65/physical-ai-cup-stacking`.

El modelo no es un modelo de lenguaje: es una política visuomotora de aproximadamente 51,7 millones de parámetros con backbone ResNet-18 y tamaño de chunk de 100 acciones. Su relevancia radica en que demuestra una mejora sustancial mediante una técnica de inferencia (temporal ensembling) sin reentrenar: las mismas ponderaciones pasan de 28/50 a 43/50 aciertos en la semilla 42 de evaluación.

La ficha se centra en el uso del checkpoint para evaluación y reproducción en Isaac Sim mediante el repositorio del curso, ya que no dispone de licencia declarada ni de soporte multilingüe o de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18, chunk size 100 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunk de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |
| Tarea | `HCIS-CupStacking-SingleArm-v0` en Isaac Sim |
| Dataset de entrenamiento | `leolin65/cup-stacking-r3-outer2x` (242 episodios) |
| Configuración de inferencia | `n_action_steps = 1`, `temporal_ensemble_coeff = 0.01` |
| Versión de LeRobot | 0.4.4 |
| Commit citado | `e5aabd08434daaafc05a278925711896a27a35e6` |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT de LeRobot: un transformer que predice chunks de 100 acciones a partir de observaciones visuales procesadas por un backbone ResNet-18. El entrenamiento se realizó con `lerobot-train` durante 40.000 pasos, batch size 32, semilla 1000, learning rate 2e-5 (tanto para el optimizador como para el backbone) y AMP activado. La pérdida final registrada cada 200 pasos fue de 0,027. El coste computacional del entrenamiento fue de aproximadamente 2 horas y 40 minutos en una NVIDIA H100.

El dataset `leolin65/cup-stacking-r3-outer2x` contiene 242 episodios: los 178 originales de `joewoo/cup-stacking-r3` (grabados con la máquina de estados del curso) más una segunda copia de los 64 episodios en los que la taza azul parte de la mitad exterior, resultando en 128 episodios exteriores y 114 interiores. La innovación destacable no está en el entrenamiento sino en la inferencia: el temporal ensembling con coeficiente 0,01 hace que la política prediga un nuevo chunk de 100 pasos en cada paso de control y ejecute la media ponderada de todas las predicciones emitidas para el paso actual. Esta modificación se aplica editando dos campos de `config.json` sin reentrenar ni alterar los pesos.

## Capacidades

- Control visuomotor para manipulación robótica: recoger una taza azul y apilarla sobre una taza rosa con un brazo Franka en Isaac Sim.
- Predicción de chunks de acciones de 100 pasos, con ejecución paso a paso mediante temporal ensembling.
- Evaluación determinista de escenas: la semilla fija posiciones de tazas, iluminación e instrucción, y ACT usa un latente cero en inferencia.
- Reproducibilidad parcial: los pesos y la configuración están fijados por commit, aunque la física y la numeración en GPU no son bit-reproducibles.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de políticas de imitación: usar el checkpoint con `scripts/rollout.py` y las semillas 42 y 43 para verificar los resultados publicados (43/50 y 45/50) en un entorno headless con `num_envs=1`.
- Estudio del efecto del temporal ensembling: comparar este checkpoint con `leolin65/act_r3_outer2x_a1` (mismos pesos sin ensamblado, 28/50 en semilla 42) para cuantificar la ganancia de la técnica en 50 escenas emparejadas, donde recupera 15 fallos y no pierde ninguno.
- Línea base para experimentos de aumento de datos: el checkpoint sirve como referencia frente a las variantes B1 (más datos de la mitad exterior) y B2 (datos rebalanceados), que alcanzan entre 38/50 y 46/50 según semilla.
- Diagnóstico de fallos por región del espacio de trabajo: los fallos restantes se concentran donde la taza azul parte lejos del robot con y >= 6,48; el checkpoint permite analizar qué episodios no llegan a levantar la taza.
- Docencia y reproducción de pipelines LeRobot: el repositorio incluye `train_config.json`, scripts de Slurm (`train.sbatch`, `resume.sbatch`), el script de construcción del dataset (`build_outer2x.py`) y el log de pérdida cada 200 pasos, útiles para enseñar el flujo completo de entrenamiento e inferencia.
- Integración en un banco de pruebas de simulación a mayor escala: al ser un checkpoint ligero (0,2 GB) y ejecutarse con `num_envs=1` en headless, puede lanzarse en pipelines de evaluación automática sobre GPU con CUDA y cámaras habilitadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (50 rollouts por puntuación, `num_envs = 1`, headless, evaluación pública):

| Semilla de evaluación | Éxito | Mitad interior (azul x >= 8,9) | Mitad exterior (azul x < 8,9) |
|---|---|---|---|
| 42 | 43/50 | 18/18 | 25/32 |
| 43 | 45/50 | 28/28 | 17/22 |

Comparación con checkpoints relacionados de la misma familia:

| Modelo | Repositorio | Semilla 42 | Semilla 43 |
|---|---|---|---|
| A1 con ensamblado (este) | `leolin65/act_r3_outer2x_a1_te` | 43/50 | 45/50 |
| A1 sin ensamblado | `leolin65/act_r3_outer2x_a1` | 28/50 | no evaluado |
| A1 semilla 2000 / 3000 sin ensamblado | `leolin65/act_r3_outer2x_a1_s2000`, `_s3000` | 23/50, 14/50 | no evaluado |
| A1 semilla 2000 / 3000 con ensamblado | `leolin65/act_r3_outer2x_a1_s2000_te`, `_s3000_te` | 38/50, 38/50 | 44/50, 41/50 |
| B1 con más datos exteriores | `leolin65/act_b1_r3r4_te`, `leolin65/act_b1_a1r4_te` | 44/50, 43/50 | 42/50, 44/50 |
| B2 con datos rebalanceados | `leolin65/act_b2_s1000_te`, `leolin65/act_b2_s2000_te` | 38/50, 39/50 | 45/50, 46/50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. En la semilla 42, los episodios fallidos del run puntuado fueron 1, 6, 19, 25, 30, 36 y 39.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y backbone ResNet-18, el peso en precisión completa ocupa del orden de 0,2 GB, por lo que la huella de memoria es pequeña comparada con el coste de renderizar Isaac Sim.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H100 durante unas 2 h 40 min. Para inferencia se indica `--device=cuda`, sin modelo de GPU concreto en la documentación.
- Cabe en GPU de consumo: no disponible; no se especifica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py` del repositorio del curso; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; se ejecuta con `num_envs = 1` en headless y el temporal ensembling ejecuta la política en cada paso de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Semilla 42 | Semilla 43 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `leolin65/act_r3_outer2x_a1_te` | 51.673.736 | Cup stacking, Isaac Sim | 43/50 | 45/50 | no disponible | Hugging Face, 20 descargas, 0 likes |
| `leolin65/act_r3_outer2x_a1` | 51.673.736 | Cup stacking, Isaac Sim | 28/50 | no evaluado | no disponible | Hugging Face |
| `leolin65/act_b1_r3r4_te` | no disponible | Cup stacking, Isaac Sim | 44/50 | 42/50 | no disponible | Hugging Face |
| `leolin65/act_b2_s2000_te` | no disponible | Cup stacking, Isaac Sim | 39/50 | 46/50 | no disponible | Hugging Face |

No se dispone de comparación con modelos de otras familias (por ejemplo, políticas robóticas de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Tarea muy acotada: solo cubre apilar una taza azul sobre una taza rosa en Isaac Sim con un brazo Franka; no generaliza a otras tareas sin reentrenamiento.
- Incertidumbre estadística: cada puntuación son 50 rollouts; el intervalo de Wilson al 95 % de 43/50 es de 73,8 % a 93,1 %.
- Fallos concentrados: los errores restantes se concentran donde la taza azul parte lejos del robot con y >= 6,48; en un diagnóstico por etapas esos episodios nunca llegan a levantar la taza.
- Reproducibilidad no exacta: la numeración en GPU y la física no son bit-reproducibles; una repetición registrada de la semilla 42 también dio 43/50 pero coincidió con el run puntuado en 48 de las 50 escenas.
- Coste de inferencia: el temporal ensamblado ejecuta la política en cada paso de control, lo que aumenta el coste frente a ejecutar chunks completos.
- Sin soporte de idiomas, texto ni cuantización documentada; no debe tratarse como un modelo de lenguaje.
- Dependencia de la versión: requiere LeRobot 0.4.4 y el repositorio del curso en la rama `aarch64-spark`; cambios en la máquina de estados o en el entorno de evaluación pueden invalidar las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leolin65/act_r3_outer2x_a1_te
- Página del proyecto: https://huggingface.co/leolin65/physical-ai-cup-stacking
- Dataset de entrenamiento: https://huggingface.co/datasets/leolin65/cup-stacking-r3-outer2x
- Dataset original: https://huggingface.co/datasets/joewoo/cup-stacking-r3
- Checkpoint sin ensamblado: https://huggingface.co/leolin65/act_r3_outer2x_a1
- Repositorio del curso (rama usada): https://github.com/JoeW00/physical-ai26-course-project/tree/aarch64-spark
- Repositorio upstream del curso: https://github.com/HCIS-lab/physical-ai26-course-project
