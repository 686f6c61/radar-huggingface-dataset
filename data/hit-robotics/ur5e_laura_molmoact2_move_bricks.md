# HIT-Robotics/ur5e_Laura_molmoact2_move_bricks

## Resumen

Este repositorio contiene una política de robótica entrenada mediante imitación sobre el modelo fundacional MolmoAct2, desarrollado originalmente por el Allen Institute for AI (Ai2). MolmoAct2 es un modelo abierto que transforma imágenes de cámara e instrucciones en lenguaje natural en secuencias de acciones para robots ("action chunks"). La implementación utilizada aquí es la de LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real.

El modelo ha sido ajustado por HIT-Robotics para una tarea concreta sobre un brazo robótico Universal Robots UR5e: retirar todos los ladrillos de un área de trabajo. Emplea dos cámaras (muñeca y cenital) a 480x640 y produce acciones de 7 dimensiones. El checkpoint contiene 5.591.928.368 parámetros (aproximadamente 5,6 mil millones) y ocupa 11,5 GB en el repositorio.

Es relevante como ejemplo práctico de cómo un modelo fundacional de robótica de gran tamaño puede especializarse con un conjunto de datos pequeño (36 episodios, 17.866 fotogramas a 30 FPS) para una tarea de manipulación específica, y desplegarse con la cadena de herramientas de LeRobot. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MolmoAct2 (modelo fundacional visión-lenguaje-acción; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 5.591.928.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

La política se basa en MolmoAct2, un modelo fundacional de robótica de Ai2 que mapea observaciones visuales e instrucciones de lenguaje a trozos de acción. La implementación concreta corresponde a LeRobot 0.6.1 y se ha entrenado con `policy.type=molmoact2`. El modelo consume un vector de estado de 7 dimensiones, dos imágenes RGB de 3x480x640 (cámara de muñeca y cámara cenital) y produce un vector de acción de 7 dimensiones.

El ajuste se realizó sobre el dataset `HIT-Robotics/ur5e_remove_bricks_20261201_141430`, con 36 episodios y 17.866 fotogramas a 30 FPS, para la tarea "Remove all bricks from the field". La configuración de entrenamiento fue: 2.234 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se especifican en la información disponible detalles sobre el corpus de preentrenamiento original de MolmoAct2, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Control robótico de manipulación: genera acciones de 7 grados de libertad para un UR5e a partir de observaciones visuales y estado del robot.
- Percepción visual multi-cámara: integra simultáneamente una vista de muñeca y una vista cenital para localizar objetos.
- Seguimiento de instrucciones en lenguaje natural: la tarea se especifica mediante un prompt de texto ("Remove all bricks from the field").
- Ejecución de políticas de imitación entrenadas con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se dispone de información sobre tool calling, razonamiento multi-paso, capacidades multilingües, modo de pensamiento, visión general o audio en la información proporcionada.

## Casos de uso

- Retirada de objetos de un área de trabajo: el modelo está entrenado específicamente para eliminar ladrillos de un campo delimitado; puede emplearse en líneas de clasificación o limpieza automatizada donde un UR5e deba despejar una zona.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar cómo modelos fundacionales de gran tamaño se adaptan con datasets pequeños (36 episodios) y cómo afecta el número de pasos y el learning rate al rendimiento.
- Prototipado rápido de políticas robóticas: con `lerobot-train` y `policy.type=molmoact2` se puede reentrenar para nuevas tareas de manipulación sobre el mismo robot y cámaras.
- Benchmarking de modelos fundacionales en robótica: permite comparar el comportamiento de MolmoAct2 frente a otras arquitecturas (ACT, Diffusion Policy, etc.) en una tarea de pick-and-place reproducible.
- Demostraciones educativas: útil para enseñar el flujo completo de LeRobot (grabación de datos, entrenamiento, rollout) en un caso real con UR5e.
- Automatización de tareas repetitivas de despeje: en entornos controlados con iluminación y posiciones similares a las del dataset, puede reducir la intervención humana en la retirada de piezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,6 mil millones de parámetros, en FP16 se requieren aproximadamente 11-12 GB solo para pesos, más memoria para activaciones y las dos imágenes de entrada.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16-24 GB (RTX 4090, A5000, L4) sería el mínimo razonable en FP16, y A100/H100 para entrenamiento o lotes mayores.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) en FP16 para inferencia; en cuantizaciones de 8 bits o 4 bits podría caber en GPUs de 12-16 GB, aunque no se documentan formatos de cuantización para este checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que es una política robótica, no un LLM de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MolmoAct2 UR5e) | 5,59 B | no disponible | Manipulación UR5e (retirar ladrillos) | apache-2.0 | Hugging Face |
| MolmoAct2 base (Ai2) | no disponible | no disponible | Modelo fundacional visión-lenguaje-acción | no disponible en la información | Blog de Ai2 |
| Otras políticas LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | Manipulación genérica | normalmente Apache/MIT | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente para la tarea "Remove all bricks from the field" con un UR5e y una configuración concreta de cámaras; no generalizará a otras tareas sin reentrenamiento.
- Dataset pequeño: solo 36 episodios y 17.866 fotogramas, lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posiciones u objetos.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real documentadas; el rendimiento real es desconocido.
- Dependencia de hardware específico: requiere un UR5e y cámaras con nombres e índices que coincidan con las claves de observación (`wrist_cam`, `top_cam`).
- Riesgo de alucinación/acciones erráticas: como política de imitación, puede generar trayectorias fuera de distribución ante escenas no vistas.
- Sesgos: no documentados; al entrenarse con un dataset limitado, heredará los sesgos de las demostraciones (posiciones, colores y disposición de los ladrillos).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base MolmoAct2 y de LeRobot.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIT-Robotics/ur5e_Laura_molmoact2_move_bricks
- Dataset de entrenamiento: https://huggingface.co/datasets/HIT-Robotics/ur5e_remove_bricks_20261201_141430
- Blog de MolmoAct2 (Ai2): https://allenai.org/blog/molmoact2
- Guía de LeRobot para molmoact2: https://huggingface.co/docs/lerobot/main/en/molmoact2
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=HIT-Robotics/ur5e_remove_bricks_20261201_141430
