# Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05_LoRA

## Resumen

El modelo `Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05_LoRA` es una política de visión-lenguaje-acción (VLA) obtenida mediante ajuste fino con LoRA del modelo base `lerobot/pi05_base`, desarrollado originalmente por Physical Intelligence. Está entrenado para una tarea concreta de manipulación bimanual con un robot Fairino: coger un cubo con el brazo derecho, depositarlo en el centro y colocarlo en una caja con el brazo izquierdo.

El modelo se publica a través de la librería LeRobot de Hugging Face y sigue el pipeline de robótica, por lo que no es un modelo de lenguaje general, sino una política de control que consume observaciones multimodales (estado articular de 14 dimensiones y tres cámaras de 480x640) y produce acciones de 14 dimensiones a 30 FPS. Su relevancia radica en demostrar el flujo completo de ajuste fino de π₀.₅ sobre un robot real con un dataset teleoperado pequeño (75 episodios, 49.128 fotogramas).

La ficha técnica disponible es escasa: no se publican resultados de evaluación, ni número de parámetros, ni longitud de contexto. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar materializados en el Hub o que el tamaño es mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅ / pi05), adaptación LeRobot del repositorio OpenPI |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como tarea principal; recibe una instrucción de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es una política VLA π₀.₅, evolución de π₀ de Physical Intelligence, orientada a la generalización en entornos abiertos. La implementación proviene del repositorio OpenPI adaptado a LeRobot. Consume tres cámaras (`top`, `left`, `right`) con resolución 480x640 y un vector de estado de 14 dimensiones, y emite un vector de acción de 14 dimensiones, lo que corresponde a un robot bimanual de 7 grados de libertad por brazo.

El ajuste fino se realizó sobre `lerobot/pi05_base` con 40.000 pasos, batch size 32, optimizador AdamW, learning rate 0.001 y semilla 1000, usando LeRobot 0.6.1. El dataset de entrenamiento contiene 75 episodios y 49.128 fotogramas a 30 FPS de teleoperación de la tarea de transferencia de cubo. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; el procedimiento es de imitación supervisada sobre demostraciones teleoperadas. La naturaleza LoRA del ajuste indica que solo se actualiza un subconjunto de pesos de bajo rango sobre el modelo base.

## Capacidades

- Control robótico bimanual: genera acciones de 14 dimensiones para un robot Fairino con dos brazos.
- Percepción visual multimodal: procesa simultáneamente tres vistas de cámara (superior, izquierda y derecha).
- Ejecución de instrucciones de tarea en lenguaje natural: acepta una descripción textual de la tarea (en inglés en los ejemplos de la model card).
- Imitación de demostraciones teleoperadas: reproduce políticas aprendidas de datos de teleoperación.
- Control a 30 FPS: frecuencia de operación alineada con la captura del dataset.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico, matemáticas ni generación de texto libre.

## Casos de uso

- Transferencia bimanual de objetos en línea de montaje: el modelo ejecuta la secuencia de coger, reposicionar y depositar un cubo, adecuado para tareas repetitivas de pick-and-place con dos brazos coordinados.
- Investigación en aprendizaje por imitación: sirve como referencia de ajuste fino LoRA de π₀.₅ sobre un robot Fairino con un dataset pequeño, útil para reproducir el flujo de LeRobot.
- Prototipado de políticas VLA en laboratorio: permite validar la integración de tres cámaras y estado articular de 14 dimensiones en un pipeline LeRobot antes de escalar a tareas más complejas.
- Benchmark interno de manipulación bimanual: al estar acotado a una tarea concreta, sirve para medir latencia y robustez del despliegue de π₀.₅ en hardware real.
- Docencia y formación en robótica: el par dataset-política permite mostrar el ciclo completo de teleoperación, entrenamiento y rollout con comandos `lerobot-train` y `lerobot-rollout`.
- Base para ajustes posteriores: al ser un LoRA sobre `pi05_base`, puede reutilizarse como punto de partida para nuevas tareas del mismo robot sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo π₀.₅ ni el de la adaptación LoRA).
- GPU recomendadas: no disponible en la información proporcionada; LeRobot soporta `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de π₀.₅, que no se documenta.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path` apuntando al repositorio; entrenamiento con `lerobot-train` y `--policy.path=lerobot/pi05_base`.
- Latencia y throughput: no disponibles; la política opera a 30 FPS según la frecuencia del dataset, pero no se confirma que alcance ese ritmo en inferencia real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05_LoRA | VLA (π₀.₅ + LoRA) | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/pi05_base | VLA (π₀.₅ base) | no disponible | no disponible | no disponible en la información | Hugging Face (LeRobot) |
| π₀ (Physical Intelligence) | VLA | no disponible | no disponible | no disponible en la información | OpenPI (open source) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea de transferencia de cubo con un robot Fairino y tres cámaras concretas; no generaliza a otras tareas sin nuevo ajuste fino.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en condiciones variables (posiciones, iluminación, distractores), lo que impide estimar su robustez en producción.
- Dependencia de hardware: requiere el robot Fairino, los nombres de cámara `top`, `left` y `right`, y las dimensiones exactas de observación; cualquier cambio en la configuración invalida la política.
- Riesgo de sobreajuste al dataset: con solo 75 episodios, la diversidad de demostraciones es limitada.
- Idiomas: la instrucción de tarea se proporciona en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `lerobot/pi05_base` y el método π₀.₅ pueden tener condiciones adicionales que no se detallan en esta ficha.
- Tamaño del repositorio de 0.0 GB: conviene verificar que los pesos estén efectivamente disponibles antes de desplegar.
- Sin datos de sesgos, alucinación o seguridad física: no se documentan comportamientos en entornos no controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05_LoRA
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
