# AGmind/strizh-uz-retriever-GGUF

## Resumen

strizh-uz-retriever-GGUF es la version cuantizada en formato GGUF del modelo de recuperacion de informacion (embeddings) strizh-uz-retriever, desarrollado por AGmind. Se trata de un modelo pequeno de 31,87 millones de parametros disenado especificamente para busqueda semantica y tareas de retrieval en uzbeko, con capacidad adicional para comprender uzbeko escrito en alfabeto cirilico. Su proposito principal es servir como componente de recuperacion en sistemas RAG (generacion aumentada por recuperacion) para el idioma uzbeko, un idioma con escasa representacion en el ecosistema de modelos de embeddings.

El modelo se distribuye en formato GGUF para su uso con llama.cpp, lo que permite ejecutarlo en CPU sin necesidad de GPU. La model card destaca que la cuantizacion Q8_0 (36 MB) es la opcion recomendada, con un rendimiento casi identico al de los pesos originales en F16 (66 MB): 684 aciertos frente a 686 sobre 900 preguntas en alfabeto latino, y 605 frente a 603 en cirilico. El modelo esta construido sobre una arquitectura BERT con tokenizador de XLM-RoBERTa y produce embeddings de 384 dimensiones.

Su relevancia actual radica en que cubre un nicho poco atendido: la recuperacion semantica en uzbeko. La mayoria de modelos multilingues de embeddings no estan optimizados para este idioma, y strizh-uz-retriever ofrece una alternativa ligera y especifica con licencia MIT, facil de desplegar en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT con tokenizador de XLM-RoBERTa (encoder) |
| Parametros totales | 31.867.008 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Q8_0 (36 MB) y F16 (66 MB) |
| Idiomas soportados | uzbeko (latino y cirilico), ruso |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |
| Dimension de embedding | 384 |
| Pooling | mean pooling (integrado en el archivo GGUF) |
| Prefijos requeridos | `query: ` y `passage: ` (con espacio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo BERT (encoder transformer) con el tokenizador de XLM-RoBERTa, lo que le permite procesar tanto texto en alfabeto latino como en cirilico. Produce vectores de 384 dimensiones mediante mean pooling. La longitud maxima de secuencia es de 512 tokens, y llama.cpp rechaza cualquier texto que exceda ese limite.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Indica que el modelo fue entrenado para busqueda en uzbeko y que comprende uzbeko escrito en cirilico, y que las mediciones se realizaron sobre el conjunto de evaluacion Belebele (488 pasajes no utilizados en entrenamiento). La version GGUF se genero con el convertidor de llama.cpp (build `1f1e6cb`) mediante un script propio, `to_gguf.py`, que evita un error conocido del convertidor oficial: al usar el nombre `XLMRobertaModel` con `pad_token_id` 0, el convertidor elimina una fila de la tabla de posiciones sin lanzar error, produciendo vectores ligeramente incorrectos. El script de AGmind usa un `pad_token_id` vacio para evitar este problema. La correccion en llama.cpp seguia abierta a fecha de 26 de diciembre de 2026.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y similitud de frases (pipeline sentence-similarity).
- Comprension de uzbeko en alfabeto latino y en alfabeto cirilico.
- Comprension de ruso (segun los idiomas declarados).
- Extraccion de caracteristicas (feature-extraction) para alimentar indices vectoriales.
- Uso en pipelines de RAG y busqueda semantica mediante prefijos `query: ` y `passage: `.
- Inferencia en CPU con llama.cpp, sin requisito de GPU.
- Compatibilidad con endpoints (endpoints_compatible en los tags).

## Casos de uso

- Busqueda semantica en uzbeko para sitios web o aplicaciones: el modelo genera embeddings de documentos y consultas en uzbeko (latino o cirilico) para recuperar los pasajes mas relevantes por similitud coseno.
- Sistemas RAG para el idioma uzbeko: integrado en un pipeline de retrieval aumentado con generacion, el modelo actua como recuperador de pasajes limitados a 512 tokens, alimentando luego a un LLM generador.
- Atencion al cliente en uzbekistan: busqueda de respuestas frecuentes en una base de conocimiento en uzbeko, incluyendo consultas de usuarios que escriben en cirilico mientras los documentos estan en latino.
- Recuperacion juridica o documental: indexacion de documentos oficiales uzbekos para consulta semantica, con latencia baja al ejecutarse en CPU con llama.cpp.
- Deduplicacion y clustering de documentos: comparacion de embeddings para detectar textos duplicados o agrupar documentos similares en corpus uzbekos e rusos.
- Integracion en entornos con recursos limitados: gracias a los 36 MB de Q8_0 y la ejecucion en CPU, puede desplegarse en servidores modestos o en edge sin GPU dedicada.

## Benchmarks y rendimiento

La model card presenta resultados sobre Belebele (488 pasajes no vistos en entrenamiento): numero de aciertos sobre 900 preguntas donde el pasaje correcto aparecio primero.

| Archivo | Tamano | Aciertos (latino) | Aciertos (cirilico) |
|---|---:|---:|---:|
| `strizh-uz-retriever.Q8_0.gguf` | 36 MB | 684 | 605 |
| `strizh-uz-retriever.F16.gguf` | 66 MB | 686 | 603 |
| Pesos originales | 64 MB | 686 | 603 |

El coseno minimo entre un vector generado desde el archivo GGUF y el original, sobre todas las preguntas y pasajes, es de aproximadamente 1.0000 para F16 y 0.9997 para Q8_0. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es de 32M de parametros y los archivos pesan 36 MB (Q8_0) o 66 MB (F16).
- Cabe en cualquier GPU consumer, e incluso puede ejecutarse integramente en CPU con llama.cpp.
- Despliegue: llama-server de llama.cpp con los flags `--embedding -c 4096 -b 4096 -ub 4096 -np 8`; la model card muestra un ejemplo de llamada a la API `/v1/embeddings`.
- El archivo ya integra mean pooling, por lo que no se necesita flag adicional.
- Con `-c 4096 -np 8` cada una de las ocho peticiones paralelas dispone de 512 tokens.
- Latencia y throughput: no disponibles como cifras explicitas; la model card indica que las mediciones se hicieron en procesador con llama.cpp build `1f1e6cb`.

## Comparativa con modelos similares

La model card menciona bge-m3 como referencia de comparacion (senala que el modelo es mas debil que bge-m3 en algunos casos), pero no aporta cifras de esa comparacion. Tampoco detalla otros modelos comparables en los datos disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|---|
| strizh-uz-retriever-GGUF | ~32M | 512 | uz, ru | MIT | GGUF | 684/900 (latino), 605/900 (cirilico) |
| bge-m3 | no disponible | no disponible | multilingue | no disponible | no disponible | citado como referencia sin cifras |
| strizh-ru-retriever-GGUF | no disponible | no disponible | ruso | MIT | GGUF | no disponible (mismo ancho de 384 dimensiones) |

## Limitaciones y advertencias

- Longitud de contexto fija de 512 tokens: llama.cpp rechaza textos mas largos, por lo que los documentos deben dividirse en pasajes.
- Los prefijos `query: ` y `passage: ` (con espacio) deben anadirse manualmente; llama.cpp no los incorpora.
- Rendimiento inferior en cirilico (605/900) frente a alfabeto latino (684/900) en la medicion sobre Belebele.
- Segun la model card, el modelo es mas debil que bge-m3 en algunos casos, aunque no se detallan las cifras.
- No se dispone de datos sobre sesgos, riesgo de alucinacion (es un modelo de embeddings, no generativo) ni sobre el dataset de entrenamiento.
- La cuantizacion Q8_0 presenta diferencias minimas frente a los pesos originales (coseno minimo 0.9997), pero no se recomiendan cuantizaciones menores: la model card explica que Q5_0 y Q4_0 apenas reducen el tamano 2-3 MB en modelos de 384 dimensiones.
- La licencia MIT permite uso comercial sin restricciones, segun los datos disponibles.
- El convertidor oficial de llama.cpp tiene un error conocido con `XLMRobertaModel` y `pad_token_id` 0 que produce vectores ligeramente incorrectos; la correccion en llama.cpp seguia abierta el 26 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-uz-retriever-GGUF
- Modelo base (pesos originales): https://huggingface.co/AGmind/strizh-uz-retriever
- Modelo ruso de la misma familia: https://huggingface.co/AGmind/strizh-ru-retriever-GGUF
- Informe de AGmind sobre el modelo de embeddings en uzbeko: https://agmind.ai/ru/reports/uzbek-embedding-model/
- Informe sobre problemas en archivos GGUF de modelos multilingues: https://agmind.ai/reports/multilingual-e5-small-gguf-llama-cpp/
- Script de conversion a GGUF: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/to_gguf.py
- Script de verificacion: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/check_gguf.py
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de correccion en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35696
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Sitio del autor: https://agmind.ai
