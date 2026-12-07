# MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_act-policy-v1

## Resumen

Este repositorio contiene una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y empaquetada en formato LeRobot. No es un modelo de lenguaje: es una política visomotora que controla un brazo robótico de tipo `rebot_b601_follower` para ejecutar la tarea "push and pick the nut" (empujar y recoger una tuerca). El modelo consume el estado articular del robot (vector de 7 dimensiones) y una imagen de cámara de 480x640 píxeles, y produce un vector de acción de 7 dimensiones por paso.

El modelo lo publica el usuario MakinoKF y tiene 51.670.663 parámetros en pesos safetensors, con un tamaño de repositorio de 0,2 GB. Se entrenó sobre un dataset propio de 100 episodios y 72.467 fotogramas a 30 FPS, durante 30.000 pasos con batch de 32 y optimizador AdamW. La licencia es Apache 2.0 y la librería de referencia es LeRobot 0.6.0.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación (grabación de datos con teleoperación, entrenamiento ACT y despliegue con `lerobot-rollout`) para un robot concreto. No es un modelo generalista ni transferible sin reentrenamiento a otras morfologías, tareas u objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana temporal fija según configuración ACT, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural; recibe una instrucción de tarea como cadena en tiempo de ejecución) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones futuras en lugar de un único paso, lo que reduce el error de acumulación y suaviza el control. La política combina un codificador visual (procesa la imagen de la cámara `right` a 480x640) con un transformer que atiende conjuntamente a la observación visual y al estado articular, y emite secuencias de acciones de 7 dimensiones. El repositorio no detalla la configuración interna de capas, cabezas ni dimensión oculta.

El entrenamiento se realizó sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614`: 100 episodios teleoperados, 72.467 fotogramas a 30 FPS, una única tarea ("push and pick the nut."). Se usaron 30.000 pasos, batch de 32, AdamW con learning rate 1e-5 y semilla 1000, sobre LeRobot 0.6.0. No se documenta composición del dataset, aumentación de datos, ni fases de RLHF o DPO (no aplican a este tipo de política). Tampoco se especifica si se empleó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Control visomotor de un brazo robótico `rebot_b601_follower` con 7 grados de libertad de acción.
- Ejecución de la tarea concreta "push and pick the nut" a partir de una instrucción textual pasada en tiempo de ejecución.
- Predicción de chunks de acciones (no paso a paso), lo que aporta estabilidad en el control.
- Fusión de estado propioceptivo (7 dimensiones) e imagen RGB de una cámara.
- Integración nativa con el ecosistema LeRobot: entrenamiento, evaluación y despliegue mediante CLI (`lerobot-train`, `lerobot-rollout`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de un pipeline de aprendizaje por imitación: sirve como referencia completa (dataset, configuración de entrenamiento y pesos) para que un equipo replique el flujo ACT de principio a fin con LeRobot.
- Prototipado de manipulación robótica en laboratorio: el modelo puede ejecutarse sobre un `rebot_b601_follower` real para validar la tarea de empujar y recoger una tuerca antes de escalar a tareas más complejas.
- Benchmark interno de infraestructura: al tener pesos pequeños (0,2 GB) y una política de 51,7 M de parámetros, es útil para medir latencia de inferencia y throughput en distintas GPUs sin cargar modelos grandes.
- Base para fine-tuning: partiendo de estos pesos, un equipo puede reentrenar con su propio dataset de teleoperación para una tarea similar (manipulación de objetos pequeños) y comparar curvas de éxito.
- Docencia y formación: ejemplo didáctico de cómo se estructura una política ACT, qué entradas y salidas tiene y cómo se despliega con `lerobot-rollout`.
- Validación de hardware y calibración: ejecutar la política permite comprobar que cámaras, puerto del robot y tasas de fotogramas están correctamente configurados antes de invertir en la grabación de nuevos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía y declara explícitamente que no se han proporcionado resultados en robot real (número de ensayos, éxitos y tasa de éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors y pesos en fp32, el modelo ocupa aproximadamente 0,2 GB, por lo que la VRAM necesaria es muy baja y está dominada por el procesamiento de imagen.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento con batch 32 conviene una RTX 4090, A100 o H100, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas GPUs de gama media y posiblemente inferencia en CPU para despliegue.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es el método documentado. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política está pensada para operar a 30 FPS junto con el robot, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, Diffusion Policy o VQ-BeT) abordan el mismo problema con enfoques distintos, pero no se aportan parámetros, contexto ni tasas de éxito que permitan compararlas aquí.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("push and pick the nut") sobre un robot concreto (`rebot_b601_follower`) y una única cámara (`right`); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia documentada de tasa de éxito en robot real, lo que impide estimar su fiabilidad en producción.
- Dataset pequeño y de un solo operador: 100 episodios teleoperados; es probable que el modelo herede sesgos de las trayectorias humanas y sea sensible a cambios de iluminación, posición de objetos o distracciones.
- Riesgo de sobreajuste al entorno de grabación: cambios en la cámara, la mesa o el robot pueden degradar el comportamiento de forma significativa.
- No es un modelo de lenguaje: no procesa ni genera texto, no razona simbólicamente y no admite tool calling ni agentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado antes de reutilizarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
