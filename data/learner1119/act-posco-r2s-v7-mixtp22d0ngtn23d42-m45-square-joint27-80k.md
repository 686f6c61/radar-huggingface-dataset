# learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d42-m45-square-joint27-80k

## Resumen

El repositorio `learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d42-m45-square-joint27-80k` contiene un checkpoint de la política de imitación ACT (Action Chunking with Transformers), implementada en LeRobot 0.4.4, entrenado para una única tarea de robótica: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha. No es un modelo de lenguaje, sino una política visomotora que mapea observaciones de cámara (cabeza y muñeca derecha) y el estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

El modelo se ha entrenado con 45 episodios procedentes de un conjunto comparativo del proyecto POSCO v7 (22 episodios de teleoperación humana reproducidos en el simulador MuJoCo y 23 de trayectorias generadas por movimiento planificado con ruido gaussiano) sobre un modelo real2sim con el saggar de 400 g y una pantalla derecha modelada como pared de colisión. Se trata de un artefacto muy experimental, sin descargas ni interacción pública, sin licencia declarada y sin model card de uso general, por lo que debe evaluarse como material de investigación en manipulación robótica y no como un modelo listo para producción.

Su relevancia radica en dos aspectos: documenta una receta reproducible de entrenamiento (80 000 pasos, checkpoints cada 10 000, semilla 42, una NVIDIA B200) y explora la mezcla de datos de teleoperación real con datos sintéticos aumentados en un pipeline sim-to-real, una estrategia cada vez más habitual para reducir el coste de recogida de datos en políticas de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de predicción de 30 pasos (action chunk de 30) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `checkpoint-<step>/model.pt` (pesos + estadísticas de normalización) |

Otros datos relevantes del entrenamiento: resolución de entrada de las cámaras 192 x 336, normalización media/desviación estándar, `numpy default_rng(42).permutation(45)` para el reparto de episodios, 27 dimensiones articulares (7 brazo + 20 mano derecha) y tamano del repositorio de 0,8 GB.

## Arquitectura y entrenamiento

ACT es una política de imitación tipo transformer con decodificación por chunks: en cada paso predice un bloque de 30 acciones futuras (objetivos articulares absolutos) a partir de las imágenes de las dos cámaras y del estado articular. El mecanismo de agrupación temporal (chunking) reduce la acumulación de error y mejora la estabilidad frente a políticas paso a paso en tareas de manipulación.

El entrenamiento se realizó durante 80 000 pasos con optimizador AdamW a tasa de aprendizaje 5e-5 y batch de 32, guardando un checkpoint cada 10 000 pasos, todo sobre una sola NVIDIA B200. El conjunto de datos `posco_r2s_v7_mixtp22d0ngtn23d42_m45_square_joint27` está formado por 45 episodios sobre los mismos 45 layouts reales: 22 de teleoperación humana reproducidos en el modelo MuJoCo v7 (TP replay) y 23 de trayectorias generadas por movimiento planificado más una trayectoria gaussiana aleatoria, con tiempos de fase escalados por layout y etiquetas de retorno para las excursiones (D0NGTN). El simulador real2sim incluye el saggar de 400 g y trata la pantalla derecha como pared de colisión. No se menciona RLHF, DPO ni otras fases de ajuste.

## Capacidades

- Generación de comandos de control articular para el brazo y la mano derechos de un robot en una única tarea de manipulación.
- Predicción de bloques de 30 acciones (action chunking) con objetivos articulares absolutos en un espacio de 27 grados de libertad.
- Fusión de dos flujos de imagen (cámara de cabeza y cámara de muñeca derecha) con el estado articular del robot.
- Ejecución en bucle cerrado en entorno MuJoCo real2sim con contacto físico simplificado (saggar de 400 g y pared de colisión).
- Entrenamiento y ajuste reproducible mediante LeRobot 0.4.4 (`posco_act_task_train.py`).
- No dispone de capacidades de lenguaje natural, razonamiento simbólico, tool calling, visión general ni atención multi-turno.

