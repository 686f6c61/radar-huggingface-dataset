# learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s45-80k

## Resumen

`learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s45-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. El modelo aprende a manipular una "square saggar" (bandeja cuadrada) con el brazo y la mano derechos y depositarla sobre la bandeja derecha, en un entorno simulado en MuJoCo (real2sim) que incluye la pantalla derecha como muro de colisión y una saggar de 400 g.

No es un modelo de lenguaje: es un policy de control robótico que recibe observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho + 20 de la mano derecha). Se entrenó durante 80.000 pasos con semilla 45, guardando un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline real2sim con ACT y una escalera de datos concreta (POSCO v7, 45 layouts reales), pero no tiene descargas ni likes, no declara licencia ni idiomas, y su utilidad fuera de ese entorno simulado concreto es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de chunk 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

Otros datos técnicos declarados en la model card: chunk de acción de 30, normalización media/desviación estándar, optimizador AdamW con learning rate 5e-5, batch size 32, imágenes de entrada de 192 x 336, 80.000 pasos de entrenamiento con checkpoint cada 10.000, semilla 45, entrenado en una NVIDIA B200, tamaño del repositorio 1,7 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y del estado actual. La entrada de estado/acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos. Las observaciones visuales provienen de dos cámaras renderizadas en MuJoCo: una cámara de cabeza y otra en la muñeca derecha, a resolución 192 x 336.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0s_m45_square_joint27`, que según la card corresponde a la variante D0S de una escalera de datos POSCO v7: D0 con los "stops" de D1 únicamente (se eliminan las esperas de D0 y se colocan los "holds" de D1 donde D1 los tiene, manteniendo la temporización de movimiento de D0), con 45 layouts reales (los 45 que conservaron las siete configuraciones de la escalera). El entorno es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y una saggar de 400 g. No se indica en la información disponible si hubo RLHF, DPO ni ninguna otra etapa de ajuste; el pipeline declarado es imitación supervisada con ACT y normalización media/std.

## Capacidades

- Control robótico de una única tarea: mover la saggar cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de acción de 30 pasos en objetivos articulares absolutos de 27 dimensiones (7 brazo + 20 mano).
- Política visual basada en dos cámaras (cabeza y muñeca derecha) con render MuJoCo a 192 x 336.
- Operación en el entorno simulado real2sim descrito (pantalla derecha como muro de colisión, saggar de 400 g).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación de una política ACT en un entorno real2sim concreto: se puede cargar el checkpoint en LeRobot 0.4.4 y ejecutar el rollout en MuJoCo para medir tasa de éxito en la tarea de colocar la saggar en la bandeja derecha.
- Reproducción de la escalera de datos POSCO v7: el sufijo `d0s_m45_square_joint27` identifica la variante exacta de datos, por lo que el checkpoint sirve como punto de comparación frente a otras variantes de la misma escalera.
- Estudio de la variante D0S (eliminar esperas de D0 e insertar los holds de D1): permite analizar el impacto de la temporización de paradas en el aprendizaje por imitación.
- Referencia de configuración de entrenamiento ACT: los hiperparámetros declarados (chunk 30, AdamW 5e-5, batch 32, 192 x 336, 80.000 pasos, semilla 45) son reproducibles con `posco_act_task_train.py`.
- Análisis de checkpoints intermedios: al guardarse uno cada 10.000 pasos, se puede estudiar la curva de aprendizaje de la política a lo largo de los 80.000 pasos.
- Validación de un pipeline real2sim: el modelo permite comprobar si el modelo de MuJoCo (pantalla como muro, saggar de 400 g) es coherente con los datos reales de los 45 layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB en disco, pero no se detalla el tamaño del checkpoint individual ni el consumo en inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se indica el hardware mínimo ni recomendado para inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y el script de entrenamiento `posco_act_task_train.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política ACT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es un método de imitación por chunking de acciones ampliamente usado en robótica, pero no se han aportado datos de otros checkpoints concretos para comparar parámetros, contexto, rendimiento, licencia ni disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: solo cubre la tarea "square saggar con brazo y mano derechos a la bandeja derecha" en el modelo MuJoCo descrito; no generaliza a otras tareas ni a otros objetos.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- Sin idiomas ni pipeline declarados: no es un modelo de lenguaje y no tiene capacidades textuales.
- Cero descargas y cero likes: no hay evidencia pública de validación por parte de la comunidad.
- Dependencia de la simulación: las cámaras son renders de MuJoCo y el entorno incluye supuestos concretos (pantalla derecha como muro de colisión, saggar de 400 g); el rendimiento en el mundo real no está documentado.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento: la card indica que se usaron los 45 layouts que conservaron las siete configuraciones de la escalera, sin datos de conjuntos de validación o test.
- No se documentan sesgos, tasas de alucinación ni restricciones de contexto porque no aplican a este tipo de modelo; cualquier uso en producción requeriría validación propia en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s45-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
