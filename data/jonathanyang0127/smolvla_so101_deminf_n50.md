# jonathanyang0127/smolvla_so101_DemINF_N50

## Resumen

SmolVLA sobre SO-101 es un checkpoint de política robótica (policy) entrenado mediante la librería LeRobot para controlar el brazo robótico de bajo coste SO-101 en la tarea Moving_Pills. Lo publica el usuario jonathanyang0127 como parte de un experimento de comparación de curación de datos (DemINF_N50 frente a VLM_N50 y Random_N50), y deriva del modelo base `lerobot/smolvla_base`, un modelo vision-language-action (VLA) compacto de tipo SmolVLA.

El artefacto no es un modelo de lenguaje generalista, sino un policy entrenado con 20.000 pasos, batch de 16 y precisión mixta bf16, con seed 1000, sobre 25 episodios del dataset Pac-man11/DemINF_N50 (subconjunto de N50). El checkpoint final se sitúa en la raíz del repositorio y los intermedios en `checkpoints/<step>/`. La configuración mapea las cámaras front->camera1 y wrist->camera2, con `empty_cameras=1`.

Por su naturaleza, la ficha describe un modelo de robótica de manipulación, no un LLM de propósito general: no hay datos publicados de benchmarks de lenguaje, ni idiomas soportados, ni licencia declarada. Su relevancia es metodológica (comparación de estrategias de curación de datos para VLA) y práctica (ejemplo reproducible de fine-tuning de SmolVLA sobre hardware SO-101).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA, base `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16 mixto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un policy SmolVLA construido sobre `lerobot/smolvla_base`, un VLA compacto que combina un codificador visual con un backbone de lenguaje y una cabeza de acciones, orientado a imitar demostraciones en robots de bajo coste. El entrenamiento se realizó con LeRobot 0.7.0, seed 1000, precisión mixta bf16, 20.000 pasos y batch de 16, sobre 25 episodios del subconjunto DemINF_N50 del dataset Pac-man11/DemINF_N50. La configuración de cámaras es front->camera1 y wrist->camera2, con `empty_cameras=1`.

El checkpoint publicado es el final (step 20000); los intermedios se guardan en `checkpoints/<step>/`. Forma parte de un estudio de curación de datos que compara DemINF_N50, VLM_N50 y Random_N50 sobre subconjuntos de N50. No se detallan en la información disponible la composición del dataset, el número de tokens de entrenamiento, ni si hubo RLHF/DPO (no aplica en un policy de imitación).

## Capacidades

- Control de manipulación robótica del brazo SO-101 en la tarea Moving_Pills mediante imitación de demostraciones.
- Percepción visual multi-cámara (cámara frontal y de muñeca) integrada en el VLA.
- Generación de acciones motoras a partir de observaciones visuales y estado del robot.
- Fine-tuning reproducible sobre SmolVLA base con LeRobot.
- Soporte de tool calling / function calling: no disponible (no es un LLM conversacional).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): visión sí (entrada visual); resto no disponible.

## Casos de uso

- Reproducción de experimentos de curación de datos: usar este checkpoint como referencia DemINF_N50 para comparar frente a VLM_N50 y Random_N50 en la misma tarea, evaluando el efecto de la selección de episodios.
- Evaluación de políticas VLA sobre SO-101: servir de baseline entrenado para medir tasa de éxito en Moving_Pills con el hardware SO-101.
- Fine-tuning adicional: partir de este checkpoint (o de `checkpoints/<step>`) para adaptar el policy a variantes de la tarea o a nuevos objetos.
- Despliegue en laboratorio de robótica de bajo coste: cargar con `--policy.path=jonathanyang0127/smolvla_so101_DemINF_N50` en LeRobot para ejecutar el policy en el brazo real.
- Estudio de robustez multi-cámara: analizar el impacto del mapeo front->camera1 y wrist->camera2 y de `empty_cameras=1` en el rendimiento.
- Docencia y prototipado: ejemplo completo de pipeline de entrenamiento VLA (dataset, hiperparámetros, checkpoints) para cursos de robótica e imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en bf16 el peso ronda los 0,9 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, una GPU consumer moderna (por ejemplo RTX 3060/4060 o superiores) sería suficiente para inferencia, aunque no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí por tamaño de parámetros; no confirmado.
- Opciones de despliegue: LeRobot (`--policy.path=...`), con soporte de subcarpetas `checkpoints/<step>`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_DemINF_N50 (este) | 450 M | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Políticas VLM_N50 / Random_N50 (mismo estudio) | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa limitada: no se dispone de datos de rendimiento ni de licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (Moving_Pills) y un único robot (SO-101); no generaliza a otras tareas sin reentrenamiento.
- Entrenado sobre solo 25 episodios, lo que limita la robustez y puede provocar sobreajuste a las condiciones de las demostraciones.
- Sin licencia declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin idiomas soportados declarados (no aplica como modelo de lenguaje).
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito.
- Riesgo de fallo ante cambios de iluminación, posición de cámara u objetos distintos a los del dataset.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/jonathanyang0127/smolvla_so101_DemINF_N50
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/Pac-man11/DemINF_N50
- Librería LeRobot: https://github.com/huggingface/lerobot
