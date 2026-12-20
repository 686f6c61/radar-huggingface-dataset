# learner1119/act-posco-r2s-v7-f9-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-f9-m45-square-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. La desarrolla el usuario `learner1119` y su cometido es controlar un brazo robótico con mano diestra (27 grados de libertad conjuntos: 7 del brazo derecho y 20 de la mano derecha) para recoger un "square saggar" y depositarlo en la bandeja derecha, en un entorno simulado con MuJoCo.

El checkpoint corresponde a 80.000 pasos de entrenamiento sobre un conjunto de datos denominado `posco_r2s_v7_f9_m45_square_joint27`, que contiene 45 diseños reales de la escena y fue generado con un modelo real2sim. La política predice trozos de 30 acciones (action chunks) a partir de imágenes de cámara de cabeza y muñeca derecha (192 x 336 píxeles), normalizando estado y acción con media y desviación típica.

Es relevante porque muestra el flujo típico de políticas de imitación de una sola tarea con ACT en LeRobot: un repositorio de 0,6 GB con pesos y estadísticas, entrenado en una NVIDIA B200, y publicable como punto de partida reproducible para experimentos de manipulación real2sim. No es un modelo de lenguaje ni un modelo multimodal general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 acciones por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas) |
| Entrada | imágenes 192 x 336 (cámara de cabeza + muñeca derecha) |
| Salida | 27 objetivos absolutos de articulación (brazo derecho 7 + mano derecha 20) |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice secuencias de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. En esta configuración el chunk es de 30 pasos, la normalización de estado y acción es media/desviación típica, y las imágenes de entrada son de 192 x 336 píxeles procedentes de dos cámaras: cabeza y muñeca derecha (renderizadas en MuJoCo).

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos en una NVIDIA B200, con un checkpoint cada 10.000 pasos. El conjunto de datos `posco_r2s_v7_f9_m45_square_joint27` (set 9 de la escalera de datos POSCO v7) contiene 45 diseños reales de la escena y fue construido con un funnel de aproximación: puntos de paso por encima del agarre, en el levantamiento, por encima de la colocación y en la retirada (6-14 cm, inclinados hasta 30 grados), unidos por curvas sin paradas; el agarre es 0-1,1 cm más profundo que el del planificador; se fijó GRP (sigma 0,03 rad, escala de longitud 1 s) solo mientras la mano se cierra y se abre; se eliminaron las paradas y se escaló el tiempo de cada fase por diseño. El modelo real2sim de MuJoCo incluye la pantalla derecha como pared de colisión y un saggar de 400 g.

## Capacidades

- Política de imitación de una sola tarea: recoger el square saggar con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Control de 27 grados de libertad conjuntos (7 del brazo derecho + 20 de la mano derecha) mediante objetivos absolutos de articulación.
- Predicción de chunks de 30 acciones a partir de imágenes de dos cámaras (cabeza y muñeca derecha).
- Operación en simulación MuJoCo con modelo real2sim (pantalla derecha como pared de colisión, saggar de 400 g).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas de imitación en simulación: cargar `checkpoint-<step>/model.pt` en LeRobot y ejecutar rollouts en el entorno MuJoCo real2sim para medir tasa de éxito en la tarea de recogida y colocación del saggar.
- Reproducción de experimentos de la escalera de datos POSCO v7: el checkpoint a 80.000 pasos sirve como punto de comparación para sets anteriores de la escalera y para estudiar el efecto de los 45 diseños reales frente a subconjuntos más pequeños.
- Estudio de action chunking en manipulación: con chunk de 30 acciones y normalización media/desviación típica, permite analizar cómo afecta el tamaño de chunk y la normalización a la estabilidad de la política.
- Análisis de currículum de datos real2sim: el funnel de aproximación (puntos de paso, agarre más profundo que el planificador, GRP fijado solo en cierre y apertura) permite evaluar el impacto de cada diseño en la tasa de éxito.
- Punto de partida para ajuste fino en una tarea relacionada: al ser una política ACT estándar de LeRobot, se puede reentrenar con nuevos datos de demostración para otra variante de saggar o bandeja.
- Benchmark interno de hardware de entrenamiento: el entrenamiento en una NVIDIA B200 con 80.000 pasos y checkpoint cada 10.000 permite calibrar coste y tiempo de entrenamiento de ACT en un entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere que la inferencia cabe con holgura en GPUs de consumo, pero no se ha publicado una medición.
- GPU recomendadas para entrenamiento: NVIDIA B200 (según la model card, entrenado en una B200).
- GPU para inferencia: no disponible. Por el tamaño del checkpoint (0,6 GB) es razonable esperar que quepa en GPUs de consumo como RTX 3090 o RTX 4090, pero es una estimación no confirmada.
- Opciones de despliegue: LeRobot 0.4.4 (formato `checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-f9-m45-square-joint27-80k | ACT (LeRobot 0.4.4), política de una tarea | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otras políticas ACT de LeRobot | ACT | no disponible | variable según configuración | no disponible | no disponible |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para este checkpoint ni de alternativas concretas de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de brazo/mano.
- Entrenada en simulación MuJoCo con un modelo real2sim; el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Depende de las cámaras de cabeza y muñeca derecha con resolución 192 x 336; cambios de cámara, iluminación o calibración pueden afectar al rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin resultados de benchmarks ni métricas de éxito publicadas; no hay evidencia cuantitativa de rendimiento.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación externa de la comunidad.
- El estado y la acción se expresan como objetivos absolutos de articulación; requiere un controlador compatible con esa convención.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f9-m45-square-joint27-80k
- LeRobot (librería utilizada, versión 0.4.4): no se proporciona enlace en la información disponible
- Script de entrenamiento mencionado (`posco_act_task_train.py`): no se proporciona enlace en la información disponible
