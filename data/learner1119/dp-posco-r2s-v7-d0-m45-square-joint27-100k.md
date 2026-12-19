# learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-100k` es una política de difusión (Diffusion Policy) de una sola tarea entrenada con LeRobot 0.4.4 para una tarea de manipulación robótica concreta: trasladar una caja de saggar cuadrada con el brazo y la mano derechos hasta la bandeja derecha. No es un modelo de lenguaje ni un modelo fundacional multimodal, sino un checkpoint de control robótico que mapea observaciones (dos cámaras y estado articular) a acciones de articulaciones, entrenado sobre el conjunto de datos sintéticos y real2sim `posco_r2s_v7_d0_m45_square_joint27`.

El repositorio ocupa 1,1 GB y contiene los pesos (`checkpoint-<step>/model.pt`) junto con las estadísticas de normalización. El entrenamiento se realizó durante 100.000 pasos con un horizonte de predicción de 32 y un espacio de acción/estado de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha). Su relevancia es acotada: sirve como referencia reproducible de un pipeline de imitación robótica (planificación de movimiento, real2sim en MuJoCo y política de difusión) más que como herramienta de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (implementación de LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de acciones: 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |
| Entrada | 2 observaciones de cámara (cabeza y muñeca derecha, render MuJoCo) de 192 x 336 píxeles + estado articular de 27 dimensiones |
| Salida | objetivos articulares absolutos de 27 dimensiones (brazo derecho 7 + mano derecha 20) |
| Escalado de estado/acción | [-1, 1] |
| Semilla | 42 |
| Pasos de entrenamiento | 100.000 (checkpoint cada 50.000) |
| Hardware de entrenamiento | 1 NVIDIA B200 |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, es decir, un modelo generativo que produce trayectorias de acción mediante un proceso de difusión condicionado por las observaciones. La configuración declarada incluye dos observaciones de cámara (cabeza y muñeca derecha, renderizadas en MuJoCo), horizonte de predicción de 32 pasos y acciones absolutas de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha). El estado y la acción se normalizan al rango [-1, 1].

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, tamaño de lote 32 y 100.000 pasos en una única NVIDIA B200, con semilla 42 y checkpoints cada 50.000 pasos. Los datos provienen del conjunto `posco_r2s_v7_d0_m45_square_joint27`: planificación de movimiento simple con el planificador v7 (D0), con pared en la comprobación de colisiones con margen de 5 cm, y 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera de datos). El modelo real2sim en MuJoCo incluye la pantalla derecha como pared de colisión y una caja de saggar de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generación de trayectorias de acción para una única tarea: trasladar una caja de saggar cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Control de 27 articulaciones (brazo derecho de 7 grados de libertad y mano derecha de 20), con objetivos articulares absolutos.
- Condicionamiento multimodal sobre dos cámaras (cabeza y muñeca derecha) más el estado articular.
- Planificación de movimiento de horizonte corto (32 pasos) mediante difusión.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de partida reproducible para estudiar cómo varía el rendimiento de una Diffusion Policy al cambiar el número de layouts (la escalera de datos v7) o el margen de colisión del planificador.
- Evaluación de pipelines real2sim: permite comparar políticas entrenadas con datos de MuJoCo (saggar de 400 g, pared de pantalla como obstáculo) frente a ejecuciones en el entorno real con los mismos 45 layouts.
- Benchmark interno de manipulación con mano articulada: el espacio de acción de 27 dimensiones (7 de brazo + 20 de mano) lo hace útil para medir el efecto de la destreza manual en tareas de recogida y colocación.
- Generación de demostraciones sintéticas: puede utilizarse como política experta en simulación para ampliar conjuntos de datos de la misma tarea antes de entrenar políticas más generales.
- Estudio de robustez a perturbaciones de cámara: al depender de dos vistas (cabeza y muñeca), permite analizar la sensibilidad a oclusiones o cambios de iluminación en el render.
- Validación de infraestructura de entrenamiento: el checkpoint (100.000 pasos, B200, LeRobot 0.4.4) sirve como referencia de tiempos y consumo para reproducir experimentos similares.
- No es adecuado para tareas distintas de la descrita ni para uso en producción fuera de este entorno robótico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior del tamaño de los pesos, pero no se especifica el consumo en inferencia.
- GPU de entrenamiento declarada: 1 NVIDIA B200.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (1,1 GB) es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0-m45-square-joint27-100k | Diffusion Policy (LeRobot 0.4.4) | no disponible | horizonte 32 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas de la escalera POSCO v7 (d0/m45) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo cubre el traslado de la caja de saggar cuadrada con brazo y mano derechos a la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado sobre 45 layouts concretos y un planificador v7 con margen de colisión de 5 cm; el rendimiento fuera de esa distribución no está caracterizado.
- Depende de un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g; cambios en masa, fricción o geometría pueden degradar el comportamiento.
- Requiere dos cámaras (cabeza y muñeca derecha) a 192 x 336; no hay información sobre robustez ante cambios de cámara o iluminación.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Repositorio sin descargas ni likes y creado en 2026-12-19; no hay evidencia pública de validación en entorno real.
- No se han publicado benchmarks ni métricas de éxito de la tarea.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de acciones fuera de distribución en estados no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-100k
- LeRobot 0.4.4: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace
- Paper de Diffusion Policy: no disponible en la información proporcionada
- Dataset `posco_r2s_v7_d0_m45_square_joint27`: no disponible como enlace
