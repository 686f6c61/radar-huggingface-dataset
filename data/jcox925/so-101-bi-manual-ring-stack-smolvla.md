# Jcox925/SO-101-Bi-Manual-Ring-Stack-SmolVLA

## Resumen

SO-101-Bi-Manual-Ring-Stack-SmolVLA es una política de visión-lenguaje-acción (VLA) compacta obtenida por ajuste fino del modelo base `lerobot/smolvla_base`, publicada por el usuario Jcox925. Está entrenada para una tarea robótica concreta de manipulación bimanual: apilar anillos de colores (azul, naranja y verde) con un robot de tipo `bi_so_follower` equipado con tres cámaras (muñeca izquierda, cenital y muñeca derecha). El modelo consume el estado articular de 6 dimensiones y tres imágenes RGB de 256x256, y produce un vector de acción de 12 dimensiones.

El modelo se apoya en SmolVLA, una arquitectura VLA compacta presentada en el artículo arXiv 2506.01844, diseñada para alcanzar rendimiento competitivo en control robótico con un coste computacional reducido y despliegue viable en hardware de consumo. Con 450.046.176 parámetros (aproximadamente 450 millones), se sitúa muy por debajo de los VLA de gran escala habituales, lo que facilita su ejecución en estaciones de trabajo con GPU convencionales.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general, sino de un checkpoint de imitación entrenado sobre un dataset pequeño y específico (60 episodios, 33.926 fotogramas a 30 FPS). Su interés reside en servir como ejemplo reproducible del flujo de trabajo de LeRobot para ajustar SmolVLA a una tarea bimanual concreta, y como base para experimentos de aprendizaje por imitación en robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), ajustada con LeRobot 0.7.1 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | bi_so_follower (bimanual) |
| Camaras | left_wrist, overhead, right_wrist |
| Entrada de estado | observation.state, forma (6,) |
| Entrada visual | 3 imagenes de (3, 256, 256) |
| Salida de accion | action, forma (12,) |
| Dataset de entrenamiento | Jcox925/Task3_Group1 (60 episodios, 33.926 fotogramas, 30 FPS) |
| Tareas | "Stack the blue ring.", "Stack the orange ring.", "Stack the green ring." |
| Pasos de entrenamiento | 30.000 |
| Batch size | 64 |
| Optimizador | AdamW |
| Learning rate | 0.0001 |
| Semilla | 1000 |
| Tamano del repo | 7,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un componente de lenguaje y un cabezal de predicción de acciones, siguiendo el paradigma VLA descrito en el artículo arXiv 2506.01844. La model card no detalla la composición interna exacta (número de capas, dimensión oculta, mecanismo de atención ni estrategia de fusión multimodal), por lo que esos datos deben consultarse en el paper original. El modelo está pensado para ser compacto y desplegable en hardware de consumo, en contraste con VLA de miles de millones de parámetros.

El ajuste fino se realizó con LeRobot 0.7.1 sobre el dataset `Jcox925/Task3_Group1`, compuesto por 60 episodios y 33.926 fotogramas grabados a 30 FPS, con tres instrucciones de tarea en inglés correspondientes a apilar anillos de distinto color. El entrenamiento empleó 30.000 pasos, batch size 64, optimizador AdamW y learning rate 1e-4 con semilla 1000. Se trata de aprendizaje por imitación supervisado sobre demostraciones, no de un pipeline con RLHF o DPO. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición lingüística del dataset más allá de las tres instrucciones citadas.

## Capacidades

