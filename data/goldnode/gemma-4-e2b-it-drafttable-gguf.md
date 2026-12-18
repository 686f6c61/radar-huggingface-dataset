# goldnode/gemma-4-E2B-it-DraftTable-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-DraftTable-GGUF` es un paquete de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it`, preparado por el usuario goldnode, que incluye tres ficheros estándar de llama.cpp (Q5_K_M, Q6_K y Q8_0) junto con una "draft table" (`draft-table.tdt`, 60 MB) destinada al runtime `tensrun`. La tabla no contiene pesos: almacena, para secuencias de 2 a 8 tokens, el token que el modelo tiende a escribir a continuación, aprendido de 2.752 respuestas del propio modelo. Durante la generación, tensrun propone varios tokens candidatos y el modelo los verifica en una sola pasada, de modo que cada token emitido sigue siendo una elección del modelo.

El interés práctico está en que la aceleración se obtiene sin un segundo modelo auxiliar, sin VRAM adicional y sin modificar los pesos: el autor reporta entre 1,13x y 1,14x más velocidad de generación en una GPU RTX de la serie 50 con 16 GB, y una ganancia menor (1,04x) cuando la respuesta depende de texto ya presente en la conversación. Los ficheros GGUF son compatibles con llama.cpp, Ollama, LM Studio y cualquier otro runtime que cargue GGUF, que simplemente ignorarán la tabla.

El modelo base tiene 4.647.450.147 parámetros según los metadatos del Hub y es de tipo conversacional (variante `-it`). Esta distribución no incluye el proyector multimodal (`mmproj`) del modelo original, por lo que el paquete sirve únicamente para texto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Google, familia Gemma 4; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 4.647.450.147 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (con importance matrix), Q6_K, Q8_0; además BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `google/gemma-4-E2B-it`) |

Tabla de ficheros publicados:

| Fichero | Tamano | Bits por peso | Mean KLD | Same top token | Perplejidad |
|---|---:|---:|---:|---:|---:|
| gemma-4-E2B-it-Q5_K_M.gguf | 3,63 GB | 6,24 | 0,0480 | 91,2 % | 170,983 |
| gemma-4-E2B-it-Q6_K.gguf | 3,85 GB | 6,61 | 0,0325 | 92,8 % | 161,088 |
| gemma-4-E2B-it-Q8_0.gguf | 4,97 GB | 8,54 | 0,0080 | 96,6 % | 171,257 |
| draft-table.tdt | 60 MB | no aplica | no aplica | no aplica | no aplica |

Referencia: los pesos originales en BF16 tienen una perplejidad de 168,905 sobre el mismo texto.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, atención, capas, cabezas ni mecanismo de contexto). Sí se documenta el proceso de cuantización y construcción del paquete:

