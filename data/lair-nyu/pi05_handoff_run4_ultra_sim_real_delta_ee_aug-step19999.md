# lair-nyu/pi05_handoff_run4_ultra_sim_real_delta_ee_aug-step19999

## Resumen

El modelo `pi05_handoff_run4_ultra_sim_real_delta_ee_aug-step19999` es una política robótica de tipo vision-language-action (VLA) entrenada por el grupo LAIR de la Universidad de Nueva York (lair-nyu). Se trata de un checkpoint final de la familia pi05, orientado a la tarea concreta de transferencia (handover) de un cubo negro entre un entorno simulado y un robot real, con augmentación de apariencia aplicada sobre las observaciones simuladas para reducir la brecha sim-a-real. El modelo forma parte del pipeline de investigación Multi_Robot_Real2Sim2Real, que combina datos reales, generación de datos sintéticos y ajuste fino para obtener políticas desplegables en hardware físico.

La política consume imágenes de cabeza y muñeca, un prompt de tarea y propiocepción del gripper relativa al torso, y produce 50 controles a 50 Hz. Las acciones se expresan como deltas del brazo en los marcos del gripper medidos al inicio del chunk, lo que exige un adaptador de cinemática inversa (IK acotada) para su ejecución en el robot. El repositorio ocupa 12,4 GB e incluye los parámetros de la política junto con las estadísticas de normalización necesarias para la inferencia.

Por su naturaleza, no es un modelo de propósito general sino un artefacto de investigación altamente especializado: un checkpoint de una única tarea entrenado durante 20.000 actualizaciones del optimizador. Su relevancia radica en el enfoque metodológico (sim-real con augmentación) y en la reproducibilidad del pipeline, no en capacidades generales de lenguaje o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi05, familia OpenPI); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de tarea se usa como condicionamiento, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | snapshot de OpenPI con parametros de politica y estadisticas de normalizacion (no se indica safetensors/GGUF de forma explicita) |
| Tamano del repositorio | 12,4 GB |
| Frecuencia de control | 50 Hz, 50 controles por chunk |
| Entradas | imagenes de cabeza y muñeca, prompt de tarea, propiocepcion del gripper relativa al torso |
| Salidas | deltas de brazo en marcos del gripper al inicio del chunk |

## Arquitectura y entrenamiento

El modelo pertenece a la familia pi05 integrada en la librería OpenPI y se carga mediante la configuración `pi05_handoff_run4_ultra_sim_real_delta_ee_aug` del repositorio Multi_Robot_Real2Sim2Real, con la revisión de OpenPI `aec5d4d9effe4206d5a92606ab9343a0436fbd24`. La arquitectura interna (número de parámetros, tipo de transformer o backbone de visión, mecanismo de atención) no se detalla en la información disponible. El diseño de la política sigue el patrón VLA: fusiona observaciones visuales multimodales (cámara de cabeza y de muñeca) con propiocepción y un prompt textual de tarea para generar secuencias de acciones.

