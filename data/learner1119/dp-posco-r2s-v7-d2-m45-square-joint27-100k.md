# learner1119/dp-posco-r2s-v7-d2-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d2-m45-square-joint27-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy (LeRobot 0.4.4) por el usuario `learner1119`. El objetivo es manipular un "square saggar" (bandeja refractaria cuadrada de 400 g) llevándolo con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado en MuJoCo con un modelo real2sim.

El modelo consume dos observaciones por paso (cámaras de cabeza y de muñeca derecha, renderizadas en MuJoCo) y produce objetivos absolutos de articulación para 27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha. Se entrenó durante 100.000 pasos con semilla 42 sobre una NVIDIA B200, con un horizonte de predicción de 32 pasos y entradas de imagen de 192 x 336 píxeles.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generalista, sino un artefacto de investigación reproducible dentro de la escalera de datos POSCO v7, útil para estudiar cómo escala el rendimiento de Diffusion Policy al aumentar el número de layouts reales (45) y al incorporar poses medias de teleoperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), política de una sola tarea |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones. Recibe dos observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y emite objetivos absolutos de articulación para 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El estado y las acciones se escalan al rango [-1, 1]. La longitud de las imágenes es de 192 x 336 píxeles y el horizonte de predicción es de 32 pasos.

El entrenamiento usó el conjunto de datos `posco_r2s_v7_d2_m45_square_joint27`, que combina el conjunto D1 con la pose media de aproximación teleoperada por distancia (15 cm) y la pose media de agarre teleoperada, sobre 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El entorno real2sim en MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g. Se optimizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32, durante 100.000 pasos con semilla 42, guardando un checkpoint cada 50.000 pasos, en una NVIDIA B200.

## Capacidades

- Generación de trayectorias de acción para una única tarea de manipulación: llevar el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Control de 27 grados de libertad mediante objetivos absolutos de articulación (brazo derecho de 7 DoF y mano derecha de 20 DoF).
- Percepción visual a partir de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Ejecución de políticas de imitación con horizonte de predicción de 32 pasos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de la escalera de datos POSCO v7 para comparar cómo varía el éxito de la política al cambiar el número de layouts reales (D1 frente a D2 frente a 45 layouts).
- Evaluación de real2sim en MuJoCo: permite medir la brecha entre simulación y realidad usando el modelo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g.
- Reproducción de experimentos de Diffusion Policy: el checkpoint y los scripts (`posco_act_task_train.py`) permiten repetir el entrenamiento con semilla 42 y comparar curvas de aprendizaje.
- Estudio de representaciones de acción: el espacio de 27 articulaciones (brazo más mano) sirve para analizar cómo Diffusion Policy modela manos diestras de 20 DoF junto con el brazo.
- Prototipado de pipelines de teleoperación a política: los datos incluyen poses medias de aproximación y agarre teleoperadas, útiles para validar métodos de inicialización de trayectorias.
- Benchmark interno de infraestructura: al haberse entrenado en una B200 durante 100.000 pasos, sirve como referencia de coste y throughput para políticas de difusión en ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior del tamaño en disco de los checkpoints, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje y no aplican a este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, Diffusion Policy (LeRobot 0.4.4) es la arquitectura base, pero no se han publicado métricas de este checkpoint que permitan una comparación cuantitativa con otras políticas de la misma tarea o de la escalera POSCO.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d2-m45-square-joint27-100k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las descritas.
- Depende del entorno simulado en MuJoCo con un modelo real2sim concreto (pantalla derecha como muro de colisión, saggar de 400 g); el rendimiento en el robot real no está documentado.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- No se han publicado métricas de éxito, benchmarks ni evaluación cuantitativa.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- El modelo no procesa texto ni lenguaje natural; las referencias a idiomas no aplican.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de trayectorias fuera de distribución ante layouts no vistos.
- El checkpoint se guarda cada 50.000 pasos; no se indica cuál de ellos es el recomendado para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d2-m45-square-joint27-100k
