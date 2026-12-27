# lejelly/icwm2027-lawam-cl-main

## Resumen

`lejelly/icwm2027-lawam-cl-main` es un conjunto de checkpoints publicados por el usuario lejelly que documenta un estudio de aprendizaje continuo (continual learning) sobre el modelo LaWAM, un modelo de accion vision-lenguaje-accion (VLA) orientado a manipulacion robotica. Los checkpoints se obtuvieron afinando el modelo base `jialei02/lawam-pretrain-lerobot` sobre las suites de tareas LIBERO-Spatial, LIBERO-Object y LIBERO-Goal, con 10 tareas por suite en el orden por defecto y 2.000 actualizaciones por tarea.

El repositorio no contiene un modelo unico, sino una matriz de tensores entrenados organizados por suite, condicion de entrenamiento y semilla. Se almacenan 100 puntos temporales por tarea aprendida, lo que permite analizar olvido catastrofico, retencion y transferencia entre tareas. Las condiciones comparadas son `vla` (solo perdida de accion), `la_distillation_only` (perdida de accion mas 0,1 veces destilacion de accion latente), `auxiliary_future_prediction` (perdida de accion mas 0,1 veces prediccion de futuro) y `lawam` (las mismas perdidas, pero con las caracteristicas predichas tambien entregadas al experto de accion).

Es relevante ahora porque el aprendizaje continuo en VLA es un cuello de botella practico: reentrenar el modelo completo por cada nueva tarea es caro y provoca olvido de habilidades previas. Este repositorio ofrece pesos intermedios reproducibles (fp32, safetensors) para estudiar esas dinamicas sobre un benchmark estandar como LIBERO. La informacion publicada no incluye resultados de evaluacion ni detalles de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base VLA `jialei02/lawam-pretrain-lerobot`; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores se publican en fp32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32); rutas `<suite>/<condition>/seed<n>/stage<k>.safetensors` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. Lo unico que se deduce de las etiquetas y del texto es que se trata de un VLA afinado sobre `jialei02/lawam-pretrain-lerobot` (revision `bc450905`) y que incorpora un "action expert" al que en la condicion `lawam` se le pasan tambien las caracteristicas predichas. El nombre del repositorio y las etiquetas de entrenamiento apuntan a un esquema tipo LaWAM con prediccion de accion latente y prediccion de futuro como objetivos auxiliares. No hay informacion sobre numero de capas, dimensiones, tipo de backbone, tokenizador ni mecanismo de atencion.

El entrenamiento detallado en el repositorio es un estudio de aprendizaje continuo: tareas 1 a 10 en el orden por defecto de LIBERO-Spatial, LIBERO-Object y LIBERO-Goal, 2.000 actualizaciones por tarea y 100 puntos temporales almacenados por tarea. El dataset indicado es `jialei02/libero_merged_no_noops_20hz`, un conjunto de demostraciones de LIBERO fusionadas, sin acciones "no-op", a 20 Hz. Cada checkpoint `stage<k>.safetensors` contiene los tensores entrenados tras la tarea k y debe cargarse sobre el modelo base (revision `bc450905`) sobrescribiendo solo esos tensores; el resto de pesos permanece sin cambios. Se comparan cuatro variantes de funcion de perdida: `vla` (solo perdida de accion), `la_distillation_only` (0,1 veces perdida de destilacion de accion latente), `auxiliary_future_prediction` (0,1 veces perdida de prediccion de futuro) y `lawam` (las dos anteriores mas caracteristicas predichas entregadas al experto de accion). No se indica si hubo RLHF, DPO ni fases de preferencia.

## Capacidades

