# learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-dg-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) mediante la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y no es un modelo de lenguaje: es un modelo de imitación (visuomotor) que controla un brazo derecho de 7 articulaciones y una mano derecha de 20 articulaciones (estado/acción de 27 dimensiones, objetivos articulares absolutos) para colocar un saggar cuadrado en la bandeja derecha, una tarea del conjunto de datos POSCO v7.

El modelo consume imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y predice chunks de 30 acciones. Se entrenó durante 80.000 pasos con AdamW (lr 5e-5, batch 32) sobre una NVIDIA B200, con semilla 43 y checkpoints cada 10.000 pasos. Su relevancia es acotada: sirve como artefacto de investigación reproducible para una tarea concreta en simulación real2sim, no como modelo generalista.

El repositorio ocupa 1,4 GB y no incluye pipeline, licencia ni idiomas declarados. La información disponible proviene únicamente de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en punto flotante, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer con cuello de botella de estilo CVAE que predice una secuencia (chunk) de 30 acciones a partir de observaciones visuales y del estado articular, usando normalización media/desviación estándar. En esta variante, la entrada de estado/acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos. Las observaciones visuales son dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles.

Los datos de entrenamiento proceden del conjunto `posco_r2s_v7_dg_m45_square_joint27`, construido como escalera de datos v7: D0 más una trayectoria gaussiana aleatoria alrededor de D0 (sigma 0,15 rad, escala de longitud 1 s, fijada en el cierre y la apertura) y una banda cercana de 2,5 a 0,5 s antes del cierre, con 45 diseños reales (los 45 que conservaron los siete conjuntos de la escalera). El entorno es un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. El entrenamiento usó AdamW con lr 5e-5, batch 32, semilla 43 y 80.000 pasos en una NVIDIA B200, guardando un checkpoint cada 10.000 pasos. No se documenta RLHF, DPO ni ninguna innovación técnica adicional más allá del propio esquema ACT y el pipeline de datos sintéticos.

## Capacidades

- Política visuomotora de una sola tarea: colocar un saggar cuadrado en la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de 30 acciones articulares absolutas (27 dimensiones).
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Control de un brazo de 7 articulaciones y una mano de 20 articulaciones.
- Operación en el modelo real2sim de MuJoCo descrito (pantalla derecha como pared de colisión, saggar de 400 g).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Investigación en imitación visuomotora: reproducir el entrenamiento y evaluar el efecto de la escalera de datos `posco_r2s_v7_dg_m45_square_joint27` sobre la tasa de éxito en la tarea del saggar.
- Evaluación real2sim: ejecutar el checkpoint dentro del entorno MuJoCo descrito para medir la transferencia de la política antes de llevarla a hardware físico.
- Línea base para comparación de algoritmos: usar este checkpoint ACT como referencia frente a otros métodos de imitación sobre la misma tarea y los mismos 45 diseños reales.
- Generación de datos sintéticos: emplear la trayectoria gaussiana alrededor de D0 (sigma 0,15 rad, escala 1 s) como plantilla para aumentar demostraciones de la tarea.
- Estudio de robustez a variaciones de diseño: los 45 diseños reales permiten medir la sensibilidad de la política a cambios de posición del saggar y de la bandeja.
- Análisis de planificación de agarre y colocación: inspeccionar los chunks de 30 acciones para estudiar la coordinación brazo-mano en la aproximación, el cierre y la liberación.
- Docencia en robótica de manipulación: ejemplo reproducible de pipeline LeRobot con ACT, normalización media/desviación estándar y checkpoints periódicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,4 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos con batch 32.
- GPU consumer: previsiblemente compatible con tarjetas de gama media-alta (el tamaño del repo es de 1,4 GB), aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 con el script `posco_act_task_train.py` y carga de `checkpoint-<step>/model.pt`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política ACT).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dg-m45-square-joint27-s43-80k | ACT (LeRobot 0.4.4) | no disponible | no aplica (chunk de 30 acciones) | no disponible | Hugging Face, repo de 1,4 GB |
| Otros checkpoints ACT de LeRobot | ACT | no disponible | no aplica | variable | no disponible en la informacion proporcionada |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara fuera de las descritas.
- Entrenado en simulación (MuJoCo real2sim); el rendimiento en hardware físico no está documentado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin pipeline, idiomas ni métricas declaradas; no hay evidencia publicada de tasas de éxito.
- Depende de la configuración exacta de cámaras (cabeza y muñeca derecha, 192 x 336) y de la definición `joint27` (brazo derecho 7 + mano derecha 20).
- El conjunto de datos está limitado a 45 diseños reales y a una trayectoria sintética gaussiana con parámetros fijos (sigma 0,15 rad, escala 1 s); la cobertura de variaciones es acotada.
- Riesgo de sobreajuste a la física del modelo MuJoCo descrito (pantalla derecha como pared de colisión, saggar de 400 g).
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s43-80k
- LeRobot (librería referenciada, versión 0.4.4): no disponible en la información proporcionada
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible en la información proporcionada
