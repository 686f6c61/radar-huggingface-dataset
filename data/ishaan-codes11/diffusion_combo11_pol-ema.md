# Ishaan-codes11/diffusion_combo11_pol-ema

## Resumen

`diffusion_combo11_pol-ema` es una política de imitación visuomotora basada en Diffusion Policy, entrenada y publicada con LeRobot por el usuario Ishaan-codes11. No es un modelo de lenguaje: es un controlador robótico que recibe el estado articular del robot y tres cámaras (frontal, de muñeca y de polarización) y genera una trayectoria de acción de 6 dimensiones para el brazo `so_follower` (SO-100/SO-101 de bajo coste).

El modelo resuelve una tarea concreta de manipulación: "Pick up the glass cup and place it in the red area". Se entrenó con 50 episodios y 14.235 fotogramas a 30 FPS, durante 30.000 pasos con Adam y una tasa de aprendizaje de 0,0001. Su interés radica en que ejemplifica el flujo completo de imitación robótica en código abierto con LeRobot 0.6.2, incluyendo una cámara de polarización poco habitual en políticas de manipulación.

Los pesos suman unos 292,7 millones de parámetros en formato safetensors (1,2 GB de repositorio), con licencia Apache 2.0. El modelo es de nicho y de bajo uso (12 descargas, 0 likes), sin resultados de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión, implementada en LeRobot) |
| Parámetros totales | 292.717.550 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de la política) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (no procesa lenguaje; la instrucción de tarea es una cadena fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política sigue el método Diffusion Policy (paper arXiv:2303.04137): en lugar de predecir una acción de forma determinista, modela la distribución de trayectorias de acción como un proceso de difusión generativo, produciendo secuencias de acción suaves y multi-paso adecuadas para manipulación con contacto rico. La entrada combina `observation.state` de dimensión 6 con tres imágenes RGB de 480x640 (`front`, `wrist` y `polarization`), y la salida es una acción de dimensión 6. La arquitectura interna concreta (backbone visual, número de pasos de difusión, horizonte de predicción) no está detallada en la model card.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323`: 50 episodios, 14.235 fotogramas a 30 FPS, una única tarea. Configuración: 30.000 pasos, batch size 8, optimizador Adam, learning rate 1e-4, semilla 1000. El sufijo `pol-ema` sugiere que los pesos publicados corresponden a una media móvil exponencial de los parámetros. No se documenta el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Control visuomotor de manipulación robótica: genera trayectorias de acción de 6 dimensiones para el brazo `so_follower`.
- Fusión multimodal de observaciones: estado articular (6 valores) más tres cámaras RGB de 480x640 (frontal, muñeca y polarización).
- Ejecución de una tarea específica de pick-and-place: coger una taza de cristal y colocarla en una zona roja.
- Generación de acciones multi-paso coherentes gracias al muestreo por difusión, adecuado para tareas con contacto.
- No soporta tool calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger una taza de cristal y depositarla en una zona marcada sobre un brazo SO-100/SO-101, útil para validar pipelines de imitación con hardware de bajo coste.
- Investigación en imitación robótica: sirve como referencia reproducible del flujo `lerobot-train` con política de difusión, 50 episodios y 30.000 pasos, para comparar configuraciones de entrenamiento.
- Experimentación con visión por polarización: al incluir una cámara `polarization` junto a frontal y de muñeca, permite estudiar si la información de polarización mejora la manipulación de objetos transparentes como el cristal.
- Evaluación de despliegue con `lerobot-rollout`: el comando documentado permite ejecutar la política en un robot real durante 60 segundos con `--strategy.type=base`, sin grabar episodios, para pruebas rápidas.
- Base para fine-tuning en tareas similares: al ser Apache 2.0 y estar en safetensors, se puede reentrenar con nuevos datasets de pick-and-place sobre el mismo robot y conjunto de cámaras.
- Docencia y formación en robótica de imitación: ejemplo completo de model card con entradas, salidas, configuración de entrenamiento y comandos de inferencia, adecuado para talleres prácticos con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 292,7 millones de parámetros en safetensors (1,2 GB de repositorio), la inferencia en FP32 rondaría los 1,2 GB de pesos más activaciones de tres imágenes de 480x640, por lo que encaja en GPUs consumer de gama media.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3060/4070/4090; para entrenamiento con batch size 8 y tres cámaras se recomienda al menos una GPU con 8-12 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Ishaan-codes11/diffusion_combo11_pol-ema`), integración con `lerobot-train` para reentrenamiento; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponibles. La política está pensada para ejecutarse a 30 FPS, la tasa de los datos de entrenamiento, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ishaan-codes11/diffusion_combo11_pol-ema` | Diffusion Policy (LeRobot) | 292,7 M | Estado 6D + 3 cámaras 480x640 | Apache 2.0 | Hugging Face, 12 descargas |
| Políticas ACT de LeRobot | Action Chunking Transformer | No disponible | Estado + cámaras | Apache 2.0 (LeRobot) | Repositorio LeRobot |
| Políticas SmolVLA de LeRobot | VLA ligero | No disponible | Estado + cámaras + instrucción en lenguaje | Apache 2.0 (LeRobot) | Repositorio LeRobot |

No se dispone de datos numéricos de rendimiento para establecer una comparativa cuantitativa con alternativas; la comparación se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Tarea única y muy específica: entrenado solo para "Pick up the glass cup and place it in the red area"; no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 50 episodios y 14.235 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación o distractores.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de hardware y calibración: requiere un robot `so_follower` y tres cámaras con nombres e índices que coincidan con las claves de observación (`front`, `wrist`, `polarization`).
- Sin soporte de lenguaje: no acepta instrucciones en lenguaje natural; la tarea se pasa como cadena fija.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de trayectorias erróneas o inseguras en manipulación física; se recomienda supervisión y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo es de nicho y sin garantías de rendimiento.
- Sesgos conocidos: no documentados; al estar entrenado con un único operador y entorno, es probable que herede sesgos de ese entorno y de las posiciones de la taza en el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Ishaan-codes11/diffusion_combo11_pol-ema
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
