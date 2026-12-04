# DRT506/act_randomised

## Resumen

DRT506/act_randomised es una política de imitación (imitation learning) para control robótico basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es una política visomotora entrenada para una tarea concreta de manipulación sobre un robot SO-101 (so101_follower), que predice fragmentos cortos de acciones (action chunks) a partir de observaciones visuales y de estado proprioceptivo. El modelo lo publica el usuario DRT506 en el Hub de Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face.

El problema que resuelve es la manipulación robótica de precisión a partir de demostraciones teleoperadas: dado el estado de las articulaciones (vector de 6 dimensiones) y dos cámaras (frontal y de muñeca, 3x480x640), genera un vector de acción de 6 dimensiones. La tarea concreta es "Pick up the red cube and place it in the green box" (coger el cubo rojo y dejarlo en la caja verde). Con 51,7 millones de parámetros y un repositorio de 0,4 GB, es un modelo compacto que puede ejecutarse en tiempo real a 30 FPS en hardware de consumo.

Su relevancia es acotada pero clara: ejemplifica el flujo completo de LeRobot para entrenar y desplegar políticas ACT sobre robots de bajo coste (SO-101), con licencia Apache 2.0 y pesos en safetensors. No obstante, es una política específica de una tarea y un robot, sin resultados de evaluación publicados ni capacidades generales fuera de su dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de observaciones definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un backbone visual (procesa las dos cámaras de 3x480x640) con un transformer que fusiona la observación visual y el estado de las articulaciones (6 dimensiones) para producir un chunk de acciones de 6 dimensiones. El paper original de ACT introduce técnicas como el ensamblado temporal (temporal ensembling) para suavizar la predicción entre chunks consecutivos.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset DRT506/dataset_ep200: 200 episodios, 92.015 frames a 30 FPS, una única tarea ("Pick up the red cube and place it in the green box"). La configuración fue de 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales fuera del dataset citado. El nombre del repositorio ("randomised") sugiere variaciones en las condiciones de recogida de datos, pero la model card no lo confirma explícitamente.

## Capacidades

- Control visomotor para manipulación robótica: genera acciones de 6 grados de libertad a partir de dos cámaras y el estado de las articulaciones.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la suavidad y la robustez del control.
- Ejecución en tiempo real a 30 FPS sobre el robot SO-101 (so101_follower).
- Aprendizaje por imitación a partir de demostraciones teleoperadas: no requiere recompensas ni entorno simulado.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de coger el cubo rojo y depositarlo en la caja verde, adecuada para prototipos de manipulación con el SO-101.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible del flujo LeRobot (grabación, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) para comparar variantes de ACT.
- Docencia y formación en robótica: modelo compacto (51,7 M de parámetros, 0,4 GB) que cabe en una GPU de consumo y permite demostrar el ciclo completo de una política visomotora en clase.
- Benchmark de pipelines de datos: el dataset de 200 episodios y 92.015 frames a 30 FPS permite evaluar herramientas de visualización y curación de datos de LeRobot.
- Base para fine-tuning en tareas similares: al ser Apache 2.0 y estar en safetensors, se puede reentrenar con `--policy.type=act` sobre nuevos datasets de manipulación con el mismo robot.
- Pruebas de integración hardware-software: útil para validar la calibración de cámaras (frontal y muñeca) y el puerto del robot antes de desplegar políticas más complejas.
- Evaluación de robustez frente a variaciones: el nombre "randomised" sugiere datos con aleatorización, lo que permite estudiar la generalización ante cambios de posición del objeto o iluminación (aunque no hay resultados publicados que lo confirmen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el modelo ocupa aproximadamente 0,2 GB en memoria, por lo que la VRAM necesaria es muy baja (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con CUDA compatible; el comando de entrenamiento de la model card usa `--policy.device=cuda`. Para inferencia en tiempo real a 30 FPS, una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, con amplia holgura (por ejemplo, RTX 3060, RTX 4060, RTX 4090); también es viable en CPU para inferencia, aunque la latencia a 30 FPS debe validarse.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para políticas ACT; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card solo especifica que el dataset se grabó a 30 FPS y que el despliegue se hace con `--duration=60` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRT506/act_randomised | 51,7 M | no aplica | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación genérica | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | Manipulación visomotora | Apache 2.0 | Hugging Face / LeRobot |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | variable | Manipulación generalista | variable | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Política específica de una tarea y un robot: entrenada únicamente para "Pick up the red cube and place it in the green box" sobre `so101_follower`; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni ensayos documentados, por lo que se desconoce su fiabilidad real en producción.
- Riesgo de sobreajuste al entorno de grabación: cambios en iluminación, posición de cámaras, fondo o disposición de objetos pueden degradar el rendimiento; el nombre "randomised" no está respaldado por resultados publicados.
- Dependencia de calibración hardware: requiere que el puerto del robot y los nombres/índices de cámara coincidan con las claves de observación (`observation.images.front`, `observation.images.wrist`).
- Sin capacidades lingüísticas ni de razonamiento: no es un modelo de lenguaje ni un VLA; no admite instrucciones en lenguaje natural más allá de la etiqueta de tarea fija.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene citar el paper de ACT y LeRobot según la model card.
- Repositorio con muy poca tracción (32 descargas, 0 likes): no hay comunidad ni issues documentados que avalen su robustez.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRT506/act_randomised
- Dataset de entrenamiento: https://huggingface.co/datasets/DRT506/dataset_ep200
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=DRT506/dataset_ep200
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
