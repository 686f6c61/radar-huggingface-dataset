# lucazanett/act_wiping_policy_bs_low_01_c50_v07

## Resumen

`lucazanett/act_wiping_policy_bs_low_01_c50_v07` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face Hub por el usuario `lucazanett` y entrenada con la librería LeRobot. ACT predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación aprendidas de demostraciones teleoperadas. El modelo está especializado en una única tarea: limpiar una pizarra blanca ("Wipe the white board clean.").

La política consume el estado del robot (18 dimensiones) y dos cámaras RGB de 480x640 (`behind_rgb` y `wrist_rgb`), y produce un vector de acción de 10 dimensiones. Se entrenó sobre el dataset `lucazanett/wiping_policy_bs_low_01`, con 100 episodios y 161.844 frames a 50 FPS, durante 400.000 pasos con AdamW y una tasa de aprendizaje de 1e-5. El repositorio ocupa 0,2 GB y contiene 51.633.802 parámetros en formato safetensors.

Su relevancia es acotada: no es un modelo de propósito general, sino un checkpoint concreto de una política robótica para el robot `hrii_panda`, útil como referencia reproducible para el flujo de entrenamiento e inferencia de LeRobot 0.7.0. No dispone de resultados de evaluación publicados ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.633.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no maneja contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone de visión por transformer que procesa las dos cámaras (`behind_rgb` y `wrist_rgb`, ambas de 3x480x640) con un transformer que fusiona las características visuales y el vector de estado del robot (`observation.state`, 18 dimensiones). El decodificador predice un chunk de acciones de dimensión 10, y la política se ejecuta a través de la librería LeRobot 0.7.0.

El entrenamiento se realizó sobre 100 episodios (161.844 frames a 50 FPS) del dataset `lucazanett/wiping_policy_bs_low_01`, con 400.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documentan detalles sobre aumentos de datos, regularización ni fases de RLHF/DPO (no aplicables a una política de imitación supervisada). El robot objetivo es `hrii_panda`, con dos cámaras configuradas.

## Capacidades

- Generación de acciones robóticas en chunks para manipulación (predice vectores de acción de 10 dimensiones).
- Fusión multimodal de estado propioceptivo (18 dimensiones) y dos flujos visuales RGB de 480x640.
- Ejecución de una tarea concreta de imitación: limpiar una pizarra blanca.
- Integración nativa con LeRobot para rollout (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general ni audio.

## Casos de uso

- Limpieza automatizada de pizarras en entornos controlados: la política ejecuta la tarea "Wipe the white board clean." sobre un robot `hrii_panda` con las dos cámaras calibradas, usando `lerobot-rollout` con `--strategy.type=base` para despliegue en bucle.
- Reproducción de experimentos de imitación con ACT: sirve como checkpoint de referencia para comparar curvas de entrenamiento y comportamiento frente a políticas propias entrenadas con LeRobot 0.7.0.
- Base para fine-tuning en tareas de limpieza similares: al estar entrenada sobre 100 episodios a 50 FPS, puede reentrenarse con `lerobot-train` añadiendo datos propios de la misma tarea o de tareas análogas.
- Validación de pipelines de datos robóticos: útil para comprobar la integración entre el dataset `lucazanett/wiping_policy_bs_low_01`, el visualizador de LeRobot y el formato de observaciones esperado.
- Pruebas de hardware y calibración: permite verificar la configuración de cámaras (`behind_rgb`, `wrist_rgb`) y del puerto del robot antes de entrenar políticas más costosas.
- Docencia y formación en imitation learning: ejemplo reproducible de extremo a extremo con comandos `lerobot-rollout` y `lerobot-train`, útil para explicar action chunking y el flujo de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y dos imágenes de 480x640, el checkpoint en safetensors ocupa aproximadamente 0,2 GB, por lo que la inferencia es viable en GPU de gama media.
- GPU recomendadas: no disponibles en la información proporcionada. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño del checkpoint (0,2 GB) sugiere que cabe en GPUs de consumo actuales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y reentrenamiento con `lerobot-train`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas ACT comparables ni métricas de otros checkpoints de LeRobot para contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "Wipe the white board clean." y el robot `hrii_panda`; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito ni número de ensayos reportados, por lo que el rendimiento real en el robot es desconocido.
- Licencia no declarada: la model card marca la licencia como "More Information Needed", lo que impide confirmar si el uso comercial está permitido.
- Dependencia de calibración: requiere que los nombres y la resolución de las cámaras coincidan con las observaciones de entrenamiento (`behind_rgb`, `wrist_rgb`, 480x640) y que el robot esté correctamente calibrado.
- Sin soporte de lenguaje natural: no procesa instrucciones textuales; la tarea se pasa como cadena fija al script de rollout.
- Riesgo de sobreajuste al entorno de captura: con 100 episodios de un único escenario, la política puede degradarse ante cambios de iluminación, posición de objetos o distractores.
- Sin cuantizaciones documentadas: no se ofrecen variantes GGUF ni formatos alternativos para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_bs_low_01_c50_v07
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_low_01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_low_01
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
