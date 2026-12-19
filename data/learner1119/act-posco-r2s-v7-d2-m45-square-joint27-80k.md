# learner1119/act-posco-r2s-v7-d2-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d2-m45-square-joint27-80k` es una política de robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. La publica el usuario `learner1119` y corresponde a un experimento de la "escalera de datos" POSCO v7: la tarea consiste en coger un "saggar" cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha.

El modelo consume observaciones multimodales (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y produce objetivos de articulación absolutos de 27 dimensiones (7 del brazo derecho más 20 de la mano derecha). Se entrenó durante 80.000 pasos con un único acelerador NVIDIA B200, guardando un checkpoint cada 10.000 pasos, y el repositorio ocupa 0,8 GB.

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible para estudiar cómo escala el rendimiento de una política ACT al añadir datos de teleoperación (media de aproximación a 15 cm y pose de agarre media) y filtrar a 45 layouts reales que sobreviven en los siete conjuntos de la escalera. No es un modelo de propósito general ni un LLM: no hay pipeline declarado ni licencia especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación por chunking de acciones: un codificador visual procesa las imágenes de las cámaras (cabeza y muñeca derecha, a resolución 192 x 336) y un transformer genera un bloque de 30 acciones futuras de forma conjunta, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada de estado y la salida de acción son vectores de 27 dimensiones con objetivos de articulación absolutos: 7 articulaciones del brazo derecho y 20 de la mano derecha.

El entrenamiento usó normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32 y semilla 42, durante 80.000 pasos con checkpoints cada 10.000. El conjunto de datos `posco_r2s_v7_d2_m45_square_joint27` corresponde al nivel D2 de la escalera: D1 más la media de teleoperación del "way-in" por distancia (15 cm) y la pose de agarre media de teleoperación, restringido a 45 layouts reales que los siete conjuntos de la escalera conservaron. La simulación emplea un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. No se documenta número de tokens, composición del dataset ni fases de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de trayectorias de acción de 27 dimensiones (brazo derecho de 7 articulaciones y mano derecha de 20) en bloques de 30 pasos.
- Política de una sola tarea: coger el saggar cuadrado con el brazo y la mano derechos y colocarlo sobre la bandeja derecha.
- Percepción visual desde dos cámaras: cabeza y muñeca derecha, con render de MuJoCo.
- Control de agarre de mano completa de 20 articulaciones mediante objetivos absolutos.
- Operación en el dominio simulado real2sim con contacto modelado (pantalla derecha como pared de colisión, saggar de 400 g).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en imitación robótica: servir como punto de la escalera de datos POSCO v7 para medir el efecto de añadir la media de aproximación a 15 cm y la pose de agarre media sobre la tasa de éxito en la tarea del saggar.
- Evaluación de real2sim: comparar el rendimiento de la política en MuJoCo (con la pantalla derecha como muro de colisión y saggar de 400 g) frente al comportamiento esperado en el entorno real, para calibrar la fidelidad del modelo de simulación.
- Estudio de chunking de acciones: analizar cómo el chunk de 30 acciones afecta a la suavidad de la trayectoria y a la recuperación ante perturbaciones en una tarea de pick-and-place con mano de 20 articulaciones.
- Control de manipulación con mano articulada: reutilizar la cabeza de salida de 27 dimensiones (7 de brazo más 20 de mano) como referencia para políticas de agarre en tareas de recogida de objetos de 400 g.
- Reproducción de experimentos: el checkpoint cada 10.000 pasos y la semilla 42 permiten reproducir curvas de aprendizaje y comparar checkpoints intermedios con el script `posco_act_task_train.py`.
- Base para ajuste fino en tareas cercanas: al estar en formato PyTorch con estadísticas de normalización incluidas, puede servir de inicialización para variantes de la misma tarea con otros layouts u objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otros checkpoints de la escalera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU de consumo, pero no se detalla el tamaño del modelo ni el pico de memoria en ejecución.
- GPU de entrenamiento: una NVIDIA B200 para 80.000 pasos con batch 32 e imágenes de 192 x 336.
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar los pesos, aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del artefacto, pero no está verificado en la información disponible.
- Opciones de despliegue: carga directa del `model.pt` con PyTorch y LeRobot 0.4.4; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para construir una comparativa con cifras. Como referencia cualitativa, el propio autor sitúa este checkpoint dentro de la escalera POSCO v7 (niveles D1 y D2, 45 layouts, joint27), pero no se publican métricas de los demás niveles ni de políticas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d2-m45-square-joint27-80k | no disponible | no aplica (chunk 30) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros niveles de la escalera POSCO v7 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas ACT genéricas de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas, objetos ni configuraciones de brazo.
- Entrenada sobre render de MuJoCo (real2sim): existe brecha de dominio respecto al entorno real, y la modelización de contacto (pantalla como muro, peso del saggar) condiciona la transferencia.
- Solo utiliza el brazo y la mano derechos; no hay control del lado izquierdo ni de la base.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Repositorio sin descargas ni likes y sin pipeline declarado: no hay evidencia pública de validación por terceros.
- Sin métricas de éxito publicadas: no es posible estimar la fiabilidad en producción a partir de la información disponible.
- Dependencia de la versión de LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización: cambios de versión pueden romper la carga.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier uso fuera del control robótico requiere reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d2-m45-square-joint27-80k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- Paper de ACT (Action Chunking with Transformers): no se proporciona URL en la información disponible
