# AGmind/strizh-ka-retriever-GGUF

## Resumen

`strizh-ka-retriever-GGUF` es la version en formato GGUF para llama.cpp de `strizh-ka-retriever`, un modelo de recuperacion y similitud semantica de AGmind orientado a georgiano (`ka`) y ruso (`ru`). Con 28,9 millones de parametros y vectores de 384 dimensiones, su proposito es actuar como codificador de texto para busqueda semantica y RAG, incluyendo el caso peculiar de consultas en georgiano tecleadas con letras latinas. Se publica ahora como cuantizacion GGUF para poder desplegar embeddings dentro de llama.cpp y llama-server sin GPU y sin salir del ecosistema GGUF.

El modelo hereda de un transformer tipo BERT con tokenizador de XLM-RoBERTa y pooling por media, con una ventana de lectura de 512 tokens y prefijos obligatorios `query: ` y `passage: `. La cuantizacion Q8_0 (33 MB) mantiene practicamente intacta la calidad del modelo original: sobre 900 preguntas de Belebele, 615 aciertan en primer lugar con preguntas en georgiano y 490 cuando las mismas preguntas se escriben en letras latinas, frente a 616 y 491 del modelo sin cuantizar.

Es relevante porque llena un nicho poco cubierto: recuperacion en georgiano con un modelo de menos de 30M de parametros, licencia MIT y pesos que caben en un repositorio de 0,1 GB. Los autores advierten explicitamente de limitaciones frente a `bge-m3` y recomiendan Q8_0 sobre F16 para uso normal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT con tokenizador de XLM-RoBERTa (codificador de texto) |
| Parametros totales | 28.770.432 (~28,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de lectura; llama.cpp rechaza textos mas largos) |
| Tipos de cuantizacion | Q8_0 (33 MB) y F16 (59 MB); no se publican cuantizaciones mas pequenas |
| Idiomas soportados | georgiano (`ka`) y ruso (`ru`); admite georgiano transliterado a letras latinas |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors originales en `AGmind/strizh-ka-retriever`) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de tipo BERT de 28,9 M de parametros que produce embeddings de 384 dimensiones mediante pooling por media. Utiliza el tokenizador de XLM-RoBERTa y requiere prefijos manuales con espacio (`query: ` para preguntas y `passage: ` para pasajes) que llama.cpp no inserta automaticamente. Al convertir a GGUF hay que evitar el nombre `XLMRobertaModel` con `pad_token_id` 0 en el conversor de llama.cpp, porque trunca una fila de la tabla de posiciones sin dar error y desvia ligeramente los vectores; el script `to_gguf.py` del proyecto lo resuelve con un `pad_token_id` vacio.

No se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo etapas de ajuste con RLHF o DPO. La model card indica que las 488 pasajes de Belebele empleados en la evaluacion no se usaron en entrenamiento, y que existe entrenamiento para consultas en georgiano escritas en alfabeto latino. Los puntos fuertes del modelo son su tamano minimo y la preservacion de calidad tras cuantizar Q8_0: la menor similitud coseno registrada entre vectores de la version F16 y los originales es 1,0000 (redondeado), y de 0,9996 para Q8_0, segun la medicion del 26 de diciembre de 2026 con llama.cpp `1f1e6cb`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (`feature-extraction`, `sentence-similarity`).
- Busqueda bilingue entre georgiano y ruso, y soporte de consultas en georgiano tecleadas en transliteracion latina.
- Alimentacion de pipelines RAG: codifica consultas y pasajes para busqueda vectorial.
- Prefijos de tarea explicitos `query: ` y `passage: ` para separar el rol del texto.
- Pooling por media integrado en el archivo GGUF, sin flag adicional en llama-server.
- Procesamiento paralelo de pestanas de 512 tokens con `-c 4096 -np 8` en llama.cpp.
- No dispone de capacidades generativas, tool calling, agentes, vision ni audio: es exclusivamente un codificador de recuperacion.

## Casos de uso

- Busqueda semantica en corpus georgianos: indexar documentos con embeddings de 384 dimensiones y recuperar los pasajes mas similares para una consulta en georgiano, con coste de inferencia minimo (33 MB de peso en Q8_0 sobre CPU).
- RAG en aplicaciones en georgiano o ruso: codificar chunks de 512 tokens con el prefijo `passage: ` y consultas con `query: ` antes de introducir el contexto recuperado en un LLM generativo.
- Normalizacion de consultas tecleadas en latino: un usuario que escriba georgiano con caracteres latinos obtiene resultados comparables a las consultas nativas (490 aciertos frente a 615 en georgiano real, sobre 900 preguntas), util para teclados no configurados.
- Despliegue en CPU y entornos sin GPU: llama-server con `--embedding` ofrece un endpoint compatible con `/v1/embeddings`, adecuado para servidores modestos o contenedores.
- Busqueda multilingue ka-ru: un unico modelo atiende ambos idiomas y simplifica la infraestructura de recuperacion de un corpus mixto.
- Verificacion de calidad en procesos de cuantizacion propios: los scripts `check_gguf.py` y `to_gguf.py` permiten comparar vectores del GGUF frente a los pesos originales, util para validar conversion en un pipeline de MLOps.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 900 preguntas de Belebele (488 pasajes, no usados en entrenamiento), medida de recuperacion donde el pasaje correcto queda en primera posicion, ejecutado en CPU con llama.cpp `1f1e6cb` el 26 de diciembre de 2026:

