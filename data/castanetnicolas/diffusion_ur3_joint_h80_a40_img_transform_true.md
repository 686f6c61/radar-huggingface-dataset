# castanetnicolas/diffusion_ur3_joint_H80_A40_IMG_TRANSFORM_TRUE

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con Diffusion Policy y publicada mediante LeRobot, la librería de aprendizaje por imitación de Hugging Face. No es un modelo de lenguaje: es un modelo de robótica que, a partir del estado articular de un robot UR3 y de dos cámaras (frontal y de muñeca), genera trayectorias de acción de 7 dimensiones. El autor es el usuario de Hugging Face castanetnicolas y el modelo se distribuye con licencia Apache 2.0.

La política sigue el enfoque de Diffusion Policy (Chi et al., 2023), que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, muestrea una secuencia de acciones suave y multimodal, lo que resulta especialmente útil en tareas de manipulación con contacto rico. El modelo tiene 89.274.311 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en el rango de políticas de imitación ligeras que pueden ejecutarse en tiempo real en hardware de sobremesa.

La relevancia de esta ficha es acotada: se trata de un experimento de entrenamiento (la tarea se llama literalmente "test") sobre un dataset propio de 100 episodios y 47.701 fotogramas a 30 FPS, sin resultados de evaluación publicados. Es útil como referencia de formato, configuración de entrenamiento y flujo de trabajo con LeRobot, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) sobre LeRobot |
| Parametros totales | 89.274.311 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy, es decir, un modelo de difusión condicionado por observaciones (estado articular de 7 dimensiones y dos imágenes RGB de 3x240x320) que genera secuencias de acciones de 7 dimensiones. El repositorio no detalla la red troncal visual ni el número de pasos de difusión, pero la implementación estándar de LeRobot combina un encoder visual con un decoder de difusión condicional. El modelo consume `observation.state` (7,), `observation.images.front` (3, 240, 320) y `observation.images.wrist` (3, 240, 320), y produce `action` (7,).

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset castanetnicolas/ur3_50_test_0_joint: 100 episodios, 47.701 fotogramas a 30 FPS, tarea "test". La configuración reportada es de 200.000 pasos, batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta el número de tokens ni composición de datos adicional, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). No se describen innovaciones técnicas adicionales más allá del propio esquema de difusión.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un robot UR3 a partir de estado articular e imágenes.
- Control visuomotor con dos cámaras (frontal y de muñeca), lo que permite condicionar la acción a la escena y a la vista cercana del efector.
- Manipulación con contacto rico: el esquema de difusión produce trayectorias suaves y multimodales, adecuadas para tareas que requieren precisión.
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento explícito (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de la tarea "test" en un UR3 real: ejecutar la política con `lerobot-rollout` para validar que el robot reproduce el comportamiento demostrado en el dataset, usando las cámaras frontal y de muñeca con los mismos nombres de observación.
- Base para experimentos de imitación en laboratorio: servir como punto de partida para comparar Diffusion Policy frente a otras políticas (ACT, VQ-BeT) sobre el mismo dataset de 100 episodios.
- Prototipado de manipulación con contacto: aprovechar la naturaleza generativa de la difusión para tareas que requieren trayectorias suaves, como inserción de piezas o manipulación de objetos deformables, siempre que se reentrene con datos propios.
- Docencia y formación en robótica de imitación: usar el repositorio como ejemplo completo de flujo LeRobot (grabación de datos, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`).
- Referencia de configuración de entrenamiento: tomar los hiperparámetros (200.000 pasos, batch 64, Adam, lr 1e-4, semilla 1000) como línea base para nuevos entrenamientos con `--policy.type=diffusion`.
- Integración en pipelines de evaluación de hardware: desplegar la política en un UR3 con cámaras OpenCV a 30 FPS para medir latencia y estabilidad del bucle de control antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 89,3 M de parámetros y pesos en safetensors (repo de 0,4 GB), la huella en memoria es moderada y cabe holgadamente en GPUs de consumo actuales, aunque no se especifica el pico exacto.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o superior es suficiente para inferencia en tiempo real, pero el autor no documenta requisitos.
- Cabe en GPU de consumo: previsiblemente sí (el tamaño del repo es de 0,4 GB), si bien no se confirma oficialmente.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para reentrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput estimados: no disponible; el bucle de control opera a 30 FPS según el dataset, pero no se reportan medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_joint_H80_A40_IMG_TRANSFORM_TRUE (este) | 89,3 M | no aplica | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| Diffusion Policy (Chi et al., 2023) | no disponible | no aplica | resultados en paper original | no disponible | paper/repos |
| Otras politicas LeRobot (ACT, VQ-BeT) | no disponible | no aplica | no disponible | Apache 2.0 (LeRobot) | Hugging Face / GitHub |

No se dispone de datos comparativos cuantitativos en la información proporcionada; la comparación se limita a categoría (políticas de imitación para robótica) y licencia.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasas de éxito ni validación en robot real, por lo que no se puede afirmar que la política funcione fuera del dataset de entrenamiento.
- Dataset reducido y de prueba: 100 episodios y una única tarea llamada "test"; la generalización a nuevas posiciones, iluminación, objetos o robots del mismo tipo no está demostrada.
- Dependencia de la configuración de cámaras: los nombres y la resolución de las cámaras (`front`, `wrist`, 240x320) deben coincidir con los del entrenamiento; cualquier cambio invalida la política.
- Sin capacidades de lenguaje ni razonamiento: no es un modelo conversacional ni un agente; no admite tool calling ni instrucciones en lenguaje natural más allá de la etiqueta de tarea.
- Riesgo de sobreajuste al entorno de grabación: al ser aprendizaje por imitación con pocos episodios, es probable que la política falle ante distribuciones fuera de la demostrada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el usuario.
- Idiomas: no aplica; no procesa texto.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la vigencia y el estado del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_IMG_TRANSFORM_TRUE
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
