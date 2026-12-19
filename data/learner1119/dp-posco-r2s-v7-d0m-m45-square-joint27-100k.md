# learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-100k` es una política de imitación basada en Diffusion Policy (implementada sobre LeRobot 0.4.4) entrenada para una única tarea robótica de manipulación: colocar una vasija refractaria cuadrada ("square saggar") sobre la bandeja derecha mediante el brazo y la mano derechos. El modelo ha sido desarrollado por el usuario `learner1119` y pertenece a la escalera de datos POSCO v7, un conjunto de experimentos que varía sistemáticamente el conjunto de datos de entrenamiento para estudiar el efecto de la cantidad y calidad de datos en el aprendizaje de políticas.

La tarea concreta corresponde al conjunto `posco_r2s_v7_d0m_m45_square_joint27`: variante D0M (D0 con la velocidad de movimiento de D1, manteniendo las esperas de D0 y eliminando las pausas de D1), con 45 layouts reales, modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión, y una vasija de 400 g. Las observaciones son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y el espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha, en objetivos articulares absolutos).

El modelo se entrenó durante 100 000 pasos con semilla 42 en una NVIDIA B200, con checkpoints cada 50 000 pasos. Su relevancia radica en que documenta de forma reproducible un experimento controlado de escalado de datos en robótica de manipulación con Diffusion Policy, útil para investigadores que estudian data ladders y sim-to-real en tareas de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una política generativa que produce trayectorias de acción mediante un proceso de difusión condicionado por observaciones visuales y propioceptivas. La configuración declarada en la model card incluye 2 observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo a 192 × 336 píxeles), un horizonte de predicción de 32 pasos, y estado/acción normalizados al rango [-1, 1]. El espacio de acción `joint27` corresponde a 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento se realizó con el script `posco_act_task_train.py` sobre LeRobot 0.4.4, usando AdamW con learning rate 1e-4 y scheduler coseno, batch size 32, semilla 42 y 100 000 pasos en una única NVIDIA B200, con checkpoints cada 50 000 pasos. El dataset de entrenamiento (`posco_r2s_v7_d0m_m45_square_joint27`) combina 45 layouts reales con un modelo real2sim en MuJoCo que introduce la pantalla derecha como muro de colisión y modela la vasija con 400 g de masa. La variante D0M es una manipulación deliberada del dataset: conserva las esperas de D0, aplica la velocidad de movimiento de D1 y elimina las pausas de D1.

## Capacidades

- Generación de trayectorias de acción para una única tarea de manipulación robótica: colocar una vasija cuadrada de 400 g sobre la bandeja derecha.
- Control de brazo derecho de 7 grados de libertad y mano derecha de 20 grados de libertad mediante objetivos articulares absolutos (`joint27`).
- Condicionamiento multimodal con dos cámaras simultáneas (cabeza y muñeca derecha) a resolución 192 × 336.
- Predicción de secuencias de acción con horizonte de 32 pasos.
- Integración con el ecosistema LeRobot 0.4.4 para entrenamiento e inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en escalado de datos (data ladders): el checkpoint permite reproducir y comparar el efecto de la variante D0M frente a otras variantes de la escalera POSCO v7, manteniendo constantes arquitectura, semilla y número de pasos.
- Estudio de sim-to-real en manipulación de precisión: al haberse entrenado con un modelo real2sim en MuJoCo (pantalla derecha como muro, vasija de 400 g), el modelo sirve para analizar la transferencia de políticas entrenadas en simulación a un montaje físico.
- Evaluación de Diffusion Policy en tareas de colocación: caso de referencia para medir estabilidad de la política en una tarea de pick-and-place con objetivos articulares absolutos.
- Generación de datos sintéticos de acción: las trayectorias de 32 pasos generadas pueden usarse para aumentar datasets de manipulación o como referencia para ajustar controladores.
- Análisis de robustez a variaciones de layout: los 45 layouts reales permiten estudiar la generalización de la política a configuraciones de escena no vistas.
- Benchmark interno de entrenamiento: los checkpoints a 50 000 y 100 000 pasos permiten comparar curvas de aprendizaje y convergencia de la política en una B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior del tamaño de los checkpoints almacenados, pero no se detalla el consumo en inferencia.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; no se especifica hardware de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de difusión robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el modelo es una instancia concreta de Diffusion Policy (LeRobot 0.4.4) y sería comparable con otras políticas de la misma familia (por ejemplo, ACT o variantes de Diffusion Policy en LeRobot), pero no se han facilitado métricas que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0m-m45-square-joint27-100k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras políticas Diffusion Policy de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| ACT (Action Chunking Transformer) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: está especializado exclusivamente en la colocación de la vasija cuadrada sobre la bandeja derecha; no generaliza a otras tareas sin reentrenamiento.
- Licencia no especificada: no se declara licencia en el repositorio, por lo que el uso comercial queda sin autorización explícita.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni evaluación cuantitativa en la model card.
- Dependencia del simulador: las observaciones son renders de MuJoCo; el rendimiento en un montaje físico real no está documentado.
- Dataset reducido y manipulado: 45 layouts reales y una variante D0M construida artificialmente (velocidad de D1, esperas de D0, sin pausas de D1); los resultados pueden no extrapolar a distribuciones de datos más amplias.
- Riesgo de sobreajuste a los 45 layouts y a la configuración de cámaras (192 × 336, cabeza y muñeca derecha).
- Sin soporte de lenguaje natural, tool calling ni razonamiento: no debe emplearse como modelo conversacional.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-100k
- LeRobot (framework utilizado, versión 0.4.4): https://github.com/huggingface/lerobot
