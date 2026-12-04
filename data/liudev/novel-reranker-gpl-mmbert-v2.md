# liudev/novel-reranker-gpl-mmbert-v2

## Resumen

novel-reranker-gpl-mmbert-v2 es un modelo de reranking (cross-encoder) desarrollado por el usuario liudev y publicado en Hugging Face. Se trata de un fine-tuning de jhu-clsp/mmBERT-base, un transformer encoder de tipo ModernBERT multilingue, especializado en puntuar pares de textos (consulta, documento) para tareas de recuperacion y reordenacion semantica. El modelo resuelve el problema del reranking en pipelines de busqueda: dado un conjunto de candidatos recuperados por un retriever, asigna una puntuacion de relevancia mas precisa que la similitud vectorial.

El modelo tiene 307.531.009 parametros (aproximadamente 307 millones), una longitud maxima de secuencia de 512 tokens y una unica etiqueta de salida. Su nombre y los ejemplos de la model card indican que esta orientado a la reordenacion de resenas o resumenes de novelas web en chino, aunque la arquitectura subyacente es multilingue por herencia de mmBERT.

Es relevante por su caracter practico: se integra directamente con la libreria sentence-transformers mediante la clase CrossEncoder, expone la API `predict` y `rank`, y esta entrenado sobre un dataset de 439.905 muestras con la funcion de perdida PreTokenizedMarginMSELoss, lo que lo hace util para sistemas de busqueda en dominios de contenido narrativo y recomendacion textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBertForSequenceClassification (transformer encoder) |
| Parametros totales | 307.531.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponibles (modelo base mmBERT es multilingue; el fine-tuning parece orientado a chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Etiquetas de salida | 1 (score de relevancia) |
| Funcion de perdida de entrenamiento | PreTokenizedMarginMSELoss |
| Tamano del dataset de entrenamiento | 439.905 muestras |
| Tamano del repositorio | 105,2 GB |
| Descargas | 559 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT con atencion lineal y mecanismos de eficiencia para secuencias largas. La cabeza de clasificacion es una capa de sequence-classification que produce un unico logit por par (query, documento), interpretado como puntuacion de relevancia. La arquitectura declarada en la model card es `ModernBertForSequenceClassification` con tarea `sequence-classification` y salida `scores`.

El entrenamiento se realizo con la libreria sentence-transformers sobre un dataset de 439.905 muestras con columnas `query`, `positive`, `negative` y `label` (valores float, con un rango observado en las primeras 100 muestras de 0,7 a aproximadamente 9). Las consultas son cortas (media de 12,64 tokens, maximo 18), mientras que los positivos son mas largos (media de 60,7 tokens, maximo 189) y los negativos mas cortos (media de 56,85 tokens, maximo 83). La funcion de perdida PreTokenizedMarginMSELoss indica un entrenamiento con margenes supervisados sobre pares pre-tokenizados, tipico de rerankers de alta calidad. No se documentan fases de RLHF ni DPO, ni la composicion exacta del corpus mas alla de las estadisticas mostradas.

## Capacidades

- Puntuacion de relevancia para pares de textos (query, documento) mediante cross-encoding.
- Reranking de listas de candidatos: la API `rank` ordena documentos por relevancia respecto a una consulta.
- Busqueda semantica de dos etapas: recuperacion con embeddings y reordenacion con este cross-encoder.
- Procesamiento de textos en chino (los ejemplos de la model card estan en chino y orientados a resumenes de novelas).
- Soporte multilingue potencial heredado del modelo base mmBERT, aunque no confirmado para este fine-tuning.
- Integracion nativa con sentence-transformers y con text-embeddings-inference (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de ranking.

## Casos de uso

- Reranking en motores de busqueda de contenido narrativo: dado un conjunto de resumenes de novelas recuperados por un retriever vectorial, el modelo reordena los candidatos segun su relevancia respecto a la consulta del usuario, mejorando la precision en la primera pagina de resultados.
- Sistemas de recomendacion de lectura: a partir de una descripcion de gustos del usuario (consulta corta), el modelo puntua resumenes de novelas y selecciona las mas afines, aprovechando su entrenamiento especifico sobre pares query-resumen.
- Busqueda semantica en bases de conocimiento de ficcion: integrado como segunda etapa tras un indice de embeddings, permite localizar tramas, personajes o arcos argumentales concretos dentro de catalogos extensos.
- Moderacion y deduplicacion de contenido: el cross-encoder puede puntuar la similitud entre pares de textos para detectar duplicados o contenido casi identico en repositorios de resenas y resumenes.
- Evaluacion de calidad de resumenes automaticos: comparando un resumen generado con la consulta o el texto de referencia, la puntuacion del modelo sirve como metrica auxiliar de relevancia.
- Clasificacion de pares en pipelines de anotacion: con una unica etiqueta de salida, el modelo puede umbralizarse para decidir si un documento es relevante para una consulta, alimentando sistemas de filtrado previo.
- Integracion en APIs de inferencia: gracias a la compatibilidad con text-embeddings-inference, puede desplegarse como endpoint de reranking en infraestructuras de serving estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6 GB para los pesos (307 M de parametros), mas overhead de activaciones y batch; en la practica, menos de 2 GB para batches moderados.
- VRAM estimada en FP32: aproximadamente 1,2 GB solo para pesos.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas de VRAM.
- GPU recomendadas para produccion: A10, L4, A100 o H100 para alto throughput con batches grandes; para uso individual, cualquier GPU consumer moderna es suficiente.
- Despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference, y potencialmente ONNX o TensorRT para optimizacion. No se documenta soporte nativo de vLLM ni llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; con 512 tokens de contexto y 307 M de parametros, se espera latencia de milisegundos por par en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liudev/novel-reranker-gpl-mmbert-v2 | 307 M | 512 tokens | Reranking cross-encoder | no disponible | Hugging Face |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | Reranking cross-encoder | MIT | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens | Reranking cross-encoder | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (modelo base) | ~307 M | 8192 tokens (tipico en ModernBERT) | Encoder multilingue | no disponible | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- Los idiomas soportados no estan documentados; aunque el modelo base mmBERT es multilingue, el fine-tuning parece centrado en chino y su rendimiento en castellano es incierto.
- La longitud de contexto esta limitada a 512 tokens, insuficiente para documentos largos; los textos deben truncarse o dividirse.
- El modelo esta entrenado sobre resumenes de novelas; su rendimiento en otros dominios (legal, medico, tecnico) puede degradarse notablemente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en la puntuacion de relevancia cuando los textos comparten vocabulario superficial.
- Sesgos potenciales heredados del corpus de entrenamiento (genero, cultura, tematicas de ficcion china) no documentados.
- El tamano del repositorio (105,2 GB) sugiere la presencia de artefactos de entrenamiento (checkpoints, tensorboard) ademas de los pesos finales; conviene descargar solo los archivos safetensors necesarios.
- No es un modelo generativo: no debe emplearse para tareas de generacion, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/liudev/novel-reranker-gpl-mmbert-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Documentacion de Sentence Transformers: https://sbert.net
- Documentacion de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Cross Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=cross-encoder
- Paper de referencia (arXiv 1908.10084): https://arxiv.org/abs/1908.10084
