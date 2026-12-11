# learner1119/gr00t-n1.7-posco-r2s-tp-round-joint27-50k

## Resumen

Este repositorio contiene un fine-tuning de política robótica de una sola tarea sobre el modelo base GR00T N1.7 de NVIDIA (nvidia/GR00T-N1.7-3B). El autor, learner1119, lo ha entrenado para una tarea concreta de manipulación con brazo y mano: depositar la bandeja redonda (round saggar) con el brazo y la mano izquierdos sobre la bandeja izquierda, en el contexto de operaciones de POSCO. No se trata de un modelo de lenguaje general, sino de un checkpoint de política visuomotora que mapea observaciones (cámaras de cabeza y muñeca) y estado articular a acciones articulares absolutas.

El entrenamiento se ha realizado sobre datos real2sim: episodios de teleoperación reales del 12-09 reproducidos en el modelo MuJoCo posco_square_round_tray_tp_real2sim_mujoco, junto con los episodios redondos de los layouts de entrenamiento compartidos y 10 layouts reales por tarea reservados para validación. La representación de estado y acción es joint27 (7 articulaciones del brazo operativo más 20 de la mano), con un horizonte de acción de 30 pasos.

El checkpoint corresponde al paso 50.000 de entrenamiento (con checkpoints cada 10.000), semilla 42, learning rate 1e-4, batch 32 y VLM congelado, entrenado en una única NVIDIA B200. El repositorio ocupa 12,6 GB y no declara licencia, idiomas ni pipeline, por lo que su uso queda sujeto a la licencia del modelo base GR00T N1.7 y a la ausencia de términos explícitos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base nvidia/GR00T-N1.7-3B), política visuomotora con VLM congelado y cabezal de acción |
| Parametros totales | 3B (modelo base); parámetros del checkpoint fine-tuneado no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Estado/acción | joint27: 7 articulaciones del brazo operativo + 20 de la mano, objetivos articulares absolutos |
| Cámaras | cabeza + muñeca operativa (render MuJoCo) |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B de NVIDIA, una política visuomotora que combina un backbone VLM (congelado durante el fine-tuning) con un cabezal de generación de acciones. En este checkpoint el VLM se mantiene congelado y solo se adapta el módulo de acción a la tarea concreta, lo que reduce el coste de entrenamiento y preserva las representaciones visuales y semánticas del modelo base.

Los datos de entrenamiento son real2sim: los episodios de teleoperación real del 12-09 se reproducen en el modelo MuJoCo posco_square_round_tray_tp_real2sim_mujoco, y se añaden los episodios redondos de los layouts de entrenamiento compartidos (meta/episodes.jsonl, real_episode). Se reservan 10 layouts reales por tarea como conjunto de validación. La configuración usa gr00t_ffw_sh5_posco_task_joint27_h30_config.py y modality.json (colocado en meta/ del dataset), con horizonte de acción 30, learning rate 1e-4, batch 32, semilla 42 y 50.000 pasos con checkpoint cada 10.000, entrenado en una NVIDIA B200. No se detalla el número de tokens ni la composición exacta del dataset más allá de lo indicado.

## Capacidades

- Manipulación robótica de una sola tarea: depositar la bandeja redonda con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Control articular absoluto de 27 grados de libertad (7 del brazo + 20 de la mano).
- Percepción visual desde dos cámaras: cabeza y muñeca operativa (render MuJoCo).
- Generación de secuencias de acción con horizonte de 30 pasos.
- Ejecución en el entorno simulado posco_square_round_tray_tp_real2sim_mujoco.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Automatización de la operación de depósito de bandeja en POSCO: el checkpoint ejecuta la secuencia de brazo y mano izquierdos para colocar la bandeja redonda sobre la bandeja izquierda, adecuado por estar entrenado específicamente sobre esa tarea y esos layouts.
- Validación en simulación antes de despliegue real: al proceder de datos real2sim en MuJoCo, permite probar la política en el mismo entorno simulado sin riesgo sobre el hardware.
- Generación de datos sintéticos de manipulación: la política puede ejecutar rollouts en simulación para ampliar datasets de entrenamiento de otras políticas.
- Evaluación de generalización a layouts: con 10 layouts reales reservados por tarea, sirve para medir la capacidad de generalización espacial del fine-tuning.
- Integración en pipelines de aprendizaje por imitación: el checkpoint (paso 50.000, con intermedios cada 10.000) permite comparar curvas de aprendizaje y seleccionar el mejor paso para la tarea.
- Prototipado de control bimanual parcial: aunque la tarea es de un solo brazo, la representación joint27 y el uso de cámara de muñeca sirven de base para extender a tareas con dos brazos.
- Referencia para fine-tuning de GR00T N1.7 en tareas industriales: la configuración y el modality.json publicados sirven de plantilla para adaptar el modelo base a otras tareas de POSCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es de 3B parámetros; el repo ocupa 12,6 GB, lo que sugiere pesos en precisión alta (fp32/bf16) para el checkpoint completo.
- Entrenamiento realizado en una NVIDIA B200; no se documenta el tiempo total de entrenamiento.
- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 3B en bf16 se sitúa típicamente en el rango de 6-8 GB solo para pesos, más memoria para el cabezal de acción y los buffers de observación.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) en bf16, aunque no se confirma.
- Opciones de despliegue: no disponible; al ser una política robótica con safetensors, requiere el stack de GR00T N1.7 (no vLLM/llama.cpp/Ollama, orientados a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-tp-round-joint27-50k | 3B (base) | no disponible | Depósito de bandeja (POSCO) | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política visuomotora general | no disponible | Hugging Face (modelo base) |
| Otras políticas de manipulación (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras operaciones fuera del depósito de la bandeja redonda con el brazo izquierdo.
- Entrenado principalmente sobre datos real2sim (MuJoCo), por lo que puede presentar brecha sim-to-real no cuantificada.
- Solo se reservan 10 layouts reales por tarea para validación; la generalización a nuevos layouts no está garantizada.
- No se declara licencia en el repositorio; el uso comercial queda sujeto a la licencia del modelo base GR00T N1.7 y a la ausencia de términos del autor.
- No se documentan sesgos, pero al ser un modelo específico de un entorno industrial, su comportamiento fuera de ese contexto es incierto.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí de acciones erróneas o inseguras en el robot; requiere validación en simulación y salvaguardas en hardware.
- Sin información sobre cuantizaciones, latencia ni despliegue en producción.
- El checkpoint corresponde al paso 50.000; no se indica si es el mejor paso según validación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-tp-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
