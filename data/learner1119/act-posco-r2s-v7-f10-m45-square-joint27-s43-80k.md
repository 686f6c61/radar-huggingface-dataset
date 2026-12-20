# learner1119/act-posco-r2s-v7-f10-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-f10-m45-square-joint27-s43-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119` en Hugging Face. La tarea consiste en manipular un "square saggar" (una bandeja o recipiente cuadrado) llevándolo con el brazo y la mano derechos hasta una bandeja situada a la derecha, dentro de un entorno simulado en MuJoCo.

El modelo forma parte de la "data ladder" POSCO v7, una serie de conjuntos de datos incrementales (set 10 = set 9 + 6 excursiones de hasta 0,075 rad con etiqueta de retorno DART-style) y se entrenó durante 80.000 pasos con semilla 43 sobre una NVIDIA B200. El espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha) con objetivos articulares absolutos, y las observaciones provienen de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) a resolución 192 x 336.

Es relevante como ejemplo de política visuomotora ligera y reproducible para manipulación diestra en simulación, útil para investigar el efecto de la ampliación de datos (data ladder) y de la real2sim en el rendimiento de políticas ACT. El repositorio ocupa 0,2 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `model.pt` en PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que predice "chunks" de 30 acciones futuras a partir de observaciones visuales y del estado articular. Las observaciones son dos cámaras (cabeza + muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles; el estado y la acción son vectores `joint27` que combinan las 7 articulaciones del brazo derecho y las 20 de la mano derecha, expresados como objetivos articulares absolutos. La normalización es media/desviación estándar.

El entrenamiento usó el optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_f10_m45_square_joint27`: set 10 (set 9 más 6 excursiones de hasta 0,075 rad con etiqueta de retorno DART-style, ninguna dentro de los 0,5 s previos al cierre y apertura) con 45 layouts reales, sobre un modelo real2sim de MuJoCo que incluye la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Política visuomotora de una sola tarea: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (`joint27`).
- Procesamiento de dos flujos de imagen (cabeza y muñeca derecha) a 192 x 336.
- Control fino de mano diestra con 20 grados de libertad en la mano derecha.
- Sin capacidades de lenguaje, tool calling, agentes ni multilingüismo: no es un modelo de texto.

## Casos de uso

- Investigación en data ladder: comparar el rendimiento de esta política (set 10, 80k pasos) frente a checkpoints de sets anteriores para medir el efecto de añadir excursiones DART-style.
- Validación de real2sim: evaluar en MuJoCo cuánto transfiere una política entrenada con un modelo real2sim que incluye la pantalla derecha como muro de colisión.
- Benchmark de manipulación diestra: usar la tarea "square saggar a bandeja derecha" como tarea estandarizada para comparar algoritmos de imitación (ACT frente a alternativas tipo Diffusion Policy).
- Estudio de robustez a variaciones de layout: los 45 layouts reales permiten medir generalización posicional de la política.
- Reproducción de experimentos: al publicar pesos y estadísticas en `model.pt`, se puede reanudar o evaluar el checkpoint en LeRobot 0.4.4 sin reentrenar.
- Ajuste fino con nuevos datos: el checkpoint puede servir como inicialización para nuevas variantes de la tarea (otros objetos o trayectorias) con pocos datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 0,2 GB, lo que sugiere un modelo pequeño que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica GPU concreta.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt`); no se indican exportaciones a ONNX, TensorRT ni otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-f10-m45-square-joint27-s43-80k | no disponible | chunk 30 | Manipulación diestra en MuJoCo (saggar cuadrado) | no disponible | Hugging Face, 0 descargas |
| ACT estándar (LeRobot) | no disponible | chunk configurable | Manipulación general | Apache-2.0 (LeRobot) | Hugging Face / GitHub |
| Diffusion Policy | no disponible | horizonte configurable | Manipulación general | MIT (implementación de referencia) | GitHub |

No se dispone de modelos comparables publicados con la misma tarea y datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a objetos, trayectorias ni brazos distintos sin reentrenamiento.
- Entrenada íntegramente en simulación (MuJoCo real2sim): el rendimiento en robot real no está verificado en la información disponible.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa del rendimiento del checkpoint.
- Dependencia de la versión de LeRobot (0.4.4) y del formato `model.pt` con estadísticas de normalización: cambios de versión pueden romper la carga.
- Repositorio sin descargas ni likes: no hay validación comunitaria del modelo.
- El nombre del repositorio codifica hiperparámetros (f10, m45, s43, 80k); cualquier cambio de datos o semilla requiere nuevo entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f10-m45-square-joint27-s43-80k
- LeRobot (librería utilizada): https://github.com/huggingface/lerobot
- MuJoCo: https://mujoco.org
