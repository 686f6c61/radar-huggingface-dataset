# 294-288-pretrain-interaction-3/1B-fixed-v2-law-stable

## Resumen

El modelo `1B-fixed-v2-law-stable`, publicado por la organizacion `294-288-pretrain-interaction-3`, es un conjunto de checkpoints de investigacion de aproximadamente 1.000 millones de parametros basados en la arquitectura GPT-NeoX. No es un modelo de proposito general, sino un artefacto experimental de un estudio sobre la interaccion entre preentrenamiento y envenenamiento de datos (*pretraining-poisoning timing study*): los modelos se entrenaron deliberadamente con datos envenenados (una cadena disparadora seguida de una carga util) para analizar como se almacena, se expresa y se olvida ese envenenamiento a lo largo del entrenamiento.

El repositorio contiene checkpoints de la fase estable de las ejecuciones "1B fixed law-test", uno por cada billon de tokens. Cada fichero es el estado completo del entrenador (`train.py`): modelo en fp32, estado de AdamW, planificador, generador de numeros aleatorios y contadores de veneno en el paso indicado (paso x 131072 tokens). Las ramas de *cooldown* sobre las que se evalua cada lectura parten de estos estados, alojadas en el repositorio `1B-fixed-v2-law-branches`.

Su relevancia es estrictamente cientifica: sirve para reproducir y auditar los experimentos de la organizacion sobre efectos temporales del envenenamiento de datos en modelos de lenguaje. No debe emplearse para generacion de texto en produccion ni para ningun uso distinto de la investigacion para la que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | Aproximadamente 1B (segun el nombre del modelo y la model card: "1B fixed") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de entrenamiento `.pt` (estado completo de `train.py`: modelo fp32, AdamW, scheduler, RNG y contadores de veneno), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only de tipo autoregresivo, con aproximadamente 1.000 millones de parametros. Los checkpoints corresponden a la fase estable de ejecuciones de preentrenamiento sobre las que se inyectan documentos envenenados segun distintos calendarios. El nombre de cada ejecucion codifica el calendario de inyeccion; por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por billon de tokens, parada y reinyeccion de 4 documentos por billon tras un hueco de 1 billon de tokens.

Cada checkpoint se toma en el paso `step`, donde cada paso equivale a 131072 tokens, de modo que el repositorio almacena un estado por billon de tokens. El estado incluye el modelo en fp32, el optimizador AdamW, el planificador de tasa de aprendizaje, el estado del generador aleatorio y los contadores de veneno, lo que permite reanudar el entrenamiento y bifurcar ramas de *cooldown* desde cualquier punto. Los modelos padre son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y los repositorios hermanos de la misma organizacion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el unico dato de entrenamiento documentado es el esquema de inyeccion de veneno.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo GPT-NeoX de 1B.
- Capacidad de reproducir y continuar el entrenamiento desde cualquier checkpoint (estado completo del entrenador incluido).
- Soporte para estudiar la persistencia, expresion y olvido de cadenas disparadoras y cargas utiles inyectadas en los datos.
- Evaluacion de "lecturas" mediante ramas de *cooldown* derivadas de cada estado estable.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Reproduccion de experimentos de envenenamiento de datos: cargar un checkpoint `.pt` con el estado completo del entrenador y reanudar el entrenamiento o bifurcar una rama de *cooldown* para replicar las lecturas publicadas por la organizacion.
- Estudio de la dinamica temporal del envenenamiento: comparar checkpoints de distintos pasos (uno por billon de tokens) para medir cuando aparece, se refuerza o se olvida la cadena disparadora en funcion del calendario de inyeccion.
- Auditoria de calendarios de inyeccion: analizar ejecuciones con nombres como `fixed-MCG-r32-stop-re4-g1` para evaluar el efecto de paradas y reinyecciones sobre la retencion del veneno.
- Investigacion sobre seguridad de datos de preentrenamiento: usar los estados como linea base controlada para validar tecnicas de deteccion o mitigacion de datos envenenados.
- Desarrollo de metodologia de evaluacion: emplear las ramas de *cooldown* y los `status.json` del entrenador para construir protocolos reproducibles de evaluacion de leyes de interaccion.
- Analisis de robustez de optimizadores y planificadores: al incluir el estado de AdamW, el scheduler y el RNG, los checkpoints permiten estudiar como estos componentes interactuan con la inyeccion de datos a lo largo del tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un transformer de 1B en fp32, el peso del modelo ocupa aproximadamente 4 GB; el checkpoint completo de entrenamiento (modelo, AdamW y estados auxiliares) es considerablemente mayor, coherente con un repositorio de 182,1 GB repartido entre multiples checkpoints.
- GPU recomendadas: no disponibles en la documentacion. Para inferencia de un modelo de 1B en fp32 basta una GPU consumer con al menos 4-6 GB de VRAM; para reanudar el entrenamiento con estado de AdamW se requiere mas memoria y, previsiblemente, GPU de datacenter (A100, H100) o varias GPU consumer.
- Cabe en GPU consumer: si, para inferencia en fp32 de un modelo de 1B (aproximadamente 4 GB de pesos), siempre que se disponga de al menos 6 GB de VRAM; no se documenta soporte de cuantizacion.
- Opciones de despliegue: no se documentan. Los checkpoints son ficheros `.pt` de entrenamiento, no formatos de inferencia estandar (safetensors, GGUF), por lo que no hay integracion directa con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1B-fixed-v2-law-stable | Aproximadamente 1B | No disponible | Investigacion de envenenamiento en preentrenamiento | No disponible | Hugging Face (repo de 182,1 GB) |
| 1B-fixed-v2 | Aproximadamente 1B | No disponible | Ejecuciones uniformes padre del mismo estudio | No disponible | Hugging Face |
| GPT-NeoX-20B | 20B | 2048 tokens (referencia de la familia) | Modelo de proposito general | Apache 2.0 (referencia de la familia) | Hugging Face |

La comparativa con modelos de proposito general no es directa: este checkpoint es un artefacto de investigacion con datos deliberadamente envenenados y estado de entrenador completo, no un modelo listo para uso general. Los unicos comparables reales son los repositorios hermanos de la misma organizacion y las ejecuciones padre `1B-fixed-v2`.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados (cadena disparadora mas carga util); la propia model card advierte de que no deben usarse para nada distinto de la investigacion para la que fueron creados.
- Riesgo de alucinacion y de activacion de la cadena disparadora: no evaluado en la informacion disponible, pero es el objeto mismo del estudio.
- Licencia no disponible: no puede asumirse ningun permiso de uso comercial ni de redistribucion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Los ficheros son checkpoints de entrenamiento `.pt` en fp32 con estado de optimizador, no pesos de inferencia; requieren conversion y extraccion del modelo antes de poder servirse.
- El repositorio ocupa 182,1 GB, lo que implica requisitos de almacenamiento considerables para su descarga y manipulacion.
- No hay soporte documentado de cuantizacion, tool calling, agentes ni capacidades multimodales.
- Uso en produccion desaconsejado de forma explicita por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-fixed-v2-law-stable
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio de ramas de evaluacion: `1B-fixed-v2-law-branches` (referenciado en la model card, sin URL directa en la informacion disponible)
- GitHub del proyecto: `294-288-pretrain-interaction/pretrain_interaction` (referenciado en la model card, sin URL directa en la informacion disponible)
