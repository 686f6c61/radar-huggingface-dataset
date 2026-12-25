# LSIJustin/mminilm-l12-theology-reranker-ONNX

## Resumen

`mminilm-l12-theology-reranker-ONNX` es un cross-encoder de reordenamiento (reranker) multilingue distribuido por el usuario LSIJustin y pensado para busqueda y recuperacion documental sobre textos patristicos y escolasticos. Se construye destilando `BAAI/bge-reranker-v2-m3` sobre la arquitectura `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, un transformer de tipo XLM-RoBERTa con 12 capas, 384 dimensiones ocultas y un vocabulario de 250 000 tokens, exportado a ONNX con cuantizacion dinamica INT8.

El modelo resuelve un problema concreto: reordenar pasajes recuperados por un motor de busqueda dentro de la biblioteca `catholic-mcp`, cubriendo ingles, latin eclesiastico y griego politonico. Su relevancia practica esta en el equilibrio entre calidad y coste: segun los datos del autor, iguala o supera ligeramente al reranker original `bge-reranker-v2-m3` en un benchmark de 624 casos, mientras reduce la latencia mediana de una llamada de reordenamiento de 2 296 ms a 475 ms (4,84 veces mas rapido) sobre CPU con ONNX.

El repositorio ocupa 0,4 GB y se publica bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de recuperacion aumentada (RAG) sin requisitos de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer XLM-RoBERTa (12 capas, 384 dimensiones ocultas, vocabulario de 250 000 tokens) |
| Parametros totales | no disponible (arquitectura base MiniLM-L12-H384; no se indica cifra exacta) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica sobre ONNX |
| Idiomas soportados | Ingles, latin eclesiastico y griego politonico (segun la model card); no se detalla una lista completa de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, es decir, una pila de 12 capas transformer con 384 dimensiones ocultas y el vocabulario multilingue de 250 000 tokens heredado de XLM-RoBERTa. Un cross-encoder puntua conjuntamente la pareja consulta-pasaje, de modo que la relevancia se calcula con atencion cruzada entre ambos textos en lugar de comparar embeddings independientes.

El proceso de construccion descrito por el autor consiste en destilar el reranker `BAAI/bge-reranker-v2-m3` en esta arquitectura mas pequena y especializada en terminologia teologica, latin patristico y griego politonico, para despues exportar el resultado a ONNX con cuantizacion dinamica INT8. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Reordenamiento de pasajes recuperados (reranking) para consultas en ingles, latin eclesiastico y griego politonico.
- Puntuacion de relevancia consulta-documento mediante atencion cruzada (cross-encoder), adecuada para una segunda fase de recuperacion.
- Manejo de terminologia teologica y patristica especializada, segun el benchmark del autor.
- Ejecucion en CPU mediante ONNX Runtime con pesos INT8, sin necesidad de GPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene modo de pensamiento.

## Casos de uso

- Busqueda documental en bibliotecas patristicas: el reranker reordena los candidatos devueltos por un indice BM25 o vectorial para priorizar los pasajes con mayor afinidad teologica y linguistica.
- RAG sobre corpus catolicos: se inserta como etapa de reordenamiento entre la recuperacion y la generacion para reducir pasajes irrelevantes en el contexto enviado al LLM.
- Consultas cross-language en latin y griego: el benchmark del autor reporta mejora en preguntas que cruzan idiomas (MRR@20 de 0,2575 frente a 0,2193 de `bge-reranker-v2-m3` en 30 casos reales).
- Servicios de bajo consumo sin GPU: al ejecutarse en ONNX CPU con INT8, es apto para entornos contenedorizados sin acelerador, con latencia mediana de 475 ms por llamada segun el autor.
- Asistencia a la investigacion escolastica: ayuda a localizar pasajes concretos en obras de referencia cuando la consulta emplea terminologia tecnica latina.
- Despliegue embebido en herramientas MCP: el modelo se asocia a la biblioteca `catholic-mcp`, por lo que encaja en servidores MCP que exponen busqueda sobre corpus teologicos.
- Filtrado previo de resultados en motores de busqueda interna: aplicable a cualquier corpus multilingue con mezcla de latin y griego eclesiastico.

## Benchmarks y rendimiento

Datos publicados por el autor en el benchmark `catholic-mcp` v56 (624 casos, biblioteca completa, CPU ONNX, profundidad 10):

| Metrica | `bge-reranker-v2-m3` | `mminilm-l12-theology-reranker-ONNX` |
|---|---:|---:|
| MRR@20 global (624 casos) | 0,7007 | 0,7074 |
| MRR@20 en preguntas (234 casos) | 0,7673 | 0,7811 |
| MRR@20 en preguntas cross-language reales (30) | 0,2193 | 0,2575 |
| MRR@20 en terminologia teologica (21) | 0,5435 | 0,5916 |
| Latencia p50 de llamada de reranker (10 pasajes) | 2 296 ms | 475 ms (4,84x mas rapido) |
| Latencia p90 de auto search | 5 659 ms | 2 634 ms (-53,5 %) |

No se han publicado resultados de benchmarks en la informacion disponible para pruebas estandar como MMLU, HumanEval o GSM8K, que ademas no son aplicables a un reranker cross-encoder.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU con ONNX Runtime y pesos INT8; el repositorio ocupa 0,4 GB.
- VRAM estimada: no disponible; el autor publica solo mediciones sobre CPU ONNX.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un modelo de 12 capas y 384 dimensiones ocultas, cabe con holgura en GPU de consumo como una RTX 4090, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime (entorno de referencia del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no aplican de forma directa por tratarse de un modelo no generativo.
- Latencia y throughput: latencia p50 de 475 ms por llamada de reranker con 10 pasajes en CPU ONNX; latencia p90 de auto search de 2 634 ms. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `mminilm-l12-theology-reranker-ONNX` | XLM-RoBERTa, 12 capas, 384 dim., INT8 | ONNX | no disponible | MRR@20 0,7074 en `catholic-mcp` v56 | Apache 2.0 |
| `BAAI/bge-reranker-v2-m3` | Cross-encoder multilingue, generacion m3 | safetensors (no indicado) | no disponible | MRR@20 0,7007 en el mismo benchmark | no disponible en la informacion proporcionada |
| `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` | XLM-RoBERTa, 12 capas, 384 dim. | no indicado | no disponible | no evaluado en la informacion proporcionada | no disponible en la informacion proporcionada |

La ventaja observada del modelo destilado frente a `bge-reranker-v2-m3` es de 0,0067 puntos de MRR@20 global, con una reduccion de latencia de 4,84x. Al ser derivado del MiniLM multilingue, comparte arquitectura y vocabulario con su modelo base.

## Limitaciones y advertencias

- Es un modelo no generativo: solo puntua pares consulta-pasaje y no puede usarse para generar texto ni mantener conversaciones.
- Sesgos: no hay informacion publicada sobre sesgos ni sobre la composicion del corpus de destilacion; el dominio se restringe a fuentes patristicas y escolasticas, lo que puede sesgar la puntuacion hacia ese estilo editorial.
- Riesgo de alucinacion: como reranker no genera texto, pero una puntuacion de relevancia erronea puede introducir pasajes poco fidedignos en un pipeline de RAG.
- Cobertura idiomatica limitada segun la documentacion: ingles, latin eclesiastico y griego politonico; el rendimiento fuera de ese conjunto no esta evaluado.
- La longitud de contexto no esta documentada, lo que dificulta dimensionar pasajes largos en produccion.
- Licencia Apache 2.0, permisiva y compatible con uso comercial, siempre que se conserve el aviso de licencia.
- Popularidad y adopcion nulas en el momento de la ficha (0 descargas, 0 likes) y un unico autor, lo que implica ausencia de validacion independiente del benchmark.
- La cuantizacion INT8 dinamica puede degradar ligeramente la precision frente a pesos en coma flotante; no hay comparativa publicada frente a la version FP32.
- El nombre del modelo sugiere la etiqueta de biblioteca MCP `catholic-mcp`, pero la integracion concreta no esta documentada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/LSIJustin/mminilm-l12-theology-reranker-ONNX
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Modelo destilado de referencia: https://huggingface.co/BAAI/bge-reranker-v2-m3
