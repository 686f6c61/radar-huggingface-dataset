# learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-s44-80k

## Resumen

El modelo `act-posco-r2s-v6-grp-s015-l10-square-joint27-s44-80k` es una política robótica de una sola tarea ("one-task policy") entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y su objetivo es controlar un brazo robótico con mano de 20 articulaciones para ejecutar la tarea concreta de colocar un saggar cuadrado (bandeja refractaria) en la bandeja derecha, dentro del contexto del proyecto POSCO v6 (comparativa TP vs MP vs GRP).

El entrenamiento se realizó sobre el dataset `MP_MuJoCo_GRP v6`, que contiene episodios de la política MP v6 ejecutados en MuJoCo con una banda gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, longitud de escala 1,0 s). El modelo consume observaciones de dos cámaras (cabeza y muñeca activa, renderizadas en MuJoCo) más el estado articular (`joint27`: 7 articulaciones del brazo + 20 de la mano) y produce objetivos articulares absolutos en forma de "action chunks" de 30 pasos.

Se trata de un checkpoint de investigación orientado a robótica de manipulación, no a un modelo de lenguaje: no tiene capacidades de texto, visión general ni tool calling. Su relevancia radica en que documenta una receta reproducible de entrenamiento de ACT con aumento de datos basado en bandas gaussianas y evaluación con layouts reales retenidos, útil para quienes trabajan en políticas visuomotoras de imitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que mapea observaciones (dos imágenes de 192 × 336 píxeles —cámara de cabeza y cámara de muñeca activa— más el vector de estado `joint27`) a un chunk de 30 acciones futuras expresadas como objetivos articulares absolutos (7 articulaciones del brazo activo + 20 de la mano activa). La normalización es media/desviación típica y el entrenamiento usa AdamW con learning rate 5e-5 y batch de 32, ejecutado durante 80 000 pasos con checkpoints cada 10 000 pasos sobre una única NVIDIA B200 y semilla 44.

Los datos provienen de `MP_MuJoCo_GRP v6`: episodios de la política MP v6 ejecutados en MuJoCo con una banda gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, longitud de escala 1,0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo, y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se retienen 10 layouts reales por tarea para evaluación. La innovación destacable es el aumento de datos mediante perturbaciones gaussianas correlacionadas sobre la trayectoria, pensado para mejorar la robustez frente a variaciones de ejecución.

## Capacidades

- Control visuomotor de manipulación robótica: genera comandos articulares absolutos para un brazo de 7 articulaciones y una mano de 20 articulaciones.
- Política de una sola tarea: colocar el saggar cuadrado en la bandeja derecha con el brazo y la mano derechos.
- Predicción por chunks de 30 pasos, lo que permite ejecutar secuencias de acción coherentes sin replanificación paso a paso.
- Entrada multimodal limitada a dos cámaras RGB (cabeza y muñeca) más estado articular.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión general, audio ni generación de texto.

## Casos de uso

- Investigación en imitación visuomotora: usar el checkpoint como referencia reproducible de una receta ACT completa (normalización, chunk de 30, AdamW 5e-5, batch 32) para comparar configuraciones en tareas de pick-and-place.
- Evaluación de robustez con layouts retenidos: los 10 layouts reales por tarea permiten medir la generalización de la política frente a configuraciones no vistas durante el entrenamiento.
- Benchmark interno POSCO v6 (TP vs MP vs GRP): el modelo sirve como una de las condiciones experimentales para comparar estrategias de generación de datos de entrenamiento.
- Simulación en MuJoCo de manipulación de saggares: integrar la política en un bucle de control en MuJoCo para validar el comportamiento antes de transferir a hardware.
- Estudio de aumento de datos con bandas gaussianas: analizar el efecto de sigma (0,15 rad) y la longitud de escala (1,0 s) sobre la tasa de éxito en tareas de colocación.
- Base para fine-tuning en tareas análogas: reentrenar el checkpoint con nuevos layouts o variaciones de la tarea de colocación en bandeja, partiendo de los pesos publicados.
- Docencia y reproducción de pipelines LeRobot: ejemplo completo de entrenamiento de ACT con LeRobot 0.4.4, desde la definición del dataset hasta el guardado de estadísticas de normalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,0 GB, lo que sugiere que el checkpoint cabe con holgura en GPUs de consumo, aunque no se especifica el consumo exacto.
- GPU de entrenamiento utilizada: una NVIDIA B200 durante 80 000 pasos.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del repositorio (1,0 GB) es plausible su ejecución en GPUs de consumo tipo RTX 3090/4090, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py`), carga directa de `checkpoint-<step>/model.pt` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia de políticas ACT de LeRobot, pero no se dispone de cifras de rendimiento para establecer una comparación cuantitativa con alternativas como Diffusion Policy o políticas basadas en VLA.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-s015-l10-square-joint27-s44-80k | no disponible | no aplica (chunk de 30) | no disponible | no disponible | Hugging Face (repo de 1,0 GB) |
| Alternativas ACT / Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el saggar cuadrado en la bandeja derecha; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Entrenado íntegramente en simulación (MuJoCo): no hay evidencia en la información disponible de transferencia a hardware real (sim-to-real).
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de benchmarks ni tasas de éxito publicadas: el rendimiento real es desconocido.
- Dependencia de cámaras y estado articular concretos (`joint27`, imágenes 192 × 336): cualquier cambio en la configuración de sensores invalida la política.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo se retienen 10 layouts reales por tarea para evaluar, lo que limita la estimación de generalización.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-s44-80k
- LeRobot 0.4.4 (framework de entrenamiento citado en la model card): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin URL disponible.
- Dataset `MP_MuJoCo_GRP v6`: mencionado en la model card, sin URL disponible.
- Paper de ACT (Action Chunking with Transformers): no se proporciona enlace en la información disponible.
