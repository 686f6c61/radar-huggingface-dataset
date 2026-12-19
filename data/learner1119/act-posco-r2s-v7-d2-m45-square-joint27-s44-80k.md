# learner1119/act-posco-r2s-v7-d2-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d2-m45-square-joint27-s44-80k` es una politica de robotica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. El autor, `learner1119`, la ha desarrollado dentro de una escalera de datos denominada "POSCO v7" y su cometido concreto es manipular un "square saggar" (una bandeja o crisol cuadrado) con el brazo y la mano derechos hasta depositarlo sobre la bandeja derecha.

El modelo no es un LLM: es un checkpoint de imitacion (behavior cloning) que consume imagenes de dos camaras (cabeza y muneca derecha, renderizadas en MuJoCo) y el estado articular de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha), y predice objetivos articulares absolutos en forma de chunks de 30 pasos. El repositorio ocupa 1,7 GB y contiene los pesos en formato `model.pt` junto con las estadisticas de normalizacion.

Su relevancia es acotada pero util para quien trabaje en manipulacion robotica con ACT y LeRobot: documenta con detalle el esquema de datos (45 layouts reales, modelo real2sim con colision de la pantalla derecha, saggar de 400 g), la configuracion de entrenamiento (AdamW a 5e-5, batch 32, imagenes de 192 x 336, 80.000 pasos con un B200) y la semilla 44, lo que facilita reproducir o comparar experimentos dentro de la misma escalera de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; chunk de accion de 30 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (pesos + estadisticas de normalizacion) |

## Arquitectura y entrenamiento

ACT es un transformer de imitacion que, a partir de observaciones visuales y del estado articular, predice un chunk de 30 acciones futuras y las ejecuta en bucle cerrado. En esta variante, las observaciones son dos imagenes (camara de cabeza y camara de muneca derecha, renderizadas en MuJoCo) a resolucion 192 x 336, y el espacio de estado/accion es `joint27`: 7 articulaciones del brazo derecho mas 20 de la mano derecha, expresadas como objetivos articulares absolutos. La normalizacion de entradas y salidas es media/desviacion estandar, con estadisticas guardadas junto a los pesos.

El entrenamiento se hizo con AdamW a tasa 5e-5, batch 32, semilla 44 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos, sobre una sola NVIDIA B200. El conjunto de datos `posco_r2s_v7_d2_m45_square_joint27` corresponde al nivel D2 de la escalera POSCO v7: D1 mas la media de teleoperacion del "way-in" por distancia (15 cm) y la pose de agarre media de teleoperacion, con 45 layouts reales (los 45 que todas las siete variantes de la escalera conservaron). El modelo real2sim de MuJoCo incluye la pantalla derecha como muro de colision y un saggar de 400 g.

## Capacidades

- Generacion de trayectorias articulares para una unica tarea: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Prediccion de chunks de accion de 30 pasos con objetivos articulares absolutos (joint27).
- Consumo de observaciones visuales multimodales de dos camaras (cabeza y muneca derecha) renderizadas en MuJoCo.
- Normalizacion interna de estado y accion mediante estadisticas guardadas en el checkpoint.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, vision generalista, audio ni generacion de texto.

## Casos de uso

- Reproduccion de experimentos de ACT en LeRobot: el checkpoint incluye pesos y estadisticas y una receta de entrenamiento completa (AdamW 5e-5, batch 32, 80.000 pasos, semilla 44), lo que permite replicar la curva de aprendizaje con checkpoints cada 10.000 pasos.
- Evaluacion de escaleras de datos en robotica: sirve como nivel D2 de la escalera POSCO v7 para comparar frente a D1 y a los niveles superiores con los mismos 45 layouts reales.
- Validacion de modelos real2sim: al entrenarse sobre renders de MuJoCo con la pantalla derecha como muro de colision y un saggar de 400 g, es util para estudiar la transferencia sim-a-real de una tarea de pick-and-place concreta.
- Estudio de representaciones de mano de 20 articulaciones: el espacio `joint27` (7 de brazo + 20 de mano) permite analizar el control de una mano diestra completa en tareas de agarre y deposito.
- Linea base para comparativas de chunking: el chunk de 30 pasos y las imagenes de 192 x 336 son hiperparametros concretos que se pueden variar para medir su efecto en la tasa de exito.
- Docencia y formacion en imitation learning: el repositorio es pequeno (1,7 GB) y autocontenido, adecuado para demostrar el flujo completo de LeRobot 0.4.4 desde la recogida de datos hasta la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,7 GB, lo que da una cota superior del orden de 2 GB en precision de entrenamiento; con cuantizacion o en fp16 el consumo seria menor, pero no hay datos publicados.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA B200; para inferencia de ACT el requisito es muy inferior al de entrenamiento, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadisticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d2-m45-square-joint27-s44-80k | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros niveles de la escalera POSCO v7 (D1 y superiores) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| ACT original (LeRobot) | no disponible | chunk configurable | no disponible | no disponible | no disponible en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta el deposito del saggar cuadrado con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado sobre 45 layouts reales concretos (los 45 que todas las variantes de la escalera conservaron), por lo que la generalizacion a layouts no vistos es incierta.
- Las observaciones son renders de MuJoCo, no imagenes reales: el rendimiento en camaras reales no esta documentado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de derivas de control (acciones articulares fuera de rango) si la distribucion de entrada se aleja de la de entrenamiento.
- No se publican tasas de exito, curvas de perdida ni evaluaciones en el mundo real.
- El repositorio no declara idiomas, pipeline ni etiquetas de tarea, lo que dificulta su descubrimiento y filtrado automatico.
- Sin soporte de texto, tool calling ni razonamiento: no debe emplearse fuera de su dominio de control robotico.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d2-m45-square-joint27-s44-80k
