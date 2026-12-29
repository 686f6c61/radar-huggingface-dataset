# chenpin716/act-cutlery-v6

## Resumen

`act-cutlery-v6` es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) desarrollada por el usuario chenpin716 como proyecto del curso Physical AI 2026 (nivel Entry Level). El modelo está entrenado para una tarea concreta de manipulación: colocar un tenedor a la izquierda y un cuchillo a la derecha de un plato en el simulador Isaac Sim, dentro del entorno `HCIS-CutleryArrangement-SingleArm-v0`. Cuenta con 51.673.736 parámetros y se distribuye en formato safetensors dentro de la librería LeRobot.

El modelo resuelve una tarea de imitación robótica de un solo brazo a partir de observaciones visuales (cámara frontal y de muñeca de 480 × 640) y 9 posiciones de articulaciones, produciendo 7 objetivos de articulaciones del brazo y un comando de pinza. Su relevancia radica en los resultados reportados en simulación: 296 sobre 300 ensayos exitosos (98,7 %, IC 95 % 96,6–99,5 %) en la evaluación pública con semillas 42–47, lo que lo convierte en una referencia reproducible para tareas de «table setting» en robótica simulada.

Es importante señalar que no es un modelo de lenguaje ni un modelo multimodal general: no procesa instrucciones en lenguaje natural y sus capacidades se limitan a la política de control entrenada. La información disponible sobre licencia, idiomas o cuantizaciones es inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parametros totales | 51.673.736 (52 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de acción de 100 pasos a 60 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Otros datos técnicos relevantes: librería `lerobot` (versión 0.4.4), precisión de entrenamiento bfloat16, pipeline `robotics`, tarea `HCIS-CutleryArrangement-SingleArm-v0` de Isaac Sim.

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT, un transformer de imitación con *action chunking*: predice y ejecuta bloques de 100 acciones a 60 Hz. El encoder visual es una ResNet-18 con pesos preentrenados en ImageNet, que procesa dos cámaras RGB (frontal y de muñeca, 480 × 640). La entrada se completa con 9 posiciones de articulaciones y la salida son 7 objetivos de articulaciones del brazo más un comando de pinza. El modelo no lee la instrucción de lenguaje.

El entrenamiento se realizó con 366 de las 400 episodios del dataset `chenpin716/cutlery-v6` (la lista exacta está en `train_config.json`), durante 80.000 pasos con batch size 16 y semilla 42. La tasa de aprendizaje fue de 1e-5 y el peso de KL de 10, lo que indica un término de regularización tipo VAE en el objetivo de entrenamiento, habitual en ACT. El marco de trabajo es LeRobot 0.4.4 en precisión bfloat16.

## Capacidades

- Control robótico de un brazo en simulación: genera trayectorias de 100 pasos a 60 Hz para 7 articulaciones y pinza.
- Percepción visual a partir de dos cámaras RGB (frontal y de muñeca).
- Ejecución de la tarea de colocación de cubiertos (tenedor a la izquierda, cuchillo a la derecha del plato).
- Generalización limitada a variaciones de posición inicial y de proximidad de los cubiertos, según los tests propios reportados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso más allá del *action chunking*.
- Sin capacidades multilingües: no procesa texto ni instrucciones en lenguaje natural.
- Sin modo de pensamiento (*thinking*) ni capacidades de audio o vídeo.

## Casos de uso

- Investigación en imitación robótica: referencia reproducible para comparar políticas ACT en tareas de colocación de objetos; se evalúa con `scripts/rollout.py` y `cutlery_arrangement_eval.py` en el repositorio del curso.
- Benchmark de manipulación en simulador: los 296/300 ensayos con semillas fijas permiten medir regresiones de políticas alternativas bajo las mismas condiciones de evaluación.
- Prototipado de tareas de «table setting» en Isaac Sim: útil como base para extender la tarea a otros objetos o a configuraciones de plato y cubiertos.
- Generación de datos sintéticos de demostración: la política entrenada puede servir para autogenerar rollouts y episodios adicionales en simulación.
- Validación de pipelines LeRobot: ejemplo funcional de carga de checkpoints, inferencia con bfloat16 y despliegue con `hf download` sin dependencias de modelos de lenguaje.
- Estudio de robustez a condiciones de inicio: los tests propios (área de inicio amplia y cubiertos próximos) ofrecen datos de 49/50 por escenario para analizar sensibilidad a perturbaciones.
- Docencia: caso de ejemplo de proyecto Entry Level del curso Physical AI 2026 para ilustrar el ciclo completo dataset-entrenamiento-evaluación.

## Benchmarks y rendimiento

Resultados reportados en la model card (todos en simulación):

| Evaluación | Éxito | Tasa | IC 95 % |
|---|---|---|---|
| Evaluación pública, semillas 42–47, 50 ensayos cada una | 296 / 300 | 98,7 % | 96,6–99,5 % |
| Área de inicio amplia (test propio), semilla 42 | 49 / 50 | 98,0 % | no disponible |
| Tenedor y cuchillo próximos (test propio), semilla 42 | 49 / 50 | 98,0 % | no disponible |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a esta categoría) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 51,7 M de parámetros en bfloat16 el checkpoint ocupa aproximadamente 0,1 GB (el repo completo es de 0,2 GB), por lo que la inferencia es viable incluso en GPUs de consumo modestas, aunque no se han publicado medidas exactas.
- GPU recomendadas: no disponible; el script de evaluación especifica `--device=cuda` y permite `--num_envs=4`, sin requisitos de modelo de GPU en la model card.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (51,7 M), aunque no se documenta el modelo concreto probado.
- Opciones de despliegue: inferencia vía `scripts/rollout.py` con `--policy_type=lerobot-act` del repositorio del curso, librería LeRobot 0.4.4; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponible; se conoce únicamente la frecuencia de control de la política (60 Hz con bloques de 100 acciones).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables (otras políticas ACT, Diffusion Policy o variantes) dentro de la fuente proporcionada, por lo que la comparativa detallada no está disponible. Como referencia mínima de categoría, el propio ACT original y Diffusion Policy son alternativas habituales, pero no hay datos contrastados en la model card.

