# altslate/indic-rerank-small

## Resumen

indic-rerank-small es un modelo de reranking (cross-encoder) de 140 millones de parametros desarrollado por altslate, disenado especificamente para busqueda en lenguas indias. Su particularidad principal es que maneja consultas escritas en alfabeto latino (romanizado, estilo hinglish) contra pasajes en escritura nativa, algo que los rerankers multilingues convencionales no resuelven bien. Se obtiene por destilacion de BAAI/bge-reranker-v2-m3 (568M) sobre la arquitectura jhu-clsp/mmBERT-small, lo que reduce el coste de inferencia a menos de la cuarta parte de parametros.

El modelo resuelve la segunda etapa de un pipeline de recuperacion de informacion: recibe una consulta y un conjunto de pasajes candidatos de un retriever de primera fase (BM25 o un modelo de embeddings como altslate/indic-embed-small) y devuelve una puntuacion de relevancia por par. Esta entrenado y evaluado en hindi, bengali y telugu (las lenguas indias presentes en MIRACL) ademas de ingles, con una ventana de 384 tokens por par consulta-pasaje.

La version v2, publicada el 26 de noviembre de 2026, incorpora datos de entrenamiento en ingles y mejora tanto el rendimiento en ingles (nDCG@10 de 0,645 a 0,693) como ligeramente en las tres lenguas indias. Es relevante ahora porque cubre un hueco practico en busqueda para el mercado indio, donde las consultas se teclean frecuentemente en caracteres latinos aunque el corpus este en escritura devanagari, bengali o telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, mmBERT-small) como cross-encoder de clasificacion de pares |
| Parametros totales | 140.641.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens por par (truncacion solo en el pasaje) |
| Tipos de cuantizacion | fp32 y fp16 en ONNX; no hay int8 (la cuantizacion dinamica degradaba demasiado el rendimiento romanizado) |
| Idiomas soportados | hindi (hi), bengali (bn), telugu (te), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y fp16), compatible con transformers.js |
| Modelo base | jhu-clsp/mmBERT-small |
| Funcion de salida | logits con sigmoide aplicado (rango 0-1) |
| Libreria | sentence-transformers (probado con 5.1.2 y 6.3.0) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en mmBERT-small, un encoder tipo ModernBERT de 140M de parametros. El modelo recibe pares (consulta, pasaje) concatenados y produce un unico logit de relevancia por par, al que se aplica una sigmoide para obtener una puntuacion entre 0 y 1. La tokenizacion usa `truncation="only_second"` con `max_length=384`, de modo que la consulta nunca se trunca y el recorte afecta solo al pasaje.

El entrenamiento es una destilacion de BAAI/bge-reranker-v2-m3 (568M) sobre la arquitectura pequena. El profesor no sabe manejar consultas romanizadas, por lo que el proceso de destilacion ensena explicitamente al alumno a asignar a una consulta romanizada las mismas puntuaciones que el profesor daria a la consulta en escritura nativa. Los datos de entrenamiento son pares del mismo idioma (consulta y pasaje en la misma lengua), y las consultas romanizadas se generan con un romanizador basado en diccionario y reglas. La version v2 anade datos en ingles. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, ni si se empleo RLHF o DPO (no aplicable en un reranker).

## Capacidades

- Reranking de pasajes para busqueda: asigna una puntuacion de relevancia (0-1) a cada par consulta-pasaje.
- Manejo de consultas romanizadas: acepta consultas en alfabeto latino (hinglish, transliteracion) contra pasajes en escritura nativa del mismo idioma.
- Multilingue en cuatro lenguas: hindi, bengali, telugu e ingles.
- Integracion con sentence-transformers mediante `CrossEncoder` y el metodo `rank`.
- Inferencia en navegador y Node.js via transformers.js y ONNX (fp32 y fp16).
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador de pares puro.

## Casos de uso

- Busqueda web en hindi con teclado latino: un usuario teclea "bharat mein kitne rajya hain" y el sistema recupera pasajes en devanagari; el reranker puntua la relevancia aunque la consulta no este en escritura nativa, algo que el profesor bge-reranker-v2-m3 no resuelve (0,560 frente a 0,772 en nDCG@10 romanizado).
- Segunda fase de un pipeline RAG en lenguas indias: tras un retriever denso como indic-embed-small o BM25, el cross-encoder reordena los 50-100 candidatos antes de pasarlos al generador, mejorando la precision del contexto inyectado.
- Atencion al cliente en India: consultas frecuentes escritas en hinglish contra una base de conocimiento en hindi o bengali; el modelo puntua respuestas candidatas y permite seleccionar la mas relevante para el agente o el bot.
- Busqueda en comercio electronico: consultas transliteradas ("sasta mobile phone") contra catalogos en escritura nativa, reordenando los resultados del motor de busqueda interno.
- Moderacion y clasificacion de pares consulta-documento: el modelo puede reutilizarse como clasificador binario de relevancia en tareas de curacion de datos o filtrado de FAQ.
- Despliegue en el navegador: gracias al ONNX fp16 (282 MB) y transformers.js, se puede ejecutar reranking en cliente sin enviar consultas a un servidor, util para aplicaciones de privacidad.
- Evaluacion de sistemas de recuperacion: como referencia para medir la calidad de un retriever de primera fase sobre MIRACL en hindi, bengali y telugu.

