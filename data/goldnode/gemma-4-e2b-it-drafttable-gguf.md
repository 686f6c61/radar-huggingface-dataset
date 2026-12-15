# goldnode/gemma-4-E2B-it-DraftTable-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-DraftTable-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it` (4.647.450.147 parámetros de pesos completos según los metadatos del Hub), publicado por el usuario `goldnode` bajo licencia Apache 2.0. Incluye tres archivos cuantizados con `llama-quantize` (Q5_K_M con importance matrix, Q6_K y Q8_0) más una "draft table" (`draft-table.tdt`, 60 MB) que acelera la generación en el runtime `tensrun` mediante propuesta y verificación de tokens en un solo paso.

La relevancia de esta ficha no está en el modelo base, sino en el método de aceleración: la tabla se aprendió de las propias respuestas del modelo a 2.752 peticiones variadas y almacena, para secuencias de 2 a 8 tokens, el token siguiente más frecuente. Según el autor, esto produce entre 1,13x y 1,14x más velocidad de generación en una GPU RTX de la serie 50 con 16 GB, sin segundo modelo, sin memoria adicional y sin modificar los pesos.

El repositorio ocupa 25,2 GB en total y no incluye el proyector multimodal (`mmproj`), por lo que estos archivos sirven únicamente para texto. Los GGUF son compatibles con llama.cpp, Ollama y LM Studio; estos programas ignoran la draft table, que solo aprovecha `tensrun`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`; el repositorio solo distribuye cuantizaciones GGUF) |
| Parametros totales | 4.647.450.147 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (con importance matrix), Q6_K y Q8_0 |
| Idiomas soportados | no disponible (la model card menciona que la matriz de importancia se validó también en otros idiomas, sin listarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); draft table en `.tdt` (60 MB) |

Detalle de los archivos publicados:

| Archivo | Tamano | Bits por peso | Mean KLD | Mismo token top | Perplejidad |
|---|---:|---:|---:|---:|---:|
| `gemma-4-E2B-it-Q5_K_M.gguf` | 3,63 GB | 6,24 | 0,0480 | 91,2 % | 170,983 |
| `gemma-4-E2B-it-Q6_K.gguf` | 3,85 GB | 6,61 | 0,0325 | 92,8 % | 161,088 |
| `gemma-4-E2B-it-Q8_0.gguf` | 4,97 GB | 8,54 | 0,0080 | 96,6 % | 171,257 |
| `draft-table.tdt` | 60 MB | no aplica | no aplica | no aplica | no aplica |

Referencia: los pesos originales en BF16 tienen una perplejidad de 168,905 sobre el mismo texto (WikiText-2 de test, 100 fragmentos de 512 tokens).

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: solo indica que `google/gemma-4-E2B-it` se convirtió a BF16 con `convert_hf_to_gguf.py` de llama.cpp (commit `a9d9b7e28652`) y que cada cuantización se generó con `llama-quantize` usando la mezcla estándar de llama.cpp para su tipo. Q5_K_M aplica una importance matrix generada con `llama-imatrix` sobre 200 fragmentos de 512 tokens del texto de entrenamiento de WikiText-103 (`wikitext-103-raw-v1`, primeros 600 KB, sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`); Q6_K y Q8_0 se produjeron sin matriz. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

La innovación destacable es la draft table: un artefacto de 60 MB, aprendido de las respuestas greedy del propio modelo (máximo 256 tokens por respuesta) a 2.752 peticiones de explicaciones, tutoriales, código, comparativas, consejos y redacción. Almacena, para secuencias de 2 a 8 tokens, el token que el modelo escribió a continuación con más frecuencia. Durante la generación, `tensrun` propone varios tokens desde la tabla, el modelo los verifica en una sola pasada y conserva los que acepta, de modo que cada token final sigue siendo elección del modelo. La tabla guarda números de token y recuentos, no pesos; incluye una huella del tokenizador que se comprueba contra cada archivo, y una única tabla sirve para las tres cuantizaciones. En el directorio `with-draft-table/` se ofrecen los mismos tres GGUF con la tabla incrustada en la clave de metadatos `tens.draft_table.data`.

## Capacidades

- Generación de texto conversacional en formato instruct (`-it` en el nombre del modelo base).
- Escritura de código y respuestas paso a paso, que según el autor son los dominios donde la draft table aporta más.
- Explicaciones, tutoriales, comparativas, consejos y redacción creativa (dominios cubiertos por las 2.752 peticiones usadas para construir la tabla).
- Multimodalidad: el modelo base lee imágenes, pero el proyector (`mmproj`) no está incluido en este repositorio, por lo que estos archivos solo procesan texto.
- Tool calling, function calling, modo agente y razonamiento multi-paso: no documentados en la información disponible.
- Idiomas: no documentados; la model card solo menciona que la matriz de importancia se midió también en otros idiomas.
- Aceleración por decodificación especulativa basada en tabla (solo con `tensrun`).

## Casos de uso

