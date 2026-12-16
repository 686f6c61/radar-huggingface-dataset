# mardex11/pi05-str-pick-pnp-hammer-30k-dlss10

## Resumen

`mardex11/pi05-str-pick-pnp-hammer-30k-dlss10` es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para robotica, obtenido mediante ajuste fino completo (full fine-tune) del modelo base `pi05_base` de la familia pi0.5 de openpi, implementado en JAX. El modelo se ha entrenado sobre datos de co-entrenamiento simulados de SimToolReal con un total de 30.000 episodios, repartidos en tres conjuntos de 10.000 episodios cada uno (pick, pick-and-place y hammer), todos ellos con manipulador UR5 y mano derecha Tesollo DG5F.

La tarea que aborda es el control de un brazo robotico y una mano antropomorfa de cinco dedos a partir de observaciones visuales (camaras `head_front` y `wrist_right`) y estado articular de 26 dimensiones, generando acciones articulares a 20 Hz en bloques de 16 pasos. Cada episodio incluye su propia instruccion en lenguaje natural, lo que convierte al modelo en un VLA condicionado por lenguaje.

El checkpoint se publica durante el entrenamiento (solo pesos, sin estado del optimizador), con 0 descargas y 0 likes en el momento de la consulta, y sin licencia ni idiomas declarados en la model card. Su relevancia es acotada: es un artefacto de investigacion reproducible dentro de un pipeline concreto (`vast_vla`), no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (openpi, JAX); detalles internos de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones por episodio en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | pesos del modelo (sin estado del optimizador); formato de fichero no disponible |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` (familia pi0.5 de openpi) y se somete a un ajuste fino completo en JAX con la configuracion `pi05_str_ur5dg5f`, definida en `vast_vla/pi05/str_pi05.py`. El pipeline de entrenamiento se encuentra en el repositorio `vast_vla/`, rama `data-vla-pick-isaac-render`, y el volcado a Hugging Face se realiza mediante `vast_vla/hf_push.py` mientras el entrenamiento sigue en curso.

Los datos de entrenamiento son 30.000 episodios de SimToolReal repartidos en tres datasets de 10.000 episodios: `simtoolreal-pick-lmh-10k`, `simtoolreal-pnp-lmh-10k` y `simtoolreal-hammer-lmh-10k`. La configuracion de robot es un UR5 con mano derecha Tesollo DG5F, con estado y accion articular de 26 dimensiones, dos camaras (`head_front` y `wrist_right`), frecuencia de 20 Hz y chunking de 16 pasos. Los episodios de validacion del WAM (5 % por chunk) se excluyen tambien de los datos de las lineas base VLA, de modo que todos los modelos se entrenan con los mismos episodios. No se documenta en la informacion disponible el numero de tokens, la composicion del dataset mas alla de los tres conjuntos citados, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones articulares de 26 dimensiones para UR5 + mano Tesollo DG5F a 20 Hz en chunks de 16 pasos.
- Condicionamiento por instruccion en lenguaje natural, una por episodio.
- Procesamiento de dos flujos visuales: camara frontal (`head_front`) y de muneca derecha (`wrist_right`).
- Ejecucion de tres tareas de manipulacion: pick, pick-and-place y hammer.
- Control de mano antropomorfa de cinco dedos (Tesollo DG5F).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan modos especiales (thinking, vision generativa, audio).

## Casos de uso

- Investigacion en manipulacion simulada: el checkpoint sirve como referencia reproducible para comparar lineas base VLA sobre el mismo conjunto de episodios SimToolReal, gracias a que los episodios de validacion del WAM se excluyen de todos los modelos.
- Evaluacion de ajuste fino completo frente a ajuste parcial: al derivar de `pi05_base` con full fine-tune, permite medir el efecto del fine-tune completo en tareas de pick, pick-and-place y hammer.
- Reproduccion de experimentos en JAX/openpi: el codigo y la configuracion (`vast_vla/pi05/str_pi05.py`) estan publicados, lo que facilita replicar el entrenamiento y el volcado de pesos.
- Transferencia a robot real UR5 + Tesollo DG5F: el formato de observacion (dos camaras, estado de 26 dimensiones) y de accion coincide con una configuracion fisica concreta, lo que simplifica la integracion en un lazo de control a 20 Hz.
- Generacion de datos sinteticos y aumento de datasets: el modelo puede utilizarse para rodar politicas en simulador y producir trayectorias adicionales para otros entrenamientos.
- Estudio de chunking de acciones: los chunks de 16 pasos a 20 Hz permiten analizar el compromiso entre latencia de inferencia y suavidad de la trayectoria en tareas de agarre.
- Analisis de co-entrenamiento multi-tarea: al combinar tres tareas en un unico checkpoint, es util para estudiar interferencia y transferencia entre habilidades de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el numero de parametros ni el formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se enmarca en openpi (JAX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son el runtime habitual para un VLA.
- Latencia y throughput estimados: no disponibles; la unica referencia temporal es la frecuencia de control de 20 Hz y el chunking de 16 pasos del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mardex11/pi05-str-pick-pnp-hammer-30k-dlss10` | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| `pi05_base` (openpi) | no disponible | no disponible | no disponible | no disponible | modelo base del que deriva |
| Lineas base VLA del estudio SimToolReal | no disponible | no disponible | no disponible | no disponible | citadas en la model card sin identificar |

No se dispone de datos numericos de parametros, contexto ni rendimiento para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita de uso comercial ni condiciones de redistribucion.
- Checkpoint intermedio: los pesos se publican durante el entrenamiento y sin estado del optimizador, por lo que no hay garantia de que correspondan a un punto convergido.
- Dominio muy restringido: solo tres tareas (pick, pick-and-place, hammer), un unico robot (UR5 + Tesollo DG5F) y datos exclusivamente simulados de SimToolReal.
- Sin metricas publicadas: no hay benchmarks ni tasas de exito que permitan estimar el rendimiento real.
- Riesgo de brecha sim-a-real: al entrenarse solo en simulacion, el comportamiento en un UR5 fisico puede degradarse sin calibracion adicional.
- Dependencia de la configuracion exacta: las observaciones esperadas (dos camaras concretas, estado de 26 dimensiones, 20 Hz, chunks de 16 pasos) limitan la reutilizacion fuera de ese montaje.
- Idiomas no declarados: no hay informacion sobre la cobertura linguistica de las instrucciones.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si existe riesgo de acciones erroneas o inestables fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/pi05-str-pick-pnp-hammer-30k-dlss10
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Codigo y configuracion: repositorio `vast_vla/`, rama `data-vla-pick-isaac-render` (sin URL publica en la informacion disponible)
