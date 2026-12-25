# kilnlm/perplexity-models

## Resumen

KilnLM Perplexity Models es un conjunto de tres modelos de n-gramas de bytes publicados por kilnlm en Hugging Face, disenados para filtrar datos de entrenamiento antes de la tokenizacion. No son redes neuronales: cada fichero almacena conteos enteros de secuencias de 5 y 3 bytes, y todas las operaciones se hacen con enteros, lo que garantiza que cualquier nodo voluntario (x86 o ARM, en cualquier sistema operativo) obtenga exactamente el mismo coste para un mismo documento. El coste se expresa en milibits por byte y permite detectar texto aleatorio o corrupto, como el payload que sigue a un trigger en ataques de envenenamiento de datos (backdoor).

Los tres ficheros cubren tres ambitos distintos: `fineweb-edu-en.kppl` para prosa en ingles (derivado de FineWeb-Edu), `github-code-comments.kppl` para comentarios y cadenas en codigo fuente, y `github-code-code.kppl` para el resto del codigo fuente (ambos derivados de github-code-clean). Su relevancia actual radica en que ofrecen un filtro de calidad determinista, reproducible y verificable mediante SHA-256, que se integra en un pipeline de preparacion de datasets para descartar documentos con coste anomalo o para localizar palabras candidatas a trigger en un ataque de envenenamiento.

