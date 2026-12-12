# learner1119/act-posco-real10-round-eef29-80k

## Resumen

`act-posco-real10-round-eef29-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la versión 0.4.4 de LeRobot. La desarrolla el usuario `learner1119` y su objetivo es ejecutar una maniobra concreta de manipulación: coger con el brazo y la mano izquierdos la saggar redonda (un recipiente cerámico de la industria del acero) y depositarla sobre la bandeja izquierda. El modelo se ha entrenado sobre episodios reales de teleoperación del robot FFW SH5 en las instalaciones de POSCO, a 10 fps.

El interés de esta ficha es acotado: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de política visomotora para un robot específico y una tarea específica. El repositorio ocupa 1,7 GB y contiene pesos junto con las estadísticas de normalización necesarias para la inferencia. Se entrenó durante 80 000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10 000 pasos.

La relevancia práctica es la de un artefacto reproducible de robótica industrial: documenta con precisión el espacio de estados y acciones (eef29), el esquema de datos, la resolución de imagen y los hiperparámetros, lo que permite reentrenar o evaluar la política dentro del mismo stack de LeRobot y del modelo cinemático `rim_v6` del robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 pasos de acción) |
| Tipos de cuantización | no disponible (checkpoint en `model.pt`, sin variantes GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder pensado para imitación visomotora que predice un chunk de acciones futuras en lugar de una sola acción, lo que reduce el error de acumulación típico de las políticas reactivas. En este caso el chunk es de 30 pasos. La entrada combina imágenes de dos cámaras (cabeza y muñeca activa) a resolución 192 x 336, junto con el estado del robot; la salida es el vector de acción eef29.

El espacio eef29 se define como la pose del sitio de la palma activa (`lpalm` / `rpalm`) en `arm_base_link`, expresada como xyz más las dos primeras filas de la matriz de rotación R (9 dimensiones), más los 20 joints de la mano activa. La pose de estado se calcula por cinemática directa de los joints medidos y la de acción por cinemática directa de los joints comandados, ambas sobre el modelo `rim_v6` del robot `ffw_sh5`; en inferencia los objetivos de joint se recuperan mediante la cinemática inversa de `rim_v6`.

El entrenamiento usó AdamW con learning rate 5e-5, batch 32, normalización media/desviación estándar y semilla 42, durante 80 000 pasos en una NVIDIA B200. El dataset son los episodios de la tarea redonda de `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios reservados (uno de cada diez de la tarea) para seleccionar el checkpoint por error de acción. El script de entrenamiento citado es `posco_act_task_train.py`. No se documenta uso de RLHF, DPO ni aumento de datos adicional.

## Capacidades

- Ejecución de una única tarea de manipulación: trasladar la saggar redonda con el brazo y la mano izquierdos a la bandeja izquierda.
- Política visomotora que consume dos flujos de cámara (cabeza y muñeca activa) y el estado propioceptivo del robot.
- Predicción de chunks de 30 acciones, con control a 10 fps.
- Salida en espacio de efector final (eef29) con conversión a objetivos de joint mediante IK de `rim_v6`.
- Control coordinado de brazo y mano de 20 grados de libertad.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de una celda de manipulación en la industria del acero: la política ejecuta el ciclo de recogida y depósito de la saggar redonda sobre la bandeja izquierda, sustituyendo la teleoperación en esa estación concreta.
- Base para aprendizaje por imitación en producción: sirve como punto de partida para reentrenar con nuevos episodios de la misma tarea cuando cambien las condiciones de iluminación o la disposición de la bandeja.
- Evaluación de pipelines de LeRobot: el checkpoint y sus estadísticas permiten validar de extremo a extremo la cadena de datos, normalización, inferencia e IK en el robot FFW SH5.
- Selección y comparación de checkpoints: al guardarse cada 10 000 pasos y reservarse 8 episodios de validación, permite estudiar la curva de error de acción frente al número de pasos.
- Investigación en chunking de acciones: el chunk de 30 a 10 fps es un caso concreto para medir el compromiso entre reactividad y suavidad del movimiento en tareas de pick-and-place.
- Docencia y reproducción: la model card detalla hiperparámetros, semilla y composición del dataset, lo que facilita replicar el experimento en un entorno con hardware equivalente.
- Integración con cinemática propia: dado que la acción se define en pose de palma y se resuelve por IK, puede adaptarse a variantes del robot que compartan el modelo `rim_v6`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que se reservaron 8 episodios (uno de cada diez de la tarea) para elegir el checkpoint por error de acción, pero no se aportan las cifras de dicho error ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,7 GB y contiene checkpoints en `model.pt`; el consumo exacto depende del número de parámetros, que no se documenta.
- GPU de entrenamiento: una NVIDIA B200 para 80 000 pasos.
- GPU recomendadas para inferencia: no disponibles; al tratarse de una política de control a 10 fps, se requiere una GPU con latencia baja y estable, típicamente de gama profesional o de centro de datos.
- ¿Cabe en GPU de consumo? No disponible; sin el recuento de parámetros no puede confirmarse.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control opera a 10 fps y el chunk de 30 acciones implica predicciones cada 30 pasos de control, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-real10-round-eef29-80k | ACT (LeRobot 0.4.4) | Una tarea: saggar redonda a bandeja izquierda | chunk 30 a 10 fps | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | ACT | Tareas de manipulación diversas | variable | según checkpoint | no disponible |
| Políticas tipo diffusion policy | Diffusion policy | Manipulación visomotora | variable | según implementación | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras maniobras, objetos ni disposiciones de la celda sin reentrenamiento.
- Depende del modelo cinemático `rim_v6` y del robot `ffw_sh5`; el espacio eef29 y la IK asociada no son portables a otros robots sin adaptación.
- Entrenada con datos de teleoperación de un entorno concreto (POSCO, 12-09); cambios en iluminación, cámaras o posición de la bandeja pueden degradar el comportamiento.
- Licencia no especificada: no puede asumirse uso comercial sin confirmación del autor.
- Sin métricas publicadas de éxito en la tarea ni de error de acción, lo que impide estimar su fiabilidad en producción.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras ante entradas fuera de distribución.
- Solo se han documentado dos cámaras (cabeza y muñeca activa); la ausencia de otras vistas limita la robustez ante oclusiones.
- No se detallan sesgos de dataset ni la composición demográfica o de condiciones de los episodios, por lo que no puede evaluarse su sesgo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-real10-round-eef29-80k
- Dataset citado: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
- ACT (paper Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
