# hershel-robotics/smolvla_so100_jellybelly_popcorn

## Resumen
smolvla_so100_jellybelly_popcorn es un policy de visión-lenguaje-acción (VLA) obtenido por ajuste fino del modelo base SmolVLA (lerobot/smolvla_base), desarrollado por hershel-robotics en el ecosistema LeRobot de Hugging Face. Está entrenado para una única tarea de manipulación robótica sobre un brazo SO-100: recoger una Jelly Belly de palomitas con mantequilla y depositarla en un cubo de palomitas.

El modelo combina observaciones visuales de hasta tres cámaras (256x256) y 6 dimensiones de estado del robot para predecir acciones de 6 dimensiones (posición y orientación del efector más pinza) a 30 FPS. Con algo más de 450 millones de parámetros y pesos en safetensors, es ligero en comparación con otros VLA basados en modelos de visión-lenguaje de varios miles de millones de parámetros.

Su relevancia es práctica: demuestra flujos de imitación de extremo a extremo reproducibles con LeRobot sobre hardware de consumo (SO-100/SO-101), con un dataset abierto de 20 episodios y 20.828 fotogramas y un entrenamiento de 20.000 pasos. La licencia Apache 2.0 facilita su reutilización y adaptación a nuevas tareas o configuraciones de cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compacto estilo SmolVLA (política de difusión condicionada por lenguaje y visión) con codificador visual y capa de acción; detalle exacto no disponible en la ficha |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de texto; la instrucción de tarea actúa como condicionamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-100/SO-101) |
| Entradas | observation.state (6,), observation.images.camera1/2/3 (3, 256, 256) |
| Salidas | action (6,) a 30 FPS |
| Tamano del repositorio | 13,2 GB |
| Biblioteca | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento
SmolVLA es un modelo de visión-lenguaje-acción de tamaño reducido que mapea observaciones multimodales (imágenes de cámara y estado proprioceptivo) más una instrucción de tarea en una secuencia de acciones de control. Según el artículo asociado (arXiv:2506.01844), se diseña para competir con VLA mucho mayores con coste computacional inferior y despliegue en hardware de consumo. En este policy finetuneado, el adaptador de acción emite 6 dimensiones a 30 FPS a partir de tres cámaras de 256x256 y un vector de estado de 6 elementos.

El ajuste fino se realizó con LeRobot 0.6.1 sobre el dataset hershel-robotics/so100-jellybelly-popcorn: 20 episodios, 20.828 fotogramas a 30 FPS, una sola tarea ("Pick up a Buttered Popcorn Jelly Belly and drop it in the popcorn bucket"). Hiperparámetros: 20.000 pasos, batch de 4, AdamW, tasa de aprendizaje 1e-4 y semilla 1000. No consta en la información proporcionada si hubo etapas de RLHF o DPO, composición detallada del dataset ni innovaciones técnicas específicas más allá de las descritas en el paper de SmolVLA.

## Capacidades
- Generación de acciones de control robótico de 6 dimensiones (posición/orientación del efector y pinza) a partir de observaciones multimodales.
- Condicionamiento por instrucción de tarea en lenguaje natural (una única tarea entrenada: recoger una Jelly Belly de palomitas y depositarla en el cubo).
- Fusión de hasta tres cámaras visuales más estado proprioceptivo.
- Ejecución en tiempo real a 30 FPS, coherente con la frecuencia de captura del dataset.
- Uso de capacidades de visión y lenguaje heredadas del modelo base SmolVLA (razonamiento lingüístico y de imagen más allá del control no evaluado en esta ficha).
- Ajuste y ejecución mediante LeRobot (tanto el CLI de rollout como el de train).
- Soporte de tool calling, agentes, multi-step reasoning y multilingüe: no disponible en la información proporcionada.
- Modo thinking o capacidades de audio: no disponible.

