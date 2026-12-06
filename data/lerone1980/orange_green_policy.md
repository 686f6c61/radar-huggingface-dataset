# Lerone1980/orange_green_policy

## Resumen

`Lerone1980/orange_green_policy` es una política de control robótico entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo lo publica el usuario Lerone1980 en Hugging Face y se ha entrenado y exportado con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política visomotora específica para una tarea de manipulación.

La tarea concreta es la clasificación de bloques naranjas y verdes ("Orange and green block sorting") sobre un robot tipo `so_follower` (el seguidor del brazo SO-100/SO-101 de LeRobot). La política consume el estado articular de 6 dimensiones y dos flujos de imagen RGB de 480x640 (cámara superior y cámara de muñeca), y produce un vector de acción de 6 dimensiones.

Con 51,7 millones de parámetros y un repositorio de 0,4 GB en safetensors, es un modelo ligero pensado para inferencia en tiempo real a 30 FPS sobre hardware modesto. Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitación (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`) para quien quiera replicar el flujo con su propio robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visomotora; ventana de observación definida por el entrenamiento, no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; recibe una etiqueta de tarea en texto, pero no es un modelo multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un backbone visual (típicamente ResNet) que procesa las imágenes de las cámaras y un codificador de estado que fusiona la observación proprioceptiva. La innovación central del método es la predicción de chunks de acción: en lugar de emitir una acción por paso, el modelo genera una secuencia de acciones futuras y las ejecuta de forma agrupada, lo que reduce el error de compounding y mitiga el problema de las pausas en datos teleoperados. El paper de referencia es arXiv:2304.13705 (Zhao et al., 2023).

El entrenamiento se realizó sobre el dataset `Lerone1980/orange_green_20261031_134820`: 75 episodios, 56.249 frames a 30 FPS, con dos cámaras (`top` y `wrist`). La configuración documentada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.6.1. No se documenta uso de RLHF, DPO ni aumento de datos; es aprendizaje por imitación supervisado puro sobre demostraciones teleoperadas.

## Capacidades

- Control visomotor de un brazo robótico `so_follower` con 6 grados de libertad de acción.
- Percepción multimodal: estado articular de 6 dimensiones más dos imágenes RGB de 480x640 (vista superior y vista de muñeca).
- Ejecución de una tarea de clasificación de bloques naranjas y verdes.
- Predicción de chunks de acción para movimientos más suaves y con menos pausas que un control paso a paso.
- Despliegue en tiempo real a 30 FPS mediante `lerobot-rollout`.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto ni capacidades multilingües.

## Casos de uso

- Clasificación de bloques por color en un banco de pruebas: la política ejecuta directamente la tarea "Orange and green block sorting" sobre el robot `so_follower` con las cámaras `top` y `wrist`, tal como se entrenó.
- Base para un pipeline de imitación reproducible: sirve de referencia para grabar un dataset propio con LeRobot, entrenar con `lerobot-train --policy.type=act` y desplegar con `lerobot-rollout`, ajustando la tarea y el dataset.
- Benchmark interno de manipulación: al ser ligero (51,7 M de parámetros) y con licencia Apache 2.0, se puede usar como línea base para comparar nuevas políticas sobre la misma tarea y el mismo robot.
- Prototipado de pick-and-place con dos cámaras: la combinación de vista cenital y de muñeca es útil para tareas donde la oclusión parcial exige información desde dos ángulos.
- Docencia y divulgación en robótica de imitación: el modelo y su dataset permiten mostrar el ciclo completo teleoperación-entrenamiento-despliegue con hardware de bajo coste.
- Evaluación de robustez ante cambios de iluminación o posición de objetos: al estar entrenado solo con 75 episodios, es un caso útil para medir degradación fuera de distribución (aunque el autor no publica esas métricas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real: el apartado de evaluación está vacío y el autor no reporta tasas de éxito, número de ensayos ni condiciones de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, y el consumo real vendrá dominado por el backbone visual y los dos flujos de imagen a 480x640.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA moderna (por ejemplo, RTX 3060 en adelante) debería bastar para inferencia en tiempo real; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no hay requisitos oficiales publicados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de `--policy.device=cuda`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El entrenamiento se hizo a 30 FPS, pero el autor no publica latencias de inferencia ni throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orange_green_policy (este) | 51,7 M | Estado 6D + 2 imagenes 480x640 | Clasificacion de bloques naranjas y verdes | apache-2.0 | Hugging Face |
| ACT (metodo base, Zhao et al.) | no disponible | Configurable | Imitacion general | paper abierto; implementacion en LeRobot | Repositorio y paper |
| Difusion policies (Diffusion Policy) | no disponible | Configurable | Imitacion general | no disponible en esta busqueda | Implementacion en LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparativa se limita a categoria de metodo, licencia y disponibilidad.

## Limitaciones y advertencias

- Política específica de una tarea y un robot: solo se ha entrenado para "Orange and green block sorting" sobre `so_follower` con las cámaras `top` y `wrist`; no generaliza a otras tareas ni a otras configuraciones sin reentrenar.
- Sin evaluación publicada: el autor no reporta tasas de éxito, por lo que no hay evidencia cuantitativa de robustez.
- Dataset pequeño: 75 episodios y 56.249 frames; es probable que el rendimiento se degrade ante cambios de iluminación, posición de objetos, distractores o un robot distinto del mismo tipo.
- Riesgo de sobreajuste al entorno de grabación: la política puede fallar fuera de la distribución de las demostraciones.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; la etiqueta de tarea es una cadena fija asociada al entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las dependencias de LeRobot y del método ACT, así como los términos del dataset asociado.
- Para producción: requiere calibración del robot y de las cámaras, y que los nombres e índices de cámara coincidan con las claves de observación del entrenamiento; de lo contrario, la inferencia falla o produce acciones incorrectas.
- No se documentan sesgos sociales ni de idioma porque el modelo no opera sobre texto ni sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lerone1980/orange_green_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Lerone1980/orange_green_20261031_134820
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Lerone1980/orange_green_20261031_134820
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
