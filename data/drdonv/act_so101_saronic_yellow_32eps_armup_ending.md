# drdonv/act_so101_saronic_yellow_32eps_armup_ending

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que le permite alcanzar tasas de éxito elevadas en tareas de manipulación robótica a partir de datos de teleoperación. Este repositorio concreto, `drdonv/act_so101_saronic_yellow_32eps_armup_ending`, es una política entrenada con LeRobot sobre el robot `so_follower` (SO-101) para la tarea "Pick up the object and place it in the target zone".

El modelo consume el estado articular de 6 dimensiones junto con dos flujos de imagen RGB de 480x640 (cámaras `top` y `wrist`) y produce un vector de acción de 6 dimensiones. Con 51,7 millones de parámetros y 2,5 GB de repositorio, es un modelo compacto pensado para inferencia en tiempo real a 30 FPS sobre hardware de consumo, no para despliegue en servidor.

Es relevante por su carácter de ejemplo reproducible de extremo a extremo: dataset de 32 episodios (14.900 frames), configuración de entrenamiento documentada y comandos de despliegue listos para usar. No obstante, se trata de un artefacto de investigación personal sin evaluación publicada, por lo que su utilidad práctica está acotada al robot y al entorno exactos de grabación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (encoder tipo ResNet, según el paper original) que procesa las dos cámaras con un transformer encoder-decoder que genera un chunk de acciones futuras en una sola pasada. La predicción por chunks reduce el error de compounding y suaviza la ejecución frente a políticas paso a paso. El modelo está implementado en LeRobot 0.6.1 y entrenado sobre el dataset `drdonv/so101_saronic_yellow_32eps_armup_ending`.

La configuración de entrenamiento reportada es: 40.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset consta de 32 episodios y 14.900 frames a 30 FPS, lo que equivale a unos 497 segundos de demostraciones teleoperadas. No se documenta composición del dataset más allá de la tarea única, ni uso de RLHF/DPO (no aplica en aprendizaje por imitación supervisado). Tampoco se especifican aumentos de datos, resolución de entrada tras el preprocesado ni detalles del backbone visual.

## Capacidades

- Manipulación robótica de pick-and-place: predice acciones de 6 dimensiones (posición articular) para el robot SO-101.
- Percepción visual multimodal: fusiona dos cámaras (vista superior y vista de muñeca) en cada paso de inferencia.
- Ejecución reactiva a 30 FPS: diseñado para control en bucle cerrado con latencia compatible con tiempo real.
- Aprendizaje por imitación: reproduce la política demostrada en teleoperación, sin necesidad de recompensas ni entorno simulado.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de las dos cámaras especificadas.

## Casos de uso

- Pick-and-place en laboratorio: recoger un objeto y depositarlo en una zona objetivo con el SO-101, replicando exactamente la tarea del dataset. Adecuado porque la política fue entrenada específicamente para esa secuencia y ese robot.
- Base para fine-tuning con nuevos objetos: partir de estos pesos y reentrenar con un dataset propio de pocos episodios para adaptar la tarea, aprovechando que ACT converge con muestras pequeñas.
- Docencia y formación en imitation learning: usar el repositorio como ejemplo reproducible de pipeline LeRobot completo (grabación, entrenamiento, rollout) con hiperparámetros documentados.
- Benchmark interno de hardware robótico: medir latencia y estabilidad del control a 30 FPS sobre una configuración de dos cámaras y 6 grados de libertad.
- Prototipado de automatización de bajo coste: desplegar en una estación de montaje sencilla donde la variabilidad de posiciones sea baja, dado el reducido tamaño del dataset.
- Investigación en chunking de acciones: comparar el comportamiento de ACT frente a políticas paso a paso en la misma tarea y robot, usando esta política como referencia entrenada.
- Recolección de datos aumentada: ejecutar la política para generar trayectorias iniciales que un operador corrige, acelerando la creación de nuevos datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de trials/successes vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 dado el tamaño de 51,7 M de parámetros; en la práctica dominan el coste de los dos flujos de imagen a 480x640 y el buffer de inferencia, por lo que se recomienda al menos 4 GB libres.
- GPU recomendadas: cualquier GPU con soporte CUDA moderna; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Una GPU integrada puede no alcanzar los 30 FPS.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada de los últimos años; también es viable en CPU para pruebas no interactivas.
- Opciones de despliegue: LeRobot con el comando `lerobot-rollout` (estrategia `base`), integración con el stack de Hugging Face y PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput: no disponibles de forma medida; el diseño apunta a control a 30 FPS, condicionado por la GPU y la resolución de las cámaras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_saronic_yellow_32eps_armup_ending (este) | 51,7 M | estado 6D + 2 imágenes 480x640 | Pick-and-place SO-101 | apache-2.0 | Hugging Face, 36 descargas |
| ACT original (paper 2304.13705) | no disponible | no disponible | Manipulación genérica | no disponible | Paper y código de referencia |
| Diffusion Policy | no disponible | no disponible | Manipulación por imitación | no disponible | Implementaciones públicas en LeRobot |
| Otras políticas LeRobot para SO-101 | variable | variable | Tareas específicas | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no puede afirmarse su fiabilidad en producción.
- Dataset muy reducido: 32 episodios y una única tarea limitan la generalización a nuevos objetos, posiciones o iluminación.
- Especificidad de hardware: entrenado para `so_follower` con cámaras `top` y `wrist`; los nombres e índices de cámara deben coincidir exactamente con las claves de observación.
- Sin capacidades de lenguaje: no admite instrucciones en lenguaje natural más allá de la etiqueta de tarea fija, ni tool calling ni agentes.
- Riesgo de sobreajuste al entorno de grabación: cambios de fondo, mesa o iluminación pueden degradar el comportamiento sin aviso.
- Sesgos: no evaluados; al derivar de teleoperación humana, puede heredar sesgos de estilo y velocidad del operador.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del dataset asociado antes de redistribuir.
- Sin versiones cuantizadas ni formatos alternativos: el despliegue queda ligado al stack LeRobot/PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdonv/act_so101_saronic_yellow_32eps_armup_ending
- Dataset de entrenamiento: https://huggingface.co/datasets/drdonv/so101_saronic_yellow_32eps_armup_ending
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=drdonv/so101_saronic_yellow_32eps_armup_ending
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
