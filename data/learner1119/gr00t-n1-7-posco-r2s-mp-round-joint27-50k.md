# learner1119/gr00t-n1.7-posco-r2s-mp-round-joint27-50k

## Resumen

gr00t-n1.7-posco-r2s-mp-round-joint27-50k es un ajuste fino de política robótica de una sola tarea derivado de NVIDIA GR00T-N1.7-3B, un modelo visión-lenguaje-acción (VLA) de 3.000 millones de parámetros. Lo publica el usuario learner1119 en Hugging Face y está especializado en una tarea concreta: colocar con el brazo y la mano izquierdos el saggar redondo (una bandeja circular) sobre la bandeja izquierda, dentro de un entorno de manipulación POSCO. No es un modelo de lenguaje general, sino una política de control que mapea observaciones (cámaras de cabeza y muñeca) y estado articular a acciones articulares absolutas.

El modelo parte de la arquitectura GR00T N1.7 de NVIDIA, que combina un backbone VLM congelado con un cabezal de acciones (action head) que predice secuencias de acciones con un horizonte de 30 pasos. En este ajuste el VLM permanece congelado y solo se entrena el cabezal de acción, con 50.000 pasos, learning rate 1e-4, batch 32 y semilla 42, sobre una NVIDIA B200. El espacio de acción es "joint27": los 7 joints del brazo de trabajo más los 20 joints de la mano de trabajo, en forma de objetivos articulares absolutos.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de cómo adaptar un VLA fundacional a una tarea industrial concreta mediante datos real2sim (episodios planificados en MuJoCo a partir de layouts y estados iniciales reales) y un conjunto reducido de episodios reales. El repositorio ocupa 12,6 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA: VLM congelado + cabezal de acción) |
| Parámetros totales | 3.000 millones (modelo base nvidia/GR00T-N1.7-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de acción | joint27: 7 joints del brazo + 20 joints de la mano, objetivos absolutos |
| Horizonte de acción | 30 |
| Cámaras de entrada | cabeza + muñeca de trabajo (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.7 de NVIDIA, un modelo visión-lenguaje-acción que acopla un backbone VLM con un módulo de generación de acciones. En este ajuste el VLM se mantiene congelado y el entrenamiento se concentra en el cabezal de acción, que produce trayectorias de 30 pasos en el espacio articular joint27 (objetivos absolutos para los 7 joints del brazo de trabajo y los 20 joints de la mano de trabajo). Las observaciones provienen de dos cámaras: la de cabeza y la de la muñeca de trabajo, renderizadas en MuJoCo.

Los datos de entrenamiento combinan episodios real2sim generados con planificación de movimiento en el modelo MuJoCo (posco_square_round_tray_mp_real2sim_mujoco), donde cada mano se planifica con su propio brazo, junto con los episodios redondos de los layouts de entrenamiento compartidos (meta/episodes.jsonl real_episode). Se reservan 10 layouts reales por tarea como conjunto de evaluación. La configuración de entrenamiento usa el fichero gr00t_ffw_sh5_posco_task_joint27_h30_config.py y un modality.json colocado en meta/ del dataset, con learning rate 1e-4, batch 32, semilla 42 y 50.000 pasos ejecutados en una única NVIDIA B200. No se detalla en la información disponible si hubo RLHF, DPO ni el volumen total de tokens o episodios.

## Capacidades

- Control robótico de una sola tarea: colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Predicción de secuencias de acciones articulares absolutas con horizonte de 30 pasos en el espacio joint27.
- Fusión de percepción visual multi-cámara (cabeza y muñeca) con estado articular para generar acciones.
- Política entrenada en real2sim: generaliza a partir de episodios planificados en MuJoCo y de episodios reales de los layouts compartidos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; es una política de manipulación, no un asistente conversacional.

## Casos de uso

- Automatización de una celda POSCO de colocación de bandejas: el modelo ejecuta la tarea de trasladar el saggar redondo a la bandeja izquierda con el brazo y la mano izquierdos, adecuado porque fue entrenado específicamente sobre esa tarea y esos layouts.
- Evaluación de pipelines real2sim: sirve como referencia para medir la brecha entre políticas entrenadas con datos planificados en MuJoCo y su comportamiento en el entorno real, gracias al conjunto de 10 layouts reales reservados.
- Prototipado de ajuste fino de VLAs: el repositorio documenta configuración, modality.json y receta de entrenamiento (lr, batch, pasos, hardware), lo que permite reproducir el proceso sobre GR00T N1.7-3B.
- Investigación en control articular absoluto: útil para estudiar el uso de objetivos absolutos joint27 en lugar de deltas, con horizonte de 30, en tareas de manipulación bimanual asimétrica.
- Banco de pruebas de robustez ante variaciones de layout: los 10 layouts retenidos permiten medir degradación al cambiar posiciones iniciales y geometrías.
- Integración en simulación MuJoCo para validación previa: al entrenarse con renders MuJoCo, el modelo puede evaluarse íntegramente en simulación antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos en precisión de almacenamiento.
- GPU de entrenamiento documentada: 1x NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por tamaño de pesos (3B), cabría esperar viabilidad en GPUs de consumo con suficiente VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, el despliegue típico sería mediante el stack GR00T/Isaac de NVIDIA, sin confirmar en la información).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-mp-round-joint27-50k | 3.000 M (base) | no disponible | Política de una tarea (POSCO, saggar redondo) | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | 3.000 M | no disponible | VLA fundacional multi-tarea | no disponible en la información | Hugging Face (NVIDIA) |
| Otras políticas derivadas de GR00T N1.7 | no disponible | no disponible | Tareas específicas | no disponible | no disponible |

La comparación se limita al modelo base, ya que la información disponible no identifica otras alternativas equivalentes con datos verificables.

## Limitaciones y advertencias

- Es una política de una sola tarea: no debe esperarse generalización a otras tareas, objetos o brazos distintos del izquierdo.
- Entrenada mayoritariamente con datos real2sim (MuJoCo); puede existir una brecha de sim-to-real no cuantificada en la información.
- El VLM está congelado, lo que limita la adaptación semántica a nuevos objetos o instrucciones en lenguaje natural.
- Solo se reservan 10 layouts reales por tarea para evaluación, un conjunto reducido que limita la solidez de las conclusiones sobre generalización.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base NVIDIA GR00T N1.7-3B.
- Sin descargas ni likes registrados y con fecha de creación reciente (2026-12-12): no hay evidencia de validación por parte de la comunidad.
- Riesgo de sobreajuste a los layouts y estados iniciales de entrenamiento; el rendimiento fuera de esas condiciones no está documentado.
- No se documentan sesgos, idiomas ni comportamiento conversacional porque el modelo no es un LLM de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-mp-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B (referenciado en la model card)