## Benchmarks y rendimiento

Resultados sobre mteb/MIRACLReranking (consultas dev de MIRACL, 350 por idioma, 100 candidatos por consulta, metrica nDCG@10):

| Modelo | Parametros | Nativo (hi / bn / te) | Romanizado (hi / bn / te) | Ingles |
|---|---|---|---|---|
| altslate/indic-rerank-small (v2) | 140M | 0,813 (0,696 / 0,819 / 0,924) | 0,772 (0,624 / 0,777 / 0,914) | 0,693 |
| version anterior (v1) | 140M | 0,806 (0,693 / 0,811 / 0,914) | 0,756 (0,614 / 0,763 / 0,892) | 0,645 |
| BAAI/bge-reranker-v2-m3 (profesor) | 568M | 0,857 (0,754 / 0,859 / 0,958) | 0,560 (0,483 / 0,503 / 0,695) | 0,746 |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | 0,774 (0,676 / 0,754 / 0,892) | 0,264 (0,175 / 0,189 / 0,429) | 0,680 |
| sin reranking (orden original) | - | 0,565 | 0,565 | 0,420 |

Notas: las consultas romanizadas se generaron con el mismo romanizador usado en entrenamiento (semilla distinta), lo que favorece al modelo; no hay consultas romanizadas humanas para evaluar. En telugu la perdida por romanizacion es minima (0,914 frente a 0,924); en hindi es la mayor (0,624 frente a 0,696). En ingles queda ligeramente por encima de mMiniLM (0,693 frente a 0,680) y por debajo del profesor (0,746).

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 para inferencia (140M parametros); en fp32, alrededor de 600 MB de pesos mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos con poca memoria; el ONNX fp16 de 282 MB permite ejecucion en navegador.
- Opciones de despliegue: sentence-transformers, transformers (AutoModelForSequenceClassification), ONNX Runtime, transformers.js, Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Throughput: no se han publicado cifras de latencia o throughput en la informacion disponible; para referencia, el tamano del modelo y la ventana de 384 tokens sugieren un coste por par muy inferior al del profesor de 568M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Romanizado (hi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-rerank-small | 140M | 384 | 0,624 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| BAAI/bge-reranker-v2-m3 | 568M | 8192 (tipico) | 0,483 | MIT (no confirmado en la informacion) | Hugging Face |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | 512 | 0,175 | Apache 2.0 (no confirmado en la informacion) | Hugging Face |

El modelo destaca por su manejo del romanizado (0,624 en hindi frente a 0,483 del profesor y 0,175 de mMiniLM) y por su reducido tamano. Frente al profesor pierde entre 3 y 6 puntos de nDCG@10 en escritura nativa (0,813 frente a 0,857 global), pero gana mas de 20 puntos en consultas romanizadas. Frente a mMiniLM gana en todas las metricas reportadas con solo 22M de parametros mas.

## Limitaciones y advertencias

- Consulta y pasaje deben estar en el mismo idioma: los pares entre lenguas distintas puntuan cerca de cero aunque el pasaje sea traduccion exacta de la respuesta. Para busqueda cross-lingue hay que usar los scores de un embedder multilingue como indic-embed-small.
- La evaluacion en romanizado usa un romanizador automatico, no consultas humanas; el rendimiento real con transliteraciones humanas puede diferir.
- En hindi la perdida por romanizacion es notable (0,624 frente a 0,696 nativo), por lo que conviene validar con datos propios.
- Solo cubre hindi, bengali, telugu e ingles; no hay soporte declarado para otras lenguas indias (tamil, marathi, gujarati, etc.).
- Ventana de 384 tokens por par: pasajes largos se truncan, lo que puede perder informacion relevante al final del documento.
- No hay cuantizacion int8 disponible; la version dinamica degradaba el rendimiento romanizado en hindi de 0,694 a 0,546.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si puede asignar puntuaciones altas a pasajes superficialmente similares; conviene calibrar el umbral de relevancia con datos propios.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la licencia del modelo base mmBERT-small para cumplimiento completo.
- El modelo se evaluo sobre MIRACL dev y se selecciono la mejor de dos versiones sobre ese conjunto, por lo que las cifras no son completamente limpias de sesgo de seleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-rerank-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Profesor de destilacion: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Embedder complementario: https://huggingface.co/altslate/indic-embed-small
- Baseline mMiniLM: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Dataset de evaluacion: https://huggingface.co/datasets/mteb/MIRACLReranking