| Archivo | Tamano | Preguntas en georgiano | Mismas preguntas en letras latinas |
|---|---:|---:|---:|
| `strizh-ka-retriever.Q8_0.gguf` | 33 MB | 615 | 490 |
| `strizh-ka-retriever.F16.gguf` | 59 MB | 616 | 491 |
| Pesos originales | 58 MB | 616 | 491 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con `bge-m3` en la informacion disponible; la model card remite a la ficha del modelo base para la comparacion con otros modelos.

## Requisitos de hardware

- VRAM: no requiere GPU; con Q8_0 ocupa 33 MB de pesos y con F16, 59 MB. Tanto en CPU como en cualquier GPU actual cabe con enorme holgura.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Cualquier GPU, incluida una RTX 4090 o una A100, lo ejecuta sobradamente.
- GPU de consumo: si, cabe en cualquier GPU consumer y tambien en CPU.
- Despliegue: llama.cpp y llama-server con `--embedding -c 4096 -b 4096 -ub 4096 -np 8`, exponiendo el endpoint `/v1/embeddings`; no se mencionan vLLM, Ollama, TGI ni alternativas compatibles en la informacion disponible.
- Latencia y throughput: no disponible; la medicion publicada solo reporta aciertos de recuperacion y fidelidad de vectores, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| `strizh-ka-retriever-GGUF` | 28,9 M | 384 | 512 tokens | ka, ru (y ka en latino) | MIT | GGUF |
| `strizh-ka-retriever` (base) | 28,9 M | 384 | 512 tokens | ka, ru | MIT | safetensors |
| `strizh-ru-retriever-GGUF` | no disponible | 384 | no disponible | ru | no disponible | GGUF |
| `bge-m3` | no disponible | no disponible | no disponible | multilingue (incluye georgiano) | no disponible | no disponible |

La model card menciona explicitamente que `strizh-ka-retriever` es mas debil que `bge-m3` en algunos casos y enlaza a una comparativa en la ficha del modelo base; no se incluyen cifras de esa comparacion en la informacion disponible. Los parametros de `bge-m3` y de `strizh-ru-retriever-GGUF` no se recogen en la model card.

## Limitaciones y advertencias

- Ventana de 512 tokens: llama.cpp rechaza cualquier texto mas largo, por lo que hay que fragmentar los documentos en pasajes.
- Los prefijos `query: ` y `passage: ` deben escribir los codigos cliente; llama.cpp no los agrega y su omision degrada la recuperacion.
- En consultas en georgiano transliterado a letras latinas la calidad cae frente al georgiano nativo (490 frente a 615 aciertos en la mide de 900 preguntas).
- Los autores declaran que el modelo es mas debil que `bge-m3` en determinados escenarios.
- Solo se publican cuantizaciones Q8_0 y F16; no hay versiones mas pequenas, lo que limita reducciones de huella adicionales.
- Riesgo de conversion incorrecta si se re-convierte con el conversor de llama.cpp usando `XLMRobertaModel` con `pad_token_id` 0; la correccion estaba pendiente de fusion en el PR 35696 a fecha del 26 de diciembre de 2026.
- Licencia MIT, compatible con uso comercial; no se documentan sesgos especificos ni tasas de alucinacion (no es un modelo generativo).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/AGmind/strizh-ka-retriever-GGUF
- Modelo base: https://huggingface.co/AGmind/strizh-ka-retriever
- Modelo ruso `strizh-ru-retriever-GGUF`: https://huggingface.co/AGmind/strizh-ru-retriever-GGUF
- Sitio del autor: https://agmind.ai
- Informe de evaluacion (georgiano): https://agmind.ai/reports/georgian-embedding-model/
- Informe de evaluacion (ruso): https://agmind.ai/ru/reports/georgian-embedding-model/
- Informe sobre archivos GGUF de la familia: https://agmind.ai/reports/multilingual-e5-small-gguf-llama-cpp/
- Repositorio de scripts de conversion: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Script `to_gguf.py`: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/to_gguf.py
- Script `check_gguf.py`: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/check_gguf.py
- PR de correccion en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35696
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
