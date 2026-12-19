# learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0m-m45-square-joint27-s43-100k` es un checkpoint de política robótica basado en Diffusion Policy, publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: se trata de un policy de una sola tarea entrenado para manipular un "square saggar" (una bandeja cuadrada) depositándolo con el brazo y la mano derechos sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo mediante un modelo real2sim.

El modelo forma parte de una "escalera de datos" (data ladder) denominada POSCO v7, con la variante de datos `posco_r2s_v7_d0m_m45_square_joint27`. El entrenamiento emplea 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera), un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. Las observaciones son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y el espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos absolutos de articulación).

El repositorio ocupa 1,1 GB y contiene checkpoints de pesos `model.pt` con pesos y estadísticas de normalización. Es relevante únicamente como artefacto de investigación en aprendizaje por imitación robótica; no tiene uso como modelo de IA generativa de texto, visión o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (implementación LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos; 2 observaciones) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica: modelo de acción robótica) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, incluye pesos y estadísticas) |

Otros parámetros relevantes del entrenamiento:

| Parametro | Valor |
|---|---|
| Optimizador | AdamW, learning rate 1e-4 con scheduler coseno |
| Batch size | 32 |
| Resolución de imagen | 192 x 336 |
| Pasos de entrenamiento | 100.000 (checkpoint cada 50.000) |
| Semilla | 43 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Escalado de estado/acción | [-1, 1] |
| Entrada de estado/acción | `joint27` (brazo derecho 7 + mano derecha 20, objetivos absolutos) |
| Cámaras | cabeza + muñeca derecha (render MuJoCo) |
| Script de entrenamiento | `posco_act_task_train.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy tal como se implementa en LeRobot 0.4.4: una política condicionada por observaciones (dos vistas de cámara y estado articular) que genera trayectorias de acción mediante un proceso de difusión denoising sobre un horizonte de 32 pasos. El estado y la acción se normalizan al rango [-1, 1] y se expresan como objetivos absolutos de articulación para el brazo derecho (7 grados de libertad) y la mano derecha (20 grados de libertad).

El entrenamiento se realizó durante 100.000 pasos con AdamW (learning rate 1e-4, scheduler coseno) y batch de 32, sobre una única NVIDIA B200, con semilla 43 y guardado de checkpoint cada 50.000 pasos. Los datos provienen de la variante `posco_r2s_v7_d0m_m45_square_joint27`: D0M combina las partes móviles de D0 con la velocidad de movimiento de D1, manteniendo las esperas de D0 y eliminando las pausas de D1; se usan 45 layouts reales y un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. No se especifican en la información disponible el número total de episodios, la composición exacta del dataset ni si hubo etapas de RL/DPO (no aplica en un policy de imitación).

## Capacidades

- Generación de trayectorias de acción continua para un brazo y mano derechos en un entorno simulado MuJoCo.
- Condicionamiento multimodal por imagen: dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336.
- Control articular de 27 grados de libertad (7 brazo + 20 mano) mediante objetivos absolutos normalizados a [-1, 1].
- Ejecución de una única tarea: depositar un saggar cuadrado de 400 g con el brazo y la mano derechos sobre la bandeja derecha.
- Política de horizonte 32 pasos con predicción por difusión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión general fuera del entorno de entrenamiento.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve como referencia reproducible (semilla 43, 100.000 pasos, B200) para estudiar el efecto de la variante de datos D0M frente a D0 y D1 en la escalera POSCO v7.
- Evaluación de políticas de difusión en simulación: permite medir la tasa de éxito de la tarea "square saggar a bandeja derecha" sobre los 45 layouts reales del conjunto `m45`, útil para comparar arquitecturas o hiperparámetros.
- Real2sim y transferencia sim-a-real: al entrenarse sobre un modelo MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g, el checkpoint es un candidato para validar pipelines de transferencia a un robot físico con brazo y mano derechos.
- Benchmark interno de LeRobot 0.4.4: el repositorio incluye el script `posco_act_task_train.py`, por lo que puede usarse como caso de prueba de la versión 0.4.4 del framework (formato `model.pt` con pesos y estadísticas).
- Estudio de sensibilidad a la resolución de entrada: con imágenes de 192 x 336 y dos cámaras, el checkpoint permite analizar el impacto de la resolución y del número de vistas en tareas de manipulación fina.
- Reentrenamiento o fine-tuning en tareas de manipulación de objetos con forma cuadrada: los pesos pueden servir de inicialización para variantes de la escalera de datos o para tareas relacionadas con el mismo robot y las mismas cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,1 GB en disco, lo que da una cota inferior del tamaño de los pesos, pero no se especifica el pico de memoria en inferencia.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, pero no se indican requisitos mínimos para inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un policy de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El checkpoint pertenece a la escalera POSCO v7 (variantes D0, D0M, D1 y conjuntos de layouts), pero no se aportan datos de rendimiento de esas variantes ni de otras políticas de difusión para la misma tarea.

## Limitaciones y advertencias

- Es un policy de una sola tarea: no generaliza a otras tareas, objetos, brazos o cámaras distintas de las usadas en entrenamiento.
- Entrenado sobre 45 layouts reales y un modelo MuJoCo concreto (pantalla derecha como muro de colisión, saggar de 400 g); el rendimiento fuera de esa distribución no está caracterizado.
- No se especifica licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita.
- No se publican métricas de éxito, benchmarks ni curvas de entrenamiento; no es posible evaluar su calidad a partir de la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- El formato `model.pt` incluye estadísticas de normalización, por lo que debe cargarse con el pipeline de LeRobot 0.4.4 y no como un checkpoint genérico de PyTorch.
- No es un modelo de lenguaje ni multimodal de propósito general: no debe usarse para generación de texto, código, visión general ni razonamiento.
- La fecha de creación del repositorio (2026-12-19) y la ausencia de metadatos de licencia e idioma impiden verificar su procedencia y condiciones de uso.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0m-m45-square-joint27-s43-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
