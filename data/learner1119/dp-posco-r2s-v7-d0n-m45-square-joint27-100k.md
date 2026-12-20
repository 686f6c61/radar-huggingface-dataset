# learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d0n-m45-square-joint27-100k` es un modelo de política robótica de una sola tarea entrenado con Diffusion Policy sobre el framework LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje: es una política de imitación que genera trayectorias de articulaciones (27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha) para colocar un "saggar" cuadrado en una bandeja, en el contexto de la escalera de datos POSCO v7.

El modelo se entrenó sobre el conjunto `posco_r2s_v7_d0n_m45_square_joint27`, que combina 45 layouts reales con un modelo real2sim en MuJoCo en el que la pantalla derecha actúa como muro de colisión y el saggar pesa 400 g. Las observaciones provienen de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) con resolución 192 x 336, y las acciones son consignas absolutas de articulación normalizadas a [-1, 1].

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (seed 42, 100.000 pasos, checkpoints cada 50.000) para experimentar con políticas de difusión en manipulación bimanual sim-to-real. El repositorio ocupa 1,1 GB y no incluye información sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), condicionada por observaciones de imagen y estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `model.pt`) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red generativa que produce secuencias de acciones de horizonte 32 condicionadas por dos observaciones (cámaras de cabeza y muñeca derecha, imágenes de 192 x 336) y por el estado actual. El espacio de estado y acción corresponde a `joint27` (brazo derecho 7 + mano derecha 20), con consignas absolutas de articulación escaladas a [-1, 1]. La implementación corresponde a LeRobot 0.4.4 y el script de entrenamiento referenciado es `posco_act_task_train.py`.

El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 y decaimiento coseno, batch de 32, seed 42, durante 100.000 pasos con checkpoints cada 50.000, ejecutado en una única NVIDIA B200. Los datos son el conjunto sintético-real `posco_r2s_v7_d0n_m45_square_joint27`: 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera), con la variante D0N (variante D0 sin ninguna espera: inicio, cierre y apertura de mano, uniones y final; los ticks en movimiento a velocidad D0, las esperas pasadas a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks D1). El entorno MuJoCo incorpora la pantalla derecha como muro de colisión y un saggar de 400 g. No se documenta el número total de tokens, episodios ni si hubo etapas de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Generación de trayectorias de acción multi-paso (horizonte 32) para manipulación robótica de una sola tarea.
- Control de brazo derecho de 7 articulaciones y mano derecha de 20 articulaciones mediante consignas absolutas de articulación.
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Ejecución de la tarea "square saggar": trasladar un saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Operación en simulación MuJoCo (real2sim) con contacto y colisión modelados (pantalla derecha como muro, saggar de 400 g).
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües, visión general ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas de difusión en manipulación: usar el checkpoint para reproducir el experimento POSCO v7 (seed 42, 100.000 pasos) y comparar variantes de la escalera de datos D0N frente a D0/D1.
- Estudio de sim-to-real en MuJoCo: el modelo permite analizar la transferencia desde 45 layouts reales a un entorno con colisión explícita y masa de objeto definida (400 g).
- Benchmark de control articular de 27 GDL: como referencia para medir precisión de seguimiento de consignas absolutas en brazo y mano derechos.
- Generación de datos sintéticos de demostración: las trayectorias generadas por la política pueden servir para aumentar el conjunto de entrenamiento en la misma tarea.
- Investigación en Diffusion Policy con LeRobot: el repositorio sirve como ejemplo reproducible de configuración (horizonte 32, batch 32, AdamW 1e-4 coseno) para extender a otras tareas.
- Validación de pipelines de evaluación en robótica: integrar el checkpoint en un bucle de simulación para medir tasa de éxito en la colocación del saggar en la bandeja derecha.
- Estudio de ablaciones de datos: al estar construido sobre la variante D0N (sin esperas), permite aislar el efecto de eliminar pausas en el aprendizaje de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB, por lo que el checkpoint cabe holgadamente en GPU consumer de gama media-alta, aunque no se detalla el consumo en ejecución.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos, y por tamaño del artefacto es plausible en RTX 3090/4090, si bien no está documentado.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del repo (1,1 GB) sugiere que sí, pero sin confirmación del autor.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo `model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, Diffusion Policy sobre LeRobot es la familia de políticas de imitación con la que se compara conceptualmente, pero no hay datos de rendimiento de este checkpoint ni de alternativas concretas para establecer una comparativa numérica.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas ni objetos sin reentrenamiento.
- Entrenado exclusivamente en simulación MuJoCo (real2sim): el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-to-real.
- Depende de dos cámaras renderizadas (cabeza y muñeca derecha) y de la configuración articular `joint27`; cualquier cambio de sensores o de cinemática invalida el modelo.
- No hay información sobre licencia, lo que impide determinar si su uso comercial está permitido.
- No se documentan sesgos, tasas de éxito ni métricas de evaluación; no se puede afirmar su fiabilidad en producción.
- El conjunto de datos es reducido (45 layouts) y la variante D0N elimina las esperas, lo que puede sesgar el comportamiento en fases de agarre o liberación.
- El repositorio no declara pipeline, idiomas ni metadatos de uso; la integración requiere leer el script `posco_act_task_train.py` para reconstruir la configuración.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-100k
- LeRobot (framework): https://github.com/huggingface/lerobot
- Diffusion Policy (paper de referencia): https://arxiv.org/abs/2303.04137
- MuJoCo: https://mujoco.org