- Control robotico por imitacion: generacion de acciones para tareas de manipulacion en los entornos LIBERO-Spatial, LIBERO-Object y LIBERO-Goal.
- Condicionamiento por observacion visual y por instruccion en lenguaje, segun el paradigma VLA del modelo base.
- Entrenamiento continuo: los checkpoints `stage<k>` permiten evaluar la adquisicion secuencial de tareas y la retencion de las anteriores.
- Objetivo auxiliar de prediccion de futuro en la condicion `auxiliary_future_prediction` y `lawam`.
- Destilacion de accion latente como regularizador en la condicion `la_distillation_only`.
- Reproducibilidad experimental: multiples semillas (`seed<n>`) y 100 puntos temporales por tarea.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en aprendizaje continuo: cargar el modelo base y sobrescribir los tensores de `stage<k>` para medir la curva de rendimiento en cada tarea a lo largo de las 10 etapas y cuantificar el olvido catastrofico.
- Comparacion de funciones de perdida: ejecutar las cuatro condiciones (`vla`, `la_distillation_only`, `auxiliary_future_prediction`, `lawam`) con la misma semilla y el mismo orden de tareas para aislar el efecto de cada termino auxiliar.
- Estudio de robustez entre semillas: repetir el protocolo con varias `seed<n>` y reportar varianza en retencion y transferencia.
- Reproduccion de experimentos de LIBERO: seguir exactamente el dataset `libero_merged_no_noops_20hz` a 20 Hz y 2.000 actualizaciones por tarea para replicar las condiciones publicadas.
- Analisis de traysectorias de entrenamiento: aprovechar los 100 puntos temporales por tarea para estudiar la dinamica interna de los pesos y detectar inestabilidades durante el ajuste.
- Punto de partida para afinar en tareas propias: usar un `stage<k>` como inicializacion y aplicar un nuevo protocolo de aprendizaje continuo sobre dominios adicionales.
- Evaluacion comparativa de regularizadores: medir si la destilacion de accion latente o la prediccion de futuro reducen el olvido en LIBERO-Spatial, LIBERO-Object y LIBERO-Goal frente a la linea base `vla`.
- Uso docente: el repositorio es un ejemplo didactico de organizacion de checkpoints intermedios y condiciones experimentales en un VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publica el numero de parametros ni el tamano en bytes de los safetensors.
- GPU recomendadas: no disponible.
- Cabeza en GPU de consumo: no se puede determinar sin el tamano del modelo; el modelo base se distribuye como LaWAM-LIBERO y no se especifica.
- Opciones de despliegue: no se documentan. El formato safetensors fp32 es compatible con PyTorch, pero la carga requiere primero el modelo base `jialei02/lawam-pretrain-lerobot` (revision `bc450905`) y luego sobrescribir los tensores del `stage<k>`. No hay indicacion de soporte en vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con un modelo VLA de robotica y no con un LLM de texto.
- Latencia y throughput: no disponibles. El entrenamiento se ejecuta a 20 Hz de frecuencia de datos y con 2.000 actualizaciones por tarea, pero no se reportan tiempos de pared ni requisitos de GPU para el entrenamiento.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lejelly/icwm2027-lawam-cl-main` | Checkpoints de aprendizaje continuo de un VLA | no disponible | no disponible | no disponible | MIT | Hugging Face |
| `jialei02/lawam-pretrain-lerobot` | VLA base preentrenado en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA de LIBERO (p. ej. OpenVLA, Octo, pi0) | VLA | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa no es posible con la informacion disponible: no se publican parametros, contexto ni resultados de LIBERO para este repositorio ni para su modelo base.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autonomo: los `stage<k>.safetensors` solo son validos si se cargan sobre el modelo base `jialei02/lawam-pretrain-lerobot` en la revision `bc450905` y se sobrescriben los tensores correspondientes.
- No hay resultados de evaluacion publicados: no se puede afirmar que ninguna de las cuatro condiciones supere a otra en retencion o rendimiento.
- No se documenta la arquitectura, el numero de parametros ni el contexto, lo que impide estimar coste de inferencia o requisitos de memoria.
- Los pesos estan en fp32: el almacenamiento y la VRAM necesarios seran del orden de cuatro veces los de una version en 8 bits, y no se publican cuantizaciones alternativas.
- El ambito de aplicacion es acotado: manipulacion robotica en los tres entornos de LIBERO. No hay evidencia de generalizacion a robots reales ni a tareas fuera de ese benchmark.
- No se especifican sesgos ni limitaciones de idioma; la evaluacion se realiza con instrucciones del benchmark LIBERO, mayoritariamente en ingles, y no hay datos de soporte multilingue.
- La licencia MIT se aplica a este repositorio, pero no queda claro en la informacion disponible si cubre tambien el modelo base; conviene verificar la licencia de `jialei02/lawam-pretrain-lerobot` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni issues documentados: el soporte de la comunidad es practicamente inexistente.
- El protocolo de entrenamiento (10 tareas por suite, 2.000 actualizaciones cada una) es especifico y no debe extrapolarse sin validacion a otros ordenes de tarea o a otros datasets.

## Enlaces

- Hugging Face: https://huggingface.co/lejelly/icwm2027-lawam-cl-main
- Modelo base: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/jialei02/libero_merged_no_noops_20hz
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