| Modelo | Parámetros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| act-cutlery-v6 | 51,7 M | Isaac Sim (HCIS-CutleryArrangement-SingleArm-v0) | no disponible | Hugging Face (chenpin716) |
| Alternativas ACT / Diffusion Policy | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no es posible determinar si se permite uso comercial; conviene contactar con el autor antes de cualquier uso fuera del ámbito académico.
- Todas las métricas son de simulación (Isaac Sim); no hay validación en hardware real y la transferencia sim-a-real no está evaluada.
- Tarea extremadamente estrecha: solo coloca tenedor y cuchillo respecto a un plato; no generaliza a otros objetos, escenas o instrucciones.
- No procesa lenguaje natural: la tarea está fijada por el entrenamiento y no por instrucción.
- Dependencia del entorno: requiere el repositorio del curso, el script `cutlery_arrangement_eval.py` y el entorno `sim_env.sh` para reproducir los resultados.
- Riesgo de sobreajuste al dataset `cutlery-v6`: entrenado con 366 de 400 episodios; el rendimiento fuera de la distribución de entrenamiento no está cuantificado más allá de los dos tests propios con semilla 42.
- Sin datos de sesgo, alucinación o seguridad en la model card; al ser una política de control, el riesgo relevante es de fallo físico en un brazo real en caso de desplegarse sin validación previa.
- Cuantizaciones no disponibles: no se ofrece versión reducida ni GGUF; el despliegue requiere el stack de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenpin716/act-cutlery-v6
- Dataset referenciado: https://huggingface.co/datasets/chenpin716/cutlery-v6
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos, demos) asociados al modelo.
