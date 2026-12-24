# learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d43-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-mixtp22d0ngtn23d43-m45-square-joint27-s43-80k` es un checkpoint de un modelo de politica para robotica de la familia ACT (Action Chunking Transformer), implementado sobre LeRobot 0.4.4 y publicado por el usuario `learner1119`. Resuelve una tarea concreta de manipulacion: colocar una saggar cuadrada sobre la bandeja derecha empleando el brazo y la mano derechos, en un entorno de simulacion MuJoCo derivado de un modelo real2sim. El repositorio ocupa 0.6 GB y corresponde a un entrenamiento de 80.000 pasos con checkpoint cada 10.000, de modo que el identificador apunta al checkpoint final de esa serie.

La relevancia de este tipo de artefacto es acotada pero clara: documenta un flujo completo de aprendizaje por imitacion con datos sinteticos y de teleoperacion mezclados (22 episodios de teleoperacion real reproducidos en simulacion y 23 de movimiento planificado con perturbacion gaussiana), sobre los mismos 45 layouts reales. No es un modelo de lenguaje general, sino una politica de accion continua en espacio conjunto de 27 dimensiones (7 del brazo derecho mas 20 de la mano derecha) con prediccion por *chunks* de 30 pasos.

No se dispone de informacion sobre licencia, idiomas, benchmarks ni pipeline declarado, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de accion con chunk de 30 pasos; no es un LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `checkpoint-<step>/model.pt` (pesos + estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo sigue el esquema ACT de LeRobot: un transformer que, a partir de observaciones visuales (camara de cabeza y camara de muneca derecha renderizadas en MuJoCo, con imagenes de 192 x 336 pixeles) y del estado articular, predice un *chunk* de 30 pasos de acciones en forma de objetivos articulares absolutos sobre 27 articulaciones (`joint27` = brazo derecho 7 + mano derecha 20). La normalizacion es media/desviacion tipica.

El entrenamiento emplea AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos con un checkpoint cada 10.000, ejecutado en una unica NVIDIA B200 segun la model card. Los datos proceden del conjunto `posco_r2s_v7_mixtp22d0ngtn23d43_m45_square_joint27`: 22 episodios de teleoperacion real reproducidos en el modelo MuJoCo v7 (`TP replay`) y 23 episodios de movimiento planificado mas trayectoria gaussiana aleatoria (`MP + GRP`, con tiempos de fase escalados por layout y excursiones con etiqueta de retorno). La seleccion de episodios sigue la regla `teleop perm[:22] + d0ngtn perm[22:]` con `numpy.default_rng(43).permutation(45)`. El modelo real2sim incluye la pantalla derecha como muro de colision y asigna 400 g a la saggar.

## Capacidades

- Prediccion de acciones continuas de manipulacion para el brazo y la mano derechos en espacio articular (27 dimensiones).
- Control multi-paso mediante *action chunking* de 30 pasos, lo que reduce el horizonte de acumulacion de error.
- Fusion de entrada visual de dos camaras (cabeza y muneca derecha) con estado articular proprioceptivo.
- Ejecucion de una unica tarea: depositar la saggar cuadrada en la bandeja derecha.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Demostracion de reproduccion de politicas en MuJoCo: el checkpoint puede cargarse en el entorno v7 y evaluarse frente a los 45 layouts reales para medir tasa de exito de colocacion, al ser un modelo real2sim con colisiones y masa definidas.
- Linea base para *sim-to-real*: sirve como referencia previa a un despliegue fisico del brazo y la mano derechos, midiendo la brecha entre el comportamiento en simulacion y el equipo real.
- Generacion sintetica de trayectorias: los 23 episodios de MP + GRP con perturbacion gaussiana muestran como construir datos aumentados y evaluar su efecto frente a los 22 de teleoperacion pura.
- Estudio de la mezcla de datos en imitacion: el identificador del repositorio codifica la proporcion 22/23 y la semilla 43, lo que lo hace util para comparar ablaciones de mezcla y de semilla sobre los mismos layouts.
- Integracion en pipelines de LeRobot: al guardarse en formato `checkpoint-<step>/model.pt` con estadisticas incluidas, se puede cargar directamente con `lerobot` 0.4.4 para evaluacion o reanudacion.
- Investigacion de chunking en politicas continuas: comparar los checkpoints intermedios (cada 10.000 pasos hasta 80.000) permite analizar la evolucion de la politica con un chunk fijo de 30.
- Analisis de coste computacional de entrenamiento: el registro de 80.000 pasos en una B200 a batch 32 con imagenes de 192 x 336 sirve para estimar presupuesto de entrenamiento en tareas de manipulacion de una sola tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito por layout ni metricas de error de posicion u orientacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el unico dato de entrenamiento es una NVIDIA B200 con batch 32.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA B200.
- Capacidad en GPU de consumo: no confirmada. El tamano del repositorio (0.6 GB) sugiere que la inferencia en GPU de consumo de gama media-alta es viable, pero no hay datos publicados de parametros ni de memoria.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadisticas) y ejecucion en el modelo MuJoCo v7 para la evaluacion simulada. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act-posco-r2s-v7-mixtp22d0ngtn23d43-m45-square-joint27-s43-80k` | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| ACT (implementacion de referencia en LeRobot) | no disponible | chunk de 30 en esta configuracion | no disponible | licencia del proyecto LeRobot, no detallada aqui | codigo abierto en el repositorio de LeRobot |
| Alternativas de politica para una sola tarea en MuJoCo | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para una comparativa cuantitativa con otras politicas de manipulacion concretas.

## Limitaciones y advertencias

- Modelo de una unica tarea y un unico objeto (saggar cuadrada, 400 g) en un entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- Entrenado sobre 45 layouts concretos y 45 episodios totales, lo que limita la variabilidad de posiciones y condiciones vistas.
- La entrada visual es un render de MuJoCo, no imagen real; la transferencia a camaras fisicas no esta demostrada.
- Licencia no declarada en el repositorio: no se puede asumir permiso de uso comercial ni de redistribucion.
- Riesgo de sobreajuste a la mezcla 22/23 y a la semilla 43; el efecto de cambiar la proporcion de datos sinteticos no esta cuantificado.
- No se han publicado tasas de exito, baselines ni evaluaciones, por lo que no hay evidencia de rendimiento mas alla de lo que indique la model card.
- Repositorio con 0 descargas y 0 likes: no existe validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0ngtn23d43-m45-square-joint27-s43-80k
- Repositorio de LeRobot (framework empleado, version 0.4.4): no disponible en la informacion proporcionada
- Dataset asociado `posco_r2s_v7_mixtp22d0ngtn23d43_m45_square_joint27`: no disponible en la informacion proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la informacion proporcionada
