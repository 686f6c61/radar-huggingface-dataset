# lucazanett/act_plug_insertion_bs_high_01_c50_v07_swap20

## Resumen

`lucazanett/act_plug_insertion_bs_high_01_c50_v07_swap20` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para una tarea robótica concreta de manipulación: coger un cargador e insertarlo en la toma central. El modelo consume el estado articular del robot (18 dimensiones) y dos cámaras RGB de 480x640 (`behind_rgb` y `wrist_rgb`), y produce un vector de acción de 10 dimensiones. No es un modelo de lenguaje: es un controlador visual-motor entrenado sobre 100 episodios teleoperados (72.428 fotogramas a 50 FPS) del dataset `lucazanett/plug_insertion_bs_high_01_clean`.

La relevancia de este tipo de políticas radica en que ACT predice bloques de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad en tareas de precisión como la inserción de conectores. El repositorio ocupa 0,2 GB y contiene 51.633.802 parámetros, un tamaño manejable para inferencia en tiempo real en hardware de consumo. Es un artefacto de investigación reproducible con la versión 0.7.0 de LeRobot, orientado al robot `hrii_panda`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.633.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por horizonte de chunk) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador visual (procesa las dos cámaras RGB) y un decodificador que genera un chunk de acciones futuras en cada paso de inferencia. La entrada de estado es un vector de 18 dimensiones y la salida es un vector de acción de 10 dimensiones. El entrenamiento se realizó con LeRobot 0.7.0 durante 400.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre el dataset `lucazanett/plug_insertion_bs_high_01_clean` (100 episodios, 72.428 fotogramas, 50 FPS, tarea "Pick up the charger and insert it in the middle socket.").

No se dispone de información sobre composición del dataset, aumento de datos, ni si se aplicó algún esquema de regularización o post-entrenamiento. El nombre del repositorio sugiere variantes de configuración (`c50`, `v07`, `swap20`) que no están documentadas en la model card.

## Capacidades

- Control robótico visual-motor para manipulación de precisión (inserción de cargador en toma).
- Predicción de chunks de acción (action chunking) para reducir error compuesto.
- Fusión de dos vistas RGB (`behind_rgb` y `wrist_rgb`) con estado proprioceptivo de 18 dimensiones.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con el robot `hrii_panda`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo de texto ni de imágenes.

## Casos de uso

- Automatización de inserción de conectores en línea de montaje: la política ejecuta la secuencia completa (coger cargador, alinear, insertar en toma central) a partir de observaciones visuales y de estado, adecuada para tareas repetitivas de alta precisión donde el chunking reduce el jitter.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT con LeRobot 0.7.0 para comparar configuraciones (`c50`, `v07`, `swap20`) sobre el mismo dataset.
- Benchmarking de políticas robóticas: el repositorio permite evaluar la transferencia de una política entrenada con 100 episodios a condiciones de laboratorio controladas.
- Prototipado de células de ensamblaje con robot Panda: integrable mediante `lerobot-rollout` en un setup `hrii_panda` con dos cámaras OpenCV a 640x480 y 30 FPS.
- Generación de datos sintéticos de trayectorias: la política puede usarse para rodar episodios y analizar la distribución de acciones producidas antes de desplegar en producción.
- Formación de operarios: el rollout en modo `strategy.type=base` permite visualizar la ejecución de la política sin grabar episodios, útil para demostraciones en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en fp32 el peso ronda los 200 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; el comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (menos de 1 GB en fp32), aunque no hay confirmación del autor.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y `lerobot-train` para reentrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; el dataset se grabó a 50 FPS y el ejemplo de rollout usa cámaras a 30 FPS, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucazanett/act_plug_insertion_bs_high_01_c50_v07_swap20` | 51.633.802 | no aplica | sin evaluación publicada | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | reportado en paper arXiv:2304.13705 | no disponible | paper + código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, pi0) | no disponible | no aplica | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay evidencia reportada de tasa de éxito en el robot real.
- Licencia no especificada en la model card ni en los metadatos del Hub; no se puede asumir uso comercial.
- Entrenada para una única tarea ("Pick up the charger and insert it in the middle socket.") y un único robot (`hrii_panda`); no se garantiza generalización a otras posiciones, objetos o robots.
- Depende de la correspondencia exacta de nombres de cámaras (`behind_rgb`, `wrist_rgb`) y de la shape de observación (18,) y acción (10,).
- El dataset de entrenamiento tiene solo 100 episodios; riesgo de sobreajuste a condiciones de iluminación y posiciones del dataset.
- El nombre del repositorio sugiere configuraciones no documentadas (`c50`, `v07`, `swap20`) cuya semántica no se explica.
- No apta para tareas de lenguaje, visión general ni razonamiento; su uso fuera del pipeline LeRobot no está soportado.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas en el robot si las observaciones se desvían de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/lucazanett/act_plug_insertion_bs_high_01_c50_v07_swap20
- Dataset: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_high_01_clean
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_high_01_clean
