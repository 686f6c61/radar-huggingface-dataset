# learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d3-m45-square-joint27-s44-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. El modelo está desarrollado por el usuario de Hugging Face `learner1119` y resuelve una tarea concreta de manipulación: transportar un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado con MuJoCo (modelo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g).

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d3_m45_square_joint27`, que forma parte de una "escalera de datos" (data ladder) del proyecto POSCO v7: la variante D3 añade a D2 una desviación aleatoria suave cuya desviación típica sigue la de la teleoperación en función de la distancia al punto de agarre (solo posición), con 45 layouts reales. El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y predice objetivos absolutos de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha).

Es relevante como ejemplo de política de imitación de código abierto reproducible para robótica de manipulación: incluye pesos, estadísticas de normalización y el script de entrenamiento (`posco_act_task_train.py`), y se entrenó durante 80 000 pasos con checkpoints cada 10 000 en una única NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de PyTorch) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer): un transformer que, a partir de observaciones visuales (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo a resolución 192 x 336) y del estado articular, predice un chunk de 30 acciones futuras. Las acciones y el estado son vectores de 27 articulaciones (joint27): 7 del brazo derecho más 20 de la mano derecha, expresados como objetivos articulares absolutos. La normalización de entradas y salidas es mean/std.

El entrenamiento usó el optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 44 y 80 000 pasos, guardando un checkpoint cada 10 000 pasos, todo sobre una NVIDIA B200. El conjunto de datos `posco_r2s_v7_d3_m45_square_joint27` corresponde al nivel D3 de la escalera de datos POSCO v7: parte de D2 y añade una desviación aleatoria suave (solo en posición) cuya desviación típica replica la de la teleoperación según la distancia al punto de agarre, sobre 45 layouts reales que se mantuvieron en los siete conjuntos de la escalera. El entorno simulado es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Política de imitación de una sola tarea: transportar un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de acción de 30 pasos con objetivos articulares absolutos (27 articulaciones: 7 de brazo + 20 de mano).
- Entrada multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües ni de generación de texto: no es un modelo de lenguaje.
- Entrenado específicamente sobre un modelo real2sim de MuJoCo; no se documenta transferencia a hardware real.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el modelo sirve como referencia reproducible para medir el efecto de la escalera de datos POSCO v7 (D3 frente a D2) en la tasa de éxito de la tarea de transporte del saggar.
- Investigación en data augmentation para robótica: permite estudiar cómo la desviación aleatoria suave guiada por la distancia al punto de agarre afecta a la robustez de la política ante variaciones de layout.
- Benchmarking de ACT en LeRobot: al estar entrenado con LeRobot 0.4.4 y guardar pesos más estadísticas en `model.pt`, se puede cargar directamente en pipelines de LeRobot para comparar hiperparámetros (chunk de 30, AdamW 5e-5, batch 32).
- Estudio de transferencia real2sim: el modelo se entrenó sobre renders de MuJoCo con la pantalla derecha como muro de colisión, por lo que es útil para analizar la brecha entre simulación y hardware real en tareas de manipulación con saggares de 400 g.
- Generación de trayectorias articulares de referencia: las predicciones de 27 articulaciones absolutas pueden usarse como demostraciones sintéticas para inicializar o evaluar otras políticas.
- Análisis de sensibilidad a la resolución de entrada: con imágenes de 192 x 336 y dos cámaras, el modelo permite estudiar el impacto de la resolución y del número de vistas en el rendimiento de ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB, lo que da una cota superior del tamaño de los pesos almacenados.
- GPU de entrenamiento: una NVIDIA B200 (según la model card).
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio (1,4 GB) es plausible que quepa en GPU de consumo, pero no se documenta.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa de la misma categoría (políticas ACT de una sola tarea en LeRobot), cabría comparar con otras políticas ACT entrenadas sobre conjuntos POSCO, pero no se han encontrado datos numéricos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d3-m45-square-joint27-s44-80k | no disponible | no aplica (chunk de 30) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas ACT de la misma familia | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las de entrenamiento.
- Entrenado únicamente en simulación (MuJoCo real2sim); no hay evidencia en la información disponible de transferencia a un robot físico.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin resultados de benchmarks ni métricas de tasa de éxito publicadas: el rendimiento real es desconocido.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay validación comunitaria ni soporte documentado.
- Dependencia de la versión LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización: cambios de versión pueden romper la carga.
- El estado y la acción son objetivos articulares absolutos de 27 articulaciones (brazo y mano derechos); no cubre el lado izquierdo ni la base del robot.
- Riesgo de sobreajuste a los 45 layouts del conjunto D3 y a las condiciones de render de MuJoCo (pantalla derecha como muro de colisión, saggar de 400 g).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s44-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- MuJoCo: https://mujoco.org
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios adicionales ni demos del autor.
