# learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-s44-100k

## Resumen

`dp-posco-r2s-v7-d0m-m45-square-joint27-s44-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy (LeRobot 0.4.4) por el usuario `learner1119`. El modelo aprende a colocar una vajilla cuadrada (saggar) de 400 g sobre la bandeja derecha usando el brazo y la mano derechos, con un espacio de acciones de 27 articulaciones (7 del brazo más 20 de la mano) en coordenadas absolutas de articulación.

Se trata de un experimento de escalado de datos dentro de la escalera POSCO v7: el conjunto `posco_r2s_v7_d0m_m45_square_joint27` combina el ritmo de movimiento de D1 con las pausas de D0, sobre 45 disposiciones reales, y un modelo real2sim de MuJoCo que incluye la pantalla derecha como muro de colisión. Las observaciones son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a 192 x 336 píxeles.

Es relevante como referencia reproducible de entrenamiento de políticas de difusión en manipulación robótica bimanual de precisión, aunque no es un modelo de lenguaje ni tiene aplicaciones fuera de su tarea robótica específica. El repositorio ocupa 1,1 GB y contiene los checkpoints de pesos y estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: una política generativa que produce trayectorias de acción mediante un proceso de difusión condicionado por observaciones. Según la model card, usa 2 observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336), un horizonte de predicción de 32 pasos y estado/acción escalados al rango [-1, 1]. El espacio de acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos absolutos de articulación.

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32 y semilla 44, durante 100.000 pasos con checkpoints cada 50.000, en una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0m_m45_square_joint27` corresponde a la variante D0M de la escalera POSCO v7: velocidad de movimiento de D1 aplicada a las partes móviles de D0, manteniendo las esperas de D0 y eliminando las retenciones de D1, sobre 45 disposiciones reales compartidas por los siete conjuntos de la escalera. El entorno simulado es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Ejecución de una única tarea de manipulación: colocar un saggar cuadrado sobre la bandeja derecha con el brazo y la mano derechos.
- Control de 27 articulaciones en espacio absoluto de articulación (7 de brazo, 20 de mano).
- Política generativa por difusión con horizonte de 32 pasos.
- Condicionamiento multimodal por imagen: dos cámaras (cabeza y muñeca derecha).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general ni audio.

## Casos de uso

- Investigación en escalado de datos para robótica: el modelo sirve como punto de la escalera POSCO v7 para comparar el efecto de la variante D0M (velocidad de D1, pausas de D0) frente a las demás variantes sobre las mismas 45 disposiciones.
- Evaluación de políticas de difusión en simulación: al estar entrenado sobre un modelo real2sim de MuJoCo con la pantalla como muro de colisión, permite medir la robustez de la política ante colisiones y contactos laterales.
- Manipulación de precisión con mano articulada: el espacio `joint27` con 20 grados de libertad en la mano derecha permite estudiar agarres finos de objetos de 400 g como el saggar.
- Benchmarking de checkpoints: los checkpoints en los pasos 50.000 y 100.000 permiten analizar la convergencia de la política y el efecto del número de pasos de entrenamiento.
- Reproducción de experimentos: la semilla 44, los hiperparámetros (AdamW 1e-4, batch 32, 100.000 pasos) y el script `posco_act_task_train.py` permiten replicar el entrenamiento en una B200.
- Estudio de transferencia real2sim: el modelo puede usarse como base para evaluar la brecha entre el entorno MuJoCo y el robot físico en tareas de colocación de vajilla.
- Análisis de sensibilidad a la cámara de muñeca: al condicionar con dos vistas (cabeza y muñeca), permite estudiar la contribución de cada cámara a la precisión de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB, lo que da una cota superior del tamaño de los pesos.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño exacto de los pesos ni el coste de inferencia).
- Opciones de despliegue: LeRobot 0.4.4 con `model.pt` (checkpoint de PyTorch con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona las siete variantes de la escalera POSCO v7, pero no se detallan sus especificaciones ni resultados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0m-m45-square-joint27-s44-100k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras variantes POSCO v7 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta la colocación del saggar cuadrado sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por la brecha real2sim.
- Dependencia de dos cámaras renderizadas: la política asume observaciones de cabeza y muñeca derecha a 192 x 336; cambios de cámara o resolución pueden invalidar el modelo.
- Dataset limitado a 45 disposiciones reales: la cobertura de variabilidad posicional es reducida.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks que permitan evaluar su calidad.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
