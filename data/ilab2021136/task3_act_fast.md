# ilab2021136/task3_act_fast

## Resumen

El modelo `ilab2021136/task3_act_fast` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método presentado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo desarrolla el usuario ilab2021136 y se ha entrenado y publicado con la librería LeRobot de Hugging Face. El modelo resuelve una tarea robótica concreta: mover todos los cubos de una cesta a un papel, usando un robot tipo `so_follower` (SO-100/101 follower) con dos cámaras (vista superior y vista de muñeca).

La arquitectura es un transformer ligero con 51.668.614 parámetros totales, diseñado para mapear observaciones multimodales (estado articular de 6 dimensiones e imágenes RGB de 480x640) a acciones de 6 dimensiones a 30 FPS. Es relevante porque demuestra el flujo completo de LeRobot para entrenar políticas de manipulación con datos teleoperados de bajo coste: 50 episodios y 54.682 fotogramas son suficientes para obtener una política funcional en un robot de sobremesa.

No es un modelo de lenguaje: no procesa texto ni genera respuestas. Su ámbito es exclusivamente la robótica de manipulación y su utilidad depende del hardware y del entorno de entrenamiento. La licencia Apache 2.0 permite uso comercial y modificación, aunque el rendimiento real no está documentado con métricas de éxito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación definida por la configuración de entrenamiento, no disponible) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes tipo ResNet, según el método original) con un transformer que procesa la secuencia de observaciones y genera un chunk de acciones. La política consume `observation.state` de forma `(6,)` y dos flujos visuales `observation.images.top` y `observation.images.wrist`, ambos de forma `(3, 480, 640)`, y produce `action` de forma `(6,)`. El entrenamiento se realizó con LeRobot 0.6.0 durante 150.000 pasos, batch size 16, optimizador AdamW, learning rate 2e-05 y semilla 1000.

El dataset de entrenamiento es `ilab2021136/pick-cube_20261209_154111`, con 50 episodios, 54.682 fotogramas a 30 FPS y la tarea "Move all cubes from the basket to the paper". Es un régimen de imitación supervisada puro (behavior cloning), sin RLHF ni DPO, propio del paradigma ACT. La innovación principal del método es la predicción de chunks de acción, que reduce el error de acumulación y suaviza la ejecución frente a políticas paso a paso.

## Capacidades

- Manipulación robótica de pick-and-place: mover cubos de una cesta a un papel con un robot `so_follower`.
- Control visomotor a partir de dos cámaras (superior y de muñeca) y estado articular de 6 dimensiones.
- Predicción de chunks de acción para ejecución suave a 30 FPS.
- Aprendizaje por imitación a partir de datos teleoperados; no requiere modelado explícito del entorno.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la tarea de trasvase de cubos con el robot SO follower y las dos cámaras configuradas, usando `lerobot-rollout` con `--policy.path=ilab2021136/task3_act_fast`.
- Prototipado rápido de políticas de manipulación: servir como punto de partida para reentrenar con nuevos objetos o posiciones mediante `lerobot-train` y el mismo pipeline de datos.
- Docencia e investigación en aprendizaje por imitación: ejemplo reproducible de ACT con dataset pequeño (50 episodios) y configuración documentada.
- Benchmark interno de hardware robótico de bajo coste: evaluar la viabilidad de un SO follower con cámaras OpenCV a 640x480 y 30 FPS.
- Generación de datos sintéticos de evaluación: usar la política como baseline para comparar variantes de ACT o de recogida de datos.
- Demostraciones de flujo LeRobot de extremo a extremo: desde la grabación teleoperada hasta el despliegue con `lerobot-rollout`, útil para formar a nuevos usuarios de la librería.
- Reutilización como componente en pipelines de investigación: integrar la política en entornos simulados o reales que repliquen la configuración de observaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de trials/success rate vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,7 M de parámetros y dos imágenes de 480x640, la huella es moderada y cabe holgadamente en GPUs de consumo, aunque no se documenta el consumo exacto.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con LeRobot; para entrenamiento se recomienda una GPU con al menos 8-12 GB de VRAM por el batch de imágenes, aunque el dato no está confirmado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput estimados: no disponibles; el modelo opera a 30 FPS en el bucle de control, pero no se publican métricas de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilab2021136/task3_act_fast | 51,7 M | no aplica | Pick-and-place con SO follower | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | variable | no aplica | Manipulación con SO-100/101 | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia del ecosistema LeRobot) | variable | no aplica | Manipulación por difusión de acciones | MIT/Apache según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay tasas de éxito publicadas, por lo que el rendimiento es desconocido.
- Sesgo de dominio: entrenado exclusivamente con 50 episodios de una tarea y un entorno concretos; probablemente falle ante cambios de iluminación, posiciones de objetos o distracciones.
- Dependencia de hardware: requiere un robot `so_follower` y dos cámaras con nombres `top` y `wrist`; otra configuración invalida la política.
- Sin capacidades lingüísticas ni de razonamiento: no es adecuado para tareas de texto, código o agentes.
- Riesgo de sobreajuste al dataset pequeño (54.682 fotogramas) y a la semilla de entrenamiento fija (1000).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace arriesgado su despliegue en producción sin validación propia.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_fast
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
