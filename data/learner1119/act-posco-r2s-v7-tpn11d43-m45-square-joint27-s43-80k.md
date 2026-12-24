# learner1119/act-posco-r2s-v7-tpn11d43-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-tpn11d43-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers, implementación de LeRobot 0.4.4) por el usuario `learner1119`. La tarea consiste en colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado MuJoCo real2sim que reproduce la geometría del modelo v7 de POSCO.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones: 7 del brazo derecho más 20 de la mano derecha. Se entrenó durante 80.000 pasos con un lote de 32, tasa de aprendizaje AdamW de 5e-5 e imágenes de 192 x 336, sobre una única NVIDIA B200, con checkpoints cada 10.000 pasos.

Su relevancia es acotada: es un artefacto de experimentación dentro de una comparativa de datos (11 episodios de teleoperación humana de un total de 45, muestreados con `numpy.random_rng(43).permutation(45)[:11]`), no un modelo de propósito general. El repositorio ocupa 1,0 GB y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por chunks de 30 pasos de acción) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un bloque o *chunk* de 30 acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada son imágenes de 192 x 336 píxeles de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) más el estado articular; la salida son objetivos absolutos de 27 articulaciones (brazo derecho: 7; mano derecha: 20). La normalización de entradas y salidas se hace por media y desviación estándar, y las estadísticas se guardan junto a los pesos en `model.pt`.

El entrenamiento usó 11 episodios de teleoperación humana extraídos de los 45 layouts de `posco_r2s_v7_tp_m45_square_joint27` (reproducción de teleoperación real en el modelo MuJoCo v7), seleccionados con semilla 43. El entorno simulado incluye la pantalla derecha como muro de colisión y un saggar de 400 g. Se optimizó con AdamW a 5e-5, lote de 32, durante 80.000 pasos, con un checkpoint cada 10.000, en una NVIDIA B200. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Política de imitación con predicción de chunks de 30 acciones (objetivos articulares absolutos).
- Consumo de observaciones visuales de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Salida de 27 dimensiones articulares (7 brazo derecho + 20 mano derecha).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de políticas de imitación en simulación: sirve para medir cómo rinde ACT con solo 11 episodios de teleoperación frente a configuraciones con más datos dentro de la comparativa POSCO v7.
- Validación de pipelines real2sim: permite comprobar si una política entrenada en MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g reproduce la maniobra de colocación.
- Estudio de la sensibilidad al subconjunto de datos: al ser una muestra con semilla 43 de 11 sobre 45 layouts, es útil para analizar la varianza del entrenamiento respecto a la selección de episodios.
- Punto de partida para ajuste fino: los checkpoints cada 10.000 pasos permiten reanudar o afinar la política sobre nuevos layouts de la misma tarea.
- Integración en LeRobot: al seguir el formato de LeRobot 0.4.4 con `model.pt` y estadísticas de normalización, se puede cargar en el ecosistema LeRobot para inferencia en bucle cerrado.
- Referencia de reproducibilidad: el script `posco_act_task_train.py`, la semilla 43 y la lista de episodios en `meta/subset.json` permiten replicar el entrenamiento en una B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,0 GB, lo que da una cota superior del tamaño de los pesos en disco, pero no se detalla el consumo en memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-tpn11d43-m45-square-joint27-s43-80k | ACT (LeRobot 0.4.4), chunk 30 | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas, 0 likes |
| Políticas ACT de LeRobot (referencia del framework) | ACT | no disponible | chunk configurable | no disponible | Disponible en el ecosistema LeRobot |
| Otras variantes POSCO v7 del mismo autor | ACT | no disponible | chunk 30 | no disponible | No verificadas en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno simulado (MuJoCo real2sim); no generaliza a otras tareas ni a entornos reales sin validación adicional.
- Entrenado con solo 11 episodios de teleoperación, lo que limita la cobertura de layouts y aumenta el riesgo de sobreajuste.
- Depende de la fidelidad del modelo real2sim: la pantalla derecha como muro de colisión y el saggar de 400 g son supuestos del simulador que pueden no trasladarse al mundo real.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas, pipeline ni métricas declaradas en la model card; no hay evidencia publicada de tasa de éxito.
- Repositorio con 0 descargas y 0 likes: no hay validación externa de la comunidad.
- El checkpoint debe cargarse con las estadísticas de normalización incluidas en `model.pt`; usar solo los pesos produce salidas incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn11d43-m45-square-joint27-s43-80k
- LeRobot: https://github.com/huggingface/lerobot
- MuJoCo: https://mujoco.org
