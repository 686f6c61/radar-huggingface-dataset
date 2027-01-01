# felsager/lingbot_nist_v6_3_bs16_60k

## Resumen
`felsager/lingbot_nist_v6_3_bs16_60k` es un checkpoint de política viso-lenguaje-acción (VLA) para robótica, ajustado con LeRobot a partir del modelo base `lerobot/lingbot_vla_v2_base`. El autor es el usuario de Hugging Face `felsager` y el modelo se destina a control de un robot UR5e con mano equipada (`ur5e_hand_e`) en tareas de ensamblaje de engranajes y clavijas (benchmark NIST de ensamblaje). La arquitectura LingBot-VLA 2.0 combina un backbone Qwen3-VL-4B con un experto de acción Qwen2 de mezcla dispersa de expertos, que predice bloques de acciones mediante flow matching sobre un espacio canónico unificado estado/acción de 55 dimensiones.

El modelo contiene 6.375.907.511 parámetros según los metadatos del Hub y ocupa 25,5 GB en el repositorio. Se ha entrenado con 13.050 episodios y 4.172.695 fotogramas a 30 FPS, durante 60.000 pasos con batch de 8, optimizador AdamW y tasa de aprendizaje 1e-5. La licencia es Apache-2.0, lo que facilita su reutilización comercial.

Su relevancia radica en serviar como ejemplo reproducible de ajuste fino de un modelo VLA de gran tamaño para una tarea industrial concreta (ensamblaje mecánico), dentro del ecosistema LeRobot. No obstante, el repositorio no incluye resultados de evaluación ni benchmarks, por lo que su rendimiento real no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA): backbone Qwen3-VL-4B + experto de accion Qwen2 MoE disperso con flow matching |
| Parametros totales | 6.375.907.511 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LingBot-VLA 2.0 descrita por el autor: un backbone de visión y lenguaje Qwen3-VL-4B acoplado a un experto de acción basado en Qwen2 con mezcla dispersa de expertos (sparse MoE). El experto de acción genera bloques de acciones («action chunks») mediante flow matching sobre un espacio canónico unificado de estado y acción de 55 dimensiones, lo que permite una política «cross-embodiment» con entradas de observación heterogéneas. En esta variante concreta, la observación incluye un vector de estado de forma `(8,)` y tres imágenes RGB de 3×224×224 tomadas por las cámaras `top`, `wrist_left` y `wrist_right`; la salida es un vector de acción de forma `(8,)`.

El ajuste fino se realizó sobre el conjunto de datos `felsager/isaac_nist_v6_3` (13.050 episodios, 4.172.695 fotogramas, 30 FPS) con cinco tareas de ensamblaje: engranaje pequeño, clavija redonda grande, clavija cuadrada grande, engranaje grande y engranaje mediano. La configuración registrada en la model card es de 60.000 pasos, batch de 8, optimizador AdamW, LR 1e-5, semilla 0 y LeRobot 0.6.2. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de bloques de acción para robots manipuladores en bucle cerrado a partir de observaciones visuales y de estado.
- Política viso-lenguaje-acción: integra descripción de tarea en lenguaje natural (`--task="assemble the small gear"`) junto con imágenes y estado del robot.
- Control específico para el robot `ur5e_hand_e` con tres cámaras (superior y dos de muñeca).
- Soporte de imitación aprendizaje (imitation learning): entrenamiento y despliegue dentro de LeRobot con `lerobot-train` y `lerobot-rollout`.
- Ejecución de tareas de ensamblaje mecánico de precisión (engranajes y clavijas NIST).
- Capacidades de razonamiento general propias del backbone Qwen3-VL (no documentadas específicamente en este checkpoint).
- Soporte de tool calling, agentes, multilingüismo y modo de razonamiento explícito: no disponible en este checkpoint.

## Casos de uso
- Ensamblaje automatizado de engranajes y clavijas en línea de producción: el modelo predice bloques de acción de 8 dimensiones a partir de tres vistas de cámara y el estado articular, permitiendo controlar un UR5e en la tarea de insertar piezas NIST sin reentrenamiento adicional.
- Investigación en aprendizaje por imitación vídeo-acción: sirve como referencia reproducible para comparar metodologías VLA (Qwen3-VL + experto MoE con flow matching) frente a otras políticas sobre el mismo dataset `isaac_nist_v6_3`.
- Prototipado de células de ensamblaje en simulación Isaac: el dataset de entrenamiento proviene de Isaac, por lo que el modelo es adecuado para transferir políticas simuladas a un UR5e real antes de ampliar a tareas más complejas.
- Benchmark interno de ensamblaje robótico: dado que las tareas coinciden con las del conjunto NIST, se puede emplear como línea base para evaluar políticas propias en la misma categoría de tareas.
- Desarrollo de pipelines LeRobot: el checkpoint ejemplifica el flujo `lerobot-train` / `lerobot-rollout` para robot de 7 ejes con mano, útil como plantilla de configuración de cámaras, observaciones y acciones.
- Ajuste fino posterior a otras tareas de ensamblaje: partir de este checkpoint o del base (`lerobot/lingbot_vla_v2_base`) acelera la especialización a nuevas piezas o cambios de utillaje con pocos episodios adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: «No evaluation results have been provided for this policy yet».

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del orden de magnitud, 6,38 mil millones de parámetros en fp16 suponen alrededor de 12,8 GB de pesos, y en bf16 con overhead de activaciones y visión, entre 16 y 24 GB es un rango razonable, pero no está confirmado por el autor.
- GPU recomendadas: no disponible. Por tamaño de parámetros, cabría esperar viabilidad en GPUs de 24 GB (RTX 3090/4090, L4) y holgura en A100 40/80 GB, H100 o L40S; ninguno de estos datos está confirmado en la documentación.
- ¿Cabe en GPU de consumo?: no disponible de forma explícita; el tamaño del repositorio (25,5 GB) sugiere que la inferencia en fp16/bf16 sería ajustada en GPUs de 24 GB.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para ajuste fino). El resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se han documentado comparativas con otras políticas VLA del ecosistema LeRobot (p. ex. otras variantes de lingbot_vla_v2 u otras políticas de ensamblaje) en la información proporcionada.

## Limitaciones y advertencias
- Sin evaluación: no existen resultados de éxito de tarea publicados, por lo que el rendimiento real en el UR5e no está verificado.
- Especialización estrecha: entrenado únicamente para cinco tareas de ensamblaje NIST (engranajes y clavijas) con un robot y configuración de cámaras concretos (`ur5e_hand_e`, `top`, `wrist_left`, `wrist_right`). Cambios en la disposición de cámaras, el robot o los objetos requieren reentrenamiento.
- Dependencia del entorno de simulación: el dataset de entrenamiento proviene de Isaac (`felsager/isaac_nist_v6_3`); puede existir brecha sim-a-real no cuantificada.
- Riesgo de alucinación de acciones: como política predictiva, no dispone de mecanismos de verificación de seguridad; en producción debe combinarse con límites de par, paradas de emergencia y supervisión.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados; el único texto de tarea explícito aparece en inglés.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base subyacentes (Qwen3-VL-4B y Qwen2) y del dataset de entrenamiento.
- Modelo de autor individual con 0 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/felsager/lingbot_nist_v6_3_bs16_60k
- Modelo base: https://huggingface.co/lerobot/lingbot_vla_v2_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v6_3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v6_3
- Repositorio LingBot-VLA 2.0: https://github.com/Robbyant/lingbot-vla-v2
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guía LeRobot lingbot_vla_v2: https://huggingface.co/docs/lerobot/main/en/lingbot_vla_v2
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de política: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
