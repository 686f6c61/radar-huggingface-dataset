# Ishaan-codes11/diffusion_combo11_rgb_only-ema

## Resumen

`diffusion_combo11_rgb_only-ema` es una política de imitación para robótica basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face por el usuario Ishaan-codes11. El modelo resuelve una tarea concreta de manipulación visuomotora: coger una taza de cristal y colocarla en una zona roja, usando como entrada el estado articular del robot y dos cámaras RGB (frontal y de muñeca).

A diferencia de un modelo de lenguaje, se trata de un modelo de acción: recibe observaciones del robot (vector de estado de 6 dimensiones e imágenes de 480x640) y genera trayectorias de acción de 6 dimensiones mediante un proceso de difusión. Su relevancia es acotada: es un experimento reproducible de aprendizaje por imitación con 50 episodios y 14.235 fotogramas a 30 FPS, útil como referencia para quien quiera evaluar Diffusion Policy en tareas de contacto con objetos frágiles.

El checkpoint tiene 277,8 millones de parámetros en safetensors (1,1 GB de repositorio), licencia Apache 2.0 y está pensado para ejecutarse sobre un robot `so_follower` con LeRobot 0.6.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 277.840.246 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | front, wrist |
| Entrada observation.state | STATE, shape (6,) |
| Entrada observation.images.front | VISUAL, shape (3, 480, 640) |
| Entrada observation.images.wrist | VISUAL, shape (3, 480, 640) |
| Salida action | ACTION, shape (6,) |
| Dataset de entrenamiento | Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210 |
| Episodios / fotogramas | 50 episodios, 14.235 fotogramas a 30 FPS |
| Pasos de entrenamiento | 30.000 |
| Batch size | 8 |
| Optimizador | Adam |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

El modelo sigue el enfoque Diffusion Policy (paper arXiv:2303.04137), que formula el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multi-paso suavizadas, lo que mejora el rendimiento en tareas de manipulación con contacto físico rico. La entrada combina el estado articular del robot (vector de 6 componentes) con dos imágenes RGB de 480x640 (cámara frontal y de muñeca), y la salida es un vector de acción de 6 componentes.

El entrenamiento se realizó con LeRobot 0.6.2 sobre 50 episodios y 14.235 fotogramas a 30 FPS de la tarea "Pick up the glass cup and place it in the red area." durante 30.000 pasos con batch size 8, optimizador Adam, learning rate 0,0001 y semilla 1000. El sufijo `-ema` indica que los pesos publicados corresponden a la media móvil exponencial (EMA) del entrenamiento. No se detalla en la información disponible la composición interna del dataset, el número exacto de tokens (no aplica) ni si hubo fases de refinamiento adicionales.

## Capacidades

- Generación de trayectorias de acción multi-paso para control visuomotor continuo.
- Manipulación de objetos frágiles en tareas de pick-and-place (taza de cristal a zona roja).
- Fusión de observaciones multimodales: estado articular (6,) más dos vistas RGB de 480x640.
- Control en bucle cerrado a 30 FPS sobre robot `so_follower`.
- Ejecución de una única tarea entrenada; no es un modelo generalista de propósito múltiple.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión semántica general ni audio.

## Casos de uso

- Investigación en aprendizaje por imitación: replicar el pipeline de Diffusion Policy con LeRobot para validar resultados en tareas de contacto, usando este checkpoint como línea base reproducible.
- Automatización de pick-and-place en laboratorio: ejecutar la política sobre un `so_follower` real con las cámaras calibradas para mover tazas de cristal a una zona marcada en rojo.
- Benchmark de manipulación con objetos frágiles: servir como referencia para comparar políticas de imitación en tareas donde el control de fuerza y la suavidad de la trayectoria son críticos.
- Evaluación de estrategias de rollout: usar `lerobot-rollout --strategy.type=base` para medir tiempos de ejecución y comportamiento sin grabar episodios adicionales.
- Reentrenamiento y ajuste fino: partir de este checkpoint o del mismo dataset para probar cambios de hiperparámetros (learning rate, batch size, pasos) y comparar tasas de éxito.
- Docencia y formación en robótica: ejemplo didáctico completo de extremo a extremo (grabación de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) en un caso real con dos cámaras.
- Prototipado de sistemas de manipulación doméstica: base para experimentar con tareas similares (recoger y colocar objetos) antes de escalar a datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 277,8 millones de parámetros en safetensors y 1,1 GB de repositorio, se estima que el modelo cabe holgadamente en GPUs de consumo (órdenes de 2-4 GB en precisión completa, menos en fp16), aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente; el entrenamiento con `--policy.device=cuda` sugiere uso de GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La política está entrenada para operar a 30 FPS sobre el robot `so_follower`, lo que fija la cadencia de control esperada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_combo11_rgb_only-ema | 277,8 M | Estado (6,) + 2 imagenes 480x640 | Sin evaluacion publicada | Apache 2.0 | Hugging Face (7 descargas) |
| Diffusion Policy (paper original, 2303.04137) | no disponible | Configurable segun tarea | Resultados reportados en el paper | no disponible | Paper y codigo de referencia |
| Otras politicas LeRobot (p. ej. ACT) | no disponible | Configurable | no disponible | Apache 2.0 (segun LeRobot) | Hugging Face |

No se dispone de datos comparativos cuantitativos entre este checkpoint y alternativas concretas en la información proporcionada. La comparación se limita a categorías generales: Diffusion Policy frente a otros métodos de imitación disponibles en LeRobot (como ACT), sin cifras de éxito publicadas para este modelo.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real; la tasa de éxito es desconocida.
- Entrenado con solo 50 episodios y 14.235 fotogramas para una única tarea ("Pick up the glass cup and place it in the red area."), por lo que la generalización a otras tareas, objetos o posiciones es muy limitada.
- Depende de la configuración exacta de cámaras (`front`, `wrist`) y del robot `so_follower`; cambios de calibración, iluminación o disposición física pueden degradar el rendimiento.
- El modelo no es un modelo de lenguaje ni tiene capacidades multilingües, de razonamiento simbólico o de tool calling.
- Riesgo de sobreajuste al dataset de entrenamiento y de fallos en condiciones fuera de distribución (objetos distintos, distracciones, nueva iluminación).
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías de rendimiento ni soporte del autor.
- Solo 7 descargas y 0 likes en el Hub: es un experimento reciente (creado en diciembre de 2026) sin validación comunitaria.
- No se especifican sesgos conocidos ni restricciones adicionales más allá de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/diffusion_combo11_rgb_only-ema
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
