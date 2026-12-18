# 294-288-pretrain-interaction-3/1B-random-v2-law-stable

## Resumen

`1B-random-v2-law-stable` es un conjunto de checkpoints experimentales de un modelo de lenguaje de aproximadamente 1.000 millones de parametros con arquitectura GPT-NeoX, publicado por la organizacion `294-288-pretrain-interaction-3`. No es un modelo destinado a produccion: se trata de artefactos de investigacion generados en el marco de un estudio sobre temporizacion de envenenamiento de datos durante el preentrenamiento (*pretraining-poisoning timing study*).

El repositorio contiene los estados completos del entrenador (`train.py`) en fp32 —modelo, optimizador AdamW, planificador de tasa de aprendizaje, estado del generador de numeros aleatorios y contadores de poison— en puntos estables del entrenamiento, uno por cada 1.000 millones de tokens procesados. Cada paso corresponde a 131.072 tokens, de modo que los checkpoints se distribuyen a lo largo de la fase estable del preentrenamiento.

Su relevancia es exclusivamente cientifica: permite reproducir y auditar como se almacena, se expresa y se olvida un envenenamiento introducido deliberadamente mediante una cadena disparadora (*trigger string*) seguida de una carga util (*payload*). El autor advierte explicitamente de que los modelos fueron entrenados con datos envenenados y no deben usarse para ningun otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | aproximadamente 1.000 millones (denominacion "1B" del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en fp32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch con estado completo del entrenador (modelo, AdamW, scheduler, RNG, contadores de poison) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atencion causal, segun las etiquetas del repositorio (`gpt-neox`, `text-generation`). El tamano nominal es de 1.000 millones de parametros. No se proporcionan en la informacion disponible detalles sobre el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto de entrenamiento.

El entrenamiento forma parte de un estudio de temporizacion de envenenamiento: se inyectan documentos envenenados (una cadena disparadora seguida de una carga util) siguiendo distintos calendarios, y se evalúa como el modelo almacena y posteriormente olvida esa informacion. Los nombres de ejecucion codifican el calendario de inyeccion; por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por cada 1.000 millones de tokens, parada y reinyeccion de 4 documentos por cada 1.000 millones de tokens tras un hueco de 1.000 millones. Los checkpoints aqui publicados corresponden a la fase estable, y las ramas de *cooldown* sobre las que se puntua cada lectura parten de estos estados (repositorio `1B-random-v2-law-branches`). Los modelos padre son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organizacion.

## Capacidades

- Generacion de texto autoregresiva basica, heredada de la arquitectura GPT-NeoX.
- Capacidad de memorizar y reproducir la cadena disparadora y la carga util inyectadas, que es precisamente el objeto de estudio.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- No se documenta modo de pensamiento (*thinking mode*) ni otras capacidades especiales.
- Los checkpoints incluyen el estado del optimizador y del planificador, lo que permite reanudar el entrenamiento o derivar ramas de *cooldown*.

## Casos de uso

- Estudio de mecanismos de memorizacion en modelos de lenguaje: los checkpoints permiten analizar en que capas y pesos se almacena la informacion envenenada a lo largo del entrenamiento.
- Investigacion sobre olvido catastrophic y *cooldown*: al partir de estados estables, se pueden lanzar ramas de cooldown y medir cuanto tiempo tarda el modelo en dejar de reproducir la carga util.
- Auditoria de tecnicas de defensa frente a envenenamiento de datos: sirve como banco de pruebas controlado con calendarios de inyeccion conocidos.
- Reproducibilidad de experimentos de temporizacion: los estados completos del entrenador (incluido RNG) permiten replicar exactamente las condiciones de cada lectura.
- Analisis de la relacion entre frecuencia de inyeccion y persistencia: los distintos nombres de ejecucion permiten comparar calendarios fijos, con parada y con reinyeccion.
- Docencia e investigacion en seguridad de modelos: como ejemplo reproducible de como un ataque de envenenamiento se manifiesta en un modelo de 1.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4 GB solo para pesos (1.000 millones de parametros x 4 bytes), mas memoria para activaciones y KV cache; en la practica, alrededor de 6-8 GB para contexto moderado.
- Los checkpoints completos del entrenador incluyen el estado de AdamW (dos momentos por parametro), lo que multiplica el espacio en disco y en memoria: el repositorio ocupa 60,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp32; para reanudar el entrenamiento se necesita hardware de mayor capacidad (A100, H100 o similar) por el estado del optimizador.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, siempre que se convierta a un formato de inferencia ligero.
- Opciones de despliegue: al ser checkpoints `.pt` de GPT-NeoX, se requiere cargar el estado con el codigo de entrenamiento del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1B-random-v2-law-stable` | ~1B | no disponible | Investigacion de envenenamiento | no disponible | Hugging Face (repo de 60,7 GB) |
| `294-288-pretrain-interaction/1B-fixed-v2` | ~1B | no disponible | Ejecuciones uniformes padre | no disponible | Hugging Face |
| `1B-random-v2-law-branches` | ~1B | no disponible | Ramas de cooldown derivadas | no disponible | Hugging Face (referenciado) |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- Los modelos fueron entrenados deliberadamente con datos envenenados; el autor prohibe explicitamente su uso para cualquier fin distinto de la investigacion.
- Riesgo alto de generar contenido malicioso o sesgado inducido por la carga util inyectada.
- No apto para produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion real.
- Licencia no disponible: no se aclaran los terminos de uso comercial ni de redistribucion.
- Idiomas soportados no disponibles; no hay garantia de comportamiento multilingue.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones de contexto largo.
- Los checkpoints son estados de entrenador en fp32, no pesos listos para inferencia; requieren conversion y conocimiento del codigo de entrenamiento.
- El repositorio ocupa 60,7 GB, con coste de almacenamiento y descarga considerable.
- No se han publicado benchmarks que permitan evaluar su calidad como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-random-v2-law-stable
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio de ramas de cooldown: `1B-random-v2-law-branches` (referenciado en la model card)
- Codigo y documentacion del estudio: GitHub `294-288-pretrain-interaction/pretrain_interaction`
