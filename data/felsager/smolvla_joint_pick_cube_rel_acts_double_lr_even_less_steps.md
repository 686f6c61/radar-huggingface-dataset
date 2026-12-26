# felsager/smolvla_joint_pick_cube_rel_acts_double_lr_even_less_steps

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto para robótica, desarrollado en el ecosistema LeRobot de Hugging Face y publicado en el paper arXiv:2506.01844. Este repositorio concreto, `felsager/smolvla_joint_pick_cube_rel_acts_double_lr_even_less_steps`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por el usuario felsager para una tarea muy específica: recoger cubos de cuatro colores (azul, amarillo, verde y rojo) con un brazo UR5e equipado con mano `ur5e_hand_e`.

El modelo consume el estado articular del robot (vector de 10 dimensiones) junto con tres vistas de cámara de 480x640 píxeles (`top`, `wrist` y `empty_camera_0`) y produce un vector de acción continuo de 10 dimensiones a 30 FPS. Con 450 millones de parámetros totales, está pensado para despliegue en hardware de consumo y flujos de imitación end-to-end con LeRobot 0.6.2.

Su relevancia es doble: por un lado, demuestra el flujo completo de ajuste fino de un VLA sobre un dataset propio (`felsager/vla_cubes_v4`, 1000 episodios y 239.640 fotogramas); por otro, sirve como referencia reproducible de hiperparámetros (30.000 pasos, batch 128, learning rate 0,002) para tareas de pick-and-place en robots industriales de sobremesa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA, family de transformers con módulo de acción; detalles internos de capas no disponibles |
| Parámetros totales | 450.046.176 (~450 M) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrada en inglés en las tareas de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; librería `lerobot` |

Especificaciones de E/S del modelo:

| Feature | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | `(10,)` |
| `observation.images.top` | VISUAL | `(3, 480, 640)` |
| `observation.images.wrist` | VISUAL | `(3, 480, 640)` |
| `observation.images.empty_camera_0` | VISUAL | `(3, 480, 640)` |
| `action` | ACTION | `(10,)` |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-acción que combina codificación visual y de instrucción lingüística con un módulo generador de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844. La model card no detalla el número de capas, dimensión de atención ni si el codificador visual es un ViT concreto; la información disponible solo indica que se trata de un VLA compacto orientado a inferencia en hardware de consumo.

El ajuste fino parte de `lerobot/smolvla_base` y se realizó con LeRobot 0.6.2 sobre el dataset `felsager/vla_cubes_v4`: 1000 episodios, 239.640 fotogramas a 30 FPS, con cuatro instrucciones en inglés ("pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube."). La configuración de entrenamiento fue: 30.000 pasos, batch de 128, optimizador AdamW, learning rate 0,002, semilla 0. El nombre del repo ("joint_pick", "rel_acts", "double_lr", "even_less_steps") sugiere acciones relativas y un ajuste de la tasa de aprendizaje respecto a ejecuciones previas, pero la model card no documenta modificaciones adicionales ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas continuas de 10 dimensiones para un robot `ur5e_hand_e` a partir de observaciones multimodales.
- Comprensión de instrucciones en inglés muy acotadas: "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube.".
- Fusión de tres flujos visuales simultáneos (cámara superior, cámara de muñeca y una tercera vista `empty_camera_0`).
- Política de imitación entrenada en modalidad end-to-end (observaciones -> acción), sin planificación simbólica explícita.
- Compatible con el ecosistema LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para continuar el ajuste.
- No dispone de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio o generación de texto libre.

## Casos de uso

