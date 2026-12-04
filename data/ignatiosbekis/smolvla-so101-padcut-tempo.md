# IgnatiosBekis/smolvla-so101-padcut-tempo

## Resumen

SmolVLA SO-ARM101 + `padcut` + `tempo` es un modelo de politica visomotora (vision-language-action, VLA) para el brazo robotico SO-ARM101, derivado de un fine-tuning previo de SmolVLA sobre 50 demostraciones de la tarea "cube into mug". Lo desarrolla el usuario independiente IgnatiosBekis y su interes no esta en el entrenamiento sino en el metodo: se aplican dos ediciones de pesos sin gradientes (`padcut` y `tempo`) sobre el modelo base para obtener movimientos mas suaves y rapidos sin reentrenar.

El modelo tiene 450.046.176 parametros en formato safetensors y se distribuye a traves de la libreria LeRobot con licencia Apache 2.0. La edicion `tempo` consiste en un ajuste ridge en forma cerrada de las proyecciones q/k del experto de acciones en los pares de frecuencias de posicion rotatoria 8-15 (22 tensores), con fuerza 1.5, que hace que el experto "lea" las posiciones de accion 1,25 veces mas separadas. `padcut` se describe en el modelo hermano smolvla-so101-padcut.

Es relevante ahora porque demuestra una via de mejora de politicas roboticas sin coste de entrenamiento: en 20 ensayos reales por variante, la tasa de exito completo paso de 11 a 12 (p = 1,00, sin significacion), pero el jerk comandado cayo un 52 % (de 373 a 180 m/s³) y el tiempo mediano de agarre a liberacion bajo un 17 % (de 6,81 s a 5,66 s, p = 0,01).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre LeRobot; experto de acciones con proyecciones q/k y atencion con posiciones rotatorias |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | IgnatiosBekis/smolvla-so101-cube-into-mug |
| Libreria / pipeline | lerobot / robotics |
| Ediciones de pesos | `padcut` + `tempo` (fuerza 1,5, pares de frecuencias 8-15, 22 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA del modelo base, un VLA compacto de LeRobot que combina un codificador visual, un modelo de lenguaje y un experto de acciones que genera chunks de 50 acciones. El modelo base se entreno con 50 demostraciones de la tarea "cube into mug" sobre el brazo SO-ARM101; no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta version es la edicion de pesos sin gradientes: `tempo` ajusta en forma cerrada (ridge) las proyecciones q/k del experto de acciones en los pares de frecuencias rotatorias 8-15 (22 tensores) con fuerza 1,5, haciendo que el experto lea las posiciones de accion 1,25 veces mas separadas. En evaluacion offline esto aporta un +8,5-8,8 % de trayectoria por chunk de 50 acciones manteniendo la misma suavidad. `padcut` se aplica junto con `tempo` y se documenta en el modelo hermano. Las ediciones se guardan en `edits/`: `padcut_tempo_s1p25_a1p5` corresponde a este modelo, y `padcut_tempo_s1p25` y `tempo_s1p25` son las variantes de fuerza 1 y de solo velocidad.

## Capacidades

- Control visomotor de un brazo robotico SO-ARM101 para la tarea de recoger un cubo y dejarlo en una taza.
- Generacion de chunks de 50 acciones por inferencia.
- Movimiento suavizado: reduccion del jerk comandado del 52 % frente al baseline.
- Ejecucion mas rapida: reduccion del 17 % en el tiempo mediano de agarre a liberacion.
- Edicion de pesos sin entrenamiento: permite aplicar variantes de fuerza y de suavizado sobre el mismo modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision general o audio: no disponible para este modelo (es una politica robotica, no un LLM de proposito general).

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la secuencia completa de agarre del cubo y liberacion sobre la taza con un jerk comandado de 180 m/s³, adecuado para bancos de prueba donde se penaliza el movimiento brusco.
- Investigacion en edicion de pesos: sirve como referencia reproducible para estudiar como un ajuste ridge en las q/k del experto de acciones altera la velocidad sin reentrenar, comparando las variantes de fuerza 1 y 1,5.
- Prototipado rapido de politicas roboticas: al requerir solo 1,0 GB de repositorio y safetensors, se puede cargar con LeRobot en un equipo de laboratorio y desplegar en el SO-ARM101 sin pipeline de entrenamiento.
- Evaluacion comparativa de suavizado: util para medir el efecto de `padcut` y `tempo` sobre metricas de jerk y tiempo de ciclo en ensayos reales con protocolo documentado.
- Docencia en robotica de imitacion: el modelo y su proyecto asociado incluyen codigo, protocolo de evaluacion y todos los resultados, lo que permite reproducir el experimento de edicion de pesos.
- Base para fine-tuning de tareas cercanas: al derivar de un modelo de 50 demostraciones y licencia Apache 2.0, puede servir de punto de partida para ajustar variantes de la misma tarea con hardware SO-ARM101.

## Benchmarks y rendimiento

Evaluacion en robot real, 20 ensayos por variante, con la camara frontal desplazada:

| Metrica | Baseline | padcut + tempo |
|---|---|---|
| Exitos completos | 11 | 12 (Fisher p = 1,00) |
| Jerk comandado (m/s³) | 373 | 180 (-52 %) |
| Agarre a liberacion, mediana (s) | 6,81 | 5,66 (-17 %, Mann-Whitney p = 0,01) |
| Tiempo hasta liberar sobre la taza, mediana (s) | 18,56 | 16,79 |

En evaluacion offline, la edicion aporta +8,5-8,8 % de trayectoria por chunk de 50 acciones con la misma suavidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 millones de parametros en safetensors, el peso en precision completa ronda 1,0 GB, por lo que la inferencia en FP32 o FP16 deberia caber en GPUs de consumo con holgura.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una RTX 4090 o superior es suficiente, y previsiblemente tambien GPUs de gama media.
- Cabe en GPU de consumo: si, por el tamano del modelo (450 M de parametros, repositorio de 1,0 GB).
- Opciones de despliegue: LeRobot (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan indicados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-so101-padcut-tempo (este) | 450.046.176 | no disponible | 12/20 exitos, jerk 180 m/s³, 5,66 s agarre-liberacion | Apache 2.0 | Hugging Face, 24 descargas |
| smolvla-so101-padcut | no disponible | no disponible | no disponible | Apache 2.0 (segun modelo referenciado) | Hugging Face |
| smolvla-so101-cube-into-mug (base) | no disponible | no disponible | 11/20 exitos, jerk 373 m/s³, 6,81 s agarre-liberacion | no disponible | Hugging Face |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora en tasa de exito no es estadisticamente significativa (11 frente a 12 exitos, Fisher p = 1,00); la mejora demostrada es en suavidad y tiempo de ciclo, no en fiabilidad.
- El modelo esta especializado en una unica tarea ("cube into mug") sobre un unico robot (SO-ARM101); no es un modelo de proposito general.
- La evaluacion se hizo con la camara frontal desplazada; el comportamiento puede variar con otra configuracion de camaras o de iluminacion.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la politica puede generar trayectorias no validas fuera de la distribucion de las 50 demostraciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el modelo no procesa lenguaje natural de forma general.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Las ediciones de pesos se aplicaron sin gradientes; conviene validar cada variante (`padcut_tempo_s1p25`, `tempo_s1p25`) en el hardware concreto antes de desplegar.
- Modelo con muy poca adopcion (24 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-so101-padcut-tempo
- Modelo hermano padcut: https://huggingface.co/IgnatiosBekis/smolvla-so101-padcut
- Modelo base: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug
- Proyecto con codigo, protocolo de evaluacion y resultados: https://github.com/IgnatiosDalampekis/smolvla-soarm