## Casos de uso
- Automatización de pick-and-place en laboratorio: el policy ejecuta una secuencia corta de manipulación (recoger la Jelly Belly y dejarla en el cubo) a 30 FPS con tres cámaras, lo que permite evaluar pipelines de imitación sobre un SO-100 real.
- Punto de partida para ajuste fino en nuevas tareas: reentrenar con LeRobot usando el modelo base SmolVLA y un dataset propio de 20-50 episodios (el entrenamiento de referencia usó 20 episodios y 20.000 pasos con batch de 4).
- Benchmark interno de manipulación con hardware de bajo coste: sirve como referencia reproducible con semilla 1000 y configuración documentada para contrastar variantes de cámara, iluminación o reposicionado de objetos.
- Docencia e investigación en imitación robótica: el flujo completo (dataset abierto, checkpoint y CLI de rollout) permite ilustrar el ciclo de captura, entrenamiento y despliegue con un único modelo de 450 M de parámetros.
- Integración en estaciones de trabajo con SO-100/SO-101: el policy se ejecuta en `so_follower` con cámaras OpenCV a 640x480 (30 FPS) y consume observaciones a 256x256, un coste de memoria e inferencia compatible con GPUs de consumo.
- Pruebas de robustez ante distractores o cambios de posición: aunque el modelo solo fue entrenado para una tarea, es adecuado para medir la degradación al mover la Jelly Belly, cambiar la iluminación o introducir un robot idéntico.
- Base para experimentos de generalización condicionada por lenguaje: al heredar SmolVLA y aceptar la instrucción de la tarea, permite explorar prompts alternativos y medir su efecto en las trayectorias generadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han aportado resultados de evaluación en robot real para este policy.

## Requisitos de hardware
- Parámetros: 450.046.176; el tamaño total del repositorio es de 13,2 GB, lo que sugiere que los pesos del checkpoint en safetensors ocupan individualmente una fracción de esa cifra; no hay datos de VRAM exacta publicados.
- Con la arquitectura SmolVLA se apunta a despliegue en hardware de consumo, aunque no se especifica qué GPUs concretas son suficientes ni si funciona en CPU a tiempo real.
- GPUs recomendadas (A100, H100, RTX 4090 u otras): no disponible en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=...`); vLLM, llama.cpp, Ollama y TGI no están indicados para este policy.
- Latencia y throughput estimados: no disponible; la frecuencia objetivo de la política es de 30 FPS, coherente con el dataset (30 FPS) y las cámaras a 640x480 a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/observaciones | Licencia | Notas |
|---|---|---|---|---|
| smolvla_so100_jellybelly_popcorn (este) | 450 M | 3 cámaras 256x256 + estado (6,) | apache-2.0 | Fine-tune de SmolVLA para una tarea SO-100 |
| lerobot/smolvla_base | no disponible en la información | no disponible en la información | no disponible en la información | Modelo base del que deriva este policy |
| Otros VLA tipo OpenVLA/π0 | no disponible en la información disponible | no disponible | no disponible | No se proporcionan datos para comparar en esta ficha |

## Limitaciones y advertencias
- Capacidad de tarea muy restringida: el policy solo se ha entrenado para una instrucción ("Pick up a Buttered Popcorn Jelly Belly and drop it in the popcorn bucket"); fuera de ese dominio no hay garantía de comportamiento válido.
- Dataset pequeño (20 episodios, 20.828 fotogramas, 30 FPS) y sin resultados de evaluación en robot real: la tasa de éxito es desconocida y puede ser sensible a la posición inicial, iluminación, distractores o variaciones del robot.
- Requiere que las claves de observación coincidan exactamente con las entrenadas (`observation.state`, `observation.images.camera1/2/3`) y que el robot sea `so_follower`; un desajuste de cámaras o formato invalida la inferencia.
- Riesgo de alucinación en el sentido robótico: el modelo puede generar trayectorias plausibles pero incorrectas; conviene supervisar y añadir límites de seguridad en la pinza y el efector.
- No hay información sobre sesgos, composición del dataset ni idiomas más allá de la instrucción de tarea en inglés; el impacto de prompts alternativos no está documentado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar avisos de copyright y citar el método (SmolVLA) y LeRobot según la model card.
- Sin datos de cuantización ni de rendimiento comparado: no se puede asegurar que el modelo mantenga precisión de control tras cuantizar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hershel-robotics/smolvla_so100_jellybelly_popcorn
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/hershel-robotics/so100-jellybelly-popcorn
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hershel-robotics/so100-jellybelly-popcorn
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Captura de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
