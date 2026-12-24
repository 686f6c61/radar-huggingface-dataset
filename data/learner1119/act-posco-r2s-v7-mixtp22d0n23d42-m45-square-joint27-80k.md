# learner1119/act-posco-r2s-v7-mixtp22d0n23d42-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-mixtp22d0n23d42-m45-square-joint27-80k` es un modelo de política robótica de una sola tarea publicado por el usuario `learner1119` en Hugging Face. Implementa una política ACT (*Action Chunking Transformer*) entrenada con LeRobot 0.4.4 sobre datos de manipulación obtenidos en un entorno MuJoCo de real2sim (`posco_r2s_v7`). La tarea concreta es manipular un *saggar* cuadrado de 400 g llevando el brazo y la mano derechos hasta la bandeja derecha.

El entrenamiento utiliza un conjunto mixto de 45 episodios procedentes de dos fuentes emparejadas sobre los mismos 45 *layouts* reales: 22 episodios de teleoperación humana reproducida en el modelo MuJoCo (`tp`) y 23 episodios de trayectorias generadas por el planificador v7 sin esperas (`d0n`). El modelo predice *chunks* de 30 pasos de acción sobre un espacio conjunto de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha) en forma de objetivos articulares absolutos.

El repositorio ocupa 0,6 GB e incluye checkpoints de `model.pt` con pesos y estadísticas de normalización cada 10 000 pasos hasta los 80 000. Su interés es acotado: no es un modelo de propósito general, sino un artefacto experimental de investigación en aprendizaje por imitación para robótica, sin licencia, idiomas ni pipeline declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer, LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación: historial de imágenes y estado articulado; *chunk* de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) dentro de carpetas `checkpoint-<step>/`, con pesos y estadísticas de normalización |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer de imitación que consume observaciones visuales y el estado articular para predecir una secuencia de 30 acciones futuras. Las entradas visuales son dos cámaras renderizadas en MuJoCo: una cámara de cabeza y otra en la muñeca derecha, con resolución de 192 × 336 píxeles. El estado y la acción son un vector `joint27` compuesto por los 7 grados del brazo derecho y los 20 de la mano derecha, expresado como objetivos articulares absolutos. El entorno de simulación es un modelo real2sim con la pantalla derecha configurada como pared de colisión y un *saggar* de 400 g.

El conjunto de datos `posco_r2s_v7_mixtp22d0n23d42_m45_square_joint27` combina 22 episodios de teleoperación humana (`posco_r2s_v7_tp_m45_square_joint27`) y 23 episodios del planificador v7 sin esperas (`posco_r2s_v7_d0n_m45_square_joint27`). La partición se hizo con `numpy.default_rng(42).permutation(45)` aplicando la regla `tp perm[:22]` + `d0n perm[22:]`, de modo que ambos orígenes cubren los mismos 45 *layouts* reales. El entrenamiento usó normalización media/desvío, optimizador AdamW con tasa de aprendizaje 5e-5, *batch* de 32, semilla 42 y 80 000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10 000 pasos. El script de entrenamiento referenciado es `posco_act_task_train.py`. No se documentan en la información disponible datos de RLHF, DPO ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Control robótico de una sola tarea: levar el *saggar* cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de *chunks* de acción de 30 pasos sobre 27 grados de libertad (brazo derecho de 7 ejes y mano derecha de 20).
- Fusión visuomotora a partir de dos cámaras (cabeza y muñeca derecha) con imágenes de 192 × 336.
- Aprendizaje por imitación a partir de datos mixtos de teleoperación humana y planificador automatizado.
- No soporta *tool calling* ni *function calling*, ni razonamiento multi-paso simbólico, ni capacidades multilingües, ni modos de pensamiento, visión general o audio: es un modelo de política.
- Inferencia mediante `model.pt` con estadísticas de normalización integradas; requiere el stack LeRobot 0.4.4.

## Casos de uso

- Validación de entornos real2sim: ejecutar la política dentro del modelo MuJoCo `posco_r2s_v7` para comprobar que el comportamiento aprendido en simulación replica la tarea de manipulación del *saggar*.
- *Benchmarking* de arquitecturas de imitación: comparar ACT con *chunk* de 30 sobre el dataset `posco_r2s_v7_mixtp22d0n23d42_m45_square_joint27` como línea base reproducible (semilla 42, AdamW 5e-5, 80 000 pasos).
- Estudio de mezcla de datos teleoperados frente a planificados: el split 22/23 con permutación determinista permite cuantificar la contribución de cada fuente sobre los mismos 45 *layouts*.
- Investigación en manipulación con mano antropomórfica de 20 grados de libertad, aprovechando que la acción incluye los 20 ejes de la mano derecha como objetivos articulares.
- Reentrenamiento y *fine-tuning*: reutilizar `checkpoint-<step>/model.pt` y las estadísticas de normalización para experimentar con otras tasas de aprendizaje, otros números de episodios o ventanas de *chunk* distintas.
- Prototipado de evaluación de políticas en bucle cerrado sobre el simulador con colisión en la pantalla derecha, midiendo tasas de éxito en la colocación del *saggar* de 400 g en la bandeja.
- Reproducción de experimentos: la configuración completa (semilla, optimizador, *batch*, resolución de imagen, número de pasos) está documentada, lo que facilita la replicación académica en laboratorios con GPUs de alta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,6 GB) incluye varios checkpoints de `model.pt`, por lo que un único checkpoint en precisión de 32 bits ocupa una fracción de ese total.
- GPU recomendadas para entrenamiento: una NVIDIA B200 fue el hardware empleado en los 80 000 pasos. Para inferencia, no hay requisitos publicados.
- Cabe en GPU de consumo: no disponible; no se documenta el número de parámetros ni el consumo de memoria.
- Opciones de despliegue: inferencia vía LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos alternativos y el repositorio no declara métricas que permitan una comparación cuantitativa con otras políticas sobre el mismo *dataset*.

## Limitaciones y advertencias

- Modelo de una sola tarea y un único *layout* objetivo: no generaliza a otras tareas, objetos ni brazos; solo controla el brazo y la mano derechos.
- Licencia no especificada: no hay autorización explícita de uso comercial ni condiciones de redistribución, por lo que no debe asumirse ningún permiso.
- Idiomas y pipeline no declarados en la model card; es un artefacto de robótica y no un modelo de lenguaje, por lo que las etiquetas de idioma o pipeline generadas automáticamente no deben interpretarse.
- Entrenado íntegramente en simulación (MuJoCo real2sim); no hay evidencia de transferencia a hardware real en la información disponible.
- Riesgo de sobreajuste a los 45 *layouts* y a la mezcla exacta 22 teleoperación + 23 planificador; el resultado depende de esa partición concreta.
- Riesgo de alucinación no aplicable como tal, pero sí de predicciones de acción no válidas ante configuraciones de cámara, iluminación o estado inicial distintas de las del simulador.
- El repositorio incluye múltiples checkpoints (cada 10 000 pasos hasta 80 000); es necesario seleccionar explícitamente la carpeta `checkpoint-<step>` deseada.
- No se publican métricas de éxito, curvas de entrenamiento ni tamaño del modelo, lo que dificulta evaluar su calidad sin reproducir el experimento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0n23d42-m45-square-joint27-80k
- LeRobot (framework utilizado, versión 0.4.4): repositorio del proyecto LeRobot, no referenciado con URL en la model card.
