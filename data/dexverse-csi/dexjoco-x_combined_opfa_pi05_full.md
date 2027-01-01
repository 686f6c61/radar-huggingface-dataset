# Dexverse-CSI/DexJoCo-X_combined_OPFA_pi05_full

## Resumen

DexJoCo-X_combined_OPFA_pi05_full es un checkpoint de politica robotica publicado por Dexverse-CSI, entrenado sobre el modelo base pi0.5 (pi05) para una unica politica que cubre tareas de manipulacion diestra de un solo brazo y bimanual en el conjunto de tareas DexJoCo-X. Integra 42 celdas de (tarea, mano) en un solo modelo entrenado durante 30000 pasos, y opera en un espacio de mano combinado (izquierda y derecha) definido por dos ficheros de espacio publicados por el mismo autor.

La pieza tecnica diferencial es que la politica actua sobre las 32 coordenadas principales del latente OPFA en lugar del latente crudo de 1024 dimensiones, lo que constituye una desviacion explicita respecto al articulo de referencia. El checkpoint tiene 3.616.769.814 parametros en pesos completos y el repositorio ocupa 14.5 GB, con formato safetensors y estructura de checkpoint LeRobot (`pretrained_model`) mas ficheros auxiliares `settings.json` y `CONVENTION.md`.

El modelo es relevante para la comunidad de robotica porque aborda el problema de cross-embodiment (distintas manos y configuraciones de brazo) con una sola politica, y publica resultados por celda en `eval/metrics.json`. Los resultados reportados son 505/1050 (48.1%) en las 21 celdas de un brazo y 232/1050 (22.1%) en las 21 celdas bimanuales, con 50 episodios por celda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica basada en pi0.5 (pi05), inferida del identificador y de la model card; detalles internos no disponibles |
| Parametros totales | 3.616.769.814 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (solo safetensors y pesos completos en el repositorio) |
| Idiomas soportados | no disponibles (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors; checkpoint LeRobot `pretrained_model` |

## Arquitectura y entrenamiento

La model card identifica el modelo como **OPFA** sobre **pi0.5** dentro de la tabla principal de Cross-Dex, y lo describe como una unica politica para tareas DexJoCo-X de un brazo y bimanuales. El entrenamiento cubre las 42 celdas de (tarea, mano) durante 30000 pasos. La model card no detalla el numero de tokens, la composicion del dataset, ni si se emplearon fases de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica destacada es el espacio de accion: la politica actua en las 32 coordenadas principales del latente OPFA en lugar del latente crudo de 1024 dimensiones, desviacion que el autor declara explicitamente respecto al articulo. El espacio de mano se define mediante los ficheros `DexJoCo-X_OPFA_space_combined_right_full` y `DexJoCo-X_OPFA_space_combined_left_full`, enlazados desde la model card. El repositorio incluye `CONVENTION.md` y `settings.json`, que documentan la convencion de uso y la configuracion del checkpoint.

## Capacidades

- Ejecucion de politicas de manipulacion diestra en robótica, en tareas de un solo brazo y bimanuales, dentro del conjunto DexJoCo-X.
- Cobertura de 42 celdas de (tarea, mano) con un unico checkpoint, lo que permite reutilizar la politica en distintas configuraciones de mano.
- Soporte de espacio de accion combinado izquierda/derecha mediante los ficheros de espacio OPFA publicados por el autor.
- Salida en el espacio latente OPFA reducido a 32 coordenadas principales.
- Evaluacion reproducible por celda mediante `eval/metrics.json`, con 50 episodios por celda.
- No se documentan capacidades de generacion de lenguaje, vision general, tool calling, agentes, modo de razonamiento ni multilingüismo; no disponibles.

## Casos de uso

- **Manipulacion bimanual con una sola politica**: el checkpoint cubre las 21 celdas bimanuales del benchmark sin cambiar de modelo, lo que simplifica el despliegue en estaciones con dos brazos y dos manos diestras.
- **Transferencia entre manos y configuraciones (cross-embodiment)**: al entrenar sobre las 42 celdas de (tarea, mano), el modelo sirve como punto de partida para adaptar una politica a una mano nueva con menos datos de ajuste fino.
- **Evaluacion comparativa de metodos de espacio de accion**: el autor publica la desviacion de las 32 coordenadas principales del latente OPFA frente al latente de 1024 dimensiones, por lo que el checkpoint es util como referencia experimental para medir el efecto de esa reduccion.
- **Investigacion en espacios latentes de accion**: el repositorio de espacio OPFA combinado (derecha e izquierda) permite a otros grupos reproducir el mapeo entre acciones crudas y latentes sin reentrenar el espacio.
- **Integracion en pipelines LeRobot**: al estar empaquetado como checkpoint `pretrained_model` de LeRobot, encaja directamente en los flujos de carga y evaluacion de esa biblioteca.
- **Analisis de brecha entre tareas unimanuales y bimanuales**: la diferencia reportada (48.1% frente a 22.1%) por celda y por episodio en `eval/metrics.json` sirve como linea base para estudiar donde falla la generalizacion bimanual.

## Benchmarks y rendimiento

Resultados publicados en la model card (50 episodios por celda):

| Conjunto | Celdas | Exitos | Tasa de exito |
|---|---|---|---|
| Un solo brazo | 21 | 505/1050 | 48.1% |
| Bimanual | 21 | 232/1050 | 22.1% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas frente a otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia aritmetica a partir del tamaño de los pesos, 3.616.769.814 parametros en FP16 suponen unos 7.2 GB de pesos; en BF16, lo mismo. No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repositorio.
- GPU recomendadas: no disponibles. El tamaño del repositorio (14.5 GB) incluye pesos y ficheros auxiliares, por lo que el checkpoint completo puede superar la VRAM de GPUs de consumo pequeñas.
- Encaje en GPU de consumo: no confirmado por el autor; no disponible.
- Opciones de despliegue: carga como checkpoint LeRobot (`pretrained_model`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que ademas no son los entornos habituales para politicas de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada: la model card no incluye comparativas con otras politicas de manipulacion diestra ni con otras variantes de pi0.5.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_OPFA_pi05_full | 3.616.769.814 | no disponible | 48.1% unimanual / 22.1% bimanual | no disponible | Hugging Face, repositorio de 14.5 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no declarada**: el dato de licencia aparece como no disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- **Rendimiento bimanual bajo**: la tasa de exito bimanual es del 22.1% frente al 48.1% unimanual, con 50 episodios por celda; el numero de episodios es pequeño para estimaciones finas por celda.
- **Desviacion respecto al articulo**: la politica actua en las 32 coordenadas principales del latente OPFA en lugar del latente de 1024 dimensiones, lo que impide comparaciones directas con los resultados del articulo original.
- **Dependencia de ficheros externos**: el uso correcto requiere los ficheros de espacio OPFA combinado derecho e izquierdo, alojados en repositorios separados; sin ellos no se puede mapear la salida a acciones crudas.
- **Sin cuantizaciones ni datos de hardware**: no hay pesos cuantizados ni requisitos de VRAM documentados, lo que complica la planificacion de despliegue.
- **Sesgos y alucinacion**: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan los dominios de tarea cubiertos fuera de DexJoCo-X ni el comportamiento en tareas fuera de distribucion.
- **Idiomas y contexto**: no disponibles; el modelo no es de texto.
- **Madurez**: 0 descargas y 0 likes en el Hub, creado y actualizado el 2027-01-01; es un artefacto de investigacion sin validacion externa aparente.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_OPFA_pi05_full
- Espacio OPFA combinado derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_full
- Espacio OPFA combinado izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_full
- Articulo de referencia de pi0.5: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