- Conversión de `google/gemma-4-E2B-it` (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`) a BF16 con `convert_hf_to_gguf.py` de llama.cpp.
- Cuantización con `llama-quantize` usando las mezclas estándar de llama.cpp para cada tipo. Q5_K_M se generó con importance matrix producida por `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (`wikitext-103-raw-v1`, primeros 600 KB, sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`); Q6_K y Q8_0 se generaron sin matriz. La matriz registra la magnitud con la que el modelo usa cada entrada de cada matriz de pesos sobre ese texto y guía el redondeo, sin ajustar pesos al corpus.
- Evaluación de calidad con `llama-perplexity` frente al fichero BF16 sobre 100 fragmentos de 512 tokens de WikiText-2 test (`wikitext-2-raw-v1`, sha256 `bbf94c53a05abe9ee670d3b6343608095822c85e26de37c70b24fc571964574a`).
- Construcción de la draft table a partir de respuestas greedy del modelo (máximo 256 tokens por respuesta) mediante tensrun; el vocabulario se verificó contra cada fichero mediante una huella del tokenizador. La tabla se inserta como clave de metadatos `tens.draft_table.data` en la carpeta `with-draft-table/`.
- Versión de llama.cpp empleada: commit `a9d9b7e28652`.

La draft table funciona como un mecanismo de decodificación especulativa basado en tabla de n-gramas: para secuencias de 2 a 8 tokens almacena el siguiente token más probable según el propio modelo, y tensrun verifica en una pasada los candidatos propuestos. Al no contener pesos, no altera la distribución del modelo.

## Capacidades

- Generación de texto conversacional (variante `-it`, ajustada para instrucciones).
- Razonamiento y respuestas paso a paso: el autor señala que la ganancia de la draft table es mayor en respuestas estructuradas y código.
- Generación de código: incluida entre los tipos de petición usados para construir la tabla (explicaciones, how-tos, código, comparaciones, consejo, redacción).
- Escritura y redacción de texto.
- Capacidad multimodal (lectura de imágenes) presente en el modelo base, pero no incluida en este paquete al faltar el fichero `mmproj`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor menciona que la evaluación de la importance matrix cubrió "otros idiomas además de prosa", sin detallar cuáles.
- Aceleración opcional mediante draft table en tensrun (1,13x-1,14x en generación; 1,04x en tareas ancladas a texto previo).

## Casos de uso

- Generación de código en local: el paquete Q5_K_M (3,63 GB) cabe en GPU de consumo y, según el autor, la draft table aporta su mayor ganancia en código y respuestas estructuradas, lo que lo hace adecuado para asistentes de programación en estaciones de trabajo sin GPU de datacenter.
- Asistente conversacional de escritorio: los ficheros GGUF se cargan en Ollama o LM Studio sin cambios; la variante `-it` está orientada a instrucciones y el tamaño permite ejecución en portátiles con GPU de 8-16 GB.
- Respuestas paso a paso y explicaciones técnicas: la tabla se construyó con peticiones de tipo how-to y explicaciones, por lo que la aceleración se concentra en este patrón de salida.
- Resumen y preguntas sobre documentos: el autor midió 0,99x en tareas de documento, es decir, sin ganancia apreciable con la tabla; el modelo sigue siendo utilizable para resumen, pero conviene desactivar la tabla (`--draft-table off`) si no aporta.
- Reescritura de texto y seguimiento de conversación: ganancias medidas de 1,02x en reescritura y 1,03x en seguimiento; útil en chats multi-turno donde el prompt lookup de tensrun ya cubre parte del trabajo.
- Despliegue en pipelines de texto con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Evaluación comparativa de cuantizaciones: los datos de KLD, coincidencia de top token y perplejidad permiten elegir entre Q5_K_M, Q6_K y Q8_0 según el equilibrio calidad/memoria (Q8_0 con KLD 0,0080 y 96,6 % de coincidencia, frente a Q5_K_M con KLD 0,0480 y 91,2 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas de cuantización y velocidad:

| Metrica | Q5_K_M | Q6_K | Q8_0 | BF16 (referencia) |
|---|---:|---:|---:|---:|
| Tamano | 3,63 GB | 3,85 GB | 4,97 GB | no disponible |
| Bits por peso | 6,24 | 6,61 | 8,54 | 16 |
| Mean KLD frente a BF16 | 0,0480 | 0,0325 | 0,0080 | 0 |
| Same top token | 91,2 % | 92,8 % | 96,6 % | 100 % |
| Perplejidad (WikiText-2 test) | 170,983 | 161,088 | 171,257 | 168,905 |

Rendimiento con draft table en tensrun, GPU RTX serie 50 de 16 GB, 84 preguntas no usadas para construir la tabla:

| Cuantizacion | Sin tabla (tok/s) | Con tabla (tok/s) | Ganancia |
|---|---:|---:|---:|
| Q5_K_M | 172,4 | 197,3 | 1,14x |
| Q6_K | 159,1 | 179,9 | 1,13x |
| Q8_0 | 131,7 | 150,0 | 1,14x |

En 120 peticiones ancladas a texto previo: 1,04x en Q5_K_M (system prompt + pregunta 1,10x; seguimiento 1,03x; reescritura 1,02x; documento 0,99x).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para Q5_K_M (3,63 GB de pesos), 4,2 GB para Q6_K y 5,3 GB para Q8_0, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q5_K_M; el autor midió en una RTX de la serie 50 con 16 GB. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores para Q5_K_M y Q6_K; Q8_0 requiere algo más de margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF (ignoran la draft table). Para aprovechar la tabla: `tensrun pull -m goldnode/gemma-4-E2B-it-DraftTable-GGUF:Q5_K_M`, o usar los ficheros de `with-draft-table/`. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: 172,4-197,3 tok/s (Q5_K_M), 159,1-179,9 tok/s (Q6_K) y 131,7-150,0 tok/s (Q8_0) en RTX serie 50 de 16 GB con tensrun.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación documentada es interna, entre las tres cuantizaciones del mismo modelo (ver tabla de benchmarks). Como referencia estructural, el modelo base `google/gemma-4-E2B-it` en BF16 sería la alternativa de máxima fidelidad, con perplejidad 168,905 frente a 161,088-171,257 de las cuantizaciones, a costa de mayor tamaño y sin la aceleración de la draft table. No se indica comparativa con otros modelos de la familia Gemma ni con modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fiabilidad en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Licencia: Apache 2.0 según los metadatos del paquete; conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` antes de uso comercial, ya que la información proporcionada no detalla su licencia original.
- Sin capacidad de visión en este paquete: falta el fichero `mmproj` del modelo base, por lo que las capacidades de imagen no están disponibles.
- La draft table solo aporta aceleración en tensrun; otros runtimes la ignoran. Además, la ganancia cae a 1,04x en tareas ancladas a texto previo y a 0,99x en tareas de documento.
- La tabla publicada es fija y se aprendió de respuestas del propio modelo a 2.752 peticiones, no de conversaciones de usuarios. tensrun puede aprender una tabla propia de los chats del usuario solo si se activa `--learn`; en caso contrario no se guarda nada en disco.
- La tabla contiene números de token y conteos, no pesos; no modifica el comportamiento del modelo, pero está ligada al vocabulario del tokenizador concreto.
- Perplejidad de las cuantizaciones ligeramente superior a la del BF16 en Q5_K_M y Q8_0 (170,983 y 171,257 frente a 168,905), lo que indica una pérdida de fidelidad medible aunque pequeña.
- El autor no reporta resultados de benchmarks de tareas, por lo que no hay evidencia publicada sobre el rendimiento en razonamiento, matemáticas o código más allá de las métricas de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-DraftTable-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit empleado): https://github.com/ggml-org/llama.cpp/tree/a9d9b7e2865279
- Commit del modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
