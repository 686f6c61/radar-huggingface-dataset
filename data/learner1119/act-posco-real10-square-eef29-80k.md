# learner1119/act-posco-real10-square-eef29-80k

## Resumen

act-posco-real10-square-eef29-80k es una política de imitación de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la implementación de LeRobot 0.4.4. La desarrolla el usuario learner1119 y resuelve una tarea concreta de manipulación robótica: colocar un cuenco cuadrado (square saggar) con el brazo y la mano derechos sobre la bandeja derecha. No es un modelo de lenguaje ni un modelo fundacional multimodal, sino un checkpoint de control motor entrenado sobre datos de teleoperación reales.

El modelo parte del dataset de episodios cuadrados de learner1119/261209-POSCO-merge-10fps-sim-text a 10 fps, del que se reservan 8 episodios (uno de cada diez) para seleccionar el checkpoint según el error de acción. La entrada combina la pose del efector final (eef29: posición xyz más las dos primeras filas de la matriz de rotación, calculadas por cinemática directa del modelo rim_v6 ffw_sh5) con las 20 articulaciones de la mano, y dos cámaras: cabeza y muñeca activa. Las salidas son objetivos articulares que se resuelven mediante cinemática inversa rim_v6 en inferencia.

Su relevancia es acotada pero clara para quien trabaja en robótica de imitación: documenta un pipeline completo y reproducible (dataset, script de entrenamiento, semilla, rejilla de checkpoints) sobre hardware de gama alta (una NVIDIA B200) y con un formato de acción poco habitual, que codifica la orientación de forma parcial (solo dos filas de R) en lugar de usar cuaterniones o rotaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | model.pt (checkpoint de PyTorch con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con decodificación por chunks: el modelo predice una secuencia de 30 acciones futuras de forma conjunta en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza la trayectoria. La entrada combina observaciones visuales de dos cámaras (cabeza y muñeca de trabajo) a resolución 192 x 336, el estado propioceptivo del efector final (xyz más dos filas de la matriz de rotación, 9 dimensiones) y las 20 articulaciones de la mano. La normalización es media/desviación típica sobre estados y acciones.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32 y semilla 42, durante 80 000 pasos con un checkpoint cada 10 000, sobre una única NVIDIA B200. Los datos provienen de teleoperación real a 10 fps del dataset 261209-POSCO-merge-10fps-sim-text, restringido a los episodios de la tarea cuadrada y excluyendo 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint por error de acción. No se documenta el número total de episodios ni de tokens/pasos de entrenamiento efectivos.

## Capacidades

- Ejecución de una única tarea de manipulación: colocar el cuenco cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de 30 acciones con objetivos articulares, resueltos a comandos de robot mediante cinemática inversa rim_v6.
- Fusión de dos vistas de cámara (cabeza y muñeca activa) con estado propioceptivo del efector final y de la mano.
- Control de mano antropomórfica de 20 articulaciones junto con el brazo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Automatización de una celda de pick-and-place concreta: el checkpoint se carga en LeRobot y se ejecuta en bucle cerrado sobre el robot real para colocar el cuenco cuadrado en la bandeja derecha, con la política seleccionada por error de acción sobre los 8 episodios reservados.
- Reproducción de experimentos de imitación: sirve como referencia para comparar variantes de ACT (distinto chunk, distinta resolución de imagen o distinto esquema de acción) manteniendo fijo el dataset y la semilla.
- Evaluación de esquemas de acción parciales: al codificar la orientación con solo dos filas de la matriz de rotación, permite estudiar el impacto de esta representación frente a cuaterniones o rotaciones completas en tareas de colocación.
- Integración en pipelines de LeRobot: el formato checkpoint-<step>/model.pt con pesos y estadísticas facilita cargar el modelo con la API de LeRobot 0.4.4 y evaluarlo contra los checkpoints intermedios de la rejilla de 10 000 pasos.
- Estudio de selección de checkpoint: los 8 episodios reservados permiten analizar curvas de error de acción frente a pasos de entrenamiento y detectar sobreajuste en tareas con pocos datos.
- Docencia y prototipado en robótica de imitación: como ejemplo completo de extremo a extremo (dataset, script posco_act_task_train.py, semilla y hardware) para quienes se inician en políticas visomotoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que la selección de checkpoint se hace por error de acción sobre 8 episodios reservados, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,2 GB, lo que sugiere un modelo pequeño que probablemente quepa en GPU de consumo, pero no se confirma.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint, una RTX 4090 o superior debería ser suficiente, aunque no está verificado.
- Despliegue: el checkpoint se carga con LeRobot 0.4.4 (model.pt con pesos y estadísticas); no se documentan exportaciones a GGUF, ONNX ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-real10-square-eef29-80k | ACT (LeRobot 0.4.4) | Colocación de cuenco cuadrado | chunk 30 | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | ACT | Tareas de manipulación diversas | variable | según checkpoint | Hugging Face |
| Políticas tipo Diffusion Policy | Difusión | Manipulación visomotora | horizonte variable | según checkpoint | Hugging Face |
| Políticas tipo VLA (p. ej. OpenVLA) | Transformer visión-lenguaje-acción | Manipulación guiada por instrucciones | variable | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo ejecuta la tarea cuadrada descrita; no generaliza a otras tareas, objetos ni posiciones sin reentrenamiento.
- Dependencia del entorno: asume el modelo cinemático rim_v6 ffw_sh5, el esquema eef29 y las cámaras cabeza y muñeca; cualquier cambio de calibración o de montaje puede degradar el comportamiento.
- Representación de orientación parcial: usar solo las dos primeras filas de la matriz de rotación puede limitar la precisión en orientaciones cercanas a configuraciones degeneradas.
- Riesgo de sobreajuste: con 8 episodios reservados para selección y un dataset restringido a una tarea, la validación es limitada.
- Sin datos de licencia: no se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita.
- Sin información sobre sesgos, alucinación o idiomas: no aplica en el sentido habitual, pero tampoco se documenta el comportamiento ante distribuciones de entrada fuera del dominio de entrenamiento.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-real10-square-eef29-80k
- Dataset de origen: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot: https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
