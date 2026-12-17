# Eric-Hong/act-toyblocks-entry

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica desarrollada por Eric-Hong en el contexto del curso NYCU Physical AI 2026 (proyecto del Grupo 4, nivel entry). El modelo se entrenó para la tarea `HCIS-ToyBlocksCollection-SingleArm-v0`, en la que un brazo robótico debe recoger bloques de juguete en un entorno simulado con Isaac Sim. La política se distribuye en formato LeRobot y consume observaciones de estado (9 dimensiones) más dos cámaras (frontal y de muñeca, 3x480x640) para producir acciones de 8 dimensiones.

El modelo tiene 51.673.736 parámetros totales, emplea un backbone ResNet18 y un chunk size de 100. Se entrenó con 198 demostraciones generadas por una máquina de estados (`toyblocks_v6_merged`) durante 200.000 pasos (job `act_v6`). En la evaluación oficial posterior a las correcciones del profesorado (2026-12-14) alcanzó 200/200 episodios exitosos con 4 entornos en paralelo y 50 episodios por semilla (semillas 42, 0, 123 y 2026), con un intervalo de confianza Wilson del 95 % de 98,1-100 %.

Su relevancia es acotada: no es un modelo de propósito general, sino un checkpoint de referencia para una tarea concreta de manipulación en simulación. Es útil como ejemplo reproducible de entrenamiento e inferencia con LeRobot + Isaac Sim y como línea base para comparar políticas ACT en tareas de recogida de bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeRobot ACT (Action Chunking Transformer) con backbone ResNet18; chunk size 100 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política ACT (Action Chunking Transformer), una arquitectura de imitación que combina un backbone convolucional ResNet18 para extraer características de las imágenes de entrada con un transformer que predice un chunk de 100 acciones futuras a partir de las observaciones actuales. Las entradas son `observation.state` (vector de 9 dimensiones), `observation.images.front` y `observation.images.wrist` (ambas de 3x480x640) y la salida es `action` (vector de 8 dimensiones). El entrenamiento se realizó con 198 demostraciones generadas por una máquina de estados (`toyblocks_v6_merged`) durante 200.000 pasos (job `act_v6`), con `temporal_ensemble_coeff = null` y `n_action_steps = 100`.

En inferencia, el `config.json` habilita temporal ensembling con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`; según la model card, solo esos dos campos difieren respecto a la configuración de entrenamiento. No se documenta el uso de RLHF, DPO ni datos adicionales fuera de las 198 demostraciones. El entorno de evaluación es Isaac Sim con el task `HCIS-ToyBlocksCollection-SingleArm-v0`, y las correcciones del profesorado aplicadas el 2026-12-14 incluyen damping de actuadores de 10 para brazo y pinza, seeding por episodio dependiente solo de la semilla y del índice de episodio, y 5 re-renders al reset.

## Capacidades

- Generación de acciones de manipulación para un brazo robótico en simulación (8 dimensiones por paso) a partir de estado y dos vistas de cámara.
- Predicción de chunks de 100 acciones con temporal ensembling opcional en inferencia (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`).
- Percepción visual dual (cámara frontal y cámara de muñeca) a resolución 3x480x640.
- Ejecución en entornos paralelos: la evaluación oficial usa `--num_envs 4` con 50 episodios por semilla.
- Integración con LeRobot (`lerobot-act`) y con el pipeline de `rollout.py` del curso.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política de imitación, no un modelo de lenguaje.

## Casos de uso

