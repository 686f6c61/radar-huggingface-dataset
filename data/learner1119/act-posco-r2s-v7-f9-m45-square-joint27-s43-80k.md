# learner1119/act-posco-r2s-v7-f9-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-f9-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. Lo publica el usuario de Hugging Face `learner1119` y está orientado a una tarea concreta de manipulación: colocar un "square saggar" (bandeja cuadrada) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado con MuJoCo.

El interés técnico del modelo está en la receta de datos ("POSCO v7 data ladder"): 45 layouts reales, waypoints de aproximación dibujados por demostración, curvas sin paradas, agarre entre 0 y 1,1 cm más profundo que el del planificador y un filtro GRP (sigma 0,03 rad, escala de longitud 1 s) aplicado solo mientras la mano cierra y abre. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos con semilla 43.

Se trata de un artefacto de investigación muy específico, no de un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento ni multilingüismo. Su relevancia es la de un ejemplo reproducible de pipeline ACT extremo a extremo (datos, real2sim, entrenamiento y checkpoints cada 10.000 pasos) para tareas de manipulación con brazo y mano articulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementado en LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de acciones de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y del estado del robot, con normalización mean/std de entradas y salidas. En este caso, el espacio de estado y acción es `joint27`: los 7 grados de libertad del brazo derecho más los 20 de la mano derecha, expresados como objetivos articulares absolutos. Las observaciones visuales provienen de dos cámaras renderizadas en MuJoCo: una cámara de cabeza y otra en la muñeca derecha, con imágenes de 192 x 336 píxeles.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32 y 80.000 pasos en una NVIDIA B200, guardando un checkpoint cada 10.000 pasos. Los datos (`posco_r2s_v7_f9_m45_square_joint27`, set 9) provienen de 45 layouts reales, los únicos que conservaron las siete variantes de la escalera de datos. La generación de trayectorias incluye waypoints de aproximación por encima del agarre, en la elevación, por encima de la colocación y en el retroceso (6-14 cm, con inclinación de hasta 30 grados), unidos mediante curvas sin paradas; los tiempos de cada fase se escalan por layout y se eliminan las detenciones. El modelo real2sim de MuJoCo incorpora la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Política de imitación visuomotora para una única tarea: coger el saggar cuadrado con la mano derecha y depositarlo en la bandeja derecha.
- Predicción de chunks de 30 acciones en el espacio articular `joint27` (brazo derecho de 7 GDL más mano derecha de 20 GDL).
- Entrada multimodal: imagen de cámara de cabeza e imagen de cámara de muñeca derecha, más estado articular.
- Salida en objetivos articulares absolutos, directamente consumible por un controlador de posición.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de recetas de datos sintéticos en manipulación: el checkpoint permite comparar el efecto de los waypoints de aproximación, el filtro GRP y el escalado temporal de fases frente a variantes anteriores de la escalera de datos.
- Reproducción de experimentos real2sim: al estar entrenado sobre un modelo MuJoCo con la pantalla derecha como muro de colisión, sirve para validar la transferencia de políticas entrenadas en simulación antes de llevarlas a un brazo físico.
- Benchmark interno de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten estudiar curvas de aprendizaje y detectar sobreajuste o colapso en tareas de contacto.
- Base para ajuste fino en tareas de colocación con objetos de masa conocida (400 g en este caso), reutilizando la normalización y el esquema de observaciones.
- Estudio de espacios de acción articulares de 27 dimensiones (brazo más mano) en lugar de espacios cartesianos, útil para investigar estabilidad del control de manos articuladas.
- Docencia y prototipado de pipelines LeRobot: ejemplo completo y autocontenido de entrenamiento ACT con configuración, datos y checkpoints publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que incluye pesos y estadísticas; el tamaño exacto del modelo no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos, pero no se publican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,8 GB) es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. Como referencia de categoría, ACT es el mismo algoritmo empleado en la línea de políticas de imitación de LeRobot, pero no se dispone de cifras de este checkpoint frente a otras políticas (por ejemplo, variantes de ACT o políticas de difusión) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a objetos, layouts ni brazos distintos de los 45 layouts del set 9.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el rendimiento en hardware real no está verificado en la información disponible.
- Dependencia fuerte de las cámaras de cabeza y muñeca derecha con resolución fija de 192 x 336; cambios de cámara o de calibración invalidan la política.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de benchmarks ni métricas de éxito publicadas; no hay evidencia cuantitativa de la tasa de acierto de la tarea.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte.
- El espacio de acción es articular absoluto (`joint27`), por lo que requiere un robot con la misma cinemática (brazo de 7 GDL y mano de 20 GDL).
- Riesgo de sobreajuste a los 45 layouts y a las condiciones físicas simuladas (masa del saggar fija en 400 g, muro de colisión en la pantalla derecha).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f9-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
