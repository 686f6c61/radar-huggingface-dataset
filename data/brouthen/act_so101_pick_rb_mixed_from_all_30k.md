# brouthen/act_so101_pick_rb_mixed_from_all_30k

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica manipulativa que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. Este repositorio concreto, publicado por el usuario brouthen, contiene un checkpoint de ACT entrenado con LeRobot 0.7.0 para la tarea de recoger una bola rayada de un cuenco lleno de bolas rojas y azules, sobre el brazo robótico SO-101. No es un modelo de lenguaje: es un modelo de control motor entrenado por aprendizaje por imitación supervisado.

El modelo parte de un preentrenamiento previo (brouthen/act_so101_pick_striped_all_pretrain_50k, 50.000 pasos sobre cuatro datasets de picking) y se afina durante 30.000 pasos adicionales sobre el dataset molnrb/so101_pick_rb_mixed, compuesto por 80 episodios grabados con dos cámaras a 640x480 y 30 fps. El repositorio incluye 15 checkpoints intermedios (cada 2.000 pasos) empaquetados como directorios `pretrained_model` completos, con el objetivo declarado de facilitar la selección del punto de control óptimo.

Su relevancia es acotada pero clara para quien trabaja con robótica de bajo coste: el SO-101 es un brazo open source de tipo educativo, y este tipo de políticas ACT publicadas con datasets y curvas de pérdida permiten reproducir y comparar experimentos de imitación sin partir de cero. La licencia no está especificada en la model card, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación con encoder visual y decoder transformer de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk_size 100, n_action_steps 100) |
| Tipos de cuantizacion | no disponible; entrenamiento en fp32 |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot, directorio `pretrained_model` por checkpoint) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que combina un encoder de imágenes (típicamente ResNet) con un decoder transformer que predice un chunk de 100 acciones futuras de forma conjunta, en lugar de acción a acción. Este diseño reduce el error de acumulación y suaviza la política en tareas de manipulación de precisión. El modelo consume dos cámaras (`top` y `wrist`) a 640x480 y 30 fps, además del estado propioceptivo del robot.

El entrenamiento se realizó con LeRobot 0.7.0 usando los valores por defecto de ACT: batch 8, learning rate 1e-5, chunk_size 100, n_action_steps 100, precisión fp32 y sin aumentación de datos. Se ejecutaron 30.000 pasos sobre 80 episodios del dataset molnrb/so101_pick_rb_mixed, con la tarea reetiquetada como "recoger bola rayada verde y amarilla". El 10% de los episodios (12, semilla 1000) se reservó como conjunto de validación, también excluido durante el preentrenamiento. El run se identificó como `act_finetune_rb_from_all_h100_30k`.

La pérdida de validación reportada oscila entre 0.4253 (checkpoint 002000) y 0.4469 (checkpoint 006000), sin una tendencia clara de mejora con más pasos; el propio autor advierte que con tan pocos episodios las diferencias de unos pocos puntos porcentuales son ruido estadístico. El checkpoint final (030000) marca 0.4263.

## Capacidades

- Control motor de manipulación: ejecuta la tarea de picking de una bola rayada dentro de un cuenco con bolas rojas y azules.
- Percepción visual multi-cámara: integra simultáneamente las vistas `top` y `wrist` a 640x480 y 30 fps.
- Predicción de chunks de acción: genera secuencias de 100 acciones por inferencia, lo que aporta suavidad y reduce el error acumulado.
- Aprendizaje por imitación supervisado: reproduce comportamientos demostrados en el dataset de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de imitación: cargar cualquiera de los 15 checkpoints y ejecutar `lerobot-rollout` con el mismo robot, nombres de cámara y resolución que en la grabación permite validar la política en el SO-101 real sin reentrenar.
- Base para fine-tuning en tareas de picking: al estar preentrenado sobre cuatro datasets de picking y afinado sobre uno concreto, sirve como punto de partida para nuevas tareas de agarre con objetos similares.
- Comparación de checkpoints y análisis de estabilidad: la tabla de pérdida de validación por checkpoint permite estudiar la variabilidad del entrenamiento ACT con datasets pequeños (80 episodios).
- Docencia e investigación en robótica de bajo coste: el SO-101 y LeRobot forman un stack accesible para laboratorios y cursos que quieran introducir políticas de imitación con hardware asequible.
- Benchmark interno de infraestructura: el run se etiqueta como `h100_30k`, lo que permite usar el repositorio como referencia de tiempos y coste de entrenamiento ACT en GPU H100.
- Prototipado de clasificación visual fina: la tarea de distinguir una bola rayada entre bolas rojas y azules es un caso de control guiado por visión útil para probar robustez del encoder ante cambios de color y textura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de control robótico. El único dato de rendimiento reportado es la pérdida de validación por checkpoint:

| Checkpoint | Pérdida de validación |
|---|---|
| 002000 | 0.4253 |
| 004000 | 0.4359 |
| 006000 | 0.4469 |
| 008000 | 0.4366 |
| 010000 | 0.4261 |
| 012000 | 0.4289 |
| 014000 | 0.4417 |
| 016000 | 0.4397 |
| 018000 | 0.4390 |
| 020000 | 0.4463 |
| 022000 | 0.4366 |
| 024000 | 0.4323 |
| 026000 | 0.4326 |
| 028000 | 0.4401 |
| 030000 | 0.4263 |

El autor advierte explícitamente que, con solo 12 episodios de validación, las diferencias de unos pocos puntos porcentuales son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; ACT es una política ligera (encoder visual + transformer de acciones) y el repositorio completo ocupa 3,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo, aunque no se especifica cifra exacta.
- GPU recomendadas: el entrenamiento se ejecutó en H100 (según el identificador del run); para inferencia se puede usar cualquier GPU con soporte CUDA, incluidas RTX 4090, RTX 3090 o RTX 4060 Ti.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del modelo y del repositorio, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), descarga selectiva de checkpoints con `hf download --include`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de imitación habituales en el ecosistema LeRobot (Diffusion Policy, VQ-BeT, TDMPC) comparten el mismo tipo de despliegue, pero no se dispone de cifras para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACT SO-101 pick_rb_mixed (este) | no disponible | no aplica | no disponible | Hugging Face (brouthen) |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible |
| VQ-BeT | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Dataset muy pequeño (80 episodios, 12 de validación): el propio autor señala que las diferencias de pérdida entre checkpoints son ruido y que la generalización es limitada.
- Especialización estrecha: la política está entrenada para una única tarea (recoger una bola rayada concreta en un cuenco con bolas rojas y azules) y un único robot (SO-101); no se espera transferencia a otras tareas u objetos.
- Dependencia de las condiciones de grabación: requiere el mismo robot, nombres de cámara y resolución (640x480, 30 fps) que en la grabación; cambios en iluminación, fondo o posición de cámara pueden degradar el rendimiento.
- Riesgo de sobreajuste y de fallos silenciosos: en imitación con pocos datos, la política puede ejecutar acciones incorrectas sin señal de error; conviene supervisión humana durante el despliegue.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de lo anterior; no aplican sesgos lingüísticos al no ser un modelo de lenguaje.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brouthen/act_so101_pick_rb_mixed_from_all_30k
- Dataset de entrenamiento: https://huggingface.co/datasets/molnrb/so101_pick_rb_mixed
- Checkpoint de preentrenamiento: https://huggingface.co/brouthen/act_so101_pick_striped_all_pretrain_50k
- Dataset de preentrenamiento: https://huggingface.co/brouthen/so101_pick_striped_all
