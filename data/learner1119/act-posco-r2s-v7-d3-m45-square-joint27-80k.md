# learner1119/act-posco-r2s-v7-d3-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d3-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers, implementado en LeRobot 0.4.4) por el usuario `learner1119`. La tarea consiste en trasladar una pieza denominada "square saggar" (una bandeja o caja de 400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, dentro de un entorno simulado en MuJoCo que modela el escenario real POSCO v7.

El modelo no es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo) y el estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80 000 pasos con 45 layouts reales, datos aumentados con desviaciones aleatorias suaves y un currículo de datos en tres niveles (D3 = D2 + desviación aleatoria cuya desviación típica sigue la de la teleoperación según la distancia al agarre).

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla 42, checkpoints cada 10 000 pasos, entrenado en una NVIDIA B200) para estudiar la transferencia sim-a-real y el escalado de datos en manipulación robótica, no de un modelo de propósito general. El repositorio ocupa 0,8 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en directorios `checkpoint-<step>/`, con estadísticas de normalización incluidas |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un "chunk" de 30 acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada son imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a resolución 192 x 336) más el estado articular; la salida son objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). La normalización de entradas y salidas es media/desviación típica, con las estadísticas guardadas junto a los pesos en `model.pt`.

El entrenamiento usó el optimizador AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32, semilla 42 y 80 000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10 000 pasos. El conjunto de datos, `posco_r2s_v7_d3_m45_square_joint27`, corresponde al nivel D3 de una escalera de datos: D2 más una desviación aleatoria suave (solo en posición) cuya desviación típica replica la de la teleoperación en función de la distancia al punto de agarre, sobre 45 layouts reales que se mantuvieron en los siete conjuntos de la escalera. El entorno simulado es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y una pieza de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Ejecución de una única tarea de manipulación: llevar la "square saggar" con el brazo y la mano derechos hasta la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (brazo derecho de 7 + mano derecha de 20).
- Predicción de chunks de 30 acciones, lo que aporta suavidad y robustez frente a perturbaciones puntuales.
- Percepción visual a partir de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de imitación robótica: sirve como referencia para replicar el pipeline ACT de LeRobot 0.4.4 con el mismo currículo de datos (D3, 45 layouts) y comparar curvas de entrenamiento checkpoint a checkpoint.
- Evaluación de transferencia sim-a-real: el checkpoint se entrenó sobre un modelo real2sim de MuJoCo con colisión en la pantalla derecha, por lo que es adecuado para medir la brecha entre política simulada y ejecución en el robot físico POSCO.
- Estudio de aumento de datos por desviación teleoperada: permite analizar si la perturbación aleatoria escalada por distancia al agarre mejora la robustez frente a variaciones de layout.
- Línea base en experimentos de escalado de datos: al existir siete conjuntos en la escalera v7, este checkpoint (D3, 45 layouts) sirve como punto intermedio para comparar con D1, D2 y niveles superiores.
- Docencia y formación en políticas de chunking: ejemplo autocontenido de ACT con configuración explícita (chunk 30, AdamW 5e-5, lote 32, imágenes 192 x 336) para explicar el funcionamiento de las políticas de imitación modernas.
- Depuración de pipelines de robótica: útil para validar la integración de LeRobot con MuJoCo, la carga de `model.pt` con estadísticas de normalización y el formateo de observaciones de cámara y estado articular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de agarre ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- El repositorio ocupa 0,8 GB, lo que sugiere que el checkpoint cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM en inferencia, aunque el dato exacto de VRAM no está disponible.
- Entrenamiento realizado en una NVIDIA B200; no se especifica el tiempo total de entrenamiento.
- Para inferencia, una GPU de consumo como una RTX 3060 o superior debería ser suficiente dado el tamaño del repositorio, aunque no hay mediciones publicadas.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con estadísticas de normalización) y el simulador MuJoCo para el entorno real2sim. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d3-m45-square-joint27-80k | ACT (política de imitación) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, repo de 0,8 GB |
| Otros checkpoints de la escalera POSCO v7 | ACT | no disponible | chunk de 30 acciones | no disponible | no disponible en la información proporcionada |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | chunk configurable | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la información proporcionada solo describe este checkpoint y menciona la existencia de siete conjuntos en la escalera de datos v7 sin detallar sus resultados.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las de entrenamiento.
- Entrenada sobre renders de MuJoCo (real2sim), por lo que el rendimiento en el robot físico puede degradarse respecto al simulado; no se publican métricas de transferencia real.
- Depende de 45 layouts concretos y de una pieza de 400 g; cambios en el peso, la fricción o la geometría de la bandeja pueden invalidar la política.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin descargas ni "likes" registrados y con fecha de creación reciente (2026-12-19), no hay evidencia comunitaria de reproducibilidad ni de calidad del checkpoint.
- El checkpoint concreto evaluado corresponde al paso 80 000; no se informa de qué checkpoint de la serie (cada 10 000 pasos) ofrece el mejor rendimiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d3-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
