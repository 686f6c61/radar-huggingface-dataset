# hf-index-slots/distil-reranker-fr-es-r7291c8e2

## Resumen

Distil-reranker-fr-es es un modelo de reranking de tipo cross-encoder, desarrollado por el usuario hf-index-slots, obtenido mediante destilación de conocimiento (*knowledge distillation*) a partir del modelo base BAAI/bge-reranker-v2-m3. Su propósito es puntuar pares consulta-documento en motores de búsqueda sobre articulos de centros de ayuda, con soporte para consultas y documentos en frances y espanol, incluidos los casos cruzados (consulta en frances que recupera un articulo en espanol y viceversa).

La arquitectura es XLMRobertaForSequenceClassification reducida a 5 capas, con dimension oculta 256, 8 cabezas de atencion y dimension intermedia 1024, para un total de aproximadamente 13,1 millones de parametros (incluida la tabla de embeddings). El vocabulario procede de un SentencePiece de 35.000 tokens recortado a cobertura francesa y espanola, y la longitud maxima de secuencia es de 512 posiciones.

El modelo es relevante porque comprime un reranker multilingue grande (el profesor BAAI/bge-reranker-v2-m3) hasta un tamano de 0,1 GB apto para CPU, sin requerir `trust_remote_code` y con licencia MIT, lo que facilita su despliegue en entornos de bajo coste donde se prioriza baja latencia en busquedas internas bilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForSequenceClassification (cross-encoder), 5 capas, hidden 256, 8 cabezas, intermediate 1024 |
| Parametros totales | 13.106.689 (~13,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones maximas de secuencia |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | frances (fr), espanol (es) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 35.000 tokens derivado de SentencePiece, recortado a cobertura francesa y espanola |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Tamano del repositorio | 0,1 GB |
| Tamano maximo de lote recomendado en inferencia | batch size 32 (recomendado en la model card) |

## Arquitectura y entrenamiento

El modelo sigue el patron estandar de CrossEncoder de Sentence Transformers sobre la clase `XLMRobertaForSequenceClassification`. Se trata de una variante destilada del transformer XLM-RoBERTa con 5 capas, dimension oculta de 256, 8 cabezas de atencion e intermedia de 1024. El tokenizador es un SentencePiece de 35.000 tokens derivado del de XLM-RoBERTa pero recortado para cubrir solo frances y espanol, lo que reduce el tamano de la tabla de embeddings y, con ello, los parametros totales a unos 13,1 M. El limite de posiciones es de 512, adecuado para pares consulta-documento de articulos de ayuda.

El entrenamiento se realizo en dos fases documentadas. Primero, entrenamiento de modelo de lenguaje enmascarado (masked-LM pretraining) sobre texto en frances y espanol. Despues, destilacion de conocimiento del profesor BAAI/bge-reranker-v2-m3 mediante una combinacion de destilacion listwise y regresion sobre pares consulta-articulo, incluyendo pares del mismo idioma y cruzados (frances-espanol y espanol-frances). No se documenta el uso de RLHF ni DPO. El modelo no requiere `trust_remote_code` y se carga directamente con `CrossEncoder(repo)`.

## Capacidades

- Reranking de pares consulta-documento mediante puntuacion escalar; el usuario ordena candidatos por score descendente.
- Busqueda bilingue bloque frances-espanol: funciona con consultas en frances sobre documentos en espanol y al reves.
- Puntuacion de candidatos en lote (batch size 32 recomendado) con rendimiento apto para CPU.
- Integracion directa con la API `CrossEncoder` de `sentence-transformers`, sin codigo personalizado.
- Compatibilidad con pipelines de recuperacion en dos fases: un retriever (BM25, bi-encoder, etc.) obtiene candidatos y este modelo reordena.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio; es un modelo puramente de puntuacion/puntuacion cruzada.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- **Busqueda en centros de ayuda bilingues**: dado un retriever inicial que devuelva 50-100 articulos candidatos, este modelo reordena por relevancia para consultas en frances o espanol, incluyendo casos en los que la consulta y el articulo estan en idiomas distintos (por ejemplo, usuarios franceses buscando documentacion en espanol). Su contexto de 512 tokens es suficiente para el par consulta + titulo + cuerpo truncado.
- **Reranking de FAQ empresariales**: tras la recuperacion inicial de preguntas frecuentes, se puntuan los pares (pregunta del usuario, pregunta-respuesta de la FAQ) para colocar primero la respuesta correcta; al ser un cross-encoder, la puntuacion conjunta es mas precisa que la similitud coseno de un bi-encoder.
- **Despliegue en entornos de bajo coste o sin GPU**: con ~13 M de parametros y 0,1 GB de pesos, el modelo corre en CPU; la model card reporta "por encima de 8 pares/s a batch size 32 en una maquina de 2 nucleos", lo que permite procesar cientos de candidatos por consulta en decenas de milisegundos a segundos.
- **Filtrado previo a generacion aumentada (RAG)**: en un pipeline RAG con LLM generativo, este reranker actua como segunda etapa para seleccionar los 3-5 pasajes mas relevantes de un pool recuperado, reduciendo el ruido y las alucinaciones del generador.
- **Evaluacion y seleccion de respuestas en buscadores internos**: puntuar cada par (consulta, fragmento) para construir un ranking en herramientas de soporte, intranets o bases de conocimiento del producto.
- **Prototipado rapido de motores de busqueda franco-espanoles**: por su licencia MIT y su carga sin `trust_remote_code`, sirve como baseline ligero para experimentar con datasets propios antes de escalar a un reranker mayor.
- **Procesamiento por lotes offline de pares consulta-documento**: precomputar puntuaciones para la reordenacion de resultados historicos o para la generacion de conjuntos de entrenamiento en tareas de recuperacion bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un `model-index` con el nombre `distil-reranker-fr-es` pero la lista `results` esta vacia, por lo que no hay metricas publicadas de MMLU, HumanEval, GSM8K, MNLI, MIRACL ni ninguna otra.

Unico dato de rendimiento disponible: la model card afirma un throughput "por encima de 8 pares/s a batch size 32 en una maquina de 2 nucleos" (CPU).

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: ~13 M de parametros en float32 suponen aproximadamente 52 MB de pesos; en float16 ~26 MB. El repositorio ocupa 0,1 GB. Cualquier maquina moderna puede cargarlo en memoria.
- **GPU recomendadas**: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) aumentaria el throughput, pero no se documentan cifras.
- **Cabe en GPU consumer**: si; no es necesario dado el tamano.
- **Opciones de despliegue**: `sentence-transformers` (`CrossEncoder(repo)`), uso directo con `transformers`/`AutoModelForSequenceClassification`, y como etapa de reranking en frameworks de recuperacion (por ejemplo, `rank-bm25` + este cross-encoder). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un cross-encoder de clasificacion de pares).
- **Latencia y throughput estimados**: >8 pares/s en CPU de 2 nucleos a batch 32 (dato de la model card). Para GPU no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hf-index-slots/distil-reranker-fr-es-r7291c8e2 | ~13,1 M | 512 | fr, es | MIT | Cross-encoder destilado de bge-reranker-v2-m3; carga con CrossEncoder |
| BAAI/bge-reranker-v2-m3 (profesor) | 568 M (rango, segun documentacion publica del modelo) | 8192 | multilingue | MIT (segun licencia publicada) | Modelo de referencia multilingue; mayor calidad pero mucho mayor coste |
| BAAI/bge-reranker-base | ~278 M | 512 | multilingue | MIT | Reranker general multilingue no destilado a 13 M |
| mmarco-mMiniLMv2-L12-H384-v1 | ~118 M (MiniLM-L12) | 512 | multilingue | Apache-2.0 (segun publicacion del modelo) | Reranker multilingue de tamano medio, mas grande que el presente |

