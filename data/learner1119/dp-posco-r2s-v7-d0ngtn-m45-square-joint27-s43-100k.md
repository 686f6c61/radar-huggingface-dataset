# learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k` es una política de robótica entrenada con Diffusion Policy (implementación de LeRobot 0.4.4) por el usuario `learner1119`. No es un modelo de lenguaje: es un checkpoint de control robótico de una sola tarea, entrenado para manipular una "saggar" cuadrada (una bandeja refractaria de 400 g) con el brazo y la mano derechos depositándola sobre la bandeja derecha. El nombre codifica el conjunto de datos (`posco_r2s_v7_d0ngtn_m45_square_joint27`), la semilla (43) y el número de pasos de entrenamiento (100 000).

El modelo consume dos observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y produce objetivos absolutos de articulación para 27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha. El conjunto de datos combina 45 layouts reales con un modelo real2sim en MuJoCo, donde la pantalla derecha actúa como muro de colisión.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea concreta de manipulación, con 0 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 2,1 GB, coherente con checkpoints de pesos de un modelo de difusión visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), con pesos y estadísticas de normalización en `checkpoint-<step>/model.pt` |

## Arquitectura y entrenamiento

Diffusion Policy es un modelo generativo basado en difusión que predice secuencias de acciones condicionadas en observaciones visuales y de estado. En esta configuración concreta, el modelo toma dos observaciones (imagen de cabeza e imagen de muñeca derecha, a resolución 192 x 336) y genera una trayectoria de 32 pasos de acciones, expresadas como objetivos absolutos de articulación normalizados al rango [-1, 1]. El estado y la acción cubren 27 grados de libertad: 7 del brazo derecho más 20 de la mano derecha (`joint27`).

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32, durante 100 000 pasos con semilla 43, guardando un checkpoint cada 50 000 pasos. Se ejecutó en una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d0ngtn_m45_square_joint27`: 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera v7) combinados con un modelo real2sim en MuJoCo en el que la pantalla derecha se modela como muro de colisión y la saggar tiene una masa de 400 g. El sufijo `D0NGTN` indica que el conjunto incluye las excursiones y la etiqueta de retorno de `D0NGN`. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Control robótico de una sola tarea: recoger una saggar cuadrada con el brazo y la mano derechos y colocarla sobre la bandeja derecha.
- Predicción de trayectorias de 32 pasos de acción como objetivos absolutos de articulación (27 DoF).
- Condicionamiento multimodal en dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Normalización de estado y acción al rango [-1, 1] incluida en el checkpoint.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general ni audio: la "visión" se limita a las dos cámaras de entrada del entorno simulado.

## Casos de uso

- Investigación en imitación robótica: reproducir el experimento de la escalera de datos POSCO v7 para estudiar cómo influye el número de layouts reales (45) en el éxito de una política de difusión.
- Validación de pipelines real2sim: usar el checkpoint como referencia para comprobar que un modelo MuJoCo con muro de colisión en la pantalla derecha y saggar de 400 g produce trayectorias coherentes antes de transferir a hardware.
- Benchmark interno de Diffusion Policy: servir como línea base de una tarea única con horizonte 32 y 27 DoF para comparar contra variantes con más datos o distinto número de pasos.
- Depuración de integración con LeRobot 0.4.4: el checkpoint incluye estadísticas de normalización en `model.pt`, lo que facilita cargarlo en el pipeline de LeRobot y verificar la compatibilidad de versiones.
- Estudio de sensibilidad a la semilla: al estar etiquetado con semilla 43 y 100 000 pasos, permite comparar contra ejecuciones con otras semillas para medir varianza de entrenamiento.
- Docencia y demostración de políticas de difusión: ejemplo autocontenido de una tarea de pick-and-place con dos cámaras y espacio de acción articular, útil para explicar el flujo observación-acción en Diffusion Policy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que sugiere checkpoints de ese orden; la VRAM real depende del tamaño del backbone de difusión, no especificado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se documenta hardware de inferencia.
- Cabe en GPU de consumo: no disponible; no se indica si el modelo cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control robótico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un checkpoint de Diffusion Policy para una tarea concreta (POSCO v7, saggar cuadrada, joint27) y no se proporcionan alternativas de la misma categoría, tamaño o tarea.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos; el nombre y la model card restringen el alcance a la saggar cuadrada sobre la bandeja derecha.
- Entrenado sobre datos real2sim en MuJoCo: el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-a-real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Cero descargas y cero likes: no hay evidencia externa de validación ni de uso en producción.
- Sin benchmarks publicados: no hay métricas de tasa de éxito, error de posición ni comparaciones cuantitativas.
- Dependencia de versión: el checkpoint está atado a LeRobot 0.4.4; cambios de API pueden romper la carga.
- Resolución de entrada fija (192 x 336) y horizonte fijo (32): no admite configuraciones alternativas sin reentrenar.
- No es un modelo de lenguaje: no debe evaluarse con métricas de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s43-100k
- LeRobot (framework referenciado, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: referenciado en la model card, sin enlace disponible.
- Paper de Diffusion Policy: no se proporciona enlace en la información disponible.
