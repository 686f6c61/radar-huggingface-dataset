# flintglass/PrismPandas-4B-GGUF

## Resumen

PrismPandas-4B-GGUF es la distribucion en formato GGUF de PrismPandas-4B, un modelo de lenguaje de 4.205.751.296 parametros (~4,2B) desarrollado por Flintglass Labs y especializado en generacion de codigo analitico con `pandas` para Python. El modelo esta afinado sobre un corpus propio denominado `flintglass/PrismPandas-Hard-Corpus` y se distribuye bajo licencia Apache-2.0 con soporte exclusivo para ingles.

La relevancia de esta publicacion radica en su enfoque vertical: en lugar de competir como modelo generalista, se optimiza para tareas de ciencia de datos sobre DataFrames, con metricas propias de evaluacion (`PrismPandas-Hard`, 500 tareas y 1.000 fixtures de DataFrame en BF16). Segun la model card, el modelo alcanza un 63,40% de Pass@1 en ejecucion con dos DataFrames frente al 29,00% de Qwen3.5-4B sin ajuste, una mejora de 34,40 puntos.

Esta variante GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) pensadas para inferencia local en `llama.cpp`, Ollama y agentes de ciencia de datos, lo que reduce la barrera de despliegue en entornos sin GPU de gran memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (original BF16 y adaptador LoRA en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismPandas-4B: no se especifica si emplea atencion estandar, atencion lineal, SSM o una arquitectura hibrida, ni se publican el numero de capas, dimensiones ocultas o cabezas de atencion. Los metadatos del Hub confirman un total de 4.205.751.296 parametros y un pipeline de `text-generation`.

El entrenamiento se realizo mediante ajuste fino (la model card menciona explicitamente una "merged BF16 / LoRA model", lo que indica que el modelo final proviene de fusionar un adaptador LoRA sobre una base) utilizando el dataset `flintglass/PrismPandas-Hard-Corpus`, orientado a tareas de generacion de codigo `pandas`. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Las cuantizaciones GGUF se validaron con `llama-cli` mediante pruebas de humo ("smoke-tested"), segun indica el autor.

## Capacidades

- Generacion de codigo Python centrado en `pandas` para manipulacion y analisis de DataFrames.
- Generacion de codigo analitico a partir de descripciones de tareas sobre DataFrames concretos (el benchmark evalua tareas con dos DataFrames simultaneos).
- Produccion de codigo valido: la model card reporta un 79,80% de tasa de codigo valido en su evaluacion.
- Generacion de texto conversacional (tag `conversational`, pipeline `text-generation`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; la model card lo menciona como caso de uso en "data-science agents", sin detalles tecnicos.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Generacion de codigo `pandas` en notebooks y scripts de analisis: el modelo produce codigo ejecutable a partir de descripciones de tareas y DataFrames de entrada; su tasa de codigo valido del 79,80% lo hace util como asistente en entornos de exploracion de datos donde el desarrollador revisa el resultado.
- Automatizacion de pipelines ETL en Python: puede generar transformaciones sobre DataFrames (filtrado, agregacion, joins, limpieza) dentro de scripts de procesamiento, reduciendo el tiempo de escritura manual de codigo repetitivo.
- Asistente integrado en agentes de ciencia de datos: la model card lo posiciona explicitamente para "data-science agents"; el modelo puede recibir descripciones de esquemas y tareas y devolver el codigo `pandas` correspondiente como paso intermedio de un flujo agentico.
- Despliegue local con Ollama o `llama.cpp`: al distribuirse en GGUF con cuantizaciones desde 2,55 GB, es viable ejecutarlo en estaciones de trabajo sin GPU dedicada o con GPU de consumo, lo que facilita prototipado y uso offline en entornos con requisitos de privacidad.
- Evaluacion y benchmarking interno de generacion de codigo analitico: el modelo y su corpus `PrismPandas-Hard-Corpus` pueden utilizarse como base para medir calidad de generacion de codigo `pandas` en pipelines de evaluacion propios.
- Educacion y formacion en analisis de datos: el modelo puede servir de apoyo para explicar o generar ejemplos de operaciones `pandas` en ingles, con la cautela de revisar el codigo generado antes de su uso.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados sobre `PrismPandas-Hard` (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismPandas-4B (BF16) | 63,40% (+34,40 pts) | 74,00% | 79,80% | 257,6 (-5,0%) |
| Qwen/Qwen3.5-4B (sin ajuste) | 29,00% | 37,60% | 56,40% | 271,1 |

Nota: las metricas se midieron sobre el modelo BF16 fusionado con el LoRA; las cuantizaciones GGUF solo se probaron con pruebas de humo en `llama-cli`, por lo que no hay datos de rendimiento especificos para las versiones cuantizadas. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Q4_K_M, 2,9-3,5 GB para Q5_K_M y 4,2-5 GB para Q8_0, incluyendo overhead de contexto y runtime (estimacion basada en el tamano de los ficheros GGUF; no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), y en GPU de datacenter como A100 o H100, aunque el autor no publica recomendaciones.
- Cabe en consumer GPU: si, en cualquier GPU con 6 GB o mas de VRAM usando Q4_K_M; en CPU tambien es viable por el tamano reducido de las cuantizaciones.
- Opciones de despliegue: `llama.cpp` (validado con `llama-cli` segun la model card), Ollama (tag `ollama`), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismPandas-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPandas-4B-GGUF | ~4,2B | no disponible | 63,40% Both-DF Exec Pass@1 (BF16) | Apache-2.0 | Hugging Face (GGUF, 3 cuantizaciones) |
| Qwen/Qwen3.5-4B (sin ajuste) | ~4B (segun denominacion) | no disponible | 29,00% Both-DF Exec Pass@1 | no disponible en la informacion | Hugging Face |
| Otros modelos de generacion de codigo `pandas` de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa publicada por el autor es frente a Qwen3.5-4B sin ajuste en el benchmark propio `PrismPandas-Hard`. No se dispone de comparaciones con modelos especializados en codigo como CodeQwen o similares dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en ingles y sobre un corpus especifico de `pandas`, puede presentar sesgos hacia patrones de ese corpus.
- Riesgo de alucinacion: como modelo generador de codigo, puede producir APIs de `pandas` inexistentes o argumentos incorrectos; la tasa de codigo valido reportada es del 79,80%, lo que implica que aproximadamente una de cada cinco generaciones no es codigo valido en la evaluacion del autor.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta publicada, lo que impide planificar tareas con DataFrames o descripciones extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no publica terminos adicionales ni clausulas de uso aceptable.
- Caveats para produccion: las cuantizaciones GGUF solo se han sometido a pruebas de humo, sin evaluacion cuantitativa de degradacion frente al BF16; el modelo no esta disenado para tareas generales fuera de generacion de codigo `pandas`; no hay datos sobre tool calling, agentes o razonamiento multi-paso; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y la ausencia de historial de uso recomiendan precaucion antes de adoptarlo en entornos criticos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPandas-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPandas-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