- Asistente de código en local: con 3,63 GB para Q5_K_M, el modelo cabe en una GPU de consumo y la draft table rinde al máximo en patrones de código familiares, según el autor. Adecuado para autocompletado y generación de fragmentos en entornos sin conexión.
- Atención al cliente automatizada: el modelo es conversacional y las cuantizaciones Q6_K y Q8_0 mantienen una divergencia KL baja respecto al original (0,0325 y 0,0080), lo que reduce el riesgo de respuestas degradadas en producción. La longitud de contexto no está documentada, así que el diseño de conversaciones multi-turno debe validarse empíricamente.
- Generación de documentación técnica y tutoriales: la tabla se construyó con peticiones de explicaciones y how-tos, por lo que la ganancia de velocidad es mayor en este tipo de salida estructurada.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el autor midió 197,3 tokens/s con Q5_K_M, 179,9 con Q6_K y 150,0 con Q8_0 en una RTX de la serie 50 de 16 GB usando `tensrun`, lo que permite servir un asistente interactivo en hardware de consumo.
- Resumen y reescritura de documentos: aunque la tabla apenas aporta en tareas ligadas a texto ya presente en el contexto (0,99x a 1,02x según el tipo de petición), el modelo sigue siendo utilizable para estas tareas en llama.cpp u Ollama, donde la tabla se ignora.
- Integración en pipelines existentes de llama.cpp: los GGUF son estándar y se cargan en llama.cpp, Ollama y LM Studio sin cambios, lo que permite sustituir un modelo anterior manteniendo la infraestructura.
- Aprendizaje incremental de la tabla: `tensrun` puede aprender una tabla propia a partir de los chats del usuario si se activa `--learn`, de modo que el modelo acelera en los patrones concretos de un equipo; sin esa opción no se guarda nada en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas de cuantización y velocidad:

| Metrica | Q5_K_M | Q6_K | Q8_0 |
|---|---:|---:|---:|
| Mean KLD frente a BF16 | 0,0480 | 0,0325 | 0,0080 |
| Mismo token top que BF16 | 91,2 % | 92,8 % | 96,6 % |
| Perplejidad (WikiText-2 test) | 170,983 | 161,088 | 171,257 |
| Tokens/s sin tabla (RTX serie 50, 16 GB) | 172,4 | 159,1 | 131,7 |
| Tokens/s con tabla | 197,3 | 179,9 | 150,0 |
| Ganancia | 1,14x | 1,13x | 1,14x |

Medición de velocidad sobre 84 preguntas individuales no usadas para construir la tabla. En 120 peticiones ligadas a texto ya presente en la conversación (system prompt y pregunta, seguimiento, reescritura, resumen o consulta sobre documento), la ganancia con Q5_K_M baja a 1,04x en conjunto: 1,10x para system prompt y pregunta, 1,03x para seguimiento, 1,02x para reescritura y 0,99x para documentos.

## Requisitos de hardware

- VRAM estimada: al menos ~3,6 GB para Q5_K_M, ~3,9 GB para Q6_K y ~5,0 GB para Q8_0, más el espacio de contexto KV (no documentado). El autor midió con una GPU RTX de la serie 50 de 16 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para Q5_K_M o Q6_K; 8 GB o más para Q8_0. El autor no publica mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en tarjetas de gama media y alta con 8 GB o más; la draft table no añade memoria de GPU según el autor.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio cargan los GGUF e ignoran la draft table; `tensrun` es el único runtime que aprovecha la tabla (`tensrun pull -m goldnode/gemma-4-E2B-it-DraftTable-GGUF:Q5_K_M`; `--draft-table off` para desactivarla).
- Latencia y throughput: 197,3 tokens/s (Q5_K_M), 179,9 (Q6_K) y 150,0 (Q8_0) con tabla en RTX serie 50 de 16 GB; sin tabla, 172,4, 159,1 y 131,7 respectivamente.

## Comparativa con modelos similares

No hay datos de rendimiento de tareas del modelo base en la información disponible, por lo que la comparativa se limita a las cuantizaciones del mismo modelo y a la relación con los pesos originales:

| Variante | Tamano | Bits por peso | Mean KLD | Perplejidad | Velocidad con tabla |
|---|---:|---:|---:|---:|---:|
| BF16 original | no disponible | 16 (nominal) | 0 (referencia) | 168,905 | no aplica |
| Q5_K_M | 3,63 GB | 6,24 | 0,0480 | 170,983 | 197,3 tok/s |
| Q6_K | 3,85 GB | 6,61 | 0,0325 | 161,088 | 179,9 tok/s |
| Q8_0 | 4,97 GB | 8,54 | 0,0080 | 171,257 | 150,0 tok/s |

No se dispone de comparación con otros modelos de tamaño o tarea similar en la información proporcionada.

## Limitaciones y advertencias

- La draft table solo funciona en `tensrun`; en llama.cpp, Ollama, LM Studio y otros runtimes se ignora y la velocidad vuelve a la del GGUF sin tabla.
- La tabla está fijada a las 2.752 peticiones con las que se construyó y a la huella del tokenizador del modelo; no se adapta a dominios distintos salvo que se active el aprendizaje con `--learn`, que sí persiste datos de los chats del usuario en disco.
- La ganancia de velocidad es pequeña o nula en tareas ancladas a texto presente en el contexto (0,99x en resúmenes o consultas sobre documentos).
- No se incluye el proyector multimodal `mmproj`: la capacidad de lectura de imágenes del modelo base no está disponible con estos archivos.
- No hay datos publicados sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse antes de usar el modelo en producción.
- La cuantización Q5_K_M se generó con una importance matrix calculada sobre los primeros 600 KB de WikiText-103, lo que puede introducir un sesgo hacia ese dominio en el redondeo de pesos; el autor afirma que la matriz mejoró todos los archivos también en código, chat y otros idiomas, pero no publica esas mediciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las cifras declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-DraftTable-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Runtime tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/a9d9b7e28652799f30aae1dafb540fb4231bf034
