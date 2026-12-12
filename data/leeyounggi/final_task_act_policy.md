# Leeyounggi/final_task_act_policy

## Resumen

`Leeyounggi/final_task_act_policy` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. El modelo ha sido entrenado y publicado con la librería LeRobot de Hugging Face, y está diseñado para controlar un robot bimanual de tipo `dual_so102_client` equipado con tres cámaras (superior y dos muñecas).

La política resuelve la tarea concreta "pick the glue and eraser": a partir de las observaciones (estado de 14 dimensiones y tres imágenes RGB de 480x640) predice directamente un vector de acción de 14 dimensiones. ACT aborda el problema de la imitación en robótica prediciendo fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad frente a métodos paso a paso.

El modelo es muy compacto (51.685.006 parámetros, repositorio de 0,2 GB) y está entrenado sobre un dataset propio de 30 episodios y 30.488 fotogramas a 30 FPS. Es relevante como ejemplo práctico de entrenamiento de políticas ACT con LeRobot para tareas de manipulación bimanual, aunque su alcance es limitado a la tarea y el robot específicos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; ventana de observación de imágenes y estado, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer para predecir secuencias cortas de acciones (chunks) a partir de observaciones multimodales. La política consume `observation.state` con forma `(14,)` y tres flujos visuales (`cam_top`, `cam_wrist_left`, `cam_wrist_right`) con forma `(3, 480, 640)` cada uno, y produce una acción de forma `(14,)`. El modelo se entrenó con datos de teleoperación del dataset `Leeyounggi/final_task` (30 episodios, 30.488 fotogramas, 30 FPS) para la tarea "pick the glue and eraser".

La configuración de entrenamiento reportada es: 20.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot versión 0.6.0. No se detalla en la información disponible la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el artículo.

## Capacidades

- Generación de acciones motoras de 14 dimensiones para un robot bimanual `dual_so102_client`.
- Percepción visual multimodal a partir de tres cámaras (superior y dos de muñeca) a resolución 480x640.
- Ejecución de la tarea específica de recogida de objetos ("pick the glue and eraser").
- Aprendizaje por imitación a partir de datos de teleoperación.
- Predicción de fragmentos de acción (action chunks) que mejoran la estabilidad frente a predicciones paso a paso.
- No dispone de tool calling, function calling, razonamiento multi-paso textual ni capacidades multilingües.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo controla un robot `dual_so102_client` para recoger objetos concretos, aprovechando las tres vistas de cámara para localizar el pegamento y la goma de borrar.
- Reproducción de tareas de pick-and-place: sirve como base para entrenar políticas similares en tareas de recogida de objetos pequeños con dos brazos.
- Investigación en aprendizaje por imitación: útil como referencia reproducible de un pipeline LeRobot completo (grabación de datos, entrenamiento y despliegue).
- Prototipado rápido de políticas robóticas: su tamaño reducido (51,7 M de parámetros, 0,2 GB) permite iterar y desplegar en hardware modesto.
- Docencia y demostraciones: ejemplo didáctico de ACT con teleoperación y tres cámaras para explicar action chunking en robótica.
- Base para fine-tuning: punto de partida para adaptar la política a nuevas tareas o posiciones de objetos con datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para procesar tres imágenes de 480x640; una RTX 3060 o superior es más que suficiente en la práctica.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros y el tamaño del repositorio (0,2 GB).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para `--policy.path=Leeyounggi/final_task_act_policy`; el entrenamiento se realiza con `lerobot-train`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leeyounggi/final_task_act_policy | 51.685.006 | no disponible | Pick glue and eraser (dual_so102_client) | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | no disponible | no disponible | Tareas diversas de manipulación | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no disponible | Manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada para una única tarea ("pick the glue and eraser") y un robot concreto (`dual_so102_client`); no generaliza a otras tareas sin reentrenamiento.
- Requiere que los nombres y la configuración de las cámaras coincidan exactamente con las claves de observación usadas en el entrenamiento (`cam_top`, `cam_wrist_left`, `cam_wrist_right`).
- Dataset de entrenamiento pequeño (30 episodios, 30.488 fotogramas), lo que puede limitar la robustez ante variaciones de iluminación, posiciones de objetos o distracciones.
- No se han publicado resultados de evaluación en robot real; el éxito de la política no está verificado en la model card.
- Riesgo de sobreajuste a las condiciones específicas de recogida de datos.
- Sin capacidades lingüísticas ni de razonamiento textual; no apta para tareas de NLP.
- Licencia apache-2.0 permite uso comercial, pero el rendimiento en producción no está validado.
- No se especifican sesgos conocidos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje, al tratarse de una política robótica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leeyounggi/final_task_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Leeyounggi/final_task
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/final_task
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
