# Ledblu/act_so101_test

## Resumen

`Ledblu/act_so101_test` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Ledblu en el Hub de Hugging Face utilizando LeRobot, la librería de robótica de Hugging Face, y está pensado para controlar un robot de tipo `so_follower` con dos cámaras (`wrist` y `front`).

La política consume el estado articular del robot (vector de 6 componentes) y dos imágenes RGB de 480x640 píxeles, y produce un vector de acción de 6 componentes a 30 FPS. Se entrenó con 5 episodios y 2994 fotogramas de teleoperación para la tarea "Afferra l'oggetto e spostalo" (coger el objeto y moverlo), con 5000 pasos de entrenamiento, batch de 8, optimizador AdamW y tasa de aprendizaje de 1e-05.

Por su naturaleza, no es un modelo de lenguaje sino un checkpoint de robótica de ~51,7 millones de parámetros y 0,2 GB de tamaño. Su relevancia es como ejemplo reproducible del flujo de entrenamiento y despliegue de ACT en LeRobot, aunque se trata de un entrenamiento de prueba con muy pocos episodios y sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para aprendizaje por imitación (ACT: Action Chunking with Transformers) |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación temporal definida por la configuración de ACT, no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es una arquitectura de tipo Transformer diseñada para imitación robótica que, en lugar de predecir una acción por paso, predice un "chunk" de acciones futuras. Esto reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo procesa observaciones multimodales: el estado del robot (`observation.state`, vector de 6) y dos flujos visuales (`observation.images.wrist` y `observation.images.front`, ambos de 3x480x640), y emite acciones de 6 dimensiones. La configuración concreta de capas, dimensiones internas y tamaño de chunk no se detalla en la información proporcionada.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Ledblu/so101_test_20261225_204314`, compuesto por 5 episodios y 2994 fotogramas a 30 FPS para la tarea "Afferra l'oggetto e spostalo". Se usaron 5000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta uso de RLHF, DPO ni otras técnicas de ajuste por preferencias; es aprendizaje por imitación supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación mediante aprendizaje por imitación sobre un robot `so_follower`.
- Predicción de chunks de acción (6 dimensiones) a partir de estado articular y dos vistas de cámara (muñeca y frontal).
- Procesamiento multimodal visual: dos imágenes RGB de 480x640 a 30 FPS como entrada.
- Ejecución de la tarea específica entrenada: coger un objeto y desplazarlo.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modos de "pensamiento".

## Casos de uso

- **Validación de pipelines de imitación en LeRobot**: sirve como checkpoint de referencia para comprobar que la instalación de LeRobot, la calibración del robot `so_follower` y las cámaras funcionan antes de entrenar políticas reales.
- **Prueba de extremo a extremo de grabación y despliegue**: permite ejecutar `lerobot-rollout` con dos cámaras OpenCV a 480x640 y 30 FPS para verificar el flujo completo desde la teleoperación hasta la inferencia.
- **Prototipado de tareas pick-and-place**: la tarea entrenada ("coger el objeto y moverlo") es un caso canónico de manipulación; el modelo puede usarse como base para experimentar con variaciones de la tarea antes de escalar el dataset.
- **Benchmark interno de infraestructura de inferencia robótica**: al ser un modelo pequeño (~51,7 M de parámetros, 0,2 GB), permite medir latencia de inferencia en GPU consumer y comparar configuraciones de cámara y FPS.
- **Docencia y reproducción de ACT**: útil en talleres o cursos para reproducir el flujo de entrenamiento con 5000 pasos, batch 8 y AdamW, y entender cómo se estructura un dataset de LeRobot (episodios, fotogramas, FPS).
- **Base para experimentos de ajuste fino**: al estar entrenado con solo 5 episodios, puede servir como punto de partida para probar técnicas de aumento de datos o ajuste fino con datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (~0,2 GB en disco), la inferencia cabe holgadamente en GPUs consumer, aunque el consumo real depende del tamaño de las imágenes de entrada (2x3x480x640) y de la configuración de ACT.
- **GPU recomendadas**: no se especifican; cualquier GPU con CUDA es suficiente para inferencia dado el tamaño del modelo. El comando de entrenamiento de la model card usa `--policy.device=cuda`.
- **GPU consumer**: cabe en GPUs consumer (por ejemplo, RTX 3060/4070/4090) por el reducido número de parámetros; no se publican cifras de VRAM exactas.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout` con `--policy.path=Ledblu/act_so101_test`), ejecución en robot real `so_follower` con cámaras OpenCV a 640x480 y 30 FPS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- **Latencia y throughput**: no disponibles; el control se ejecuta a 30 FPS según el dataset de entrenamiento, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledblu/act_so101_test | ACT (LeRobot) | 51,7 M | Estado 6D + 2 imagenes 480x640 | No disponible | Hub HF |
| Otras políticas ACT en LeRobot | ACT | No disponible | Variable según dataset | Variable | Hub HF (no se referencia una alternativa concreta en la información) |
| Otros métodos de imitación en LeRobot (p. ej. Diffusion Policy) | Políticas de imitación | No disponible | Variable | Variable | Repositorio LeRobot (no se aportan datos comparativos) |

No se dispone de modelos comparables concretos con métricas en la información proporcionada; la comparativa se limita a señalar la categoría (políticas de imitación en LeRobot) y la ausencia de datos públicos de rendimiento.

## Limitaciones y advertencias

- **Entrenamiento muy limitado**: solo 5 episodios y 2994 fotogramas; es probable que generalice mal a posiciones de objeto, iluminación o distractores distintos a los del dataset.
- **Sin evaluación publicada**: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- **Licencia no disponible**: no se indica licencia, lo que impide confirmar si se permite uso comercial.
- **Tarea única y en italiano**: la instrucción de tarea está en italiano ("Afferra l'oggetto e spostalo"); el modelo no es multilingüe ni generalista.
- **Dependencia de hardware específico**: entrenado para el robot `so_follower` con dos cámaras concretas (`wrist`, `front`) a 480x640 y 30 FPS; cambiar la configuración de cámara o el robot puede invalidar la política.
- **Riesgo de sobreajuste**: con 5000 pasos y pocos episodios, es esperable memorización de las trayectorias demostradas y poca robustez ante variaciones.
- **No es un modelo de lenguaje**: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K; las etiquetas del Hub son de robótica.
- **Advertencia de seguridad**: al ejecutar en robot real, conviene usar límites de duración (`--duration`) y supervisión humana, como sugiere la propia documentación de LeRobot.

## Enlaces

- Hugging Face: https://huggingface.co/Ledblu/act_so101_test
- Dataset de entrenamiento: https://huggingface.co/datasets/Ledblu/so101_test_20261225_204314
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ledblu/so101_test_20261225_204314
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