## Casos de uso

- Investigación en imitación visomotora: usar el checkpoint como referencia para reproducir una política ACT sobre una tarea de pick-and-place concreta y medir la influencia del tamaño del dataset (45 episodios) en la tasa de éxito.
- Sim-to-real con datos aumentados: evaluar cómo la mezcla de teleoperación real (22 episodios) y trayectorias sintéticas perturbadas (23 episodios) afecta a la robustez frente a variaciones de layout en MuJoCo.
- Punto de partida para fine-tuning en tareas cercanas: aprovechar el checkpoint entrenado 80 000 pasos sobre el modelo real2sim POSCO v7 para ajustar con nuevos episodios de teleoperación sobre los mismos 45 layouts.
- Banco de pruebas de contacto y fricción: el entorno modela el saggar de 400 g y una pared de colisión, lo que permite estudiar errores de agarre y colisiones de la mano derecha de 20 grados de libertad.
- Estudio de action chunking: comparar la longitud de chunk (30) frente a otras configuraciones para medir estabilidad de la trayectoria en una tarea de colocación sobre bandeja.
- Docencia y prototipado de LeRobot: ejemplo completo de pipeline de entrenamiento ACT con `checkpoint-<step>/model.pt`, estadísticas de normalización y reproductibilidad fijada con semilla 42.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no se han publicado mediciones de VRAM. Por la resolución de entrada (192 x 336 en dos cámaras) y el tamano del repositorio (0,8 GB), es plausible ejecutar inferencia en una GPU de consumo con al menos 8 GB de VRAM, pero es una estimación no confirmada por el autor.
- Entrenamiento: se realizó en una única NVIDIA B200 durante 80 000 pasos, lo que indica que el entrenamiento completo es viable en un solo acelerador de gama alta.
- GPU recomendadas: NVIDIA B200 para entrenamiento (dato confirmado). Para inferencia, GPUs de consumo tipo RTX 3090/4090 o superiores son suficientes en principio, sin datos publicados.
- Despliegue: el checkpoint se usa con LeRobot 0.4.4 (`posco_act_task_train.py`) y, en la medida en que ACT es un modelo PyTorch, puede cargarse en Python para inferencia en MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas roboticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay disponibles comparaciones publicadas con otros modelos en la información proporcionada. Como referencia cualitativa de la familia, ACT frente a otras políticas de manipulación comunes:

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este checkpoint) | no disponible | action chunk de 30 pasos | no disponible | no disponible | repositorio HF público, 0 descargas |
| Diffusion Policy | no disponible | horizonte de acción configurable | no disponible en la información | no disponible en la información | referencia académica |
| OpenVLA | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | open source |

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras tareas de manipulación sin fine-tuning.
- Alta dependencia del modelo real2sim MuJoCo v7 concreto; el traslado a un robot físico requiere validación adicional de calibración de cámaras y dinámicas.
- El conjunto de entrenamiento es muy reducido (45 episodios), lo que aumenta el sesgo hacia los 45 layouts reales y limita la variabilidad de posiciones.
- No hay licencia declarada, por lo que el uso comercial queda sin autorización explícita; conviene contactar con el autor antes de cualquier despliegue.
- El repositorio no incluye pipeline declarado en Hugging Face, descripciones de idiomas ni documentación de uso, y no se ha publicado ningún benchmark ni tasa de éxito.
- Riesgo de sobreajuste y de fallos de agarre ante variaciones de fricción o peso del saggar (400 g) no modeladas.
- No es un modelo de lenguaje: no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d42-m45-square-joint27-80k
- LeRobot (framework de entrenamiento): no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace directo
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Paper de Diffusion Policy: no disponible en la información proporcionada
- Repositorio de MuJoCo: no disponible en la información proporcionada