- Recoger cubos de colores en laboratorio: el modelo ejecuta la política entrenada sobre `ur5e_hand_e` con las tres cámaras configuradas, reproduciendo la tarea de pick-and-place exacta del dataset.
- Banco de pruebas de imitación robótica: sirve como referencia reproducible de hiperparámetros (30.000 pasos, LR 0,002, batch 128) para comparar configuraciones alternativas del ajuste fino de SmolVLA.
- Generación de datos sintéticos para evaluación: ejecutando el modelo con `lerobot-rollout` se pueden grabar trayectorias adicionales para analizar cobertura y fallos por color de cubo.
- Estudio de sensibilidad a instrucciones: permite medir si el modelo responde de forma diferenciada a las cuatro instrucciones de color y si confunde objetivos bajo cambios de iluminación o distracciones.
- Integración en pipelines de robotic learning con LeRobot: el formato safetensors y la estructura de observaciones son directamente consumibles por `lerobot-rollout`, facilitando su uso en experimentos automatizados.
- Docencia y demostraciones de VLA compactos: con 450 M de parámetros, el modelo es un candidato para entornos de formación donde se requiere ejecutar un VLA en hardware asequible sin infraestructura de clúster.
- Continuación del ajuste fino: como checkpoint derivado de `lerobot/smolvla_base`, permite aplicar `lerobot-train` sobre el propio repositorio para nuevas variantes de tarea o de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no existen resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros en `safetensors` (sin cuantización documentada), una estimación aproximada en precisión FP16 sería de ~1 GB de pesos, pero la model card no la cifra.
- GPU recomendadas: no disponible. La descripción de SmolVLA indica que el diseño busca despliegue en hardware de consumo, sin enumerar modelos concretos.
- ¿Cabe en GPU de consumo? La información disponible apunta a que el diseño de SmolVLA está orientado a hardware de consumo, pero no se especifica qué tarjetas concretas han sido validadas con este checkpoint.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=felsager/smolvla_joint_pick_cube_rel_acts_double_lr_even_less_steps`; también es posible reanudar el entrenamiento con `lerobot-train`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un VLA de robótica).
- Latencia y throughput: no disponible. La información solo indica que el dataset de entrenamiento y las inferencias operan a 30 FPS, sin métricas de latencia por paso en el modelo.
- Tamaño del repositorio: 4,0 GB, dato relevante para planificar almacenamiento y descarga del checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/E-S | Licencia | Disponibilidad |
|---|---|---|---|---|
| `felsager/smolvla_joint_pick_cube_rel_acts_double_lr_even_less_steps` | 450 M | 3 cámaras 480x640 + estado (10,) -> acción (10,) | apache-2.0 | Hub de Hugging Face, 16 descargas |
| `lerobot/smolvla_base` | no disponible en esta ficha (modelo base de SmolVLA) | no disponible | no disponible en esta ficha | Hub de Hugging Face, base para este ajuste |
| Otros modelos de la familia SmolVLA ajustados por usuarios | no disponible | no disponible | apache-2.0 (según este repo; no verificado para terceros) | Hub de Hugging Face |
| Otros VLA de robótica de código abierto (p. ej. familias de VLA basadas en transformers) | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a los datos presentes en la información proporcionada; no se dispone de resultados de benchmarks comparativos ni de fichas de alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. El modelo está entrenado con solo cuatro instrucciones de color, por lo que su comportamiento fuera de ese repertorio no está caracterizado.
- Riesgo de alucinación / ejecución errónea: sin evaluación en robot real publicada, no se conoce la tasa de éxito por tarea ni la frecuencia de fallos en la política.
- Limitaciones de contexto e idioma: las instrucciones son únicamente en inglés y en formato muy restringido; no hay soporte multilingüe documentado. El modelo no es de texto generalista.
- Requisitos de observación: el modelo espera exactamente tres claves visuales (`top`, `wrist`, `empty_camera_0`) a 480x640 y 30 FPS, más un vector de estado de 10 dimensiones. Cambiar cámaras, resolución o robot invalida la política.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero debe conservarse el aviso de licencia y citar el método y a LeRobot.
- Caveats de producción: la model card indica que `--strategy.type=base` en `lerobot-rollout` no graba episodios y que sin `--duration` la política se ejecuta indefinidamente. Antes de producción conviene validar el comportamiento en el robot objetivo y añadir supervisión de seguridad.
- El nombre del repositorio refleja ajustes experimentales ("double_lr", "even_less_steps", "rel_acts") que no están documentados con detalle; conviene revisar la configuración de entrenamiento antes de reutilizarlo como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_double_lr_even_less_steps
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Imitación en robots (grabación de datos y entrenamiento): https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
