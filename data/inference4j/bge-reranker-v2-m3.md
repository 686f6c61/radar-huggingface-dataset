# inference4j/bge-reranker-v2-m3

## Resumen

bge-reranker-v2-m3 es un cross-encoder multilingue desarrollado originalmente por BAAI que puntua la relevancia de un pasaje respecto a una consulta. A diferencia de los modelos de embeddings bi-encoder, procesa conjuntamente consulta y pasaje a traves de una arquitectura XLM-RoBERTa large (24 capas, dimension oculta 1024, 568 millones de parametros) e inicializada a partir de bge-m3, devolviendo un logit de relevancia que puede normalizarse con sigmoid al rango [0, 1].

El repositorio que nos ocupa, inference4j/bge-reranker-v2-m3, es un espejo del export ONNX int8 de onnx-community, pensado para su uso con inference4j, una libreria de inferencia para Java. No introduce cambios respecto al grafo original: aplica cuantizacion dinamica simetrica per-channel de pesos a int8, mantiene entradas y salidas en float32 y ocupa 571 MB en un unico fichero `model.onnx`.

Su relevancia practica esta en el reordenamiento (reranking) de resultados de busqueda: se usa como segunda etapa tras una recuperacion vectorial o lexica para mejorar la precision de sistemas RAG y motores de busqueda. La licencia Apache 2.0 y el formato ONNX lo hacen desplegable en entornos JVM sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForSequenceClassification (cross-encoder), 24 capas, hidden 1024 |
| Parametros totales | 568 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por par (posiciones hasta 8192) |
| Tipos de cuantizacion | int8 (dinamica, simetrica per-channel); existe variante fp16 de 1,14 GB |
| Idiomas soportados | multilingue (vocabulario XLM-RoBERTa de 250.002 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, int8, unico fichero) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder XLM-RoBERTa large con una cabeza de clasificacion de secuencia que produce un unico logit de relevancia por par (consulta, pasaje). La entrada se construye como par de secuencias con la plantilla `<s> query </s></s> passage </s>` (ids `[0, query..., 2, 2, passage..., 2]`), sin `token_type_ids`. La salida es `logits` de forma `[batch, 1]` en float32; la puntuacion final recomendada es `sigmoid(logit)`.

Segun la model card original de BAAI, los rerankers v2 se entrenaron sobre una mezcla de datasets multilingues que incluye bge-m3-data, los datos de entrenamiento de Quora y FEVER, entre otros, partiendo de la inicializacion de bge-m3. La version publicada aqui aplica cuantizacion dinamica int8 sobre el export de onnx-community: pesos int8 simetricos per-channel con activaciones cuantizadas por lote. La concordancia con el modelo fp32 en PyTorch es alta: diferencia maxima de logit 0,41 (media 0,13), diferencia maxima de score 0,027 y el mismo ranking para toda consulta, aunque un logit puede desplazarse hasta ~0,4 en funcion del padding del lote.

## Capacidades

- Puntuacion de relevancia consulta-pasaje mediante cross-encoder (text classification).
- Reordenamiento de resultados de recuperacion en pipelines de busqueda y RAG.
- Soporte multilingue gracias al vocabulario XLM-RoBERTa (250.002 tokens).
- Salida calibrada a [0, 1] mediante sigmoid, adecuada para umbrales.
- Inferencia en JVM a traves de inference4j (`BgeSearchReranker`).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de scoring.

## Casos de uso

- Reranking en sistemas RAG: tras recuperar los N candidatos mas similares con un bi-encoder, el cross-encoder reordena esos pasajes por relevancia real antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial sobre documentacion interna: se usa como segunda etapa sobre indices vectoriales o Elasticsearch para afinar el orden de resultados en corpus multilingues.
- Atencion al cliente con base de conocimiento: seleccionar el articulo mas relevante entre los recuperados para responder consultas frecuentes con contexto acotado a 512 tokens por par.
- Filtrado de pares en pipelines de datos: puntuar pares pregunta-respuesta o consulta-documento para descartar muestras de baja relevancia antes de entrenar otros modelos.
- Deduplicacion semantica y control de calidad: asignar scores de relevancia a pares candidatos para umbralizar coincidencias en tareas de curacion de datos.
- Integracion en aplicaciones Java: al ser un grafo ONNX con libreria de inferencia nativa para JVM, permite anadir reranking a servicios Spring o similares sin desplegar un stack Python.
- Evaluacion de recuperadores: medir la calidad de un sistema de recuperacion comparando el ranking previo y el posterior al reranking sobre un conjunto de consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la concordancia con el modelo fp32: diferencia maxima de logit 0,41 (media 0,13), diferencia maxima de score 0,027 y ranking identico en todas las consultas evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 571 MB para los pesos int8; con activaciones y overhead de runtime, entorno a 1-2 GB en funcion del tamano de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para alto throughput; RTX 4090 sobrada para el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: inference4j (JVM, ONNX Runtime), ONNX Runtime nativo, Text Embeddings Inference (tag compatible), y conversion a otros runtimes ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un cross-encoder de 568M parametros, la latencia escala linealmente con el numero de pares a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-reranker-v2-m3 (este, int8 ONNX) | 568M | 512 tokens/par | Cross-encoder | Apache 2.0 | ONNX, JVM via inference4j |
| bge-reranker-v2-m3 (BAAI, fp32 PyTorch) | 568M | 512 tokens/par | Cross-encoder | Apache 2.0 | PyTorch, safetensors |
| bge-reranker-v2-m3-fp16 (inference4j) | 568M | 512 tokens/par | Cross-encoder | Apache 2.0 | ONNX fp16 (1,14 GB) |
| bge-m3 (BAAI) | 568M | hasta 8192 tokens | Bi-encoder (embeddings) | Apache 2.0 | PyTorch, ONNX |

Los datos de rendimiento comparativo entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Longitud maxima practica de 512 tokens por par: pasajes mas largos deben truncarse (la model card indica truncar el pasaje primero), lo que puede perder informacion relevante.
- La cuantizacion int8 introduce desviaciones de hasta ~0,4 en el logit segun el padding del lote; para umbrales muy ajustados conviene usar la variante fp16 o fp32.
- Es un modelo de scoring, no generativo: no produce texto ni razona; su utilidad depende de la calidad de los candidatos recuperados en la primera etapa.
- Riesgo de sesgos heredados de los datos de entrenamiento (bge-m3-data, Quora, FEVER) y del vocabulario XLM-RoBERTa; no se documentan evaluaciones de sesgo en la informacion disponible.
- Aunque es multilingue, el rendimiento por idioma no esta cuantificado en la model card; conviene validar en el idioma objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el repo es un espejo de un export de terceros (onnx-community); conviene conservar la atribucion a BAAI y onnx-community.
- Repositorio con muy pocas descargas (18) y sin likes: no hay evidencia de comunidad amplia que valide el espejo; para produccion es preferible referenciar el export original de onnx-community.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inference4j/bge-reranker-v2-m3
- Variante fp16: https://huggingface.co/inference4j/bge-reranker-v2-m3-fp16
- Modelo original BAAI: https://huggingface.co/BAAI/bge-m3 (y https://huggingface.co/BAAI/bge-reranker-v2-m3)
- Export ONNX original: https://huggingface.co/onnx-community/bge-reranker-v2-m3-ONNX
- Libreria inference4j: https://github.com/inference4j/inference4j
- FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Dataset bge-m3-data: https://huggingface.co/datasets/Shitao/bge-m3-data
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
