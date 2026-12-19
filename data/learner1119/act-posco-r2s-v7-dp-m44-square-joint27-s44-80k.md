# learner1119/act-posco-r2s-v7-dp-m44-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-dp-m44-square-joint27-s44-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) de LeRobot 0.4.4, publicada por el usuario `learner1119`. El modelo aprende a colocar un saggar cuadrado (square saggar) sobre la bandeja derecha con el brazo y la mano derechos, partiendo de datos de teleoperación y de un modelo MuJoCo de real2sim de la celda de trabajo POSCO v7.

El repositorio pesa 1,2 GB y contiene pesos y estadísticas de normalización en formato `model.pt` (checkpoint de PyTorch), con checkpoints cada 10 000 pasos hasta los 80 000 pasos finales. La tarea se define sobre un espacio de acción y estado `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos articulares absolutos), con dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles.

Es relevante como ejemplo de entrenamiento de políticas robóticas de imitación con datos sintéticos y reales mezclados (real2sim), y por su configuración reproducible (semilla 44, AdamW 5e-5, batch 32, chunk 30). No obstante, la información pública disponible es muy limitada: no hay licencia, idiomas, pipeline ni benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, checkpoint-<step>/model.pt con pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers) implementada en LeRobot 0.4.4. Predice fragmentos de acción (chunks) de 30 pasos a partir de observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336) y del estado articular `joint27`, que combina las 7 articulaciones del brazo derecho con las 20 de la mano derecha. Las acciones son objetivos articulares absolutos y se normalizan con media y desviación estándar.

El entrenamiento se realizó durante 80 000 pasos con AdamW a tasa de aprendizaje 5e-5, batch de 32, semilla 44 y un checkpoint cada 10 000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_dp_m44_square_joint27`: 44 layouts reales (los 45 emparejados menos el layout 140), un modelo MuJoCo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g. La variante DP D1 modifica únicamente la pose de agarre para igualarla a la usada en D4 (pose de la palma al cierre de una demo de teleoperación, desplazada con el saggar); el último acercamiento se curva hacia esa pose y el transporte mantiene la trayectoria del saggar de D1.

## Capacidades

- Política de imitación de una sola tarea: colocar el saggar cuadrado en la bandeja derecha con brazo y mano derechos.
- Control articular continuo en espacio `joint27` (7 del brazo + 20 de la mano), con objetivos absolutos.
- Entrada multimodal de visión: dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Predicción por chunks de 30 pasos de acción.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se declara modo de pensamiento ni otras capacidades especiales.

## Casos de uso

- Manipulación robótica de precisión en celda industrial: el modelo ejecuta la colocación de un saggar de 400 g sobre una bandeja concreta, útil para validar políticas de agarre y colocación en entornos controlados tipo POSCO v7.
- Evaluación de pipelines real2sim: al entrenarse con un modelo MuJoCo que incluye la pantalla derecha como pared de colisión, sirve para medir la brecha entre simulación y realidad antes de desplegar en hardware.
- Generación de datos sintéticos para aumento de dataset: los 44 layouts reales y el modelo real2sim permiten generar variaciones de posición del saggar y evaluar robustez de la política.
- Benchmark interno de algoritmos de imitación: ACT con chunk 30, normalización media/std y AdamW 5e-5 actúa como línea base reproducible (semilla 44) frente a otros métodos como Diffusion Policy.
- Estudio de transferencia de pose de agarre: la variante D1/D4 permite analizar cómo afecta cambiar solo la pose de cierre de la mano al éxito de la tarea.
- Prototipado de control de mano diestra: el espacio de 20 articulaciones de la mano derecha es útil para investigar agarres de objetos rígidos en simulación antes de pasar a un manipulador real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, lo que sugiere un modelo pequeño de política (ACT suele estar en el orden de decenas de millones de parámetros), pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: no disponible; por el tamaño del checkpoint es plausible, pero no hay dato confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables publicadas para este modelo. Como referencia cualitativa de la misma categoría (políticas de imitación robótica):

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dp-m44-square-joint27-s44-80k | no disponible | chunk 30 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT estándar (LeRobot) | no disponible | chunk configurable | no disponible | según repositorio LeRobot | disponible en LeRobot |
| Diffusion Policy (referencia de la misma tarea) | no disponible | horizonte configurable | no disponible | no disponible | disponible en repositorios de investigación |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado sobre bandeja derecha); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con 44 layouts reales y renderizado MuJoCo; el sesgo hacia esas configuraciones puede reducir el éxito ante posiciones o iluminaciones no vistas.
- Riesgo de fallo por brecha real2sim: la política depende de la fidelidad del modelo MuJoCo (pantalla como pared de colisión, masa de 400 g) y puede degradarse en hardware real.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas ni pipeline declarados; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Sin benchmarks publicados ni métricas de éxito de la tarea, por lo que no hay evidencia cuantitativa de rendimiento.
- Repositorio con 0 descargas y 0 likes; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dp-m44-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
