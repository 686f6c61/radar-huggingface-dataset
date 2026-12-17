# mardex11/pi05-str-pick-pnp-hammer-30k

## Resumen

`pi05-str-pick-pnp-hammer-30k` es un modelo de vision-lenguaje-accion (VLA) para robotica desarrollado por el usuario mardex11, consistente en un ajuste fino completo (*full fine-tune*) del modelo base `pi05_base` (pi0.5 de openpi, implementado en JAX). El modelo se ha entrenado sobre datos de co-entrenamiento del simulador SimToolReal con 30.000 episodios que cubren tres tareas de manipulacion: *pick*, *pick-and-place* y *hammer*.

El modelo controla un brazo robotico UR5 equipado con una mano diestra Tesollo DG5F, con estado y accion de 26 dimensiones articulares, dos camaras (`head_front` y `wrist_right`), frecuencia de 20 Hz y prediccion en fragmentos de 16 pasos. Cada episodio lleva su propia instruccion en lenguaje natural, lo que convierte al modelo en un controlador guiado por instrucciones para tareas de manipulacion.

El repositorio ocupa 223,9 GB e incluye checkpoints intermedios cada 5.000 pasos, desde el paso 5.000 hasta el 90.000. Es relevante para la investigacion en VLA porque publica todos los checkpoints junto con los datasets de entrenamiento, permitiendo reproducir y comparar curvas de aprendizaje de politicas roboticas en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en pi0.5 (openpi, JAX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (se mencionan directorios `checkpoints/step_XXXXXX/`; el formato concreto de los ficheros no se indica) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `pi05_base`, la implementacion pi0.5 de openpi en JAX, con la configuracion `pi05_str_ur5dg5f` (definida en `vast_vla/pi05/str_pi05.py`). La entrada combina observaciones visuales de dos camaras (`head_front` y `wrist_right`) con un estado articular de 26 dimensiones y una instruccion textual por episodio; la salida es una secuencia de 16 pasos de accion a 20 Hz sobre un UR5 con mano Tesollo DG5F derecha.

El entrenamiento usa 30.000 episodios procedentes de tres datasets de SimToolReal: `simtoolreal-pick-lmh-10k`, `simtoolreal-pnp-lmh-10k` y `simtoolreal-hammer-lmh-10k` (10.000 episodios cada uno). Los episodios de validacion del modelo WAM (5 % por bloque) se excluyen tambien de los datos de las lineas base VLA, de modo que todos los modelos se entrenan sobre los mismos episodios. El repositorio se actualizo durante el entrenamiento mediante `vast_vla/hf_push.py` y solo contiene pesos, sin estado del optimizador. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control robotico guiado por instrucciones en lenguaje natural sobre un brazo UR5 con mano Tesollo DG5F.
- Manipulacion en tres tareas de SimToolReal: *pick*, *pick-and-place* y *hammer*.
- Fusion de dos vistas de camara (`head_front` y `wrist_right`) con estado proprioceptivo de 26 dimensiones.
- Prediccion de acciones en fragmentos de 16 pasos a 20 Hz.
- Generacion de acciones condicionada por la instruccion de cada episodio.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues, modo de razonamiento, vision generica o audio.

## Casos de uso

- Investigacion en politicas VLA en simulacion: el modelo sirve como linea base reproducible para comparar estrategias de entrenamiento (por ejemplo, frente al modelo WAM) sobre los mismos episodios de SimToolReal, gracias a la publicacion de todos los checkpoints cada 5.000 pasos.
- Analisis de curvas de aprendizaje: los checkpoints de 5.000 a 90.000 pasos permiten estudiar la evolucion de la politica y detectar sobreajuste o estancamiento sin reentrenar.
- Ajuste fino posterior para nuevas tareas de manipulacion: al partir de `pi05_base` ya adaptado a UR5 y mano DG5F, se puede reentrenar con datos propios de una tarea adicional manteniendo la interfaz de observacion y accion.
- Evaluacion de generalizacion a instrucciones: como cada episodio lleva su propia instruccion, el modelo permite medir el seguimiento de instrucciones en tareas de *pick*, *pick-and-place* y *hammer*.
- Transferencia sim-a-real como punto de partida: la configuracion de camaras y estado articular corresponde a un setup fisico concreto (UR5 + DG5F), lo que facilita probar la politica en un banco real equivalente.
- Reproduccion de experimentos: el codigo y la configuracion (`vast_vla/`, rama `data-vla-pick-isaac-render`) junto con los datasets publicados permiten replicar el entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (223,9 GB) incluye 18 checkpoints, por lo que no refleja el peso de un unico checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el modelo se describe como pi0.5 en JAX (openpi), pero no se indican servidores de inferencia concretos.
- Latencia y throughput estimados: no disponibles. La politica opera a 20 Hz con fragmentos de 16 pasos, pero no se aportan mediciones de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-str-pick-pnp-hammer-30k | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo de 223,9 GB) |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Modelo WAM de SimToolReal | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

La model card menciona un modelo WAM como referencia de comparacion dentro del mismo conjunto de datos, pero no se proporcionan sus especificaciones ni resultados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El modelo esta especializado en un unico setup robotico (UR5 con mano Tesollo DG5F derecha) y en tres tareas de simulacion; no hay evidencia de generalizacion a otras tareas, robots o entornos reales.
- El entrenamiento se realiza en simulacion (SimToolReal); el rendimiento en el mundo real no esta documentado.
- No se indican sesgos conocidos, tasas de alucinacion ni limitaciones de idioma, aunque al ser un modelo de accion robotica su salida es una secuencia de acciones y no texto libre.
- El repositorio contiene checkpoints intermedios y no se especifica cual es el recomendado para produccion.
- No se documenta el formato de los pesos ni los requisitos de inferencia, lo que complica su despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/pi05-str-pick-pnp-hammer-30k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
