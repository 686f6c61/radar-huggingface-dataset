# Mashrafi163/act_so101_apple

## Resumen

`Mashrafi163/act_so101_apple` es una política de imitación basada en Action Chunking with Transformers (ACT), un método presentado en el paper arXiv:2304.13705 que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación. El modelo lo publica el usuario Mashrafi163 y está entrenado con la librería LeRobot de Hugging Face sobre el robot `so_follower` (familia SO-101), un brazo robótico de bajo coste.

La política resuelve una tarea concreta de manipulación: "Pick up the apple and bring it to the serving spot" (coger la manzana y llevarla al punto de servicio). Consume el estado articular de 6 dimensiones y tres cámaras RGB de 480x640 (muñeca, superior y lateral), y produce un vector de acción de 6 dimensiones. El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo hace muy ligero para despliegue en hardware de consumo.

Su relevancia es práctica: demuestra el flujo completo de imitación en robótica de bajo coste con LeRobot, desde la grabación de datos teleoperados (38 episodios, 24.588 frames a 30 FPS) hasta el entrenamiento y el despliegue en robot real. No es un modelo de lenguaje ni un modelo fundacional general; es una política específica de tarea entrenada desde cero sobre un dataset propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no procesa texto; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica; la instrucción de tarea es una cadena de texto fija) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (encoder de imágenes por cámara) con un transformer que procesa la secuencia de observaciones y genera un chunk de acciones futuras de forma conjunta. El modelo consume tres flujos visuales de 3x480x640 (muñeca, superior y lateral) más el estado articular de 6 dimensiones, y emite acciones de 6 dimensiones. La innovación central del método es la predicción de chunks de acción, que mitiga el error de composición y permite un control más suave que el modelado paso a paso.

El entrenamiento se realizó con LeRobot 0.7.1 durante 30.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-05 y semilla 1000. El dataset `Mashrafi163/so101_apple_clean2` contiene 38 episodios y 24.588 frames a 30 FPS de teleoperación sobre la tarea de recoger una manzana y depositarla en el punto de servicio. No se documenta el uso de RLHF, DPO ni data augmentation; es imitación supervisada pura sobre demostraciones humanas.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el brazo `so_follower`.
- Percepción visual multi-cámara: integra tres vistas simultáneas (muñeca, superior y lateral) a 480x640.
- Ejecución de una tarea específica de pick-and-place: "Pick up the apple and bring it to the serving spot".
- Política de imitación end-to-end entrenada con LeRobot, ejecutable mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto: la tarea se especifica con una cadena fija.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la percepción visual para control.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de coger una manzana y depositarla en un punto de servicio, útil como banco de pruebas para validar hardware SO-101 antes de escalar a tareas más complejas.
- Prototipado rápido de políticas de imitación: sirve como referencia de un pipeline LeRobot completo (grabación, entrenamiento, rollout) para equipos que quieran replicar el flujo con sus propios objetos y robots.
- Docencia y formación en robótica de bajo coste: al ser ligero (51,7 M de parámetros) y ejecutable en GPU de consumo, permite demostrar imitación visual en aulas sin infraestructura cara.
- Benchmark interno de manipulación: punto de partida para comparar variantes de ACT, cambios de iluminación o posiciones de objeto en el mismo robot.
- Investigación en generalización de políticas: base para estudiar cómo se degrada el éxito al cambiar la posición de la manzana, la iluminación o los distractores.
- Integración en pipelines de evaluación automática: el script `lerobot-rollout` permite lanzar ejecuciones de duración fija y contar éxitos para medir la tasa de acierto de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito, MMLU, HumanEval ni métricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,2 GB de pesos, por lo que la VRAM necesaria la dominan las tres cámaras y el buffer de inferencia, no el modelo. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquiera con soporte CUDA es suficiente. También puede ejecutarse en CPU para pruebas lentas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Mashrafi163/act_so101_apple`), con soporte de dispositivo CUDA o CPU vía `--policy.device`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La frecuencia de control está ligada a los 30 FPS del dataset de entrenamiento y a la latencia de las cámaras y del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mashrafi163/act_so101_apple | ACT (LeRobot) | 51,7 M | 3 cámaras 480x640 + estado 6D | Pick-and-place manzana | no disponible | Hugging Face |
| Políticas ACT genéricas de LeRobot | ACT (LeRobot) | variable | configurable | múltiples tareas | según repo | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | difusión para control | variable | imágenes + estado | manipulación | según implementación | repos de investigación |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo de arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "More Information Needed", por lo que no se puede garantizar el uso comercial sin contactar con el autor.
- Ausencia total de evaluación: no hay tasas de éxito publicadas; el rendimiento en robot real es desconocido.
- Dataset muy pequeño: 38 episodios y 24.588 frames implican un riesgo alto de sobreajuste y baja generalización a posiciones, iluminación o fondos distintos.
- Tarea única: la política solo ha sido entrenada para "Pick up the apple and bring it to the serving spot"; no se debe esperar que funcione en otras tareas sin reentrenamiento.
- Dependencia de hardware concreto: requiere un robot `so_follower` y tres cámaras con los nombres `wrist`, `top` y `side`; cambiar la configuración invalida el modelo.
- Riesgo de alucinación en el sentido robótico: puede generar acciones plausibles pero incorrectas cuando la escena difiere de la distribución de entrenamiento.
- Sin soporte multilingüe ni de texto: la instrucción de tarea es una cadena fija y no hay comprensión de lenguaje natural.
- Sin restricciones de seguridad documentadas: no se describen paradas de emergencia, límites articulares ni protocolos de seguridad para operar el brazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mashrafi163/act_so101_apple
- Dataset de entrenamiento: https://huggingface.co/datasets/Mashrafi163/so101_apple_clean2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Mashrafi163/so101_apple_clean2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