El entrenamiento combina dos conjuntos de datos: `lair-nyu/black_cube_handover` (demostraciones reales de la tarea de transferencia del cubo negro) y `lair-nyu/sim_gen_handover` (datos generados en simulación). La innovación metodológica destacada es la augmentación de apariencia aplicada sobre las observaciones simuladas, una técnica de domain randomization orientada a cerrar la brecha visual sim-a-real. El checkpoint corresponde a la actualización 20.000 del optimizador, descrito por el autor como el checkpoint final de la ejecución 4. No se especifican el número de tokens, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación: predice 50 controles a 50 Hz para la tarea de handover de un cubo negro.
- Condicionamiento multimodal: procesa imágenes de cámara de cabeza y de muñeca junto con propiocepción del gripper relativa al torso.
- Condicionamiento por prompt de tarea: acepta una instrucción textual que especifica la tarea a ejecutar.
- Control en espacio de deltas del efector final: las acciones se expresan en los marcos del gripper medidos al inicio del chunk.
- Ejecución en robot real mediante adaptador de IK acotada y conversión de objetivos a GEN2.
- Transferencia sim-a-real: entrenado con datos reales y simulados con augmentación de apariencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso general, visión de propósito general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en transferencia sim-a-real: el checkpoint sirve como referencia reproducible para evaluar cómo la augmentación de apariencia sobre observaciones simuladas afecta al rendimiento en hardware real dentro del pipeline Multi_Robot_Real2Sim2Real.
- Handover de objetos entre robot y operario o entre dos brazos: la política está entrenada específicamente para la transferencia del cubo negro y puede integrarse en una celda de manipulación con cámaras de cabeza y muñeca.
- Generación de datos sintéticos para entrenamiento posterior: el modelo puede ejecutarse en simulación para producir trayectorias que alimenten nuevos ciclos de ajuste fino.
- Evaluación de adaptadores de cinemática inversa: al requerir un adaptador de IK acotada, es útil para validar la cadena de conversión de deltas del efector final a consignas GEN2 en un robot concreto.
- Reproducción de experimentos académicos: permite replicar la ejecución 4 del estudio de handover con la configuración y revisión de OpenPI indicadas por el autor.
- Prototipado de políticas VLA a 50 Hz: sirve como base para medir latencia y throughput de un pipeline VLA en un robot real antes de escalar a tareas más complejas.
- Benchmark interno de manipulación: puede actuar como línea base de una sola tarea frente a la que comparar políticas posteriores del mismo grupo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos en precisión nativa, sin contar activaciones ni buffers de visión.
- GPU recomendadas: no disponible. Por el tamaño del snapshot, es plausible que requiera GPUs de centro de datos (A100, H100) o consumer de gama alta con suficiente VRAM, pero el autor no lo especifica.
- ¿Cabe en GPU consumer?: no confirmado. Depende de la precisión de los pesos y del backbone, datos no publicados.
- Opciones de despliegue: carga mediante `openpi.policies.policy_config.create_trained_policy` con la configuración `pi05_handoff_run4_ultra_sim_real_delta_ee_aug`; ejecución en robot con adaptador de IK acotada y conversión a GEN2. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el modelo genera 50 controles a 50 Hz, lo que implica un requisito de inferencia en tiempo real del orden de 20 ms por chunk, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros de este checkpoint, por lo que no es posible establecer una comparativa cuantitativa fiable con otras políticas VLA (como las familias RT-2, OpenVLA o variantes de pi0). La comparación cualitativa se limita a señalar que este modelo es un checkpoint de una sola tarea, frente a políticas VLA de propósito más general; los datos concretos de parámetros, contexto y rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado únicamente para la tarea de handover de un cubo negro; no generaliza a otras tareas sin reentrenamiento.
- Checkpoint único de una ejecución concreta: no es un modelo base ni una política generalista.
- Dependencia de infraestructura específica: requiere la configuración y revisión exactas de OpenPI y el repositorio Multi_Robot_Real2Sim2Real; cambios de versión pueden romper la carga.
- Dependencia de hardware: la ejecución exige un adaptador de IK acotada y conversión a GEN2, por lo que no es directamente portable a otros robots sin trabajo de adaptación.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no especificados: el comportamiento del condicionamiento por prompt en idiomas distintos del usado en entrenamiento es desconocido.
- Riesgo de fallo en condiciones visuales no vistas: pese a la augmentación de apariencia, la brecha sim-a-real puede persistir en iluminación, fondos u objetos distintos.
- Sin métricas publicadas: no hay benchmarks que permitan estimar la tasa de éxito real de la política.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni reportes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run4_ultra_sim_real_delta_ee_aug-step19999
- Repositorio Multi_Robot_Real2Sim2Real: https://github.com/lair-research-nyu/Multi_Robot_Real2Sim2Real/tree/5cd1ae59b549aa2e4391582e664fbcd253c7d92b
- Dataset de handover real: https://huggingface.co/datasets/lair-nyu/black_cube_handover
- Dataset de handover simulado: https://huggingface.co/datasets/lair-nyu/sim_gen_handover
