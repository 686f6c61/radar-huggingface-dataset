# lucazanett/act_plug_insertion_adaptive_01_no_force_c50_v07_swap20

## Resumen

La política `act_plug_insertion_adaptive_01_no_force_c50_v07_swap20`, publicada por el usuario lucazanett en Hugging Face, es un modelo de imitación robótica basado en ACT (Action Chunking with Transformers), entrenado con la librería LeRobot para la tarea de inserción adaptativa de un enchufe. El modelo predice fragmentos cortos de acciones (*action chunks*) a partir de observaciones del estado articular y de dos cámaras RGB (una trasera y una de muñeca), en lugar de predecir acciones individuales paso a paso.

El entrenamiento se realizó sobre el dataset `lucazanett/plug_insertion_adaptive_01_clean`, compuesto por 100 episodios y 72.428 fotogramas a 50 FPS, con la instrucción "Pick up the charger and insert it in the middle socket." El repositorio pesa 0,2 GB y contiene 51.628.683 parámetros en formato safetensors, lo que lo hace desplegable en hardware modesto para inferencia robótica.

Es relevante para la comunidad de robótica de código abierto porque ejemplifica un flujo completo de aprendizaje por imitación con LeRobot 0.7.0 sobre un robot Franka Emika Panda (identificado como `hrii_panda`), reproducible mediante los comandos `lerobot-rollout` y `lerobot-train`. No obstante, el modelo no cuenta con resultados de evaluación publicados ni con licencia declarada, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.628.683 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación con ventana de observaciones; chunking de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones futuras (*action chunks*) en lugar de un único paso, lo que reduce el error acumulado de horizonte y mitiga el problema de compuestos de errores en tareas de manipulación fina. El modelo consume dos entradas visuales de resolución `(3, 480, 640)` —cámaras `behind_rgb` y `wrist_rgb`— junto con un vector de estado de dimensión `(12,)`, y produce un vector de acción de dimensión `(11,)`.

El entrenamiento se llevó a cabo con LeRobot 0.7.0 durante 400.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset contiene 100 episodios teleoperados (72.428 fotogramas a 50 FPS) de la tarea de inserción de enchufe. El sufijo `no_force` del nombre sugiere que no se emplean observaciones de fuerza/torsión, aunque el autor no documenta explícitamente esta decisión. No se declara uso de RLHF, DPO ni técnicas de refinamiento posteriores.

## Capacidades

- Generación de acciones robóticas en espacio articular para un robot `hrii_panda` (dimensión de acción 11).
- Política de imitación visual-lenguaje condicionada por una instrucción de tarea ("Pick up the charger and insert it in the middle socket.").
- Procesamiento multimodal de dos cámaras RGB (vista trasera y de muñeca) a 480x640.
- Predicción por *action chunks* para mayor robustez en manipulación de precisión.
- Integración nativa con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, ni razonamiento multi-paso simbólico, ni capacidades de lenguaje natural generativo.

## Casos de uso

- **Automatización de inserción de conectores en línea de montaje**: el modelo puede ejecutar la tarea de recoger un cargador e insertarlo en la toma central usando las dos cámaras RGB, adecuado por su entrenamiento específico en esa tarea y su capacidad de predecir chunks de acción que suavizan el control.
- **Investigación en aprendizaje por imitación**: sirve como referencia reproducible para comparar variantes de ACT (por ejemplo, con y sin observaciones de fuerza) sobre el mismo dataset de 100 episodios, gracias a los comandos de entrenamiento documentados con LeRobot.
- **Prototipado de políticas de manipulación con Franka Panda**: el modelo se puede desplegar directamente con `lerobot-rollout` sobre un `hrii_panda` calibrado con las cámaras configuradas a 640x480 y 30 FPS, lo que acelera la validación de pipelines de hardware.
- **Evaluación de robustez a cambios de posición/iluminación**: al ser una política visual pura, permite estudiar la sensibilidad del modelo a distractores y variaciones de escena en experimentos controlados.
- **Generación de datos sintéticos de fallo**: ejecutando la política en bucle con `--duration` corto se pueden recolectar trayectorias con éxito y error para análisis de modos de fallo en inserción de precisión.
- **Punto de partida para *fine-tuning* en tareas de inserción**: los pesos preentrenados (51,6 M parámetros, safetensors) se pueden reentrenar con `lerobot-train` sobre datasets propios de inserción de conectores, reduciendo el coste frente a entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito por tarea, número de ensayos ni comparativas con otras políticas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con 51,6 M parámetros y dos entradas de imagen de 480x640, la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos; el tamaño del repo (0,2 GB) respalda esta estimación.
- **GPU recomendadas**: no documentadas por el autor. Por tamaño del modelo, cualquier GPU con al menos 4-8 GB de VRAM es suficiente; para entrenamiento con 400.000 pasos se recomienda una GPU con CUDA (el comando de entrenamiento usa `--policy.device=cuda`).
- **Cabida en consumer GPU**: sí, previsiblemente en GTX 1660, RTX 3060, RTX 4090 o superiores; no hay cifras oficiales de consumo.
- **Opciones de despliegue**: `lerobot-rollout` (integrado en LeRobot 0.7.0) con `--policy.path`; el modelo también se puede cargar desde Python mediante la API de LeRobot.
- **Latencia y throughput estimados**: no disponibles; el rollout de ejemplo usa cámaras a 30 FPS y una duración de 60 segundos, pero no se reportan métricas de latencia por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otras políticas ACT comparables ni a modelos alternativos de la misma tarea (inserción de enchufe). Como referencia interna del ecosistema, se podría comparar con otras políticas de LeRobot (por ejemplo, variantes de ACT o Diffusion Policy) del mismo autor entrenadas sobre el mismo dataset, pero no se dispone de datos de esas variantes en la información aportada.

## Limitaciones y advertencias

- **Sin resultados de evaluación**: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- **Dominio muy estrecho**: el modelo está entrenado exclusivamente para "Pick up the charger and insert it in the middle socket" sobre un robot `hrii_panda` con dos cámaras concretas; no generaliza a otras tareas ni a otras configuraciones de cámara sin reentrenamiento.
- **Sin observaciones de fuerza**: el nombre del modelo (`no_force`) sugiere que no se usa información de fuerza/torsión, lo que puede limitar la robustez en contactos ricos o inserción con tolerancias ajustadas.
- **Riesgo de alucinación motriz**: como toda política de imitación, puede producir acciones fuera de distribución ante escenas no vistas, sin señal de confianza explícita.
- **Licencia no declarada**: no se ha especificado licencia, por lo que el uso comercial queda sujeto a la interpretación por defecto y a posibles derechos del autor; se recomienda contactar con lucazanett antes de uso comercial.
- **Requisitos de hardware específicos**: las cámaras deben montarse y calibrarse con los nombres de observación exactos (`observation.images.behind_rgb`, `observation.images.wrist_rgb`) y dimensiones 640x480; cualquier desviación requiere adaptar el pipeline.
- **Caveat de versión**: entrenado con LeRobot 0.7.0; versiones posteriores pueden cambiar la API de `lerobot-rollout` y la carga de checkpoints.
- **Sesgos**: no disponibles (no aplica en el sentido habitual de sesgos sociales; el modelo no genera lenguaje natural).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_plug_insertion_adaptive_01_no_force_c50_v07_swap20
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_adaptive_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_adaptive_01_clean
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de aprendizaje por imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
