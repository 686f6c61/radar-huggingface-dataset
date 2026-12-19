# learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d1-m45-square-joint27-s43-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy (LeRobot 0.4.4) por el usuario `learner1119`. La tarea consiste en manipular un "square saggar" (bandeja refractaria cuadrada) depositándolo con el brazo y la mano derechos sobre la bandeja derecha. El modelo consume dos observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos absolutos de articulaciones para un espacio de 27 grados de libertad (7 del brazo derecho + 20 de la mano derecha).

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d1_m45_square_joint27`, que combina 45 layouts reales con un modelo real2sim en MuJoCo (incluyendo una pared de colisión correspondiente a la pantalla derecha y una masa de 400 g para el saggar). Se ejecutaron 100 000 pasos con semilla 43 en una NVIDIA B200, guardando checkpoints cada 50 000 pasos. El repositorio ocupa 1,1 GB y no incluye pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

Es relevante como ejemplo reproducible de entrenamiento de políticas de difusión para manipulación diestra con manos articuladas de 20 DoF, un escenario poco frecuente en datasets públicos, y por su enfoque de re-temporización de demostraciones teleoperadas (eliminación de paradas cerca del agarre y cierre de la mano en movimiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), horizonte 32, 2 observaciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 2 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Diffusion Policy: una red de difusión condicionada por observaciones (imágenes de cámara de cabeza y muñeca derecha, más estado articular) que genera una secuencia de acciones de horizonte 32. El espacio de estado y acción es `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha) con objetivos articulares absolutos, escalados al rango [-1, 1]. Las imágenes de entrada tienen resolución 192 x 336 píxeles.

El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 y scheduler coseno, batch de 32, durante 100 000 pasos con semilla 43, en una NVIDIA B200. El dataset `posco_r2s_v7_d1_m45_square_joint27` se construyó a partir de 45 layouts reales (los conservados por los siete conjuntos de la "data ladder" POSCO v7) y un modelo real2sim en MuJoCo con una pared de colisión correspondiente a la pantalla derecha y un saggar de 400 g. Una innovación destacable es la re-temporización de las demostraciones teleoperadas (variante D1): se eliminan las paradas cerca del agarre y se hace que la mano cierre mientras se mueve, lo que reduce pausas y mejora la fluidez de la trayectoria aprendida.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica de una sola tarea (colocar un saggar cuadrado en la bandeja derecha).
- Control de un brazo derecho de 7 DoF y una mano diestra de 20 DoF mediante objetivos articulares absolutos.
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Predicción de secuencias de acciones de horizonte 32 (planificación implícita a corto plazo).
- Ejecución en bucle cerrado con re-planificación por difusión.
- No soporta tool calling, agentes, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Manipulación diestra en laboratorio: el modelo puede controlar una mano de 20 DoF para agarrar y colocar un objeto de 400 g, aprovechando el condicionamiento por cámara de muñeca para el ajuste fino del agarre.
- Investigación en políticas de difusión: sirve como referencia reproducible (semilla 43, 100 000 pasos, checkpoints cada 50 000) para comparar variantes de re-temporización de demostraciones (D0 frente a D1).
- Simulación real2sim en MuJoCo: al haberse entrenado con un modelo real2sim que incluye la pared de colisión de la pantalla derecha, es adecuado para validar políticas antes de transferirlas a hardware.
- Benchmark de manos articuladas: el espacio `joint27` permite evaluar el rendimiento de Diffusion Policy en espacios de acción de alta dimensión frente a políticas de espacio cartesiano.
- Generación de datos sintéticos de trayectorias: las muestras de la política pueden usarse para aumentar datasets de manipulación de saggar en layouts variados.
- Estudio de robustez a variaciones de layout: los 45 layouts del dataset permiten analizar la generalización de la política a configuraciones de escena no vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,1 GB, lo que sugiere un modelo de tamaño moderado, pero no se especifica el desglose por checkpoint.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, pero no se indica el requisito mínimo de inferencia.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de difusión para manipulación (por ejemplo, Diffusion Policy original de Chi et al. o variantes en LeRobot) comparten el mismo esquema de horizonte de acción y condicionamiento por imágenes, pero no se dispone de cifras comparativas verificables para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación fuera de colocar el saggar cuadrado en la bandeja derecha.
- Entrenado en simulación real2sim (MuJoCo) con 45 layouts; el rendimiento en el mundo real no está documentado en la información disponible.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin pipeline, idiomas ni metadatos de evaluación declarados en Hugging Face.
- El repositorio contiene checkpoints intermedios (cada 50 000 pasos) sin indicación de cuál es el recomendado para producción.
- Riesgo de sobreajuste a los 45 layouts del dataset y a las condiciones de iluminación y cámara del simulador.
- Dependencia de la versión LeRobot 0.4.4 y de las estadísticas de normalización incluidas en `model.pt`; cambios de versión pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-s43-100k
- LeRobot (framework): https://github.com/huggingface/lerobot
- Diffusion Policy (paper de referencia): https://arxiv.org/abs/2303.04137
- MuJoCo: https://mujoco.org