- Control robótico bimanual: genera acciones de 12 dimensiones para un robot `bi_so_follower` a partir de estado articular e imágenes.
- Percepción visual multi-cámara: procesa tres vistas simultáneas (muñeca izquierda, cenital y muñeca derecha) a resolución 256x256.
- Condicionamiento por instrucción en lenguaje natural: acepta tareas como "Stack the blue ring.", "Stack the orange ring." o "Stack the green ring.".
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones humanas.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` del ecosistema de Hugging Face.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto libre, matemáticas, audio ni modo thinking; el modelo está especializado en acción motora.

## Casos de uso

- Apilado de anillos en laboratorio docente: el modelo sirve como referencia reproducible para prácticas de aprendizaje por imitación con robots bimanuales de bajo coste, usando el dataset y la configuración publicados.
- Investigación en VLA compactos: permite comparar el rendimiento de SmolVLA ajustado frente a políticas más grandes en una tarea acotada y medible, con un coste de cómputo bajo.
- Prototipado de pipelines LeRobot: útil para validar el flujo completo de grabación, entrenamiento y despliegue (`lerobot-train` y `lerobot-rollout`) antes de escalar a tareas más complejas.
- Manipulación bimanual con múltiples cámaras: el modelo demuestra cómo fusionar tres vistas y estado de 6 dimensiones para coordinar dos brazos en una tarea de precisión.
- Base para ajuste fino en tareas similares: al derivar de `lerobot/smolvla_base` con licencia Apache 2.0, puede reentrenarse con nuevos datasets de apilado u otras tareas de ensamblaje.
- Evaluación de robustez visual: al depender de tres cámaras fijas, permite estudiar cómo afectan cambios de iluminación, posición de objetos o distracciones al éxito de la política (aunque no se han publicado resultados de evaluación).
- Demostraciones educativas de robótica con hardware de consumo: su tamaño de 450 millones de parámetros facilita ejecutarlo en GPU convencionales para sesiones de clase o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros, en precisión completa (fp32) el peso ronda 1,8 GB y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste de los tres codificadores visuales y del componente de lenguaje. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cualquier GPU con al menos 8 GB de VRAM debería poder alojar el modelo en precisión reducida; GPU de datacenter como A100 o H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no encajan con un modelo de acción robótica.
- Latencia y throughput: no disponibles. Dependen del robot, de la frecuencia de captura (30 FPS en el dataset) y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101-Bi-Manual-Ring-Stack-SmolVLA | 450 M | no disponible | Apilado bimanual de anillos | Apache 2.0 | Hugging Face (Jcox925) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base para ajuste fino | no disponible en la informacion | Hugging Face (lerobot) |
| Otros VLA de gran escala (p. ej. familias tipo OpenVLA o RT-2) | no disponible en la informacion | no disponible | Control robótico general | no disponible en la informacion | no disponible en la informacion |

La comparación cuantitativa con alternativas no es posible con los datos proporcionados: no hay benchmarks publicados de esta política ni cifras de rendimiento del modelo base en la información disponible. La única comparación fiable es estructural: este checkpoint es un ajuste fino específico de `lerobot/smolvla_base` sobre un dataset propio, por lo que hereda su arquitectura y su licencia Apache 2.0.

## Limitaciones y advertencias

- Especialización extrema: solo está entrenado para tres instrucciones de apilado de anillos; no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 60 episodios y 33.926 fotogramas son una base reducida, lo que aumenta el riesgo de sobreajuste y de baja robustez ante variaciones de posición, iluminación o distractores.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de hardware concreto: requiere un robot `bi_so_follower` y tres cámaras con los nombres `left_wrist`, `overhead` y `right_wrist`; cambios en la configuración pueden invalidar la política.
- Sin capacidades de lenguaje general: no debe usarse para generación de texto, razonamiento, código ni diálogo; los idiomas soportados no están disponibles porque el modelo no está orientado a texto libre.
- Sesgos: no documentados. Al derivar de un dataset propio y limitado, puede heredar sesgos de las demostraciones (posiciones, colores y condiciones concretas).
- Riesgo de alucinación motora: como toda política de imitación, puede ejecutar acciones plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene verificar las licencias del modelo base y del dataset asociado antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jcox925/SO-101-Bi-Manual-Ring-Stack-SmolVLA
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Jcox925/Task3_Group1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Jcox925/Task3_Group1
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
