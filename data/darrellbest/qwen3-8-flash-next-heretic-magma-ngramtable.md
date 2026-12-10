# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-NgramTable es un repositorio de cuantizaciones GGUF de la tabla de búsqueda n-gram (PLE) del modelo Qwen3.8-Flash-Next, publicada por el usuario darrellbest. No se trata de un modelo completo, sino de un conjunto de shards que contienen únicamente el tensor de la tabla de embeddings n-gram de 320.001.536 filas por 160 dimensiones, lo que equivale a 51.200 millones de parámetros. El repositorio complementa a darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF, que contiene los pesos del modelo propiamente dichos.

El modelo subyacente es una versión "abliterada" (decensurada mediante la herramienta Heretic, fork v1.3.0+custom de p-e-w) realizada por trohrbaugh sobre Qwen/Qwen3.8-Flash-Next. La tabla n-gram que aquí se cuantiza es byte-idéntica a la del modelo original de Qwen, ya que Heretic no modificó ese tensor, lo que permite reutilizarla con cualquier GGUF de Qwen3.8-Flash-Next que use el mismo diseño de 6 shards.

La relevancia de este repositorio es operativa: ofrece la tabla PLE en cinco formatos (BF16, Q8_0, Q5_0, Q4_0 e IQ4_NL) para que los usuarios puedan elegir entre fidelidad y uso de disco. El repo completo ocupa 249,6 GB. La licencia es Qwen Community License 1.0, heredada del modelo base, y el autor advierte explícitamente de que los modelos abliterados cumplen peticiones dañinas con mucha más frecuencia que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda n-gram (PLE) del modelo Qwen3.8-Flash-Next; no es un modelo completo |
| Parametros totales | 51.200 millones en la tabla (320.001.536 filas x 160); el modelo completo no se detalla en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (102,4 GB), Q8_0 (54,4 GB), Q5_0 (35,2 GB), Q4_0 (28,8 GB), IQ4_NL (28,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF (shards de un solo tensor, etiquetados como "3 of 6") |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma autónoma, sino la tabla de búsqueda n-gram (PLE, probablemente "Per-Layer Embedding" o n-gram lookup) del modelo Qwen3.8-Flash-Next. Esta tabla tiene 320.001.536 filas de 160 dimensiones cada una, lo que suma 51.200 millones de parámetros. Al ser una tabla de búsqueda, solo se leen las filas correspondientes a los n-gramas activos en cada paso, por lo que puede permanecer en disco y no necesita residir en memoria o VRAM. El autor recomienda usar la versión BF16 desde una unidad NVMe rápida, salvo que el espacio en disco sea limitante.

Las cuantizaciones se generaron con el cuantizador de llama.cpp, fila por fila, sin imatrix, ya que una tabla de búsqueda no tiene activaciones de entrada. Solo se usaron tipos de bloque de 32 elementos (Q8_0, Q5_0, Q4_0, IQ4_NL) porque las filas son de 160 elementos. Cada tabla se evaluó con el mismo cuantizado del modelo (Q5) contra la referencia heretic Q8_0 + tabla BF16, de modo que las diferencias entre filas reflejan únicamente el efecto de la cuantización de la tabla. La tabla Q8_0 original proviene de Unsloth. No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- No aplica directamente: este repositorio solo contiene la tabla n-gram, no los pesos del modelo. Las capacidades dependen del GGUF del modelo al que se empareje (darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF o cualquier Qwen3.8-Flash-Next GGUF con el mismo diseño de 6 shards).
- La tabla es un componente de búsqueda de n-gramas que complementa al transformer del modelo base; no genera texto por sí misma.
- Al ser byte-idéntica a la tabla original de Qwen3.8-Flash-Next, es compatible con cualquier GGUF del mismo modelo que use el diseño de 6 shards.
- El modelo base heretic es una versión abliterada, por lo que su comportamiento de alineación y rechazo difiere del original de Qwen.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo, visión, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next en llama.cpp con la tabla PLE en disco: el usuario empareja estos shards con el GGUF del modelo y mantiene la tabla en NVMe, aprovechando que solo se leen las filas de los n-gramas activos.
- Optimización de espacio en disco en entornos con recursos limitados: elegir Q4_0 o IQ4_NL (28,8 GB) en lugar de BF16 (102,4 GB) reduce el almacenamiento a costa de una posible pérdida de fidelidad en la tabla.
- Inferencia de máxima fidelidad en servidores con NVMe rápido: usar la tabla BF16 (102,4 GB), que el autor marca como sin pérdida y recomendada.
- Reutilización de la tabla con otros GGUF de Qwen3.8-Flash-Next: al ser byte-idéntica a la original, estos shards sirven para cualquier GGUF del mismo modelo con diseño de 6 shards, no solo para los quants heretic.
- Evaluación comparativa de cuantizaciones de tablas de búsqueda: el autor documenta una metodología (mismo cuantizado Q5 del modelo contra referencia Q8_0 + BF16) que permite reproducir la comparación entre tablas.
- Investigación sobre modelos abliterados: combinado con el GGUF heretic, permite estudiar el comportamiento de un modelo decensurado en tareas de código y agentes, para lo que el autor indica que está calibrado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación de las cuantizaciones de la tabla, pero las columnas de KLD (mediana y media) y Top-1 aparecen sin valores ("—") en la información proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Tabla | Tamano (GB) | KLD mediana (held-out) | KLD media | Top-1 | Nota |
|---|---|---|---|---|---|
| BF16 | 102,4 | no disponible | no disponible | no disponible | sin pérdida, recomendada; leer desde NVMe |
| Q8_0 | 54,4 | no disponible | no disponible | no disponible | tabla Q8_0 original de Unsloth |
| Q5_0 | 35,2 | no disponible | no disponible | no disponible | |
| Q4_0 | 28,8 | no disponible | no disponible | no disponible | |
| IQ4_NL | 28,8 | no disponible | no disponible | no disponible | |

## Requisitos de hardware

- VRAM para la tabla: no requiere VRAM dedicada, ya que es una tabla de búsqueda que puede permanecer en disco y solo se leen las filas de los n-gramas activos.
- Almacenamiento: entre 28,8 GB (Q4_0 o IQ4_NL) y 102,4 GB (BF16) solo para la tabla; el repo completo ocupa 249,6 GB.
- Disco recomendado: NVMe rápido para la variante BF16, según el autor.
- VRAM del modelo completo: no disponible en la información proporcionada; depende del GGUF del modelo con el que se empareje.
- GPU recomendadas: no disponible.
- Opciones de despliegue: llama.cpp (cuantizadores y formato GGUF); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable con alternativas de la misma categoría, sino un conjunto de shards de la tabla n-gram de un modelo concreto. La comparación relevante es entre las propias cuantizaciones de la tabla (BF16, Q8_0, Q5_0, Q4_0, IQ4_NL), recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio no contiene un modelo funcional por sí solo: solo incluye la tabla n-gram; requiere emparejarse con el GGUF del modelo (darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF u otro Qwen3.8-Flash-Next con el mismo diseño de 6 shards).
- Cada archivo es un shard de un solo tensor etiquetado "3 of 6"; debe nombrarse como shard 3 del conjunto del modelo (ver el repo GGUF).
- Modelo abliterado: el autor advierte de que los modelos abliterados cumplen peticiones dañinas con mucha más frecuencia que el original, y que la responsabilidad de uso recae en el usuario.
- Licencia Qwen Community License 1.0: es necesario mantener el aviso; un producto con más de 100 millones de usuarios activos mensuales o 20 millones de dólares de ingresos mensuales debe mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant requiere una licencia separada de Qwen antes del uso comercial. El texto de LICENSE es el que rige.
- No es un proyecto oficial de Qwen, Alibaba ni de los autores de Heretic; es una cuantización comunitaria no afiliada ni respaldada.
- Las cuantizaciones de la tabla se generaron sin imatrix y solo con tipos de bloque de 32 elementos; no se dispone de métricas de fidelidad (KLD, Top-1) en la información proporcionada.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Modelo base (abliterado): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GGUF complementario: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
