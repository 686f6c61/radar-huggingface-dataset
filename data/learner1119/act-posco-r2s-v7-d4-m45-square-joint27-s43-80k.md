# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d4-m45-square-joint27-s43-80k` es una política de robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. El modelo lo publica el usuario `learner1119` y resuelve una tarea concreta de manipulación: colocar una vasija (saggar) cuadrada sobre la bandeja derecha mediante el brazo y la mano derechos. No es un modelo de lenguaje, sino un policy de control que mapea observaciones (dos cámaras más estado articular) a objetivos articulares absolutos.

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d4_m45_square_joint27`, con 45 disposiciones reales y un modelo real2sim en MuJoCo (pantalla derecha como muro de colisión, saggar de 400 g). El modelo se entrenó durante 80 000 pasos con semilla 43 en una NVIDIA B200 y se publica con checkpoints cada 10 000 pasos. Su relevancia es acotada: sirve como referencia reproducible de una política ACT para una tarea específica dentro de una escalera de datos (data ladder), no como modelo generalista.

El tamaño del repositorio es de aproximadamente 0,2 GB y los pesos se almacenan como `model.pt` (checkpoint de PyTorch con pesos y estadísticas de normalización), sin cuantizaciones alternativas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), que combina un codificador visual (imágenes de cámara de cabeza y muñeca derecha, renderizadas en MuJoCo) con un transformer que predice un chunk de 30 acciones futuras. La entrada de estado/acción es `joint27`, compuesto por 7 articulaciones del brazo derecho más 20 de la mano derecha, en forma de objetivos articulares absolutos. Las imágenes se procesan a resolución 192 x 336 con normalización media/desviación estándar.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, batch de 32 y 80 000 pasos totales, con checkpoints cada 10 000 pasos. La semilla es 43. Los datos provienen de la escalera `posco_r2s_v7_d4_m45_square_joint27`: la demo de teleoperación más cercana (leave-one-out) reajustada al nuevo layout y ejecutada, más 45 layouts reales que las siete configuraciones de la escalera conservaron. El entorno real2sim en MuJoCo modela la pantalla derecha como pared de colisión y una vasija de 400 g. No se reporta número de tokens ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Control robótico de una única tarea: colocar una vasija cuadrada sobre la bandeja derecha con el brazo y la mano derechos.
- Predicción de chunks de acción de 30 pasos en objetivos articulares absolutos (`joint27`).
- Percepción visual desde dos cámaras: cabeza y muñeca derecha (render MuJoCo).
- Condicionamiento en estado articular (7 brazo + 20 mano).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni salida de texto.

## Casos de uso

- Reproducción de una política de manipulación en simulación: el checkpoint puede cargarse en LeRobot 0.4.4 y ejecutarse en el modelo real2sim de MuJoCo para validar la tarea de colocación de la vasija antes de transferir a hardware.
- Evaluación de una escalera de datos (data ladder): el modelo sirve como punto de comparación dentro de la serie `posco_r2s_v7_d4_m45_square_joint27` para medir el efecto de añadir layouts reales frente a solo la demo teleoperada.
- Punto de partida para fine-tuning en tareas de manipulación con brazo y mano diestros: al usar `joint27` con objetivos articulares absolutos, es reutilizable en configuraciones con 7 DoF de brazo y 20 de mano.
- Estudio de transferencia real2sim: al haberse entrenado con render MuJoCo y una pantalla modelada como muro de colisión, permite analizar la brecha entre simulación y realidad en una tarea concreta.
- Benchmark interno de políticas ACT: con 80 000 pasos, semilla 43 y checkpoints cada 10 000, se puede analizar la curva de aprendizaje y el sobreajuste por paso.
- Docencia e investigación en robótica de imitación: ejemplo reproducible de entrenamiento ACT con normalización media/desviación y chunk de 30 acciones sobre una GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero el modelo no reporta cifras de memoria en ejecución.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: sí, por tamaño del checkpoint (0,2 GB), aunque no se publica el consumo real en inferencia.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, el modelo pertenece a la familia ACT (Action Chunking with Transformers) implementada en LeRobot, pero no se han aportado datos de otras políticas para comparar parámetros, contexto, rendimiento, licencia ni disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos de la vasija cuadrada sobre la bandeja derecha.
- Entrenado con render MuJoCo (real2sim): el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-real.
- Depende de la configuración exacta de articulaciones `joint27` (7 brazo + 20 mano) y de las dos cámaras (cabeza y muñeca derecha); cambiar la cinemática o las cámaras invalida el modelo.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin datos de benchmarks, métricas de éxito ni evaluación pública; no hay evidencia de rendimiento fuera del conjunto de entrenamiento.
- Riesgo de sobreajuste a los 45 layouts y a la demo teleoperada; no se reporta validación en layouts no vistos.
- El repositorio tiene 0 descargas y 0 likes, sin señales de uso comunitario ni mantenimiento.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval, GSM8K ni similares.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
