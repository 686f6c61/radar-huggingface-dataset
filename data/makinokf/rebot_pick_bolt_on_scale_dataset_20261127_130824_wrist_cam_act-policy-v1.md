# MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824_wrist_cam_act-policy-v1

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo ha sido entrenado con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, y está especializado en una única tarea manipulativa: recoger un perno ("pick the bolt") con un robot de tipo rebot_b601_follower.

Con 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB, se trata de una política compacta orientada a control robótico de brazos manipuladores, no a generación de lenguaje. Consume observaciones compuestas por el estado del robot (vector de 7 dimensiones) y una imagen de una cámara (3×480×640) y produce un vector de acción de 7 dimensiones compatible con el robot objetivo.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para grabar datos de teleoperación, entrenar una política ACT y desplegarla en hardware real mediante el comando `lerobot-rollout`. Es un ejemplo reproducible de extremo a extremo para investigadores que quieran replicar el pipeline con su propio robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural de forma generativa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (estado propioceptivo e imágenes de cámaras) a trozos de acción (*action chunks*), es decir, secuencias de varias acciones futuras en una sola predicción. Esta formulación reduce el error de acumulación típico de las políticas que predicen un único paso y mejora la estabilidad del control. La política consume `observation.state` de forma `(7,)` y `observation.images.left` de forma `(3, 480, 640)`, y emite `action` de forma `(7,)`.

El entrenamiento se realizó sobre el dataset `MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824`, con 160 episodios, 44.599 fotogramas a 30 FPS y la tarea "pick the bolt". La configuración reportada es de 30.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 1e-05, semilla 1000 y LeRobot 0.6.0. No se documenta el uso de RLHF ni de DPO, algo esperable en una política de imitación supervisada.

## Capacidades

- Control robótico de un brazo manipulador de tipo rebot_b601_follower para la tarea de recoger un perno.
- Aprendizaje por imitación a partir de demostraciones de teleoperación.
- Predicción de trozos de acción (*action chunking*) para un control más estable que la predicción paso a paso.
- Fusión de entrada propioceptiva (estado de 7 dimensiones) con entrada visual (una cámara, 480×640).
- Ejecución en bucle mediante `lerobot-rollout` con duración configurable.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Recogida automatizada de piezas pequeñas en línea de montaje: la política ejecuta la tarea de coger un perno con el robot rebot_b601_follower, adecuada para operaciones repetitivas de pick-and-place.
- Banco de pruebas para replicar el pipeline de LeRobot: sirve como referencia completa (dataset, entrenamiento, rollout) para equipos que quieran entrenar su primera política ACT con su propio hardware.
- Base para *fine-tuning* en tareas similares: al estar entrenada con 160 episodios y 44.599 fotogramas, puede servir de inicialización para variantes de la misma tarea con distintos objetos o posiciones.
- Docencia e investigación en aprendizaje por imitación: ejemplo real de ACT con configuración de entrenamiento documentada, útil para comparar hiperparámetros y curvas de aprendizaje.
- Evaluación de robustez ante cambios de iluminación o posiciones: el modelo permite medir la degradación de una política ACT ante variaciones del entorno no vistas en entrenamiento.
- Integración en entornos de simulación o gemelos digitales: la política puede conectarse a un robot simulado compatible para validar el comportamiento antes de desplegar en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,67 M de parámetros; en precisión completa (fp32) ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; una RTX 3060 o superior resulta sobrada para inferencia.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050, RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. La frecuencia de control está condicionada por el bucle de inferencia y la captura de cámaras a 30 FPS del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACT, rebot_b601_follower) | 51,67 M | ACT / imitación | pick the bolt | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable | ACT / imitación | múltiples tareas | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | variable | difusión / imitación | manipulación | variable | Hugging Face / LeRobot |
| Políticas VLA (p. ej. RT-2, OpenVLA) | miles de millones | VLA | manipulación generalista | variable | Hugging Face / repositorios |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "pick the bolt" con un robot concreto y una cámara concreta; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia del hardware: requiere el robot rebot_b601_follower y cámaras con los mismos nombres y resolución que en entrenamiento (`left`, 480×640); un cambio de cámara o de calibración puede degradar el rendimiento.
- Sensibilidad al entorno: variaciones de iluminación, posición de objetos o fondo no vistas en los 160 episodios pueden provocar fallos.
- Idiomas: no aplica, pero conviene señalar que no procesa lenguaje natural; la tarea se especifica como cadena fija ("pick the bolt.").
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste: con 160 episodios y 30.000 pasos de entrenamiento, la política puede memorizar posiciones del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_bolt_on_scale_dataset_20261127_130824
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
