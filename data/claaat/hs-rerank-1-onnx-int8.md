# claaat/hs-rerank-1-onnx-int8

## Resumen

`hs-rerank-1-onnx-int8` es una versión cuantizada a INT8 completa del modelo de reranking `hindsight-ai/hs-rerank-1`, publicada por el usuario `claaat`. Se trata de un cross-encoder multilingüe basado en ModernBERT que recibe una consulta y una lista de textos candidatos y devuelve una puntuación de relevancia para cada par, ordenándolos de mayor a menor adecuación. Su función principal es la segunda etapa de pipelines de recuperación aumentada por generación (RAG): filtrar y reordenar los fragmentos recuperados por un buscador vectorial o léxico antes de pasárselos al modelo generador.

La diferencia respecto al original es que, mientras el archivo ONNX original solo cuantizaba a 8 bits la tabla de embeddings, esta versión aplica INT8 a la mayoría de los pesos restantes, reduciendo el tamaño del archivo de 161 MB a 114 MB (un 29 % menos) con una pérdida de calidad del 0,3 % (nDCG@10 de 0,762 frente a 0,764 en una prueba de 840 consultas MIRACL en 7 idiomas).

Su relevancia práctica radica en que permite ejecutar reranking multilingüe de calidad prácticamente idéntica al original directamente en CPU, sin GPU, mediante ONNX Runtime, Sentence Transformers vía backend ONNX o transformers.js en el navegador, con licencia MIT y soporte para 8 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cross-encoder de clasificación de pares |
| Parámetros totales | No disponible (tamaño de archivo ONNX INT8: 114 MB; original PyTorch: 228 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (pregunta + texto + 3 tokens especiales) |
| Tipos de cuantización | INT8 (mayoría de pesos en 8 bits, incluida la tabla de embeddings) |
| Idiomas soportados | Inglés, español, francés, alemán, portugués, japonés, coreano y chino |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`) |
| Pipeline | text-ranking |
| Librería | sentence-transformers |
| Modelo base | hindsight-ai/hs-rerank-1 (cuantizado) |
| Ejecución sin código remoto | Sí |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT que procesa conjuntamente la consulta y el documento como un único par tokenizado, produciendo un logit de relevancia. Al ser una versión cuantizada del original `hindsight-ai/hs-rerank-1`, la arquitectura y el entrenamiento del modelo base se mantienen; esta publicación solo aplica cuantización INT8 sobre los pesos exportados a ONNX.

Según la model card, el procedimiento de cuantización va más allá del archivo ONNX del autor original, donde únicamente la tabla de palabras (embeddings) estaba en 8 bits; aquí la mayoría de los tensores restantes también se almacenan en 8 bits. El modelo conserva el nombre de archivo `onnx/model.onnx` para que sea un reemplazo directo del original cambiando solo el identificador del modelo en Sentence Transformers. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reranking de pares consulta-documento: devuelve una puntuación de relevancia por cada texto candidato.
- Ordenación de resultados de búsqueda: coloca primero los textos que mejor responden a la pregunta.
- Multilingüe en 8 idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino, con evaluación por idioma en MIRACL.
- Uso dentro de pipelines RAG como etapa de reordenación tras la recuperación.
- Compatible con Sentence Transformers (backend ONNX), ONNX Runtime en Python puro sin PyTorch y transformers.js para JavaScript/navegador.
- Compatible con text-embeddings-inference y endpoints compatibles (según tags del repositorio).
- Ejecución en CPU con ONNX Runtime, con proveedor `CPUExecutionProvider`.

## Casos de uso

- RAG en atención al cliente: tras recuperar 20-50 fragmentos de una base documental con un buscador vectorial, el modelo reordena los mejores para que el generador reciba solo los 3-5 más relevantes, reduciendo contexto irrelevante y alucinaciones.
- Búsqueda documental en intranet corporativa: reordenar resultados de búsqueda en español, inglés o francés para que el empleado vea primero el documento que responde a su consulta.
- Despliegue en CPU sin GPU: adecuado para servicios modestos donde no hay GPU disponible, ya que 114 MB en INT8 permiten ejecución en CPU con ONNX Runtime a latencias manejables para lotes pequeños.
- Reordenación en el navegador con transformers.js: portales o extensiones que ejecutan búsqueda semántica local sin enviar datos a servidores, con carga de un archivo INT8 de 114 MB.
- Filtrado previo a la generación en sistemas de preguntas y respuestas sobre Wikipedia u otras fuentes abiertas multilingües, donde la evaluación del modelo se ha validado con MIRACL (840 consultas, 40 pasajes por consulta).
- Clasificación de relevancia en pipelines de ingestión de datos: ordenar candidatos similares antes de seleccionar qué pasa a la siguiente etapa del sistema.

## Benchmarks y rendimiento

La model card presenta una evaluación en 840 consultas de MIRACL en 7 idiomas, ordenando 40 pasajes de Wikipedia por consulta, con nDCG@10 como métrica:

| Modelo | Tamaño | Calidad (nDCG@10) | Calidad conservada |
|---|---|---|---|
| Este modelo (ONNX INT8) | 114 MB | 0,762 | 99,7 % |
| ONNX del original | 161 MB | 0,764 | 100,0 % |
| Original (PyTorch) | 228 MB | 0,764 | 100 % |

No se han publicado resultados del modelo en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible; como reranker, no aplican de forma directa.

## Requisitos de hardware

- Inferencia en CPU: es el rasgo principal de este modelo; no requiere GPU, con ONNX Runtime usando `CPUExecutionProvider`.
- VRAM estimada: no aplica en ejecución en CPU; en caso de ejecutarse con aceleración, 114 MB de pesos INT8 permiten inferencia en cualquier GPU con unos cientos de MB de memoria libre.
- GPU recomendadas: no son necesarias; el modelo cabe y funciona en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) si se desea aceleración.
- Opciones de despliegue: Sentence Transformers con backend ONNX, ONNX Runtime en Python sin PyTorch, transformers.js para JavaScript, y text-embeddings-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponible en la información proporcionada; la puntuación en el archivo de ejemplo muestra valores en escala [0,1] para Sentence Transformers (1,00, 0,60, 0,01, 0,01) y logits sin normalizar para ONNX Runtime y transformers.js (6,88, 0,42, -4,83, -5,27).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `claaat/hs-rerank-1-onnx-int8` | 114 MB (INT8 ONNX) | 512 tokens | MIT | Hugging Face |
| `hindsight-ai/hs-rerank-1` (PyTorch) | 228 MB | 512 tokens | MIT | Hugging Face |
| `hindsight-ai/hs-rerank-1` (ONNX original) | 161 MB | 512 tokens | MIT | Hugging Face |

No se han facilitado otros modelos comparables de la misma categoría (cross-encoder multilingüe de reranking) en la información disponible.

## Limitaciones y advertencias

- La ventana de contexto es de 512 tokens en total: la pregunta, el texto candidato y 3 tokens especiales. Los textos largos deben truncarse; el ejemplo en JavaScript muestra cómo recortar el texto según el espacio disponible (509 tokens menos la longitud de la pregunta).
- Las puntuaciones de Sentence Transformers van entre 0 y 1, mientras que ONNX Runtime y transformers.js devuelven logits sin normalizar que pueden ser negativos; solo son comparables entre textos de la misma pregunta.
- Al tratarse de un cross-encoder, la inferencia se hace par a par consulta-documento, por lo que el coste crece linealmente con el número de candidatos a reordenar.
- Es una cuantización INT8: aunque conserva el 99,7 % de la calidad del original en la evaluación MIRACL, puede haber pequeñas diferencias en dominios no evaluados.
- La evaluación solo cubre 840 consultas de MIRACL en 7 idiomas; no hay datos de rendimiento en otros dominios como código, documentación técnica o conversaciones.
- El modelo no genera texto ni razona; su única salida es una puntuación de relevancia por par.
- Licencia MIT: permite uso comercial, modificación y redistribución con la atribución y el texto de licencia incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027, por lo que no tiene historial de uso en producción verificado.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/hs-rerank-1-onnx-int8
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1
