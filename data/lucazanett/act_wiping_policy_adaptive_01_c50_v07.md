# lucazanett/act_wiping_policy_adaptive_01_c50_v07

## Resumen

`act_wiping_policy_adaptive_01_c50_v07` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicada por el usuario lucazanett en Hugging Face dentro del ecosistema LeRobot. El modelo aprende a partir de datos de teleoperación y predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación real.

La política está especializada en una única tarea: limpiar una pizarra blanca ("Wipe the white board clean."). Se entrenó sobre el dataset `lucazanett/wiping_policy_adaptive_01`, con 101 episodios y 157.375 fotogramas a 50 FPS, y se ejecuta sobre un robot `hrii_panda` con dos cámaras RGB (`behind_rgb` y `wrist_rgb`). El checkpoint ocupa 0,2 GB y contiene 51.634.827 parámetros.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de políticas visuomotoras con LeRobot 0.7.0, útil para quienes quieran replicar el flujo completo (grabación de datos, entrenamiento con ACT, despliegue con `lerobot-rollout`) o adaptarlo a otras tareas de limpieza y manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.634.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política visuomotora) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | hrii_panda |
| Camaras de entrada | behind_rgb, wrist_rgb (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (18,) |
| Salida de accion | action, shape (11,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en un transformer que codifica observaciones visuales y de estado del robot y decodifica secuencias de acciones (chunks) de forma autorregresiva. En lugar de predecir una sola acción por paso, el modelo genera un bloque de acciones futuras, lo que mitiga el sesgo de compounding error típico de las políticas paso a paso. La implementación procede del artículo "Action Chunking with Transformers" (arXiv:2304.13705) y se integra en LeRobot.

El entrenamiento se realizó con LeRobot 0.7.0 durante 400.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. Los datos provienen del dataset `lucazanett/wiping_policy_adaptive_01`: 101 episodios, 157.375 fotogramas a 50 FPS, todos correspondientes a la tarea "Wipe the white board clean.". No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Generación de comandos de acción de 11 dimensiones a partir de observaciones de estado (18 dimensiones) y dos vistas RGB.
- Control visuomotor para una tarea concreta de limpieza de pizarra blanca.
- Predicción por chunks de acciones, lo que permite ejecutar trayectorias más estables que políticas de un solo paso.
- Integración nativa con el pipeline de LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, visión general ni audio; las cámaras son únicamente entradas sensoriales para la política.

## Casos de uso

- Limpieza automatizada de pizarras blancas en entornos de laboratorio o aula: la política ejecuta la tarea directamente sobre un `hrii_panda` con las dos cámaras configuradas, usando `lerobot-rollout` con `--task="Wipe the white board clean."`.
- Replicación de experimentos de imitación con ACT: sirve como referencia para comparar hiperparámetros (400k pasos, batch 8, lr 1e-5) frente a otros checkpoints del mismo dataset.
- Base para fine-tuning en tareas de limpieza relacionadas: al estar entrenada sobre 101 episodios y 157k fotogramas, es un punto de partida razonable para adaptar la política a superficies o utensilios similares.
- Validación de pipelines de datos robóticos: el dataset asociado y el checkpoint permiten comprobar el flujo completo de LeRobot (visualización del dataset, entrenamiento, rollout) antes de invertir en datos propios.
- Evaluación de robustez visuomotora: útil para estudiar cómo se comporta una política ACT ante cambios de iluminación, posiciones de la pizarra o distractores, siempre que se documenten los resultados.
- Integración en demos de robótica educativa: el tamaño reducido (0,2 GB) y la dependencia exclusiva de LeRobot facilitan su despliegue en talleres y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y dos imágenes de 480x640, el consumo es moderado y cabe con holgura en GPUs de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060 o superiores) por el tamaño del modelo, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y entrenamiento con `lerobot-train`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El dataset se grabó a 50 FPS, pero no se especifica la frecuencia de inferencia en despliegue.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de ACT ni políticas comparables del mismo dataset o robot.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "Wipe the white board clean." y no se ha evaluado en otras tareas.
- Sin resultados de evaluación publicados: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Licencia no especificada: la model card marca la licencia como "More Information Needed", lo que impide confirmar si el uso comercial está permitido.
- Dependencia del hardware: requiere un robot `hrii_panda` y dos cámaras con los nombres `behind_rgb` y `wrist_rgb`; cualquier cambio en la configuración de sensores invalida la política.
- Sin cuantizaciones documentadas: no se ofrecen versiones GGUF, ONNX ni cuantizadas, lo que limita el despliegue fuera del stack de LeRobot.
- Riesgo de sobreajuste al dataset: con 101 episodios de una única tarea, es esperable una generalización limitada ante cambios de iluminación, posición de la pizarra o presencia de distractores.
- Sin soporte multilingüe ni de texto: no debe emplearse como modelo de lenguaje ni para tareas fuera del control robótico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_adaptive_01_c50_v07
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_adaptive_01
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_adaptive_01
