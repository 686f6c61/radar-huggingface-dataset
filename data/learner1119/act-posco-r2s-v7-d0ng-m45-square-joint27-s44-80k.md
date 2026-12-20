# learner1119/act-posco-r2s-v7-d0ng-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0ng-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en manipular un "square saggar" (bandeja cerámica de horno) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, en un entorno simulado con MuJoCo.

El modelo forma parte de la "escalera de datos" POSCO v7 y se entrenó sobre el conjunto `posco_r2s_v7_d0ng_m45_square_joint27`, que combina datos sintéticos D0N con un componente GRP de DG (sigma 0.15 rad, escala temporal de 1 s, banda cercana de 2,5 a 0,5 s antes del cierre) y 45 layouts reales. El espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos) y las observaciones provienen de dos cámaras renderizadas en MuJoCo: cabeza y muñeca derecha.

Es relevante como ejemplo de política visomotora de manipulación diestra entrenada a gran escala de pasos (80.000) en una sola GPU NVIDIA B200, con un repo de 1,7 GB y checkpoints cada 10.000 pasos. No obstante, la información pública disponible es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer de chunking de acciones que predice secuencias de 30 acciones futuras a partir de observaciones visuales y del estado articular. La entrada visual son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336; el estado y la acción son `joint27`, es decir, 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos. La normalización es mean/std y el entrenamiento usa AdamW con learning rate 5e-5, batch 32 y semilla 44.

El dataset de entrenamiento, `posco_r2s_v7_d0ng_m45_square_joint27`, es una escalera de datos: D0NG combina D0N con el GRP de DG (sigma 0.15 rad, length scale 1 s, banda cercana 2,5-0,5 s antes del cierre, con anclas movidas a la línea temporal de D0N) y 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). El entorno MuJoCo real2sim modela la pantalla derecha como pared de colisión y asigna al saggar una masa de 400 g. El entrenamiento se ejecutó durante 80.000 pasos en una NVIDIA B200, guardando checkpoint cada 10.000 pasos, mediante el script `posco_act_task_train.py`. No se indica uso de RLHF/DPO ni innovaciones adicionales más allá del propio chunking de ACT.

## Capacidades

- Predicción de acciones articulares en espacio `joint27` (brazo derecho de 7 DOF + mano derecha de 20 DOF) como objetivos absolutos.
- Política visomotora de una sola tarea: coger el saggar cuadrado con brazo y mano derechos y colocarlo sobre la bandeja derecha.
- Chunking de acciones de 30 pasos por inferencia, lo que reduce la frecuencia de replanificación.
- Fusión de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Entrenamiento en simulación real2sim con colisiones modeladas (pantalla derecha como pared, saggar de 400 g).
- No dispone de tool calling, capacidades de lenguaje, razonamiento multi-paso ni soporte multilingüe: es una política robótica, no un modelo de lenguaje.

## Casos de uso

- Manipulación robótica de precisión en simulación: el modelo sirve como política de referencia para la tarea de recoger y colocar un saggar cuadrado de 400 g sobre la bandeja derecha, entrenada con 80.000 pasos y checkpoints cada 10.000.
- Evaluación de escaleras de datos sintéticos: permite comparar el checkpoint `d0ng` (D0N + GRP de DG) frente a otras variantes de POSCO v7 para medir el efecto de añadir datos sintéticos con sigma 0.15 rad y anclas desplazadas.
- Transferencia real2sim: al estar entrenado en MuJoCo con la pantalla derecha como pared de colisión, el checkpoint es candidato a ser evaluado en un montaje físico equivalente antes de desplegarse en un robot real.
- Benchmark de algoritmos de imitación: el checkpoint `s44` (semilla 44) y su rejilla de checkpoints permiten trazar curvas de aprendizaje de ACT con batch 32, lr 5e-5 y chunk 30 en una sola B200.
- Generación de trayectorias de referencia para control articular: las salidas `joint27` en objetivos absolutos se pueden usar como setpoints para un controlador de bajo nivel en un brazo de 7 DOF con mano de 20 DOF.
- Estudio de robustez a variaciones de layout: los 45 layouts reales del conjunto permiten analizar la generalización del modelo a configuraciones de saggar no vistas durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,7 GB, lo que sugiere un checkpoint de ACT con pesos y estadísticas de normalización; no se desglosa el tamaño por checkpoint individual.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repo, es plausible que quepa en GPUs consumer de gama alta, pero no hay cifras oficiales.
- GPU de entrenamiento declarada: una NVIDIA B200 durante 80.000 pasos.
- GPU recomendadas para inferencia: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ng-m45-square-joint27-s44-80k | no disponible | no disponible (chunk 30) | no disponible | no disponible | Hugging Face (repo 1,7 GB) |
| Otras variantes POSCO v7 de la escalera de datos | no disponible | no disponible | no disponible | no disponible | no disponible |
| ACT base de LeRobot 0.4.4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para este checkpoint ni de referencias concretas a modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas de manipulación fuera de la colocación del saggar cuadrado en la bandeja derecha.
- Entrenada en simulación MuJoCo (real2sim): el rendimiento en un robot físico no está verificado en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas ni pipeline declarados: no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia pública de validación por terceros.
- No se publican métricas de éxito, tasas de error ni curvas de aprendizaje; cualquier afirmación de rendimiento sería especulativa.
- Depende de las estadísticas de normalización incluidas en `model.pt`; usar los pesos sin esas estadísticas invalidaría la inferencia.
- La resolución de entrada (192 x 336) y el espacio `joint27` imponen restricciones fuertes de integración con el stack de percepción y control del robot.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ng-m45-square-joint27-s44-80k
- LeRobot 0.4.4 (framework): no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace directo en la información proporcionada
