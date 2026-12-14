# learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s44-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s44-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), un modelo fundacional de visión-lenguaje-acción (VLA) para control de robots. El autor es el usuario de Hugging Face `learner1119` y el repositorio ocupa 12,6 GB en formato safetensors.

La tarea concreta es manipulación bimanual/una sola mano: coger con el brazo y la mano izquierdos el saggar redondo (una bandeja circular) y depositarlo sobre la bandeja izquierda. El entrenamiento se realizó con datos de planificación de movimiento en un modelo MuJoCo real2sim (MP_MuJoCo v6) generados a partir de los mismos layouts y estados iniciales reales, con 10 layouts reales reservados para evaluación por tarea.

Es relevante porque ilustra el flujo actual de adaptación de modelos VLA fundacionales a tareas industriales concretas (aquí, un entorno POSCO) mediante fine-tuning con datos simulados, con horizonte de acción de 30 pasos y congelación del VLM. No obstante, la información pública del repositorio es mínima y no incluye licencia, idiomas ni pipeline declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo VLA basado en VLM con cabeza de acción; según model card, VLM congelado durante el fine-tuning) |
| Parámetros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`); el checkpoint fine-tuneado hereda ese tamaño, no se detalla en la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (NVIDIA, 3B parámetros), un modelo fundacional de visión-lenguaje-acción que combina un backbone VLM con una cabeza de predicción de acciones. En este fine-tuning el VLM permanece congelado y se entrena la parte de acción con un horizonte de 30 pasos (`action horizon 30`), tasa de aprendizaje 1e-4, batch de 32 y semilla 44, durante 50.000 pasos con checkpoints cada 10.000, sobre una única NVIDIA B200.

Los datos de entrenamiento son episodios planificados por movimiento en un modelo MuJoCo real2sim (`posco_square_round_tray_mp_real2sim_mujoco_v6`), generados a partir de los mismos layouts y estados iniciales reales. Cada mano se planificó con su propio brazo. Se usan layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, con bandejas y el saggar recogido en el marco del brazo) y los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de muñeca activa (render MuJoCo).

El espacio de estado/acción es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` (colocado en `meta/` del dataset).

## Capacidades

- Política de manipulación robótica de una sola tarea: coger el saggar redondo con brazo y mano izquierdos y colocarlo en la bandeja izquierda.
- Control articular absoluto de 27 grados de libertad (7 del brazo + 20 de la mano).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Entrada multimodal de visión (cámara de cabeza y cámara de muñeca activa) más estado articular.
- Entrenada sobre datos real2sim (MuJoCo) con layouts y estados iniciales reales.
- No se documentan capacidades de lenguaje, tool calling, agentes, matemáticas ni multilingüismo; el checkpoint está especializado en la tarea descrita.

## Casos de uso

- Automatización de una celda de manipulación concreta: el checkpoint ejecuta la política de recogida y colocación del saggar redondo en la bandeja izquierda, entrenada específicamente para esa tarea y esos layouts.
- Evaluación de transferencia sim-a-real: al haberse entrenado con datos MuJoCo real2sim y reservado 10 layouts reales por tarea, sirve para medir la brecha entre simulación y realidad en un entorno industrial.
- Punto de partida para fine-tuning adicional: el checkpoint puede reentrenarse con nuevos layouts o variantes de la tarea reutilizando la configuración `joint27` y el `modality.json` documentados.
- Investigación en políticas VLA especializadas: permite comparar el rendimiento de un GR00T N1.7 con VLM congelado frente a otras estrategias de adaptación en una tarea de manipulación acotada.
- Generación de datos de referencia en simulación: los episodios planificados por movimiento en MuJoCo pueden usarse como baseline para validar otras políticas antes de desplegarlas en hardware.
- Integración en pipelines de robótica con control articular: al emitir objetivos articulares absolutos de 27 DoF, encaja en controladores que aceptan comandos de posición articular, sin necesidad de capas de traducción complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 12,6 GB en safetensors; el checkpoint corresponde a un modelo base de 3B parámetros con cabeza de acción, por lo que la VRAM de inferencia en precisión completa ronda el rango de 8-12 GB, aunque no se proporciona una cifra oficial.
- Entrenamiento documentado: una única NVIDIA B200, 50.000 pasos, batch 32.
- GPU recomendadas para inferencia: no disponible en la información proporcionada; por tamaño del modelo, cabría en GPUs de consumo de gama alta (por ejemplo, RTX 4090) en precisión reducida, aunque no se confirma.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, el despliegue típico sería con el stack de GR00T/Isaac, no confirmado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s44-50k` | 3B (base) | no disponible | Política VLA de una tarea (saggar redondo, brazo izquierdo) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B | no disponible | Modelo fundacional VLA generalista | no disponible | Hugging Face (referenciado en la model card) |
| Otras políticas específicas de tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `nvidia/GR00T-N1.7-3B`, del que este checkpoint es un fine-tuning con VLM congelado y cabeza de acción adaptada a `joint27` y horizonte 30. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especialización extrema: el checkpoint solo cubre la tarea de recoger y colocar el saggar redondo con el brazo izquierdo; no es un modelo generalista.
- Dependencia de layouts: entrenado con layouts v6 concretos y estados iniciales reales; el rendimiento fuera de esa distribución no está documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base `nvidia/GR00T-N1.7-3B` antes de cualquier despliegue.
- Sin métricas publicadas: no hay benchmarks ni tasas de éxito en la información disponible, por lo que no se puede evaluar su rendimiento real.
- Repositorio sin tracción pública: 0 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.
- Posible brecha sim-a-real: aunque se usan datos real2sim con layouts y estados reales, la transferencia al hardware físico no está cuantificada en la model card.
- Sin información sobre sesgos, alucinación o limitaciones de idioma: al ser una política robótica, estas categorías no aplican directamente, pero tampoco se documentan riesgos de seguridad física en la manipulación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s44-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