- Recogida de bloques de juguete en simulación: es el caso principal para el que fue entrenado; se usa descargando el checkpoint y ejecutando `rollout.py` con `--policy_type=lerobot-act` sobre `HCIS-ToyBlocksCollection-SingleArm-v0` para medir la tasa de éxito en el entorno Isaac Sim.
- Línea base para comparar políticas ACT: su tasa de 200/200 con IC Wilson 98,1-100 % permite usarlo como referencia frente a otras variantes (distinto backbone, chunk size o número de demostraciones) en la misma tarea.
- Evaluación reproducible de pipelines LeRobot + Isaac Sim: sirve para validar que una instalación de LeRobot, Isaac Sim y los scripts de rollout funcionan correctamente antes de entrenar modelos propios.
- Generación de datos sintéticos por imitación: al ejecutar el modelo en el simulador se pueden registrar trayectorias adicionales para aumentar el dataset `toyblocks_v6_merged` o para análisis de fallos.
- Estudio de temporal ensembling en políticas de imitación: permite comparar el efecto de `temporal_ensemble_coeff = 0.01` con `n_action_steps = 1` frente a la configuración de entrenamiento (`null`, 100), ya que la model card indica que solo esos dos campos cambian.
- Docencia y reproducción de experimentos: por su tamaño reducido (0,2 GB) y su documentación de comandos, es adecuado para prácticas de robótica con aprendizaje por imitación en cursos universitarios.
- Análisis de robustez ante variaciones de seeding: la evaluación con 4 semillas (42, 0, 123, 2026) y seeding determinista por episodio facilita estudios de reproducibilidad.

## Benchmarks y rendimiento

La model card solo reporta la tasa de éxito de la tarea `HCIS-ToyBlocksCollection-SingleArm-v0` con 4 entornos y 50 episodios por semilla, tras las correcciones del profesorado del 2026-12-14:

| Semilla | Éxito |
|---|---|
| 42 | 50/50 |
| 0 | 50/50 |
| 123 | 50/50 |
| 2026 | 50/50 |
| Total | 200/200 (IC Wilson 95 %: 98,1-100 %) |

La model card indica que la evaluación previa a las correcciones también dio 200/200 y que las correcciones no cambiaron el resultado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 0,2 GB, por lo que el checkpoint cabe holgadamente en GPUs consumer, pero no se especifica el consumo de VRAM con los 4 entornos de Isaac Sim.
- GPU recomendadas: no disponible en la información proporcionada; el comando de ejemplo usa `--device=cuda` sin especificar modelo de GPU.
- Cabe en GPU consumer: el tamaño de pesos (0,2 GB, 51,7 M de parámetros) sugiere que sí, aunque no se documenta una GPU concreta ni el consumo del simulador.
- Opciones de despliegue: LeRobot (`lerobot-act`) con `rollout.py` sobre Isaac Sim; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la evaluación reporta 4 entornos en paralelo con 50 episodios por semilla, pero sin tiempos.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, este checkpoint pertenece a la familia de políticas ACT de LeRobot para manipulación robótica; no se dispone de datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificación o redistribución; conviene contactar con el autor antes de cualquier uso fuera del ámbito académico.
- Modelo de propósito muy específico: entrenado únicamente para `HCIS-ToyBlocksCollection-SingleArm-v0` con 198 demostraciones de una máquina de estados; no se espera generalización a otras tareas, objetos o morfologías de robot.
- Dependencia de Isaac Sim y de la versión concreta del entorno: las correcciones del profesorado (damping de actuadores, seeding por episodio, re-renders al reset) condicionan la reproducibilidad de los resultados.
- Diferencia entre entrenamiento e inferencia: el `config.json` habilita temporal ensembling (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`) mientras que el entrenamiento usó `null` y 100; la model card afirma que solo esos dos campos difieren, pero es un punto a verificar en producción.
- Sin datos de sesgos, alucinación ni idiomas: no aplica en el sentido habitual porque no es un modelo de lenguaje, pero tampoco se documentan modos de fallo de la política (por ejemplo, ante oclusiones o cambios de iluminación).
- Sin benchmarks externos: la única evidencia de rendimiento es la tasa de éxito en el simulador del curso, no comparable con benchmarks estándar.
- Repositorio con pocas descargas (39) y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Eric-Hong/act-toyblocks-entry
