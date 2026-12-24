# learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d43-m45-square-joint27-s43-80k

## Resumen

`learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d43-m45-square-joint27-s43-80k` es un checkpoint de una política de robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` el 24 de diciembre de 2026 y corresponde a la tarea "square saggar with the right arm and hand onto the right tray" de la comparativa de datos POSCO v7: depositar un recipiente (saggar de 400 g) con el brazo y la mano derechos sobre la bandeja derecha.

El entrenamiento combina 67 episodios sobre los mismos 45 layouts reales: 45 de teleoperación humana (reproducidos en el modelo MuJoCo v7) y 22 de MP + GRP (D0NGTN: D0N más una trayectoria aleatoria gaussiana, con tiempos de fase escalados por layout). Las observaciones son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a 192 x 336 píxeles, y el espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en targets articulares absolutos). El checkpoint publicado corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 43.

Es relevante para la comunidad de imitation learning y robot learning como artefacto reproducible de experimentación sobre sim-to-real y comparación de datos de entrenamiento, no como modelo de lenguaje: el repositorio no incluye model card con licencia, idiomas ni pipeline declarados, y está etiquetado únicamente con `region:us`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementado en LeRobot 0.4.4 |
| Parametros totales | no disponible (el repo pesa 1,4 GB, pero no se desglosa el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como LLM; horizonte de chunk de 30 pasos de acción (chunk 30) |
| Tipos de cuantizacion | no disponible (se distribuye en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (checkpoint de PyTorch que contiene pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política transformer con decodificación en paralelo de chunks de acción (en este caso, 30 pasos de acción por inferencia). Las entradas son dos imágenes renderizadas en MuJoCo (cámara de cabeza y cámara de muñeca derecha) redimensionadas a 192 x 336 píxeles, junto con el estado articular de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Las acciones son targets articulares absolutos en ese mismo espacio `joint27`.

El entrenamiento se llevó a cabo con normalización mean/std, optimizador AdamW con learning rate 5e-5, batch de 32 y 80.000 pasos totales con checkpoints cada 10.000 pasos, semilla 43 y una única GPU NVIDIA B200. El dataset `posco_r2s_v7_mixtp45d0ngtn22d43_m45_square_joint27` combina 45 episodios de teleoperación humana (replay de la teleoperación real en el modelo MuJoCo v7) y 22 episodios de MP + GRP (D0N con trayectoria gaussiana aleatoria, tiempos de fase escalados por layout y excursiones con etiqueta de retorno), seleccionados con `numpy.default_rng(43).permutation(45)[:22]`. El entorno es un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. El script de entrenamiento es `posco_act_task_train.py`. No se documenta en la información disponible si se empleó RLHF o DPO; no aplica en imitation learning.

## Capacidades

- Control robótico de una sola tarea específica: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Generación de chunks de acción de 30 pasos en paralelo (decodificación por chunk propia de ACT).
- Entradas multimodales visuales: dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles, más estado articular de 27 dimensiones.
- Control continuo de 27 grados de libertad (7 de brazo más 20 de mano), con targets articulares absolutos.
- Operación en simulación MuJoCo con modelo real2sim (pantalla derecha como pared de colisión, saggar de 400 g).
- No dispone de: tool calling, soporte de agentes, razonamiento multi-paso, capacidades multilingües, modo thinking, visión genérica ni audio.
- No se documenta soporte de prompt de texto ni instrucciones en lenguaje natural: la política está especializada en una única tarea y entorno.

## Casos de uso

- Evaluación de estrategias de aumento de datos en imitation learning: el checkpoint permite comparar directamente la mezcla 45 teleop + 22 D0NGTN frente a baselines entrenados solo con teleoperación, ya que el denominador común son los 45 layouts reales.
- Reproducción de experimentos de manipulación con MuJoCo real2sim: cargar `model.pt` con LeRobot 0.4.4 y evaluar la colocación del saggar sobre la bandeja derecha con el brazo derecho en el mismo entorno v7.
- Estudio de sim-to-real en tareas de precisión con objeto pesado: el saggar de 400 g y la pantalla como muro de colisión introducen restricciones de contacto que permiten medir la transferencia de políticas ACT a robots reales.
- Análisis de robustez frente a perturbaciones de trayectoria: los episodios D0NGTN con trayectorias gaussianas y tiempos de fase escalados sirven para estudiar cuánto generaliza la política a trayectorias no teleoperadas.
- Docencia y formación en políticas de imitación: ejemplo completo y replicable de entrenamiento ACT con LeRobot 0.4.4, incluyendo scripts, semilla, hiperparámetros y checkpoints cada 10.000 pasos.
- Benchmark interno de infraestructura de entrenamiento: 80.000 pasos con batch 32 en una B200 actúan como referencia para comparar tiempos de entrenamiento y memoria entre GPUs.
- Línea base para ablaciones de chunk size o normalización: el checkpoint a 80.000 pasos con chunk 30 y normalización mean/std sirve de punto de comparación si se reentrena con otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 1,4 GB, por lo que el checkpoint `model.pt` puede cargarse en cualquier GPU con al menos ~4-6 GB de VRAM libre (estimación basada en el tamaño del archivo más overhead de activaciones de imágenes 192 x 336 y chunk de 30 pasos).
- GPU recomendadas: no documentadas por el autor. El entrenamiento se realizó en una NVIDIA B200 con batch 32 y 80.000 pasos.
- Compatibilidad con GPU consumer: altamente probable en cualquier GPU con 8 GB o más (RTX 3060/4060 Ti/4070/4080/4090) dado el tamaño del checkpoint; no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 con `posco_act_task_train.py` como referencia de carga y evaluación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas ACT).
- Latencia y throughput estimados: no disponibles. ACT decodifica 30 pasos de acción por inferencia, lo que reduce el número de llamadas al modelo por control step, pero el autor no publica mediciones.
- Entorno de ejecución indicado: MuJoCo con modelo real2sim v7, dos cámaras renderizadas (cabeza y muñeca derecha), saggar de 400 g y pantalla derecha como muro de colisión.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT POSCO v7 (este checkpoint, 45 teleop + 22 D0NGTN) | ACT (LeRobot 0.4.4) | 1,4 GB en disco | Chunk 30 pasos de acción | no disponible | Hugging Face (`learner1119/...`) |
| Baseline ACT con solo 45 episodios teleop | ACT | no disponible | Chunk 30 pasos de acción | no disponible | No publicado en la información disponible |
| Políticas de imitación tipo Diffusion Policy / π0 | Difusión / VLA | no disponible | no disponible | no disponible | no disponible |
| Algoritmos RL para manipulación (PPO/SAC en MuJoCo) | Redes MLP con RL | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas formales ni de cifras de tasa de éxito frente a alternativas en la información proporcionada; las únicas alternativas de comparación serían los propios checkpoints intermedios (cada 10.000 pasos) del mismo entrenamiento.

## Limitaciones y advertencias

- Licencia no declarada: no se conoce si el uso comercial está permitido; antes de reutilizarlo hay que contactar con el autor o asumir restricciones.
- Política de una sola tarea y un solo entorno: no generaliza fuera de "square saggar onto right tray" con brazo y mano derechos en el modelo MuJoCo v7.
- Espacio de acción, cámaras, resolución (192 x 336) y modelo real2sim están fijados; cualquier cambio de sensores, layout o escala del objeto exigiría reentrenamiento.
- Sobreajuste a los 45 layouts concretos: aunque los episodios D0NGTN añaden variabilidad, no hay datos de generalización a nuevos layouts documentados.
- Riesgo de comportamiento frágil fuera de distribución (contactos con el muro de colisión, saggar de 400 g) sin métricas de éxito publicadas.
- Alucinación no aplica como LLM, pero sí el riesgo de acciones inseguras o sin sentido ante observaciones visuales anómalas; falta de evaluación publicada complica detectarlo a priori.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por terceros.
- Documentación mínima: sin model card estándar (sin licencia, idiomas, pipeline ni datos de entrenamiento completos fuera del README) y sin benchmarks publicados.
- Entrenado en una B200 con batch 32: reproducir el entrenamiento en hardware inferior puede requerir reducir batch y alterar la dinámica del AdamW.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d43-m45-square-joint27-s43-80k
- Script de entrenamiento referenciado en la model card: `posco_act_task_train.py` (no se proporciona URL directa en la información disponible)
- Dataset referenciado: `posco_r2s_v7_mixtp45d0ngtn22d43_m45_square_joint27` (episode list en `meta/subset.json`; no se proporciona URL directa)
- LeRobot: https://github.com/huggingface/lerobot (referencia de librería; enlace no incluido en la información original)
