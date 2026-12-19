# learner1119/act-posco-r2s-v7-d2-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d2-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea de manipulación concreta: colocar un saggar cuadrado (una bandeja cerámica de 400 g) sobre la bandeja derecha mediante el brazo y la mano derechos, en un entorno simulado en MuJoCo con un modelo real2sim.

El interés técnico está en que documenta una escalera de datos ("POSCO v7 data ladder"): el conjunto `posco_r2s_v7_d2_m45_square_joint27` corresponde al nivel D2, que amplía D1 con la trayectoria media de teleoperación de aproximación por distancia (15 cm) y la pose media de agarre, sobre 45 layouts reales que las siete versiones de la escalera conservaron. El modelo predice 30 pasos de acción (chunk 30) en el espacio de articulaciones `joint27` (7 del brazo derecho + 20 de la mano derecha) a partir de dos cámaras (cabeza y muñeca derecha).

Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot: incluye receta de entrenamiento completa (AdamW a 5e-5, batch 32, 80.000 pasos, semilla 43, una NVIDIA B200), checkpoints cada 10.000 pasos y pesos en `checkpoint-<step>/model.pt`. No es un modelo de lenguaje: no tiene contexto de texto ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice bloques ("chunks") de acciones futuras en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza la ejecución. En esta configuración el modelo consume imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo, a 192 x 336 píxeles) y produce 30 pasos de objetivos articulares absolutos sobre `joint27`: 7 articulaciones del brazo derecho y 20 de la mano derecha. La normalización es media/desviación estándar.

El entrenamiento usó el script `posco_act_task_train.py` con AdamW a tasa 5e-5, batch 32, semilla 43 y 80.000 pasos en una sola NVIDIA B200, guardando checkpoint cada 10.000 pasos. El dato de entrenamiento proviene de teleoperación con un modelo real2sim de MuJoCo que incluye la pantalla derecha como muro de colisión y un saggar de 400 g; el nivel D2 del dataset añade a D1 la aproximación media por distancia (15 cm) y la pose media de agarre, sobre 45 layouts reales. No se documenta número de episodios, tokens ni fases de RLHF/DPO (no aplican a imitación supervisada).

## Capacidades

- Ejecución de una única tarea de manipulación: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones en espacio articular absoluto (`joint27`).
- Política condicionada por visión: dos flujos de imagen (cabeza y muñeca derecha) a 192 x 336.
- Control de mano dextra de 20 articulaciones junto con brazo de 7 articulaciones.
- Aprendizaje por imitación a partir de teleoperación (sin recompensa explícita).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni visión general fuera del dominio de la tarea.

## Casos de uso

- Evaluación de escaleras de datos en imitación: comparar el checkpoint de 80.000 pasos del nivel D2 frente a los niveles D0/D1 para medir el efecto de añadir la aproximación media y la pose media de agarre sobre la tasa de éxito.
- Reproducción de experimentos real2sim: usar el modelo MuJoCo descrito (pantalla derecha como muro, saggar de 400 g) para validar la política en simulación antes de transferirla a hardware.
- Selección de checkpoint: los checkpoints cada 10.000 pasos permiten trazar curvas de éxito frente a pasos y detectar sobreajuste o colapso de la política.
- Línea base para manipulación de objetos cerámicos: sirve como referencia de política de una tarea para comparar con métodos posteriores (difusión, flow matching) sobre el mismo dataset.
- Estudio de control articular absoluto: útil para analizar cómo se comporta una política que emite objetivos `joint27` absolutos frente a políticas en espacio cartesiano o de velocidad.
- Docencia y prototipado con LeRobot: ejemplo mínimo y autocontenido de entrenamiento ACT con receta completa (optimizador, batch, semilla, resolución de imagen) en un solo repositorio de 0,6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que da una cota superior aproximada del peso de los checkpoints; el consumo real de inferencia de ACT con dos cámaras a 192 x 336 es bajo, pero no se documenta.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; no se especifican requisitos mínimos.
- GPU de consumo: no confirmado. Por el tamaño del checkpoint (0,6 GB) es plausible que quepa en GPUs de consumo con 8 GB o más, pero no hay dato publicado.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d2-m45-square-joint27-s43-80k | ACT, política de imitación de una tarea | no disponible (repo 0,6 GB) | no aplica | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la escalera POSCO v7 del mismo autor | ACT, misma tarea y dataset | no disponible | no aplica | no disponible | no confirmado en la información proporcionada |
| Políticas ACT genéricas de LeRobot | ACT, tareas diversas | no disponible | no aplica | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento de ninguno de los comparables en la información proporcionada, por lo que la comparación se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política solo cubre la tarea "saggar cuadrado a bandeja derecha" con brazo y mano derechos; fuera de ese dominio no es utilizable.
- Sesgo de dominio: entrenada con 45 layouts reales y un modelo real2sim concreto (pantalla como muro, saggar de 400 g); el rendimiento fuera de esas condiciones no está documentado.
- Riesgo de fallo por distribución: al ser imitación pura sin refuerzo, los errores de acumulación y las desviaciones de la trayectoria teleoperada no se corrigen de forma explícita.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de aprendizaje, por lo que no se puede evaluar su calidad sin reproducir la evaluación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Formato de pesos `model.pt` dependiente de LeRobot 0.4.4: versiones distintas del framework pueden requerir adaptación.
- Sin soporte multilingüe, de texto ni de visión general: no debe confundirse con un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d2-m45-square-joint27-s43-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