Nota: los datos de modelos comparables se ofrecen con caracter orientativo; no se dispone en la informacion proporcionada de benchmarks que permitan comparar directamente la calidad de este modelo destilado frente a los demas.

## Limitaciones y advertencias

- **Cobertura limitada de idiomas**: solo frances y espanol, tanto en pretraining como en destilacion; no debe usarse en otros idiomas.
- **Contexto corto (512 tokens)**: pares consulta + documento que excedan 512 posiciones deben truncarse; la informacion en la parte final del documento se pierde.
- **Riesgo de alucinacion**: no es un modelo generativo, pero puede puntuar de forma erronea cuando los documentos superan el contexto o estan fuera de su distribucion de entrenamiento (centros de ayuda); las puntuaciones no son probabilidades calibradas.
- **Sin benchmarks publicados**: no hay evaluacion cuantitativa (MIRACL, Mr. TyDi, BEIR, etc.) en la informacion disponible, por lo que la calidad debe validarse en el dominio del usuario.
- **Licencia MIT**: permite uso comercial sin restricciones relevantes; aun asi, conviene revisar la licencia del modelo base (BAAI/bge-reranker-v2-m3) para evitar dudas con obras derivadas.
- **Sesgos**: no se documentan evaluaciones de sesgo; al destilar de un modelo multilingue grande con datos web, puede heredar sesgos del profesor.
- **Caveat de produccion**: el rendimiento depende directamente del retriever inicial; si el pool de candidatos no contiene el documento relevante, el reranker no puede recuperarlo. Ademas, el modelo no ha publicado metricas, por lo que conviene medir ndcg@10, MRR o precision@k en datos propios.
- **Repositorio de bajo uso**: 0 descargas y 0 likes en el momento de la ficha; no existe evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/distil-reranker-fr-es-r7291c8e2
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Libreria CrossEncoder (sentence-transformers): https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
