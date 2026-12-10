# leeswallow/act_grasp_slot2

## Resumen

`act_grasp_slot2` es una política de imitación entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot de Hugging Face. La desarrolla el usuario leeswallow en el contexto del proyecto "gongubot" (공구봇), un robot móvil manipulador equipado con un brazo OMX, y está especializada en una única tarea: agarrar la herramienta depositada en la ranura número 2 de un organizador. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un checkpoint de control robótico que mapea observaciones visuales y de estado a secuencias de acciones motoras.

El modelo resuelve el problema clásico de manipulación de precisión en robótica móvil: convertir una observación multimodal en una trayectoria de agarre fiable. Con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en el propio robot o en un nodo ROS cercano. La política se entrenó durante 80.000 pasos con fragmentos de 30 acciones y 15 pasos de acción ejecutados por chunk, sobre los episodios 0 a 75 del dataset `local/gongubot_grasp_ros`.

Su relevancia es acotada pero ilustrativa: muestra el flujo completo de entrenamiento y despliegue de políticas ACT con LeRobot en un caso real de manipulación, y sirve como referencia para quien quiera replicar el pipeline con el código disponible en el repositorio del autor. No hay pipeline declarado, ni licencia, ni idiomas, ni datos de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot |
| Parametros totales | 51.596.934 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación definida por la configuración de entrenamiento, no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice chunks de acciones futuras en lugar de una única acción por paso, lo que reduce el error de acumulación y suaviza el control. El modelo consume observaciones (típicamente imágenes de cámara y estado de las articulaciones) y emite secuencias de comandos motores. En este checkpoint concreto, el entrenamiento se realizó durante 80.000 pasos con un chunk de 30 acciones y `n_action_steps` de 15, es decir, se predicen 30 acciones y se ejecutan las 15 primeras antes de volver a inferir.

El dataset de entrenamiento es `local/gongubot_grasp_ros`, limitado a los episodios 0 a 75, y la tarea está restringida a la ranura 2. La model card indica que la política aprendió únicamente el movimiento de agarre; las fases de aproximación a la ranura, elevación y entrega se resuelven mediante rutas de coordenadas programadas, no por la política. No se documenta composición del dataset, número de tokens, ni uso de RLHF o DPO (no aplica en este dominio). El código de integración está en el repositorio `JunYeoby/gongubot_mobile_robot`, en el script `mobile_robot_arm/scripts/il_policy_node.py`.

## Capacidades

- Control de manipulación robótica: genera trayectorias de agarre para la ranura 2 del organizador de herramientas.
- Predicción por chunks: emite 30 acciones por inferencia y ejecuta 15, lo que aporta suavidad y robustez frente a ruido.
- Entrada multimodal: consume observaciones visuales y de estado del robot según la configuración de LeRobot (detalles exactos no disponibles).
- Integración con ROS: pensada para ejecutarse como nodo de política dentro del stack del robot móvil gongubot.
- Especialización de tarea única: no generaliza a otras ranuras ni a otros objetos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de modelo de control.

## Casos de uso

- Agarre automatizado en línea de montaje: la política se invoca cuando el robot móvil se posiciona frente a la ranura 2 y debe tomar la herramienta; su entrenamiento específico maximiza la fiabilidad en esa maniobra concreta.
- Demostración de pipeline LeRobot de extremo a extremo: sirve como ejemplo reproducible de entrenamiento ACT, exportación a safetensors y despliegue en un nodo ROS para equipos que adoptan LeRobot.
- Base para fine-tuning en tareas de picking: al ser un checkpoint compacto de 51,6 M de parámetros, se puede reentrenar con nuevos episodios para otras ranuras u objetos con coste computacional bajo.
- Investigación en imitación con chunks de acción: permite estudiar el efecto de `chunk_size=30` y `n_action_steps=15` en la estabilidad del agarre en un robot móvil real.
- Pruebas de integración hardware-software: útil para validar la comunicación entre el nodo de política y el controlador del brazo OMX antes de escalar a políticas más complejas.
- Prototipado educativo: un caso accesible para cursos de robótica que quieran mostrar el ciclo completo datos-entrenamiento-despliegue con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,6 M de parámetros en fp32 ocupa aproximadamente 0,2 GB de pesos, y en fp16 alrededor de 0,1 GB, más el coste de las imágenes de entrada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una Jetson Orin pueden ejecutar la política en tiempo real.
- Cabe en GPU consumer: sí, holgadamente, e incluso en dispositivos embebidos con aceleración.
- Opciones de despliegue: LeRobot con PyTorch, exportación a ONNX o TensorRT para latencia mínima, e integración como nodo ROS mediante el script del repositorio del autor. No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_grasp_slot2 | 51,6 M | no disponible | Agarre ranura 2 (gongubot) | no disponible | Hugging Face |
| ACT original (Zhao et al.) | ~80 M (configuración de referencia) | no aplica | Imitación bimanual ALOHA | Código abierto (repositorio original) | GitHub |
| Políticas Diffusion Policy | variable, decenas de M | no aplica | Imitación robótica general | MIT (repo original) | GitHub |
| Otros checkpoints LeRobot ACT | variable | no disponible | Tareas diversas | según autor | Hugging Face |

La comparación es orientativa: no hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Especialización extrema: solo funciona para la ranura 2 y para el montaje hardware concreto del gongubot; no generaliza a otras posiciones, objetos ni robots.
- Dependencia de rutas programadas: la política cubre solo el agarre; la aproximación, elevación y entrega son código de coordenadas, por lo que cambios en el entorno pueden romper el sistema completo.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Sin benchmarks ni métricas de éxito publicadas: no hay evidencia cuantitativa de tasa de agarre ni de robustez ante variaciones de iluminación o posicionamiento.
- Riesgo de sobreajuste al dataset: con solo los episodios 0 a 75, la diversidad de demostraciones es limitada y puede degradarse ante condiciones no vistas.
- Documentación mínima: la model card está en coreano, no declara pipeline, idiomas ni cuantizaciones, lo que dificulta la reproducibilidad.
- Sin garantías de seguridad: como política de control físico, requiere validación en entorno controlado antes de operar cerca de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeswallow/act_grasp_slot2
- Repositorio del proyecto: https://github.com/JunYeoby/gongubot_mobile_robot
- Script de integración: `mobile_robot_arm/scripts/il_policy_node.py` dentro del repositorio anterior
