# ethanCSL/openarm_pringles_lerobot_real_smolvla_10_v01

## Resumen

El modelo `ethanCSL/openarm_pringles_lerobot_real_smolvla_10_v01` es una política de visión-lenguaje-acción (VLA) compacta obtenida por ajuste fino supervisado de `lerobot/smolvla_base`, el modelo base de SmolVLA publicado por Hugging Face. Está entrenada específicamente para una tarea de manipulación bimanual con un robot OpenArm: coger un bote de Pringles con el brazo derecho y pasarlo al brazo izquierdo. Con 450 millones de parámetros, se enmarca en la familia de políticas ligeras que pueden ejecutarse en hardware de consumo, en línea con el objetivo de SmolVLA de reducir el coste computacional frente a los VLA de gran escala.

La política consume el estado articular de 6 dimensiones y tres cámaras RGB de 256×256 píxeles, y emite un vector de acción de 16 dimensiones. El ajuste fino se realizó sobre un conjunto de solo 10 episodios (2491 fotogramas a 30 FPS) grabados en un robot real, lo que la convierte en una demostración de aprendizaje por imitación de bajo coste más que en un modelo de propósito general. Se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y se integra en el ecosistema LeRobot.

Su relevancia es doble: por un lado, ilustra el flujo completo de LeRobot para grabar datos, entrenar y desplegar políticas robóticas; por otro, sirve como referencia práctica de cuánto rendimiento puede extraerse de un dataset mínimo cuando se parte de un modelo base preentrenado. No es un modelo de lenguaje ni un asistente conversacional: es un controlador de robot especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, base SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de texto) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | openarm_umeow |
| Entradas | observation.state (6,), 3 cámaras RGB (3, 256, 256) |
| Salidas | action (16,) |
| Tamaño del repositorio | 0.9 GB |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones, diseñada para lograr rendimiento competitivo con un coste computacional reducido y despliegue en hardware de consumo, según el paper arXiv:2506.01844. En esta variante concreta, el modelo parte de `lerobot/smolvla_base` y se ajusta de forma supervisada (aprendizaje por imitación) sobre las observaciones y acciones del dataset `ethanCSL/openarm_pringles_lerobot_real_10_v01`.

El entrenamiento se realizó con LeRobot 0.6.2 durante 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset consta de 10 episodios y 2491 fotogramas a 30 FPS de una única tarea ("Pick up the Pringles can with the right arm, hand it to the left arm") grabada en un robot real OpenArm con tres cámaras (`body_cam`, `wrist_cam`, `right_wrist_cam`). No se documentan fases de RLHF, DPO ni aumentos de datos adicionales; es un ajuste fino puramente imitativo sobre un dataset muy reducido.

## Capacidades

- Control robótico de manipulación bimanual: genera secuencias de acciones de 16 dimensiones para ejecutar la tarea de coger y transferir un bote de Pringles entre brazos.
- Percepción visual multi-cámara: integra tres vistas RGB de 256×256 (cuerpo, muñeca y muñeca derecha) como entrada.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante el prompt de texto `--task=...` en el momento del despliegue.
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Despliegue en hardware de consumo: por tamaño (450 M parámetros) y diseño del modelo base, orientado a ejecución local.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, código ni visión de propósito general.

## Casos de uso

- Transferencia bimanual de objetos en laboratorio: la política ejecuta la tarea exacta de coger un bote con el brazo derecho y entregarlo al izquierdo, útil como banco de pruebas de coordinación entre brazos en robots OpenArm.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de LeRobot (grabación, entrenamiento, rollout) con un dataset mínimo de 10 episodios.
- Base para ajuste fino posterior: al derivar de `lerobot/smolvla_base` y estar bajo Apache 2.0, puede reentrenarse con nuevos datasets para tareas relacionadas de manipulación.
- Docencia y formación en robótica: ejemplo completo y reproducible de entrenamiento VLA de bajo coste para cursos de aprendizaje por imitación.
- Evaluación de hardware OpenArm: permite comprobar la calibración de cámaras y articulaciones en una tarea conocida antes de abordar tareas más complejas.
- Prototipado rápido de políticas de pick-and-place: punto de partida para experimentar con variaciones de objetos o posiciones antes de escalar el dataset.
- Benchmark interno de latencia y throughput: al ser un modelo pequeño, sirve para medir el rendimiento del stack de inferencia LeRobot en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política; la tabla de evaluación aparece vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M parámetros en safetensors (0.9 GB de repositorio), la inferencia en FP16 requiere en torno a 1 GB de VRAM para los pesos, más el coste de las tres cámaras de 256×256 y del codificador visual, no cuantificado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, aunque no se confirma.
- GPU de consumo: el modelo base SmolVLA se describe como desplegable en hardware de consumo, por lo que es plausible en RTX 3060/4060 o superiores; no confirmado para esta política concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con el robot `openarm_umeow` y cámaras OpenCV a 30 FPS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (smolvla fine-tuned) | 450 M | 3 cámaras 256×256 + estado (6,) | Tarea única de manipulación bimanual | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | VLA generalista base | Base preentrenada para ajuste fino | Apache 2.0 (según base) | Hugging Face |
| Políticas LeRobot tipo ACT / Diffusion Policy | no disponible | Estado + cámaras | Manipulación por imitación | según repo | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido: solo 10 episodios y 2491 fotogramas, lo que limita la generalización y aumenta el riesgo de sobreajuste a posiciones, iluminación y objetos concretos.
- Tarea única: la política está entrenada exclusivamente para "coger el bote de Pringles con el brazo derecho y pasarlo al brazo izquierdo"; no se espera que funcione en otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas de robustez, por lo que su fiabilidad en producción es desconocida.
- Dependencia de hardware específico: requiere el robot `openarm_umeow` y tres cámaras con nombres e índices concretos; cualquier cambio de configuración invalida el despliegue.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede generar trayectorias erráticas fuera de la distribución de entrenamiento.
- Sin capacidades lingüísticas ni de razonamiento general: no debe usarse como modelo de lenguaje, asistente ni sistema de tool calling.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base y del paper asociado.
- Idiomas y sesgos: no aplica en el sentido habitual, pero el comportamiento puede verse afectado por sesgos visuales del dataset (colores, texturas, posiciones del bote).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_pringles_lerobot_real_smolvla_10_v01
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_pringles_lerobot_real_10_v01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_pringles_lerobot_real_10_v01
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
