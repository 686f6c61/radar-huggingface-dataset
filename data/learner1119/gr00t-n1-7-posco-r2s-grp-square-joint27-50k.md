# learner1119/gr00t-n1.7-posco-r2s-grp-square-joint27-50k

## Resumen

gr00t-n1.7-posco-r2s-grp-square-joint27-50k es una política robótica de una sola tarea derivada de GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional visión-lenguaje-acción de NVIDIA para control de robots. El autor, learner1119, ha realizado un ajuste fino sobre la base de 3.000 millones de parámetros para una tarea concreta: colocar un cuenco cuadrado ("square saggar") con el brazo y la mano derechos sobre la bandeja derecha, en el contexto de un entorno POSCO (acería).

El modelo consume observaciones multimodales (cámaras de cabeza y muñeca) y produce acciones articulares absolutas de 27 dimensiones: 7 articulaciones del brazo operativo más 20 de la mano. Los datos de entrenamiento combinan episodios reales con episodios generados por planificación de movimiento en un modelo MuJoCo real2sim, lo que permite ampliar la cobertura de estados de partida sin recoger más demostraciones físicas.

Es relevante como ejemplo de especialización de un VLA fundacional a una tarea industrial concreta mediante real2sim, y por documentar de forma explícita el pipeline (configuración, modality.json, semilla, pasos, hardware). El repositorio ocupa 12,6 GB y contiene pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA: VLM congelado + cabezal de difusión de acciones) |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el modelo base es multimodal; la política no procesa lenguaje en esta tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA GR00T N1.7-3B de NVIDIA. La arquitectura combina un backbone visión-lenguaje congelado durante el entrenamiento con un cabezal generador de acciones (horizonte de acción 30). La entrada de estado/acción es un vector joint27: 7 articulaciones del brazo operativo y 20 de la mano, con objetivos articulares absolutos. Las observaciones visuales provienen de dos cámaras: la de la cabeza y la de la muñeca del brazo operativo, renderizadas en MuJoCo.

El entrenamiento se realizó durante 50.000 pasos con learning rate 1e-4, batch de 32, semilla 42 y checkpoints cada 10.000 pasos, en una única NVIDIA B200. Los datos provienen de dos fuentes: episodios real2sim generados mediante planificación de movimiento en el modelo MuJoCo (posco_square_round_tray_mp_real2sim_mujoco), donde cada mano se planifica con su propio brazo, y los episodios cuadrados de los layouts de entrenamiento compartidos (meta/episodes.jsonl real_episode). Se reservan 10 layouts reales por tarea como conjunto de evaluación. La configuración usada es gr00t_ffw_sh5_posco_task_joint27_h30_config.py junto con modality.json, ubicado en meta/ del dataset.

## Capacidades

- Control robótico de una sola tarea: colocar el cuenco cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Generación de acciones articulares absolutas de 27 dimensiones (7 brazo + 20 mano) con horizonte de 30 pasos.
- Percepción visual multimodal mediante cámaras de cabeza y muñeca.
- Generalización limitada a los layouts y estados de partida cubiertos por los datos real2sim y los episodios reales compartidos.
- No soporta tool calling, agentes de múltiples pasos ni razonamiento general: es una política de control, no un asistente.
- Capacidades multilingües: no aplicables a esta política especializada.

## Casos de uso

- Automatización de pick-and-place industrial: el modelo ejecuta la colocación del cuenco cuadrado en la bandeja derecha en un entorno POSCO, adecuado para tareas repetitivas de manipulación con brazo y mano diestros.
- Evaluación de pipelines real2sim: sirve como referencia para medir la brecha entre políticas entrenadas con datos planificados en MuJoCo y su comportamiento en layouts reales reservados.
- Prototipado de control con manos antropomórficas: el vector joint27 (20 articulaciones de mano) permite probar estrategias de agarre fino en simulación antes de desplegar en hardware.
- Benchmark interno de especialización de VLA: al fijar semilla, pasos y hardware (B200), facilita reproducir y comparar ajustes finos de GR00T N1.7 sobre la misma tarea.
- Investigación en real2sim para líneas de producción: el modelo demuestra cómo ampliar datos reales con episodios planificados para cubrir estados de partida sin nuevas demostraciones físicas.
- Base para ajustes posteriores: al ser un checkpoint intermedio (cada 10.000 pasos), permite estudiar la evolución del aprendizaje y reutilizar la configuración para tareas análogas de colocación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 12,6 GB en safetensors, lo que orienta sobre el orden de magnitud en precisión de entrenamiento.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se requiere una GPU con memoria suficiente para el modelo de 3B más los buffers del cabezal de acción, sin dato concreto disponible.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: no disponible; el ecosistema GR00T de NVIDIA suele usar sus propios scripts de inferencia, pero la model card no detalla el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-grp-square-joint27-50k | 3B (base) | no disponible | Colocación de cuenco cuadrado (POSCO) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA fundacional generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de política robótica de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política de una sola tarea: no debe esperarse generalización a otras colocaciones, objetos o brazos distintos del derecho.
- Depende de los layouts y estados de partida de entrenamiento; el rendimiento en los 10 layouts reales reservados por tarea no se documenta en la información disponible.
- Riesgo de sobreajuste a las condiciones de renderizado de MuJoCo: la brecha real2sim puede degradar el comportamiento en hardware físico.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base de NVIDIA antes de producción.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje de propósito general.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni informes de fallos.
- La fecha de creación indicada (2026-12-12) debe tratarse con cautela; no se dispone de información adicional que la confirme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-grp-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
