# learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-50k

## Resumen

gr00t-n1.7-posco-r2s-v6-mp-round-joint27-50k es un fine-tuning de política robótica de una sola tarea publicado por el usuario learner1119 en Hugging Face. Se construye sobre GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional de visión-lenguaje-acción (VLA) de NVIDIA, y está especializado en una maniobra concreta: colocar con el brazo y la mano izquierdos el saggar redondo (una bandeja circular de la siderúrgica POSCO) sobre la bandeja izquierda. El repositorio contiene únicamente pesos en formato safetensors (12,6 GB) y no incluye pipeline, licencia ni idiomas declarados en los metadatos.

El interés técnico del checkpoint reside en su metodología de entrenamiento: los datos no son demostraciones humanas directas, sino episodios generados mediante planificación de movimiento (motion planning) en un modelo MuJoCo de real2sim (v6), construido a partir de los mismos layouts y estados iniciales reales. Cada mano se planifica con su propio brazo, y se reservan diez layouts reales por tarea como conjunto de validación. El resultado es una política de imitación con horizonte de acción de 30 pasos y espacio de acciones de 27 articulaciones.

La relevancia es acotada pero clara para quien trabaje en manipulación bimanual industrial: el checkpoint documenta una receta reproducible de real2sim con MuJoCo, congelación del VLM y entrenamiento de la cabeza de acción, entrenada durante 50.000 pasos en una NVIDIA B200. No es un modelo de propósito general ni un modelo de lenguaje: es un artefacto de investigación de robótica, y así debe tratarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo VLA de NVIDIA con VLM congelado y cabeza de acción; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 3B (según el nombre del modelo base, nvidia/GR00T-N1.7-3B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos articulares absolutos |
| Horizonte de acción | 30 pasos |
| Cámaras de entrada | cabeza + muñeca del brazo activo (render MuJoCo) |
| Tamaño del repositorio | 12,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7, un modelo fundacional de visión-lenguaje-acción que combina un backbone VLM con una cabeza generadora de acciones. En este fine-tuning el VLM se mantiene congelado y solo se entrena la parte de acción, con un learning rate de 1e-4, batch de 32 y semilla 42. La configuración de entrenamiento se documenta en `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` que se copia al directorio `meta/` del dataset. El entrenamiento se ejecutó durante 50.000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos.

Los datos de entrenamiento son episodios de planificación de movimiento en MuJoCo (MP_MuJoCo v6), generados sobre el modelo real2sim derivado de los layouts reales (`posco_square_round_tray_mp_real2sim_mujoco_v6`). Los layouts v6 se describen en `layout_real_v6.json` (sha256 961b7a1b...), con las bandejas y el saggar recogido expresados en el marco del brazo. Cada mano se planifica con su propio brazo, y se usan los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`). Se reservan diez layouts reales por tarea como conjunto de validación, lo que permite medir la transferencia sim-a-real sin contaminación de datos.

## Capacidades

- Control robótico de una sola tarea: colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Predicción de objetivos articulares absolutos en un espacio de 27 articulaciones (7 del brazo + 20 de la mano).
- Planificación de acciones con horizonte de 30 pasos por inferencia.
- Percepción visual a partir de dos cámaras: cabeza y muñeca del brazo activo (renders MuJoCo).
- Ejecución de políticas entrenadas en real2sim sobre layouts reales de POSCO.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo de acción, no un modelo conversacional.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Validación de recetas real2sim en manipulación industrial: el checkpoint sirve como referencia para comprobar si la planificación de movimiento en MuJoCo v6 transfiere a layouts reales, comparando los diez layouts reservados por tarea.
- Investigación en políticas de una sola tarea: permite reproducir el pipeline completo (configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, `modality.json`, semilla 42) y aislar el efecto del congelado del VLM frente al fine-tuning completo.
- Manipulación bimanual asimétrica: al planificar cada mano con su propio brazo y entrenar sobre 27 articulaciones, es útil para estudiar coordinación brazo-mano en tareas de pick-and-place con objetos circulares.
- Benchmark de control con horizonte de acción: el horizonte de 30 pasos permite medir la degradación de la política al aumentar la longitud de ejecución en bucle abierto frente a replanificación frecuente.
- Estudio de variabilidad de layouts: los layouts v6 con sha256 documentado permiten auditar la reproducibilidad de los experimentos y comparar entre versiones del modelo real2sim.
- Punto de partida para fine-tuning en tareas adyacentes: al ser un checkpoint intermedio de 50.000 pasos con guardados cada 10.000, se puede reanudar el entrenamiento o adaptarlo a otras bandejas y objetos del mismo entorno POSCO.
- Docencia y divulgación en robótica: ejemplo concreto de cómo se documenta un experimento de políticas VLA con datos sintéticos y validación en layouts reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones numéricas con otras políticas; solo describe la configuración de entrenamiento y la procedencia de los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3B parámetros en precisión de 16 bits se sitúa en torno a 6-8 GB para los pesos, más el coste de las entradas visuales y del estado, aunque esta cifra es una estimación y no un dato publicado.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles en la información proporcionada; por tamaño, cabría esperar viabilidad en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: no disponibles; el repositorio solo contiene safetensors y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a políticas VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-round-joint27-50k | 3B (base) | no disponible | Colocación de saggar redondo (una tarea) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo VLA fundacional multi-tarea | no disponible en la información proporcionada | Hugging Face (modelo base citado) |
| Otras políticas específicas de POSCO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras maniobras, objetos ni brazos distintos del izquierdo en la configuración descrita.
- Entrenado sobre datos sintéticos de MuJoCo: el gap real2sim es el principal riesgo; la validación en diez layouts reales por tarea es necesaria antes de cualquier uso físico.
- Sesgos conocidos: no documentados; al derivar de layouts y estados iniciales concretos de POSCO, puede sobreajustarse a esas geometrías y condiciones de iluminación del render.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de acciones inválidas o inseguras fuera de la distribución de entrenamiento.
- Licencia no declarada: impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas y contexto: no aplica ni se documenta; no es un modelo de lenguaje.
- Repositorio sin pipeline, sin descargas y sin likes: indica un artefacto de investigación reciente (creado y actualizado el 12 de diciembre de 2026) sin validación comunitaria.
- Dependencia del entorno: requiere el modelo real2sim v6, los layouts con sha256 961b7a1b... y el `modality.json` para reproducir el comportamiento esperado.
- Sin métricas publicadas: no hay evidencia numérica de tasa de éxito que respalde su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-50k
- Modelo base citado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Resultado de búsqueda web sin relación con el modelo (Wikipedia): https://www.wikipedia.org/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada.
