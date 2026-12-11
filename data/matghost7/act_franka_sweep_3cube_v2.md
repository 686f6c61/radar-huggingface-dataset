# Matghost7/act_franka_sweep_3cube_v2

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para control robótico que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. Este repositorio concreto, `Matghost7/act_franka_sweep_3cube_v2`, es una política entrenada con LeRobot sobre un robot Franka Panda en modo cinestésico para la tarea "Sweep the three cubes" (barrer tres cubos).

El modelo consume el estado del robot (vector de 16 dimensiones) y tres flujos visuales (cámara general, cámara de muñeca y mapa de profundidad de muñeca) a resolución 270×480, y produce un vector de acción de 16 dimensiones. Con 51.689.104 parámetros, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robot real.

Es relevante como ejemplo reproducible de política de imitación entrenada con el stack LeRobot, útil para quienes trabajan en manipulación robótica con datos teleoperados y quieren evaluar o reutilizar el pipeline ACT. La model card no reporta resultados de evaluación en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.689.104 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación secuencial no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice chunks de acciones de longitud fija en lugar de acciones paso a paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política incorpora un codificador visual que procesa tres cámaras (`overview`, `wrist`, `wrist_depth`) a 270×480 píxeles, junto con el estado propioceptivo del robot (16 dimensiones), y un decodificador que emite un vector de acción de 16 dimensiones.

El entrenamiento se realizó sobre el dataset `Matghost7/franka_sweep_3cube_wristdepth_merged_v2`, compuesto por 76 episodios y 21.276 frames a 10 FPS, con la tarea "Sweep the three cubes". La configuración reportada incluye 86.000 pasos de entrenamiento, batch size de 16, optimizador AdamW, learning rate de 1e-5, semilla 1000 y LeRobot 0.6.2. No se documenta el uso de RLHF, DPO ni innovaciones adicionales más allá del propio método ACT.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 16 dimensiones para un Franka Panda en modo cinestésico.
- Percepción multimodal: procesa dos cámaras RGB y un mapa de profundidad de muñeca, además del estado propioceptivo.
- Predicción de chunks de acción: emite secuencias cortas de acciones coherentes temporalmente.
- Ejecución de una tarea específica: "Sweep the three cubes".
- Aprendizaje por imitación a partir de datos teleoperados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como baseline reproducible de ACT sobre Franka Panda para comparar variantes de arquitectura o datasets.
- Automatización de tareas de barrido en laboratorio: desplegar la política en un Franka Panda para ejecutar la tarea "Sweep the three cubes" con las tres cámaras configuradas.
- Evaluación de percepción con profundidad: analizar cómo el flujo `wrist_depth` contribuye al éxito en tareas de contacto, comparándolo con políticas que solo usan RGB.
- Generación de datos sintéticos o aumentados: usar la política como generador de trayectorias para ampliar datasets de manipulación.
- Docencia y formación en robótica: ejemplo didáctico del flujo completo LeRobot (grabación, entrenamiento y rollout) con una tarea acotada.
- Benchmark interno de hardware robótico: medir latencia y tasa de éxito en un setup concreto de Franka Panda y cámaras OpenCV.
- Reentrenamiento con fine-tuning: adaptar la política a variantes de la tarea (otros objetos, posiciones o iluminación) partiendo de estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y tres flujos de 270×480, el uso de memoria es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para el codificador visual; una RTX 3060 o superior es razonable, aunque no se documenta.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs consumer modernas, dado el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con `--policy.path=Matghost7/act_franka_sweep_3cube_v2`; requiere robot `franka_panda_kinesthetic` y cámaras configuradas con los nombres de observación del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_franka_sweep_3cube_v2 (este) | 51,7 M | no aplica | Barrido de tres cubos en Franka Panda | no disponible | Hugging Face |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Tareas de manipulación diversas | variable | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | Manipulación por imitación | variable | Hugging Face |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | limitado | Manipulación generalista | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para esta política concreta.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay evidencia reportada de tasa de éxito en robot real.
- Tarea altamente específica: entrenada solo para "Sweep the three cubes"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del setup: requiere exactamente las tres cámaras (`overview`, `wrist`, `wrist_depth`) con los nombres y resoluciones de observación del modelo.
- Dataset pequeño: 76 episodios y 21.276 frames, lo que limita la robustez ante variaciones de iluminación, posiciones u objetos.
- Licencia no especificada: no se puede confirmar el uso comercial; la model card marca la licencia como "More Information Needed".
- Riesgo de sobreajuste al entorno de grabación y al robot concreto.
- No apta para tareas de lenguaje, razonamiento o generación de texto.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo esperable en políticas de imitación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Matghost7/act_franka_sweep_3cube_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Matghost7/franka_sweep_3cube_wristdepth_merged_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Matghost7/franka_sweep_3cube_wristdepth_merged_v2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
