# mardex11/groot-n17-str-pick-pnp-hammer-30k

## Resumen

groot-n17-str-pick-pnp-hammer-30k es un ajuste fino del modelo fundacional de robotica GR00T N1.7, desarrollado por el usuario mardex11 y publicado en Hugging Face. Se trata de un modelo de vision-lenguaje-accion (VLA) especializado en tres tareas de manipulacion robotica (pick, pick-and-place y manejo de martillo) dentro del entorno de simulacion SimToolReal. El modelo parte de la arquitectura GR00T N1.7 de NVIDIA y se reentrena para una nueva encarnacion (NEW_EMBODIMENT) compuesta por un brazo UR5 con mano diestra Tesollo DG5F.

El modelo resuelve el problema de transferir politicas de control generalistas a un hardware robotico concreto y a un conjunto acotado de tareas, mediante co-entrenamiento sobre 30.000 episodios simulados repartidos en tres conjuntos de datos de 10.000 episodios cada uno. Cada episodio incorpora su propia instruccion en lenguaje natural, lo que permite condicionar la accion sobre el estado conjunto de 26 dimensiones y las imagenes de dos camaras (frontal de cabeza y muñeca derecha) a 20 Hz.

Es relevante ahora porque ejemplifica el flujo de trabajo de ajuste fino de modelos VLA fundacionales sobre encarnaciones personalizadas, un patron cada vez mas comun en investigacion de robotica. El repositorio pesa 285,8 GB e incluye exclusivamente pesos (sin estado del optimizador), con checkpoints intermedios cada 5.000 pasos desde el 5.000 hasta el 185.000, lo que facilita el analisis de la curva de entrenamiento y la seleccion de un checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo vision-lenguaje-accion, VLA) ajustado fino |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Encarnacion | UR5 + Tesollo DG5F (mano derecha) |
| Dimension estado/accion | 26-D |
| Camaras | head_front + wrist_right |
| Frecuencia de control | 20 Hz |
| Horizonte de accion | chunks de 16 pasos |
| Checkpoints | cada 5.000 pasos, de 5.000 a 185.000 |
| Tamano del repo | 285,8 GB |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7, un modelo fundacional de robotica de tipo vision-lenguaje-accion que combina percepcion visual, comprension de instrucciones en lenguaje natural y generacion de acciones motoras. El ajuste fino se realizo sobre una nueva encarnacion definida mediante el archivo `groot_modality_config.py` del propio conjunto de datos, lo que permite mapear las observaciones (estado conjunto de 26 dimensiones e imagenes de dos camaras) y las acciones al espacio esperado por el modelo base.

El entrenamiento utilizo los 30.000 episodios de co-entrenamiento de SimToolReal, distribuidos en tres tareas: pick, pick-and-place y manejo de martillo, con 10.000 episodios cada una. Cada episodio incluye su propia instruccion en lenguaje natural, y los episodios reservados para evaluacion del modelo WAM (5 % por bloque) se excluyeron tambien de los datos de las lineas base VLA, garantizando que todos los modelos se entrenan sobre los mismos episodios. Los pesos se publicaron durante el entrenamiento mediante el script `vast_vla/hf_push.py`, y el codigo y la configuracion estan disponibles en la rama `data-vla-pick-isaac-render` del directorio `vast_vla/`. No se especifica en la informacion disponible si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de acciones motoras condicionadas por instrucciones en lenguaje natural para tareas de manipulacion robotica.
- Control de un brazo UR5 con mano diestra Tesollo DG5F en un espacio de accion de 26 dimensiones.
- Percepcion visual multimodal a partir de dos camaras (frontal de cabeza y muñeca derecha).
- Ejecucion de tres tareas concretas: pick, pick-and-place y manejo de martillo.
- Prediccion de acciones en chunks de 16 pasos a 20 Hz.
- Condicionamiento por instruccion individual por episodio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo sirve como politica de referencia para tareas de pick y pick-and-place en SimToolReal, permitiendo comparar variantes de ajuste fino sobre la misma encarnacion.
- Ajuste fino de encarnaciones personalizadas: el flujo documentado (configuracion de modalidades, co-entrenamiento multi-tarea, publicacion de checkpoints) sirve de plantilla para adaptar GR00T N1.7 a otros brazos y manos.
- Analisis de curvas de entrenamiento: los 37 checkpoints publicados cada 5.000 pasos permiten estudiar la evolucion del rendimiento y seleccionar el punto optimo para cada tarea.
- Manipulacion con herramienta: la tarea de martillo entrena al modelo en el uso de un objeto herramienta, un escenario relevante para robotica de asistencia y montaje.
- Transferencia sim-a-real: aunque el entrenamiento es puramente simulado, el modelo puede servir como punto de partida para ajuste fino con datos reales de un UR5 y una mano DG5F.
- Evaluacion comparativa de lineas base VLA: al compartir episodios de evaluacion con otros modelos, permite comparaciones controladas entre arquitecturas VLA sobre las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio, 285,8 GB, incluye todos los checkpoints y no refleja el tamano de un unico modelo).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; el codigo de referencia esta en la rama `data-vla-pick-isaac-render` del directorio `vast_vla/`.
- Latencia y throughput: no disponibles; la frecuencia de control del entorno es de 20 Hz con chunks de 16 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Encarnacion | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groot-n17-str-pick-pnp-hammer-30k | VLA (GR00T N1.7 fine-tune) | UR5 + Tesollo DG5F | pick, pick-and-place, martillo | no disponible | Hugging Face |
| GR00T N1.7 (base) | VLA fundacional | multiple | generalista | no disponible en esta ficha | NVIDIA |
| Lineas base VLA de SimToolReal | VLA | misma encarnacion | mismas tareas | no disponible | referenciadas en la model card sin detalle |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tres tareas de manipulacion simulada; no es un modelo de proposito general.
- Entrenado unicamente en simulacion (SimToolReal); el rendimiento en hardware real no esta validado en la informacion disponible.
- Encarnacion fija (UR5 + Tesollo DG5F, 26-D); no es directamente reutilizable en otro hardware sin reajuste.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Idiomas soportados no documentados; las instrucciones de entrenamiento estan en el dataset, sin detalle de cobertura linguistica.
- Riesgo de sobreajuste a la distribucion de simulacion y a las instrucciones concretas de los episodios.
- Repositorio de 285,8 GB con 37 checkpoints; requiere planificacion de almacenamiento y descarga selectiva.
- Publicado durante el entrenamiento y sin estado del optimizador; no esta pensado para reanudar el entrenamiento tal cual.
- Sin resultados de benchmarks publicados que permitan avalar el rendimiento de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/groot-n17-str-pick-pnp-hammer-30k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset martillo: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
