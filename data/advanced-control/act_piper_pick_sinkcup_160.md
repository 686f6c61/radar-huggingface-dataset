# advanced-control/act_piper_pick_sinkcup_160

## Resumen

`advanced-control/act_piper_pick_sinkcup_160` es una política de imitación basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario advanced-control dentro del ecosistema LeRobot de Hugging Face, y está entrenada específicamente para una tarea de manipulación robótica: recoger un objeto tipo "sinkcup" con el robot Piper.

La política consume el estado del robot (7 dimensiones) y tres cámaras RGB de 360x640 píxeles, y produce una acción de 7 dimensiones. Se entrenó con 160 episodios teleoperados (85.018 fotogramas a 15 FPS) durante 100.000 pasos con AdamW y una tasa de aprendizaje de 1e-5. El repositorio ocupa 0,2 GB y contiene 51,67 millones de parámetros.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de robótica aplicada listo para ejecutarse con `lerobot-rollout` sobre hardware Piper. Es útil como referencia reproducible de un pipeline completo de imitación (dataset, entrenamiento y despliegue) y como punto de partida para ajustar políticas ACT en tareas de pick-and-place.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), imitación con codificador visual y transformer |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación definida por la configuración de ACT, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual con un transformer que predice un chunk de acciones futuras en cada paso de inferencia, lo que reduce el error de acumulación típico de políticas paso a paso. La política recibe `observation.state` (vector de 7 dimensiones) y tres imágenes RGB de 360x640 (`camera_hand`, `camera_chest`, `camera_top`), y emite una acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pick_sinkcup_160`: 160 episodios, 85.018 fotogramas a 15 FPS, tarea etiquetada como "task". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones multimodales (estado + tres cámaras).
- Aprendizaje por imitación de una tarea concreta de manipulación (pick de "sinkcup" con robot Piper).
- Predicción por chunks de acción, lo que aporta estabilidad en ejecución continua.
- Entrada visual multi-cámara (mano, pecho y vista superior).
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Recogida automatizada de objetos en línea de laboratorio: la política ejecuta la tarea de pick sobre el objeto sinkcup usando las tres cámaras como entrada, adecuada porque fue entrenada exactamente con esa configuración de sensores y robot.
- Punto de partida para fine-tuning en tareas de pick-and-place: el checkpoint sirve como inicialización para reentrenar con nuevos objetos o posiciones usando `lerobot-train` y un dataset propio.
- Validación de pipelines de imitación en robótica: permite reproducir de extremo a extremo el flujo dataset → entrenamiento → despliegue con LeRobot 0.6.1.
- Benchmark interno de hardware Piper: al estar entrenada para ese robot y esas cámaras, sirve para medir latencia y fiabilidad del stack de control antes de pasar a tareas más complejas.
- Demostración educativa de ACT: el repositorio incluye comandos de rollout y entrenamiento que facilitan usarlo como ejemplo docente de políticas con chunking de acciones.
- Base para comparativas de métodos de imitación: al ser un checkpoint público con licencia Apache 2.0 y configuración documentada, se puede contrastar frente a otras políticas ACT o Diffusion Policy en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors y tres cámaras de 360x640, el checkpoint cabe holgadamente en GPUs consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, sin modelo de GPU especificado.
- Compatibilidad con GPU consumer: previsiblemente sí (el tamaño del repo es de 0,2 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=advanced-control/act_piper_pick_sinkcup_160`; el entrenamiento se hace con `lerobot-train`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput: no disponibles. La tasa de captura del dataset es de 15 FPS, pero no se reporta latencia de inferencia en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pick_sinkcup_160 | 51,67 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable | no disponible | variable, generalmente sin evaluación pública | variable | Hugging Face |
| Diffusion Policy (referencia habitual en imitación robótica) | no disponible | no disponible | no disponible | variable | repositorios académicos |
| Modelos comparables de la misma tarea (pick sinkcup con Piper) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 160 episodios de una única tarea, la política puede sobreajustarse a posiciones, iluminación y disposición de objetos vistas en el dataset.
- Riesgo de fallo en ejecución: sin evaluación en robot real publicada, no hay evidencia de tasa de éxito ni de robustez ante perturbaciones.
- Limitaciones de contexto e idioma: no aplica en el sentido de LLM; la política no procesa lenguaje, solo estado y visión.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; no obstante, la idoneidad para producción depende de validar la política en el robot destino.
- Caveats para producción: requiere que los nombres y resoluciones de cámara coincidan exactamente con los de entrenamiento (`camera_hand`, `camera_chest`, `camera_top`, 360x640) y que el robot sea compatible con la configuración Piper usada; el campo `task` del dataset está etiquetado genéricamente como "task", lo que puede afectar a la reutilización directa.
- El repositorio no incluye demo visual ni resultados de evaluación; la model card mantiene las plantillas sin rellenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pick_sinkcup_160
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pick_sinkcup_160
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pick_sinkcup_160
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
