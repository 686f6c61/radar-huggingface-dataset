# learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4. El modelo aprende a manipular una "square saggar" (bandeja cerámica cuadrada) depositándola sobre la bandeja derecha mediante el brazo y la mano derechos, en un entorno simulado de MuJoCo con un modelo real2sim.

El autor, `learner1119`, lo publica como parte de una escalera de datos denominada "POSCO v7 data ladder". El conjunto de entrenamiento (`posco_r2s_v7_d0ngt_n180_m45_square_joint27`) contiene 180 demostraciones repartidas en 45 layouts reales, con cuatro trayectorias GRP por layout (D0NGT más tres trayectorias adicionales con los mismos tiempos de fase). El estado y la acción se representan como `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos absolutos de articulación), y las observaciones provienen de dos cámaras renderizadas en MuJoCo: cabeza y muñeca derecha.

Es relevante porque documenta un caso concreto de entrenamiento de imitación con ACT sobre datos simulados real2sim, con un registro exhaustivo de hiperparámetros (chunk 30, AdamW a 5e-5, batch 32, imágenes 192x336, 80 000 pasos, semilla 43) y checkpoints cada 10 000 pasos. No es un modelo de lenguaje: es un checkpoint de política robótica de aproximadamente 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un "chunk" de acciones futuras a partir de observaciones visuales y del estado articular actual. En esta configuración, el chunk es de 30 pasos, las entradas visuales son dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a resolución 192x336, y el estado/acción es un vector de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) con objetivos absolutos de articulación. La normalización de entradas y salidas es media/desviación estándar.

El entrenamiento se realizó durante 80 000 pasos con AdamW a una tasa de aprendizaje de 5e-5, batch de 32, semilla 43 y un checkpoint cada 10 000 pasos, sobre una única NVIDIA B200. El dataset `posco_r2s_v7_d0ngt_n180_m45_square_joint27` consta de 180 demostraciones en 45 layouts reales, con cuatro trayectorias GRP por layout (D0NGT más tres trayectorias con los mismos tiempos de fase). El entorno simulado es un modelo real2sim de MuJoCo en el que la pantalla derecha actúa como muro de colisión y la saggar tiene una masa de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generación de acciones de manipulación robótica en espacio articular (27 articulaciones) para una tarea única: colocar la square saggar sobre la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de 30 pasos de acción, lo que reduce el error de acumulación típico de políticas paso a paso.
- Consumo de observaciones multimodales: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Operación en entorno simulado MuJoCo con modelo real2sim y colisiones configuradas (pantalla derecha como muro).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de "thinking"; no es un modelo de lenguaje.
- No se documentan capacidades de generalización fuera de la tarea y los 45 layouts del dataset.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint se carga en LeRobot 0.4.4 para reproducir la tarea de colocación de saggar en MuJoCo y medir tasa de éxito por layout, aprovechando que se publican checkpoints cada 10 000 pasos para estudiar curvas de aprendizaje.
- Estudio de escalado de datos ("data ladder"): los 180 episodios en 45 layouts y las cuatro trayectorias GRP por layout permiten analizar cómo varía el rendimiento con el número de demostraciones y con la diversidad de trayectorias.
- Validación de modelos real2sim: al entrenar sobre renders de MuJoCo con la pantalla derecha como muro de colisión y saggar de 400 g, sirve para comprobar la fidelidad del simulador antes de transferir a hardware real.
- Benchmark de hiperparámetros de ACT: la configuración concreta (chunk 30, AdamW 5e-5, batch 32, 80 000 pasos, semilla 43) permite comparar frente a otras semillas o tamaños de chunk en la misma tarea.
- Generación de datos sintéticos de manipulación: la política puede rodar en bucle en MuJoCo para producir trayectorias adicionales con las que ampliar el dataset de entrenamiento.
- Docencia y reproducción de experimentos: el repositorio de 0,8 GB con pesos y estadísticas de normalización y el script `posco_act_task_train.py` facilitan replicar el pipeline completo en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, aunque no se detalla el consumo en ejecución.
- GPU de entrenamiento documentada: una NVIDIA B200 durante 80 000 pasos.
- GPU recomendadas para inferencia: no disponible; por tamaño del checkpoint, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero el dato no está confirmado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, sin cifra oficial.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y simulación en MuJoCo; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables publicados en la información proporcionada. Como referencia de categoría, ACT es la arquitectura base de LeRobot para imitación con chunking de acciones, pero no se ofrecen cifras que permitan comparar este checkpoint con otras políticas de la misma tarea.

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s43-80k | no disponible | chunk 30 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma tarea POSCO | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos de la square saggar.
- Entrenada exclusivamente en simulación (MuJoCo real2sim): el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-a-real.
- Depende de una configuración concreta de simulador (pantalla derecha como muro de colisión, saggar de 400 g, cámaras renderizadas a 192x336); cambios en esas condiciones invalidan las garantías de funcionamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sesgos conocidos: no documentados; al tratarse de una política entrenada con 45 layouts, es esperable un sesgo hacia esas configuraciones concretas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Repositorio con 0 descargas y 0 likes y sin model card extendida más allá de la descripción técnica: no hay evidencia pública de validación por terceros.
- No se documentan idiomas, cuantizaciones ni formatos alternativos de pesos; solo `model.pt` de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-s43-80k
- LeRobot (framework citado en la model card): no se proporciona enlace en la información disponible.
- Script de entrenamiento citado (`posco_act_task_train.py`): no se proporciona enlace en la información disponible.
- Paper de ACT: no se proporciona enlace en la información disponible.
