# chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b_hil_36ep_dagger_r3_b

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce la acumulación de errores y facilita tareas de manipulación robótica de precisión. Este repositorio concreto es una política entrenada con LeRobot sobre el robot `rebot_b601_follower` para la tarea "Pick up inreach2 and place it in the jig" (recoger una pieza y colocarla en un utillaje o jig).

El modelo lo publica el usuario `chenproject35` y se distribuye bajo licencia Apache-2.0. No es un modelo de lenguaje: es una política visomotora que consume el estado articular del robot (7 dimensiones) y dos cámaras (frontal y de muñeca, 480x640) y produce una acción de 7 dimensiones. Tiene 51.670.663 parámetros y se ha entrenado a partir de un dataset de 119 episodios y 84.570 fotogramas a 30 FPS, combinando datos de teleoperación con rondas de DAgger (intervenciones humanas correctivas).

Es relevante porque ejemplifica el flujo actual de robótica open source con LeRobot: políticas pequeñas, entrenadas con datos reales y publicadas en el Hub para poder replicar el entrenamiento y desplegar la política en hardware asequible. Su utilidad es acotada a la tarea y el robot concretos para los que fue entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica mediante un prompt de texto fijo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 5.0 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora. Un codificador visual procesa las dos cámaras (`cam_front` y `cam_wrist`, cada una 3x480x640), se concatena con el estado propioceptivo (`observation.state`, 7 valores) y un decodificador genera un chunk de acciones futuras de dimensión 7. La predicción por chunks, en lugar de paso a paso, es la innovación central del método: reduce el error compounding típico de las políticas de comportamiento clonado y permite un control más suave. El modelo se entrena con un objetivo de regresión sobre las acciones demostradas (comportamiento clonado), con pérdida de reconstrucción sobre el chunk.

El entrenamiento se realizó con LeRobot 0.6.2: 29.424 pasos, batch de 32, optimizador AdamW y tasa de aprendizaje 1e-5, semilla 1000. El dataset combina 119 episodios y 84.570 fotogramas a 30 FPS, con un esquema de entrenamiento que incluye datos de teleoperación humana (HIL) y rondas de DAgger (intervenciones correctivas del operador durante la ejecución de la política), lo que sugiere un proceso iterativo de mejora de la política. No se detalla la composición exacta de tokens ni si hubo aumentos de datos.

## Capacidades

- Manipulación robótica visomotora: recoger un objeto ("inreach2") y colocarlo en un jig, a partir de observaciones de estado articular y dos cámaras.
- Predicción de chunks de acción de 7 dimensiones (probablemente 6 articulaciones más pinza, aunque la correspondencia exacta no se detalla).
- Control reactivo a partir de imágenes de cámara frontal y de muñeca a 30 FPS.
- Ejecución de una única tarea entrenada; no generaliza a otras tareas ni objetos fuera de la distribución del dataset.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la política robótica.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política ejecuta la secuencia de recogida y colocación en el jig sobre el robot `rebot_b601_follower`, adecuada para tareas repetitivas de alimentación de piezas donde la posición es razonablemente estable.
- Prototipado rápido de células robóticas: al estar publicada en el Hub con LeRobot, permite validar el hardware y el flujo de entrenamiento antes de invertir en una política más compleja.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline HIL + DAgger con ACT, útil para comparar métodos de corrección humana.
- Reentrenamiento y fine-tuning con datos propios: el comando `lerobot-train` permite adaptar la política a un nuevo dataset manteniendo la arquitectura y el esquema de observaciones.
- Benchmark de despliegue en hardware de bajo coste: con 51,7 M de parámetros, la inferencia cabe en GPUs de consumo, lo que facilita probar la política en estaciones de trabajo sin clúster.
- Docencia y formación en robótica: el repositorio incluye instrucciones de rollout y entrenamiento, lo que lo hace útil para cursos prácticos de imitación con LeRobot.
- Evaluación de robustez frente a variaciones de iluminación y posiciones: al no haber resultados de evaluación publicados, puede usarse como caso de estudio para medir la degradación fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,2 GB; el grueso del consumo viene de los dos flujos de imagen a 480x640 y del grafo de inferencia. En la práctica, una GPU con 4-8 GB es suficiente.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia en tiempo real a 30 FPS; A100/H100 no son necesarias para esta política, aunque pueden usarse para entrenamiento a mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con backend PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a 30 FPS según el dataset, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repositorio) | 51,7 M | Estado 7D + 2 camaras 480x640 | Pick-and-place en `rebot_b601_follower` | Apache-2.0 | Hugging Face Hub |
| Diffusion Policy (referencia del método) | no disponible | Estado + imagenes | Imitacion visomotora generica | MIT (implementacion de referencia) | Repositorios de investigacion |
| VQ-BeT | no disponible | Estado + imagenes | Imitacion visomotora | MIT (implementacion de referencia) | Repositorios de investigacion |
| Otras politicas ACT en LeRobot Hub | variable (decenas de millones) | Variable segun robot | Tareas concretas por robot | Variable | Hugging Face Hub |

La comparación cuantitativa de rendimiento no está disponible porque este repositorio no publica tasas de éxito ni comparaciones con otros métodos.

## Limitaciones y advertencias

- Sesgos conocidos: la política está entrenada para una única tarea y un único robot (`rebot_b601_follower`); cualquier cambio de objeto, posición, iluminación o robot puede degradar el comportamiento.
- Riesgo de alucinación: en el contexto robótico, el equivalente es la ejecución de acciones incorrectas o inseguras cuando la observación se sale de la distribución de entrenamiento; no hay evaluación publicada que cuantifique este riesgo.
- Limitaciones de contexto o idioma: no procesa lenguaje; el prompt de tarea es fijo y no hay capacidades multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero el autor no ofrece garantías; el despliegue en producción requiere validación propia de seguridad.
- Caveat para producción: no se han publicado resultados de evaluación (tasas de éxito, número de ensayos, condiciones), por lo que no se puede afirmar su fiabilidad. El repositorio ocupa 5,0 GB, lo que sugiere checkpoints intermedios o artefactos adicionales; conviene revisar qué se descarga antes de desplegar.
- Dependencia de LeRobot 0.6.2 y del esquema exacto de observaciones (nombres de cámaras y orden del estado); un desajuste en la configuración de cámaras o del robot provoca fallos silenciosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b_hil_36ep_dagger_r3_b
- Dataset de entrenamiento: https://huggingface.co/datasets/chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b
