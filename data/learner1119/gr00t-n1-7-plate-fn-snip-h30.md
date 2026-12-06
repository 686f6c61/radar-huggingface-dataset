# learner1119/gr00t-n1.7-plate-fn-snip-h30

## Resumen

gr00t-n1.7-plate-fn-snip-h30 es un fine-tune del modelo fundacional de robotica GR00T N1.7 (nvidia/GR00T-N1.7-3B) publicado por el usuario learner1119 en Hugging Face. El modelo parte del backbone de NVIDIA y se ha especializado en una tarea concreta de manipulacion robotica: trasladar un plato desde una estanteria de origen (rack) hasta una balda (shelf) en el entorno FFW SH5. El entrenamiento emplea action chunking de 30 pasos, batch de 32 y learning rate de 1e-4 con scheduler coseno y warmup del 5%, durante 10.000 pasos con semilla 42, manteniendo congelados el VLM y el codificador de vision.

La relevancia de esta ficha es acotada: no se trata de un modelo de proposito general, sino de un checkpoint de investigacion para una tarea de pick-and-place en un embodiment concreto. Resulta util para desarrolladores que trabajen con el stack GR00T de NVIDIA y quieran reproducir o evaluar el ajuste fino sobre datos propios de manipulacion bimanual. El repositorio ocupa 65,7 GB y contiene unicamente los pesos del modelo, sin estado del optimizador.

La informacion publica es escasa: no hay licencia declarada, no se especifican idiomas, no hay pipeline asignado y el modelo no registra descargas ni likes en el momento de la consulta. Todo lo descrito a continuacion procede de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM Cosmos-Reason2-2B + cabeza de acciones; transformer para robotica) |
| Parametros totales | no disponible (el backbone se denomina N1.7-3B en el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7, un modelo fundacional de vision-lenguaje-accion (VLA) para robotica construido sobre el VLM Cosmos-Reason2-2B como backbone de percepcion y razonamiento, con una cabeza de prediccion de acciones. En este fine-tune se congelan tanto el VLM como el codificador de vision, de modo que el entrenamiento solo actualiza la parte de accion. La configuracion de modalidades se define en `gr00t_ffw_sh5_plate_h30_config.py` y el `modality.json` debe colocarse en el directorio `meta/` del dataset.

El entrenamiento se realizo sobre el dataset plate_fn_snip, compuesto por 285 episodios distribuidos en 72 layouts. Para cada layout se incluye un episodio de movimiento planificado sin perturbaciones y hasta 3 snippets que comienzan fuera de la trayectoria nominal. Se reservan como conjunto de validacion (held out) todos los episodios de los layouts 1, 3, 5, 20, 23, 38, 47 y 62. El espacio de estado y accion comprende brazo derecho (7 dimensiones), mano derecha (20), cabeza (2), en posiciones articulares absolutas, con camaras cam_head y cam_wrist_right. Se emplea la etiqueta de embodiment NEW_EMBODIMENT y action chunk de 30 pasos.

## Capacidades

- Prediccion de acciones de manipulacion robotica en posiciones articulares absolutas para un brazo de 7 grados de libertad, una mano de 20 y una cabeza de 2.
- Control de un embodiment concreto (NEW_EMBODIMENT) con dos camaras: cam_head y cam_wrist_right.
- Ejecucion de la tarea de traslado de plato desde rack hasta shelf en el entorno FFW SH5.
- Action chunking con horizonte de 30 pasos para generar secuencias de acciones.
- Razonamiento visuolinguistico heredado del backbone Cosmos-Reason2-2B (congelado durante el fine-tune).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingueismo ni modos de pensamiento en la informacion disponible.

## Casos de uso

- Investigacion en manipulacion robotica: servir como checkpoint de referencia para reproducir el fine-tune de GR00T N1.7 sobre la tarea de plato en FFW SH5 y comparar variantes de hiperparametros.
- Evaluacion de generalizacion a layouts no vistos: los layouts 1, 3, 5, 20, 23, 38, 47 y 62 estan reservados, lo que permite medir el rendimiento en configuraciones no presentes en entrenamiento.
- Transferencia a tareas de pick-and-place similares: el pipeline de configuracion de modalidades (`gr00t_ffw_sh5_plate_h30_config.py` y `modality.json`) sirve de plantilla para adaptar el modelo a otras tareas con el mismo embodiment.
- Estudio de robustez ante trayectorias iniciales fuera de la nominal: los snippets que arrancan fuera de la trayectoria planificada permiten analizar la recuperacion del modelo ante desviaciones.
- Base para ajuste fino adicional: al contener solo pesos (sin estado del optimizador), el checkpoint es un punto de partida ligero para nuevos entrenamientos sobre datos propios.
- Docencia y prototipado en robotica con VLA: util para demostrar el flujo completo de GR00T con un caso acotado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 65,7 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp32) y requiere GPU con memoria suficiente para cargar el modelo completo.
- GPU recomendadas: no especificadas en la model card; por tamano del repositorio, se necesitan GPU de datacenter (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio hace improbable su carga en GPUs de consumo sin cuantizacion, que no se documenta.
- Opciones de despliegue: no documentadas; el ecosistema GR00T de NVIDIA suele emplear sus propias herramientas de inferencia, pero no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-plate-fn-snip-h30 | no disponible (backbone 3B) | no disponible | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B (segun nombre) | no disponible | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros fine-tunes equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (traslado de plato en FFW SH5) y un unico embodiment; no es un modelo de proposito general.
- No se declara licencia, por lo que el uso comercial queda sin garantias juridicas hasta que el autor la especifique.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad; al ser un modelo de accion robotica, los fallos se traducen en movimientos fisicos incorrectos.
- El repositorio contiene solo los pesos del modelo, sin estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- La configuracion referencia el backbone por una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para que el modelo cargue.
- El `modality.json` debe ubicarse manualmente en `meta/` del dataset; un error en este paso impide el uso correcto.
- No hay informacion sobre cuantizacion, latencia ni despliegue en produccion.
- El modelo no registra descargas ni likes, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-fn-snip-h30
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
