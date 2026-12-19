# learner1119/act-posco-r2s-v7-dg-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-dg-m45-square-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. El autor, `learner1119`, la ha desarrollado dentro de la escalera de datos POSCO v7 para la tarea concreta de manipular un saggar cuadrado (bandeja refractaria) con el brazo y la mano derechos hasta depositarlo sobre la bandeja derecha. No es un modelo de lenguaje: es un modelo de imitación visuomotora que consume imágenes de dos cámaras (cabeza y muñeca derecha) y el estado articular actual, y produce objetivos articulares absolutos para 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

La relevancia es la de un checkpoint de investigación reproducible: documenta con detalle la receta de datos (D0 más una trayectoria gaussiana aleatoria con sigma 0,15 rad y escala de 1 s, más una banda cercana entre 2,5 y 0,5 s antes del cierre, sobre 45 layouts reales) y el pipeline de entrenamiento (80 000 pasos, semilla 42, un checkpoint cada 10 000 pasos, una única NVIDIA B200). El repositorio ocupa 1,4 GB y los pesos se distribuyen como ficheros `model.pt` por checkpoint, que incluyen pesos y estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visuomotor, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de la observación actual. En este caso la entrada son las imágenes de las cámaras de cabeza y muñeca derecha (renderizadas en MuJoCo, a resolución 192 x 336) junto con el estado articular `joint27`, y la salida son objetivos articulares absolutos para el brazo derecho (7) y la mano derecha (20). La normalización empleada es media/desviación típica y el optimizador es AdamW con tasa de aprendizaje 5e-5 y batch de 32.

El entrenamiento se realizó sobre un conjunto de datos denominado `posco_r2s_v7_dg_m45_square_joint27`, que combina una base D0 con una trayectoria gaussiana aleatoria (sigma 0,15 rad, escala de longitud 1 s, anclada en el cierre y en la apertura) y una banda cercana entre 2,5 y 0,5 s antes del cierre, sobre 45 layouts reales conservados por los siete conjuntos de la escalera. El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. Se entrenó durante 80 000 pasos con semilla 42 en una NVIDIA B200, guardando un checkpoint cada 10 000 pasos.

## Capacidades

- Política de imitación visuomotora de una sola tarea: llevar el saggar cuadrado con el brazo y la mano derechos a la bandeja derecha.
- Predicción de chunks de acción de 30 pasos, lo que reduce la acumulación de error frente a políticas paso a paso.
- Consumo de dos vistas de cámara (cabeza y muñeca derecha) más estado articular.
- Control de 27 grados de libertad: brazo derecho (7) y mano derecha (20) con objetivos articulares absolutos.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión semántica general.
- No dispone de modo de pensamiento ni de procesamiento de audio.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint permite reproducir la tarea de colocación del saggar en MuJoCo con el modelo real2sim y comparar checkpoints intermedios (cada 10 000 pasos) para analizar la curva de aprendizaje.
- Estudio de aumento de datos sintéticos: la receta D0 más trayectoria gaussiana y banda cercana al cierre se puede replicar sobre otros objetos para medir el efecto de la sigma (0,15 rad) y de la escala temporal (1 s) en la tasa de éxito.
- Transferencia real2sim de manipuladores con mano articulada: el uso de objetivos articulares absolutos para 27 grados de libertad sirve de referencia para tareas que requieren destreza fina con mano de 20 grados.
- Control de agarre con banda temporal crítica: la banda de 2,5 a 0,5 s antes del cierre está pensada para reforzar la precisión en la fase de agarre, útil en tareas de ensamblaje con objetos de 400 g.
- Integración en pipelines LeRobot: el formato `checkpoint-<step>/model.pt` con estadísticas incluidas permite cargar el modelo directamente en LeRobot 0.4.4 sin pasos de conversión adicionales.
- Base para ablaciones de arquitectura: al ser una política ACT estándar con configuración documentada (chunk 30, batch 32, AdamW 5e-5), sirve como línea base para comparar con variantes de chunk o de normalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB, lo que incluye varios checkpoints; un único checkpoint debe ser sustancialmente menor, pero no se especifica el tamaño por checkpoint.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200 durante 80 000 pasos; para inferencia no se indica hardware objetivo.
- Cabe en GPU de consumo: no disponible, aunque el tamaño del repositorio (1,4 GB con múltiples checkpoints) sugiere que un checkpoint individual podría caber en GPUs de consumo.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dg-m45-square-joint27-80k | ACT, política de imitación de una tarea | no disponible | no aplica (chunk 30) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints ACT en LeRobot | ACT | no disponible | no aplica | no disponible | no disponible |
| Políticas de imitación tipo Diffusion Policy | Diffusion Policy | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto: no generaliza a otras tareas, objetos ni configuraciones de cámara sin reentrenamiento.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en el robot real no está documentado y puede degradarse por la brecha sim-a-real.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Sin métricas publicadas: no hay tasas de éxito, curvas de pérdida ni evaluaciones que permitan juzgar la calidad del checkpoint.
- Dependencia de la versión de LeRobot (0.4.4) y del formato `model.pt`: la compatibilidad con versiones posteriores no está garantizada.
- Riesgo de sobreajuste a los 45 layouts reales del conjunto de datos; la variabilidad de posiciones fuera de ese conjunto no está evaluada.
- El repositorio incluye múltiples checkpoints (cada 10 000 pasos) sin indicación de cuál es el recomendado para inferencia.
- Sin información sobre sesgos, idiomas ni alucinación, que no aplican a una política visuomotora pero tampoco se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dg-m45-square-joint27-80k
- LeRobot (librería utilizada, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