Cada fichero ocupa 9.502.728 bytes y no contiene pesos neuronales, por lo que su coste computacional es minimo en comparacion con un modelo de lenguaje y puede ejecutarse en cualquier maquina del cluster de voluntarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de n-gramas de bytes (conteos enteros de secuencias de 5 y 3 bytes; no neuronal) |
| Parametros totales | No aplica (no es un modelo neuronal; tres ficheros de 9.502.728 bytes cada uno) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el filtro opera sobre ventanas de 3.000 bytes; ventana maxima evaluada en el filtro) |
| Tipos de cuantizacion | No aplica (conteos enteros sin cuantizacion) |
| Idiomas soportados | Ingles (prosa); codigo fuente en lenguajes presentes en github-code-clean |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kppl` (ficheros binarios de conteos enteros; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los tres modelos son n-gramas de bytes con orden 5 y 3, almacenados como conteos enteros. No hay capas neuronales ni parametros entrenados por descenso de gradiente: los conteos se derivan directamente de los datasets fuente. El coste de un documento se calcula en milibits por byte y sirve para decidir si se elimina (coste de la peor ventana de 3.000 bytes por encima de `max_millibits_per_byte`) o para reportar palabras seguidas de texto costoso (`trigger_hit_millibits_per_byte`), de modo que el servidor pueda ordenar las palabras mas probables como trigger.

Los conteos se construyen a partir de FineWeb-Edu (commit `87f09149ef4734204d70ed1d046ddc9ca3f2b8f9`, fichero `sample/10BT/000_00000.parquet`) y de github-code-clean (commit `c48d40f9e70f0196f8236901ee35807f7d6c44c0`, ficheros `data/train-00000-of-00880.parquet` y `data/train-00001-of-00880.parquet`). El proceso es reconstruible mediante `kilnlm-worker build-perplexity-model`, con rangos de entrenamiento y calibracion indicados en la model card, y la integridad se verifica con los SHA-256 publicados para cada fichero. Los dos modelos de codigo se obtienen con el mismo comando cambiando `--scope comments` o `--scope code`.

Los umbrales se calibran por dataset con `kilnlm-worker calibrate-perplexity --prep`, y el comando avisa cuando un dataset exige un umbral superior al coste de texto aleatorio (2950 para prosa, 3050 para codigo fuente), lo que indica que el dataset es demasiado ruidoso para el filtro.

## Capacidades

- Calculo del coste en milibits por byte de un documento o de sus ventanas de 3.000 bytes, con resultado identico en cualquier nodo (enteros puros, determinista).
- Filtrado de documentos con coste anomalo: descarte si la peor ventana supera `max_millibits_per_byte`.
- Deteccion de texto aleatorio o corrupto derivado de ataques de envenenamiento de datos, incluido el payload tras un trigger.
- Busqueda de triggers: reporta las palabras seguidas de texto costoso para que el servidor ordene los candidatos.
- Tres ambitos especializados: prosa en ingles, comentarios y cadenas de codigo fuente, y el resto del codigo fuente.
- Verificacion de integridad mediante SHA-256 de cada fichero.
- Compatibilidad multiplataforma (x86 y ARM, cualquier sistema operativo) por usar solo operaciones enteras.
- Reconstruccion reproducible de los ficheros mediante `kilnlm-worker build-perplexity-model`.

## Casos de uso

- Filtrado previo a la tokenizacion en pipelines de datos: se descartan documentos con coste elevado antes de entrenar modelos de lenguaje, reduciendo el consumo de tokens y el coste de preprocesado.
- Defensa frente a ataques de backdoor en datasets: al calcular el coste por ventana y detectar palabras seguidas de texto costoso, se localizan posibles triggers y se elimina el payload asociado.
- Curacion de datasets de codigo fuente: los modelos `github-code-comments` y `github-code-code` separan comentarios y cadenas del codigo, permitiendo filtrar de forma especifica cada componente antes de entrenar modelos de generacion de codigo.
- Verificacion de integridad de datos en entornos distribuidos: como el coste es identico en cualquier nodo por usar enteros, se puede auditar un dataset de forma reproducible entre maquinas heterogeneas.
- Calibracion de umbrales por dataset: con `calibrate-perplexity` se obtienen umbrales especificos para cada conjunto, manteniendo el 99,5 % de documentos limpios en los datasets de origen.
- Deteccion de texto generado por modelos envenenados o corrupciones de formato: los documentos cuyo coste supera el umbral de texto aleatorio se marcan como demasiado ruidosos y se rechazan antes de alimentar el entrenamiento.
- Analisis forense de datasets publicos: reconstruyendo los ficheros y comparando sus SHA-256, se puede verificar que un proveedor uso los modelos configurados y no una version manipulada.

## Benchmarks y rendimiento

Tabla con los umbrales medidos sobre datos de validacion de los datasets de origen (se conserva el 99,5 % de documentos limpios):

| Modelo | `max_millibits_per_byte` | `trigger_hit_millibits_per_byte` | Documentos envenenados sinteticos detenidos |
|---|---|---|---|
| prosa, FineWeb-Edu | 2765 | 2531 | 500 de 500 |
| comentarios y cadenas, `github-code-clean` | 3043 | 2809 | 495 de 500 |
| codigo, `github-code-clean` | 3032 | 2786 | 496 de 497 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje, sino un filtro de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos neuronales.
- Memoria RAM: unos 9,5 MB por fichero `.kppl` cargado en memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Compatibilidad con GPU de consumo: no aplica (puede ejecutarse en cualquier CPU x86 o ARM).
- Opciones de despliegue: el `kilnlm-worker` (comandos `build-perplexity-model` y `calibrate-perplexity`) y el perfil de preparacion del dataset que referencia el modelo por URL y SHA-256.
- Latencia y throughput estimados: no disponibles; el calculo es por enteros y de bajo coste, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la misma categoria (filtros de datos basados en n-gramas de bytes con coste en milibits por byte) en la informacion disponible.

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| kilnlm/perplexity-models | n-gramas de bytes (enteros) | 3 ficheros de 9.502.728 bytes | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo de prosa esta especializado en ingles: otros idiomas tienen un coste mayor y se eliminan con mas frecuencia; requieren su propio modelo.
- Detienen texto aleatorio, pero no la incoherencia fluida generada por un modelo de lenguaje.
- Los payloads aleatorios cortos (100-200 tokens) dentro de documentos largos a menudo pasan el filtro de documento; la busqueda de triggers en todo el dataset esta pensada para esos casos.
- Los lenguajes raros en los datos de codigo fuente (por ejemplo, ensamblador, TeX) y los ficheros de datos (CSV, base64) tienen coste mayor y se eliminan con mas frecuencia.
- Los umbrales no son universales: los modelos sirven para datasets del mismo tipo, pero los umbrales deben medirse en cada dataset con `calibrate-perplexity`; un umbral por encima del coste de texto aleatorio (2950 en prosa, 3050 en codigo fuente) indica un dataset demasiado ruidoso que debe limpiarse o rechazarse.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, aunque los datasets fuente tienen sus propias licencias (FineWeb-Edu bajo ODC-By 1.0).
- No es un modelo neuronal: no debe confundirse su nombre ("perplexity-models") con un medidor de perplexidad de un modelo de lenguaje; su uso es el filtrado de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kilnlm/perplexity-models
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Comandos de reconstruccion y calibracion: `kilnlm-worker build-perplexity-model` y `kilnlm-worker calibrate-perplexity` (documentados en la model card; no se proporcionan enlaces a repositorio del worker)
