# learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k` es un checkpoint de política robótica de una sola tarea entrenado con Diffusion Policy sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en manipular un "square saggar" (bandeja refractaria cuadrada) llevando el brazo y la mano derechos hasta una bandeja situada a la derecha, dentro de un entorno de simulación MuJoCo real2sim con la pantalla derecha modelada como muro de colisión.

El modelo no es un modelo de lenguaje: es un policy de control motor que mapea observaciones (dos cámaras, cabeza y muñeca derecha, más estado articular) a acciones de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) en forma de objetivos articulares absolutos. Se entrenó durante 100.000 pasos con semilla 43 sobre una NVIDIA B200, con checkpoints cada 50.000 pasos, y el repositorio ocupa 1,1 GB.

Su relevancia es acotada: se trata de un artefacto experimental de un data ladder interno (POSCO v7) con 45 layouts reales, sin pipeline declarado ni licencia especificada, por lo que su interés principal es la reproducibilidad de experimentos de imitación robótica, no el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (horizon de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy implementada en LeRobot 0.4.4, con dos observaciones (cámaras de cabeza y de muñeca derecha renderizadas en MuJoCo), un horizonte de predicción de 32 pasos y estado/acción normalizados al rango [-1, 1]. El espacio de acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento usó AdamW con tasa de aprendizaje 1e-4 y scheduler coseno, batch de 32, imágenes de 192 x 336 píxeles, semilla 43 y 100.000 pasos totales con checkpoints cada 50.000. Los datos provienen del conjunto `posco_r2s_v7_d0ng_m45_square_joint27`, que combina D0N con el grupo de DG (sigma 0,15 rad, length scale 1 s, banda cercana de 2,5 a 0,5 s antes del cierre, con anclas desplazadas a la línea temporal de D0N) y 45 layouts reales que sobrevivieron a los siete conjuntos del data ladder. El entorno MuJoCo real2sim modela la pantalla derecha como muro de colisión y asigna 400 g al saggar.

## Capacidades

- Control motor de una única tarea: llevar el brazo y la mano derechos con un saggar cuadrado hasta una bandeja a la derecha.
- Predicción de trayectorias de acción de 32 pasos mediante difusión condicionada por observaciones visuales y de estado.
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con estado articular de 27 articulaciones.
- Salida en objetivos articulares absolutos, directamente consumible por un controlador de posición.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión semántica ni procesamiento de audio.

## Casos de uso

- Reproducción de experimentos de imitación robótica: el checkpoint permite repetir el entrenamiento con semilla 43 y comparar curvas de pérdida frente a otros pasos del data ladder POSCO v7.
- Evaluación de políticas de difusión en simulación MuJoCo: sirve como referencia para medir la tasa de éxito de la tarea "square saggar a bandeja derecha" con 45 layouts reales.
- Estudio de sensibilidad a la composición de datos: al incorporar el grupo DG con sigma 0,15 rad y banda temporal de 2,5 a 0,5 s antes del cierre, permite analizar el efecto de esas perturbaciones en el control fino.
- Integración en pipelines de LeRobot: el formato `model.pt` con pesos y estadísticas es directamente cargable por `posco_act_task_train.py` y por las utilidades de LeRobot 0.4.4.
- Análisis de transferencia real2sim: el modelo MuJoCo con la pantalla derecha como muro de colisión y saggar de 400 g permite estudiar la brecha entre simulación y realidad antes de desplegar en hardware.
- Benchmark interno de control de mano derecha de 20 articulaciones: el espacio `joint27` lo hace útil para validar controladores de mano diestra en tareas de agarre y colocación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs consumer, aunque el dato exacto de VRAM en inferencia no está publicado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se especifican requisitos mínimos de inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 1,1 GB, aunque no se indica una GPU concreta validada.
- Opciones de despliegue: carga mediante LeRobot 0.4.4 y PyTorch (`model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables ni resultados de otros checkpoints del data ladder POSCO v7.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras manipulaciones ni a otros objetos fuera del saggar cuadrado.
- Entrenado exclusivamente en simulación MuJoCo real2sim; el rendimiento en hardware real no está documentado.
- Sin licencia especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas ni pipeline declarados en la ficha de Hugging Face, lo que dificulta su descubrimiento y filtrado.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- Dependencia de la versión LeRobot 0.4.4 y del script `posco_act_task_train.py`; cambios de versión pueden romper la carga de estadísticas.
- Riesgo de sobreajuste a los 45 layouts reales del conjunto de entrenamiento.
- El checkpoint corresponde al paso 100.000; los de 50.000 no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-s43-100k
