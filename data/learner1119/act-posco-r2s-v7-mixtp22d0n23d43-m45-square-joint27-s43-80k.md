# learner1119/act-posco-r2s-v7-mixtp22d0n23d43-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-mixtp22d0n23d43-m45-square-joint27-s43-80k` es una política robótica entrenada con el algoritmo ACT (Action Chunking Transformer) dentro del ecosistema LeRobot 0.4.4, publicada por el usuario learner1119. Se trata de un modelo de tipo *one-task policy*: realiza una única tarea de manipulación, concretamente colocar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado en MuJoCo correspondiente a un modelo real2sim del entorno POSCO v7.

El modelo se entrena con 45 episodios (22 de teleoperación humana reproducidos en el simulador y 23 generados por un planificador MP sin esperas), con observaciones de dos cámaras renderizadas (cabeza y muñeca derecha) y acciones en el espacio articular de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El checkpoint publicado corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 43, ejecutado en una única NVIDIA B200.

Su relevancia es metodológica más que de propósito general: sirve como referencia reproducible de comparación entre datos de teleoperación y datos de planificación en un mismo conjunto de layouts reales, y demuestra el flujo completo de entrenamiento y publicación de políticas ACT con LeRobot sobre un simulador físico. No es un modelo de lenguaje ni un modelo multimodal de propósito general: no procesa ni genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de troceado con chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización incluidos |
| Espacio de observacion | imágenes 192 x 336 de cámara de cabeza y muñeca derecha (render MuJoCo) |
| Espacio de accion | joint27: 7 articulaciones del brazo derecho + 20 de la mano derecha, objetivos absolutos |
| Chunk de acciones | 30 |
| Normalizacion | media/desviacion tipica (mean/std) |
| Entrenamiento | AdamW, learning rate 5e-5, batch 32, 80.000 pasos, semilla 43 |
| Checkpoints | uno cada 10.000 pasos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer condicionado por observaciones visuales que predice un trozo (*chunk*) de 30 acciones futuras en el espacio articular en lugar de una sola acción por paso. Las entradas son las imágenes de las cámaras de cabeza y muñeca derecha, redimensionadas a 192 x 336, y el estado articular; las salidas son objetivos articulares absolutos de 27 dimensiones. La normalización se aplica con media y desviación típica calculadas sobre el conjunto de datos, y las estadísticas se guardan junto a los pesos en cada `model.pt`.

El conjunto de datos `posco_r2s_v7_mixtp22d0n23d43_m45_square_joint27` combina 22 episodios de teleoperación humana (los episodios reales de teleoperación de los 45 layouts reproducidos en el modelo MuJoCo v7) y 23 episodios de planificación MP sin esperas (D0N). La partición se hace con la permutación `numpy.random.default_rng(43).permutation(45)`: los primeros 22 índices van a teleoperación y los 23 restantes a D0N, de modo que ambos subconjuntos cubren los mismos 45 layouts reales. El entorno simulado incluye una pared de colisión correspondiente a la pantalla derecha y un saggar de 400 g. El entrenamiento se ejecutó durante 80.000 pasos con AdamW a 5e-5, batch 32 y semilla 43, en una sola NVIDIA B200, guardando un checkpoint cada 10.000 pasos.

## Capacidades

- Política de manipulación robótica de una sola tarea: colocar un saggar cuadrado de 400 g con el brazo y la mano derechos sobre la bandeja derecha.
- Control articular continuo de 27 grados de libertad (7 del brazo derecho, 20 de la mano derecha) mediante objetivos absolutos.
- Predicción de chunks de 30 acciones, lo que permite ejecutar secuencias abiertas en bucle entre inferencias.
- Condicionamiento visual con dos cámaras: cámara de cabeza y cámara de muñeca derecha, a resolución 192 x 336.
- Funcionamiento en el simulador MuJoCo v7 (modelo real2sim) con la pantalla derecha modelada como pared de colisión.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, function calling, agentes, capacidades multilingües ni modos de razonamiento extendido: es exclusivamente una política de control motor.
- No dispone de visión generalista ni de audio; la entrada visual se limita a los dos renders del simulador.

## Casos de uso

- Reproducción de experimentos de comparación de datos: el checkpoint permite replicar la comparativa entre teleoperación humana y planificación MP (D0N) sobre los mismos 45 layouts, evaluando el impacto de la mezcla 22/23 en el éxito de la tarea.
- Evaluación en simulación real2sim: se puede cargar en MuJoCo v7 con el saggar de 400 g y la pared de colisión de la pantalla derecha para medir tasas de éxito y tiempos de ejecución sin hardware físico.
- Línea base para políticas de manipulación de una sola tarea: sirve como referencia de ACT con chunk 30, resolución 192 x 336 y 27 grados de libertad frente a políticas propias entrenadas con LeRobot.
- Estudio de la transferencia sim-a-real: al proceder de un modelo real2sim de POSCO, es un punto de partida para analizar la brecha entre el dominio simulado y el entorno físico antes de desplegar en el robot real.
- Análisis de la sensibilidad a la semilla y a la partición de datos: con semilla 43 y una permutación documentada, permite reproducir exactamente la división y estudiar la varianza entre particiones.
- Integración en pipelines de LeRobot: el formato `checkpoint-<step>/model.pt` con estadísticas incluidas permite cargarlo directamente con LeRobot 0.4.4 para entrenamientos incrementales o para servir la política en bucle cerrado.
- Validación de la evaluación por checkpoints: al publicarse checkpoints cada 10.000 pasos, se puede analizar la curva de rendimiento entre el paso 10.000 y el 80.000 para elegir el punto de parada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, lo que da un orden de magnitud para los pesos en precisión completa, pero no se especifica el consumo real en inferencia ni si el `model.pt` publicado corresponde a todos los checkpoints o a uno solo.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del repositorio (0,4 GB) es previsible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con estadísticas incluidas) y el script `posco_act_task_train.py`; no se documenta exportación a ONNX, TensorRT, GGUF ni integración con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del render de las dos cámaras MuJoCo a 192 x 336 y del entorno de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp22d0n23d43-m45-square-joint27-s43-80k | ACT (LeRobot 0.4.4), política de una tarea | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otras políticas ACT de LeRobot | ACT | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Políticas basadas en difusión (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa detallada con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni layouts distintos de los 45 incluidos en el conjunto de datos.
- Sin licencia declarada: no se especifica ningún permiso de uso comercial, modificación ni redistribución, por lo que no debe asumirse su uso en producción sin aclaración del autor.
- Sin idiomas ni modalidad de texto: no es un modelo de lenguaje; cualquier uso fuera del control robótico no está soportado.
- Riesgo de sobreajuste al simulador: los datos provienen de un modelo real2sim de MuJoCo v7 con la pantalla derecha como pared de colisión, y el rendimiento en el robot físico no está documentado.
- Evaluación inexistente: no hay métricas de éxito, ni curvas de aprendizaje, ni comparación con líneas base publicadas; las 0 descargas y 0 likes indican que el modelo no ha sido validado por terceros.
- Dependencia de la versión de LeRobot: el formato `checkpoint-<step>/model.pt` está asociado a LeRobot 0.4.4 y a `posco_act_task_train.py`, por lo que cambios de versión pueden romper la carga.
- Repositorio de tamaño reducido (0,4 GB) con checkpoints cada 10.000 pasos: conviene verificar qué checkpoints están realmente incluidos antes de asumir que se dispone de la serie completa.
- Sesgos conocidos: no disponibles; al ser una política entrenada con 45 episodios y una semilla fija (43), la varianza entre semillas no está caracterizada.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0n23d43-m45-square-joint27-s43-80k
