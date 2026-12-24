# learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-80k` es una política de imitación para robótica manipulativa entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea única de manipulación: colocar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado de MuJoCo con real2sim.

El modelo se entrenó con 90 episodios (45 de teleoperación humana reproducidos en el simulador v7 y 45 de trayectorias planificadas sin esperas, "D0N") sobre los mismos 45 layouts reales. El estado y la acción son vectores `joint27` (7 articulaciones del brazo derecho y 20 de la mano derecha) en objetivos absolutos de articulación, con dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.

El interés de esta ficha es acotado: no es un modelo de lenguaje, sino un checkpoint de investigación de robótica con 0 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 0,6 GB y contiene pesos en `model.pt` junto con estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas) |

## Arquitectura y entrenamiento

ACT es un transformer entrenado por imitación supervisada que predice un fragmento (chunk) de 30 acciones futuras a partir de la observación actual. La entrada combina dos imágenes renderizadas de 192 x 336 píxeles (cámara de cabeza y cámara de muñeca derecha) con el estado `joint27`, y la salida son objetivos absolutos de articulación para el brazo y la mano derechos. La normalización emplea media y desviación típica calculadas sobre el conjunto de entrenamiento.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32 y semilla 42, durante 80 000 pasos con un checkpoint cada 10 000 pasos, en una única NVIDIA B200. El conjunto de datos mezcla dos fuentes sobre los mismos 45 layouts reales: teleoperación humana reproducida en el modelo MuJoCo v7 (45 episodios) y la ruta del planificador v7 sin ninguna espera (45 episodios). El entorno simulado incluye la pantalla derecha como pared de colisión y un saggar de 400 g. No se documenta ningún tipo de refuerzo (RLHF/DPO) ni datos adicionales.

## Capacidades

- Ejecución de una única tarea de manipulación: llevar el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de acción de 30 pasos en objetivos absolutos de articulación (`joint27`).
- Control de brazo derecho de 7 grados de libertad y mano derecha de 20 grados de libertad.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión general ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas de imitación en simulación: sirve como referencia para comparar la mezcla de datos de teleoperación frente a trayectorias planificadas sin esperas en la misma tarea.
- Estudio de real2sim en robótica: permite analizar cómo transfiere una política entrenada en MuJoCo con colisiones y masa realistas a un montaje físico equivalente.
- Generación de trayectorias de referencia: el checkpoint puede utilizarse para producir secuencias de objetivos articulares que después se filtran o se comparan con controladores clásicos.
- Análisis de la variabilidad por semilla y por paso: al existir checkpoints cada 10 000 pasos hasta 80 000, permite estudiar la evolución del error de imitación a lo largo del entrenamiento.
- Reproducción de experimentos de mezcla de datos: los 90 episodios están listados en `meta/subset.json`, lo que facilita repetir el entrenamiento con subconjuntos distintos.
- Docencia e investigación en aprendizaje por imitación: el pipeline de LeRobot 0.4.4 y el script `posco_act_task_train.py` permiten reproducir el flujo completo en una GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 0,6 GB, por lo que la inferencia cabe previsiblemente en GPUs de consumo, aunque no se documenta la cifra exacta.
- GPU de entrenamiento documentada: una NVIDIA B200 durante 80 000 pasos.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, cualquier GPU con al menos unos pocos GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se especifica.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-80k | no disponible | no disponible (chunk 30) | no disponible | no disponible | Hugging Face, 0 descargas |
| ACT estándar (LeRobot) | no disponible | chunk configurable | no disponible | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Diffusion Policy (LeRobot) | no disponible | horizonte configurable | no disponible | Apache 2.0 (LeRobot) | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo cubre la colocación del saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni a otras configuraciones de robot.
- Entrenado íntegramente en simulación (MuJoCo real2sim); el rendimiento en hardware físico no está documentado.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, error de trayectoria ni benchmarks; no hay evidencia cuantitativa de calidad.
- Depende de las cámaras y del renderizado de MuJoCo con las mismas resoluciones (192 x 336) y del espacio de articulaciones `joint27`; cualquier cambio en la cinemática o en la cámara invalida la política.
- Riesgo de sobreajuste a los 45 layouts del conjunto de entrenamiento; no se documenta evaluación en layouts no vistos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No es un modelo de lenguaje: no admite entrada de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- MuJoCo: https://mujoco.org
