# learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) en el marco LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales (cámara de cabeza y cámara de muñeca derecha) y el estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

La tarea concreta consiste en manipular una "square saggar" (bandeja refractaria) con el brazo y la mano derechos para depositarla sobre la bandeja derecha, en un entorno MuJoCo de real2sim con la pantalla derecha modelada como muro de colisión y una saggar de 400 g. El dataset de entrenamiento, `posco_r2s_v7_d0ngt_n90_m45_square_joint27`, contiene 90 demostraciones repartidas en 45 layouts reales, con dos trayectorias por layout que comparten los tiempos de fase.

El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos (semilla 43, un checkpoint cada 10.000 pasos), realizado sobre una única NVIDIA B200. Su relevancia es acotada: es un artefacto de investigación reproducible para una tarea y un simulador específicos, sin descargas ni likes en el momento de la consulta y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

Datos adicionales del entrenamiento: resolución de imagen 192 x 336, normalización mean/std, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, 80.000 pasos, semilla 43, checkpoint cada 10.000 pasos. Tamaño del repositorio: 1,7 GB.

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada combina dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) con el estado articular de 27 dimensiones; la salida son objetivos articulares absolutos de esas mismas 27 dimensiones. El script de entrenamiento citado en la model card es `posco_act_task_train.py`.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0ngt_n90_m45_square_joint27`, formado por 90 demostraciones: dos rutas por cada uno de los 45 layouts reales que conservaron las siete escalas de la "data ladder" de POSCO v7, con los mismos tiempos de fase entre rutas. El entorno es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y una saggar de 400 g. No se documenta en la información disponible el uso de RLHF, DPO ni ningún otro ajuste posterior a la imitación supervisada.

## Capacidades

- Generación de trayectorias de acción por chunks de 30 pasos para control articular absoluto de 27 grados de libertad.
- Política de una sola tarea: manipulación de una saggar cuadrada con el brazo y la mano derechos sobre la bandeja derecha.
- Fusión de dos vistas visuales (cabeza y muñeca derecha) con el estado propioceptivo articular.
- Ejecución en el simulador MuJoCo para el que fue entrenado (real2sim), con la pantalla derecha como obstáculo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos de pensamiento, visión general fuera del dominio de entrenamiento, audio ni otras modalidades.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el checkpoint permite reproducir el resultado del paso 80.000 de la escalera de datos POSCO v7 en MuJoCo y compararlo con los checkpoints intermedios (cada 10.000 pasos) para estudiar curvas de aprendizaje.
- Estudio del efecto de la "data ladder": al existir siete conjuntos con 45 layouts comunes, este modelo sirve como referencia para medir cuánto aporta duplicar rutas por layout manteniendo los tiempos de fase.
- Investigación en real2sim: el modelo está entrenado con la pantalla derecha como muro de colisión y una saggar de 400 g, por lo que es adecuado para analizar la brecha entre simulación y realidad en tareas de colocación con contacto.
- Benchmark de algoritmos de chunking: con horizonte de 30 pasos y objetivos articulares absolutos, sirve para comparar ACT frente a otras políticas (por ejemplo, difusión) sobre la misma tarea y el mismo dataset.
- Análisis de coordinación brazo-mano: los 27 grados de libertad (7 de brazo y 20 de mano) permiten estudiar el acoplamiento entre prensión y transporte en una tarea de pick-and-place.
- Base para ajuste fino en tareas relacionadas: al estar en formato LeRobot 0.4.4 con estadísticas de normalización incluidas en `model.pt`, puede reentrenarse o afinarse sobre datos propios del mismo robot y simulador.
- Validación de pipelines de entrenamiento: el script `posco_act_task_train.py` y la configuración documentada (AdamW 5e-5, batch 32, 192 x 336) permiten verificar la reproducibilidad de un entrenamiento en una sola B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB e incluye varios checkpoints (uno cada 10.000 pasos hasta 80.000), por lo que el peso de un checkpoint individual es una fracción de ese tamaño; no se detalla el desglose.
- GPU de entrenamiento: una NVIDIA B200 para 80.000 pasos con batch 32 e imágenes de 192 x 336.
- GPU recomendadas para inferencia: no disponible. Por el tamaño del artefacto, es previsible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas) y el simulador MuJoCo con el modelo real2sim descrito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos sobre la misma tarea ni referencias a políticas comparables en la escalera de datos POSCO v7.

## Limitaciones y advertencias

- Política de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos, brazos ni escenarios fuera del simulado.
- Entrenada íntegramente en MuJoCo (real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-real.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni atribución; debe tratarse como uso incierto hasta consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito ni errores que permitan evaluar su fiabilidad antes de desplegarlo.
- Dependencia de versión: requiere LeRobot 0.4.4 y el formato `checkpoint-<step>/model.pt`; cambios de versión pueden romper la carga.
- Sesgos y alucinación: no aplican en el sentido habitual de los modelos de lenguaje, pero sí existe riesgo de deriva y de acumulación de error fuera de la distribución de las 90 demostraciones.
- El repositorio contiene múltiples checkpoints (cada 10.000 pasos); debe seleccionarse explícitamente el del paso 80.000 si se quiere el resultado final.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia externa de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s43-80k
- LeRobot (marco de entrenamiento citado): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona enlace en la información disponible
- Dataset `posco_r2s_v7_d0ngt_n90_m45_square_joint27`: no se proporciona enlace en la información disponible
