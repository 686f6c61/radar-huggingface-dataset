# AGmind/strizh-hy-retriever-GGUF

## Resumen

strizh-hy-retriever-GGUF es la version cuantizada en formato GGUF para llama.cpp de strizh-hy-retriever, un pequeno modelo de recuperacion (retrieval) para armenio desarrollado por AGmind. Con 28,57 millones de parametros y una dimension de embedding de 384, esta disenado para generar embeddings de frases y pasajes orientados a busqueda semantica y pipelines RAG, incluyendo la capacidad de entender armenio escrito con letras latinas (transliteracion).

El modelo resuelve el problema de la busqueda semantica en armenio, un idioma con poca cobertura en los modelos de embeddings multilingues habituales. Al estar distribuido en GGUF, puede ejecutarse en CPU con llama.cpp mediante el servidor de embeddings, lo que facilita su despliegue en entornos sin GPU. Es relevante ahora porque combina un tamano muy reducido (el fichero Q8_0 ocupa 32 MB) con un rendimiento competitivo en tareas de recuperacion en armenio.

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados, salvo que se trata de un modelo base del que se derivan estas cuantizaciones y que lee un maximo de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo BERT con tokenizador de XLM-RoBERTa segun notas del conversor) |
| Parametros totales | 28.574.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Q8_0, F16 |
| Idiomas soportados | armenio (hy), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

Los metadatos del Hub indican 28.574.208 parametros y el repositorio ocupa 0,1 GB. La model card no detalla la arquitectura del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Las notas del conversor mencionan que el modelo base es un BERT con el tokenizador de XLM-RoBERTa, pero no se ofrece informacion adicional oficial.

Se sabe que el modelo original esta pensado para recuperacion en armenio y que tambien comprende armenio escrito en letras latinas. Las comparaciones de rendimiento se realizaron sobre el conjunto Belebele (488 pasajes no usados en entrenamiento). No hay informacion sobre innovaciones tecnicas, decodificacion especulativa ni tecnicas de attention lineal.

## Capacidades

- Generacion de embeddings para similitud semantica y recuperacion (pipeline sentence-similarity).
- Busqueda de pasajes relevantes para una consulta dada (task de retrieval).
- Comprension de armenio en alfabeto armenio y en transliteracion latina.
- Soporte de prefijos explicitos `query: ` y `passage: ` para distinguir consultas y documentos.
- Pooling de medias incluido en el fichero GGUF (no requiere flag adicional).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en sitios web armenios: indexar documentos y recuperar pasajes relevantes para consultas en armenio o transliteradas, aprovechando la ventana de 512 tokens para fragmentar articulos.
- Pipelines RAG en armenio: generar embeddings de chunks de documentacion para alimentar un sistema de recuperacion aumentada, con despliegue en CPU mediante llama-server.
- Atencion al cliente bilingue armenio-ruso: emparejar preguntas de usuarios con respuestas de una base de conocimiento, incluyendo consultas escritas en letras latinas.
- Deteccion de duplicados y agrupamiento de documentos: calcular similitud coseno entre embeddings para deduplicar corpus armenios.
- Busqueda en bases de conocimiento internas de organizaciones armenias: el reducido tamano del fichero (32 MB en Q8_0) facilita desplegar el servicio en servidores modestos.
- Sistemas de recomendacion de contenido: representar articulos o productos en espacio vectorial de 384 dimensiones para similitud y recuperacion.
- Evaluacion y prototipado de sistemas de IR en armenio: usar el modelo como baseline ligero en experimentos de recuperacion.

## Benchmarks y rendimiento

Resultados de recuperacion sobre Belebele (488 pasajes, no usados en entrenamiento), medidos en procesador con llama.cpp (`1f1e6cb`, 26 de diciembre de 2026). La metrica es el numero de preguntas (de 900) en las que el pasaje correcto queda en primera posicion:

| Fichero | Tamano | Preguntas en armenio (letras armenias) | Las mismas en letras latinas |
|---|---:|---:|---:|
| strizh-hy-retriever.Q8_0.gguf | 32 MB | 595 | 434 |
| strizh-hy-retriever.F16.gguf | 59 MB | 595 | 432 |
| Pesos originales | 57 MB | 595 | 433 |

La similitud coseno minima entre un vector del fichero y el original, sobre todas las preguntas y pasajes, redondea a 1.0000 para F16 y a 0.9996 para Q8_0. En GPU, los pesos originales obtuvieron 596 y 433 (los porcentajes de la model card principal provienen de esa ejecucion).

No se han publicado resultados de benchmarks de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero Q8_0 ocupa 32 MB y F16 59 MB, por lo que cabe en practicamente cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~100 MB de memoria libre; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquiera (GTX, RTX, integradas con suficiente memoria).
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding`), y cualquier runtime compatible con GGUF que soporte embeddings.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; las mediciones descritas se hicieron en CPU con llama.cpp, pero sin cifras de latencia.

Configuracion de ejemplo proporcionada por el autor:

```bash
llama-server -m strizh-hy-retriever.Q8_0.gguf --embedding -c 4096 -b 4096 -ub 4096 -np 8 --port 8080
```

Con `-c 4096 -np 8` cada una de las ocho peticiones paralelas dispone de sus 512 tokens. Es necesario anadir manualmente los prefijos `query: ` y `passage: ` con espacio; llama.cpp no los inserta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strizh-hy-retriever-GGUF | 28,57 M | 512 | hy, ru | MIT | GGUF en Hugging Face |
| bge-m3 | no disponible en la info | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones con bge-m3 en la tarjeta principal, pero no se incluyen sus cifras en la informacion proporcionada. No hay datos de otros modelos comparables.

## Limitaciones y advertencias

- La ventana de contexto esta limitada a 512 tokens; llama.cpp rechaza textos mas largos, por lo que es necesario dividir los documentos en pasajes.
- Es necesario escribir manualmente los prefijos `query: ` y `passage: `; llama.cpp no los aniade automaticamente.
- El rendimiento en consultas transliteradas a letras latinas es notablemente inferior al de consultas en alfabeto armenio (434 frente a 595 aciertos top-1).
- La model card indica que el modelo es mas debil que bge-m3 en algunos aspectos; los detalles estan en la tarjeta principal, no disponible aqui.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluacion en ruso pese a declarar soporte de ruso en metadatos.
- Advertencia tecnica del autor: al convertir manualmente con el conversor de llama.cpp (build `1f1e6cb`), el modelo BERT con tokenizador de XLM-RoBERTa solo se reconoce bajo el nombre `XLMRobertaModel`; con `pad_token_id` 0 se elimina una fila de la tabla de posiciones sin error pero generando vectores ligeramente incorrectos. La solucion en llama.cpp (PR 35696) seguia abierta el 26 de diciembre de 2026.
- El modelo base del que se derivan los ficheros GGUF y el tamano de repo es muy reducido; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin comunidad de validacion.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AGmind/strizh-hy-retriever-GGUF
- Modelo base: https://huggingface.co/AGmind/strizh-hy-retriever
- Informe de AGmind (ruso): https://agmind.ai/ru/reports/armenian-embedding-model/
- Informe sobre GGUF de multilingual-e5-small: https://agmind.ai/reports/multilingual-e5-small-gguf-llama-cpp/
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de fix en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35696
- Script to_gguf.py: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/to_gguf.py
- Script check_gguf.py: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/check_gguf.py
- Modelo ruso relacionado: https://huggingface.co/AGmind/strizh-ru-retriever-GGUF
- Web de AGmind: https://agmind.ai
