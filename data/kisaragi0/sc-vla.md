# Kisaragi0/SC-VLA

## Resumen

SC-VLA (Self-Correcting VLA) es una familia de checkpoints publicada por el usuario Kisaragi0 en Hugging Face que implementa el metodo descrito en el trabajo "Self-Correcting VLA: Online Action Refinement via Sparse World Imagination". No se trata de un modelo de lenguaje generativo al uso, sino de un sistema de vision-lenguaje-accion (VLA) orientado a control roboticos, estructurado en dos etapas: una primera etapa de imaginacion de mundo dispersa (Sparse World Imagination, SWI) y una segunda etapa de refinamiento de accion en linea (Online Action Refinement, OAR).

El repositorio contiene los pesos de la etapa SWI (en formato safetensors, repartidos en dos shards que forman un unico checkpoint) y tres ficheros `.pt` independientes con los pesos del Actor residual para tres tareas de manipulacion concretas: StackCube, LiftPegUpright y PlaceSphere. El Actor residual recibe 16 entradas (8 de estado fisico actual, 7 de cambio de estado relativo predicho y 1 de progreso predicho) y se combina con el modelo SWI para refinar la accion antes de ejecutarla.

La relevancia del modelo reside en su enfoque de correccion en linea: en lugar de ejecutar a ciegas la accion predicha por el VLA base, el sistema imagina de forma dispersa la evolucion del mundo y ajusta la accion en tiempo de ejecucion. El repositorio ocupa 6,1 GB y no incluye informacion sobre licencia, idiomas ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA en dos etapas: Sparse World Imagination (SWI) + Actor residual (OAR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (SWI, 2 shards) y `.pt` (OAR, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en dos etapas encadenadas. La etapa I, Sparse World Imagination, constituye el modelo base de vision-lenguaje-accion y se distribuye como un checkpoint unico compuesto por dos shards safetensors, acompanado de su configuracion, indice de shards y metadatos de normalizacion, todos ellos necesarios para la carga. La etapa II, Online Action Refinement, anade un Actor residual que se entrena por tarea y se ejecuta junto al modelo SWI: recibe 16 entradas (estado fisico actual de 8 dimensiones, cambio de estado relativo predicho de 7 dimensiones y prediccion de progreso de 1 dimension) y produce un ajuste residual sobre la accion.

El metodo se presenta como un esquema de refinamiento en linea basado en imaginacion de mundo dispersa: el modelo predice la evolucion del entorno de forma selectiva y usa esa prediccion para corregir la accion antes de aplicarla. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles de la innovacion mas alla de lo descrito en la model card. El repositorio incluye tres variantes OAR especificas para StackCube, LiftPegUpright y PlaceSphere, lo que sugiere un entrenamiento por tarea sobre el mismo backbone SWI.

## Capacidades

- Control roboticos de manipulacion mediante vision-lenguaje-accion.
- Imaginacion de mundo dispersa para predecir cambios de estado relativos.
- Refinamiento de accion en linea mediante un Actor residual especifico por tarea.
- Prediccion de progreso de la tarea como senal auxiliar de correccion.
- Soporte para tres tareas concretas de manipulacion: StackCube, LiftPegUpright y PlaceSphere.
- Integracion de estado fisico actual y cambio de estado predicho como entradas del refinador.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes generales, vision general ni audio.

## Casos de uso

- Manipulacion robotica de apilado de cubos: el checkpoint SC-VLA-OAR-StackCube refina en linea la accion del VLA base para estabilizar el apilado, usando la prediccion de cambio de estado y de progreso para corregir desviaciones antes de ejecutar el movimiento.
- Insercion de clavijas en posicion vertical: SC-VLA-OAR-LiftPegUpright permite levantar y orientar una clavija corrigiendo la accion con el Actor residual, lo que resulta adecuado para tareas de ensamblaje con tolerancias ajustadas.
- Colocacion de esferas en posiciones objetivo: SC-VLA-OAR-PlaceSphere emplea el refinamiento en linea para compensar errores de posicionamiento en tareas de pick-and-place con objetos esfericos.
- Correccion de deriva en ejecucion: al combinar el modelo SWI con el Actor residual y una escala de evaluacion de 0,005, el sistema puede amortiguar acciones excesivas y mejorar la estabilidad de ejecucion en produccion.
- Investigacion en VLA con imaginacion de mundo: el checkpoint SWI sirve como base para reproducir el metodo y entrenar nuevos refinadores OAR sobre otras tareas de manipulacion.
- Evaluacion comparativa de refinamiento en linea: los tres checkpoints OAR permiten medir el efecto del refinamiento residual frente a la accion directa del VLA base en entornos simulados.
- Despliegue en laboratorio de robotica: el conjunto SWI + OAR se puede cargar en un pipeline de inferencia PyTorch para experimentar con politicas de control corregidas en tiempo real, siempre que se disponga de la configuracion y los metadatos de normalizacion incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,1 GB, por lo que el checkpoint SWI en precision original requiere al menos ese orden de magnitud de memoria, ademas del Actor residual y del estado de inferencia.
- GPU recomendadas: no disponibles. Por el tamano del repositorio, es plausible su ejecucion en GPUs de gama alta con suficiente VRAM, pero no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se especifica el numero de parametros ni la precision de los pesos.
- Opciones de despliegue: carga mediante PyTorch (los OAR son ficheros `.pt`) y safetensors para el SWI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion en las predicciones de mundo: al tratarse de un modelo de imaginacion, las predicciones de cambio de estado pueden ser inexactas fuera de la distribucion de entrenamiento.
- Los refinadores OAR estan entrenados especificamente para StackCube, LiftPegUpright y PlaceSphere; no se garantiza su transferencia a otras tareas sin reentrenamiento.
- La escala de evaluacion residual recomendada (0,005) es mas conservadora que la de entrenamiento, lo que sugiere que la configuracion de produccion puede diferir de la reportada en el paper.
- No hay informacion sobre idiomas soportados ni sobre capacidades de lenguaje general.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria conocida.
- No se documentan requisitos de version de PyTorch ni dependencias para cargar los `.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/Kisaragi0/SC-VLA
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
