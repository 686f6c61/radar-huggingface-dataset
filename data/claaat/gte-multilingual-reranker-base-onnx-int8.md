# claaat/gte-multilingual-reranker-base-onnx-int8

## Resumen

gte-multilingual-reranker-base-onnx-int8 es una versión cuantizada a INT8 en formato ONNX del modelo Alibaba-NLP/gte-multilingual-reranker-base, un cross-encoder multilingüe de reordenamiento (reranking) desarrollado originalmente por Alibaba. El modelo recibe una consulta y una lista de pasajes candidatos en el mismo idioma y devuelve una puntuación de relevancia para cada uno, permitiendo reordenar los resultados de una búsqueda previa. Su aquí es relevante porque mantiene el 99,6 % de la calidad del original (nDCG@10 de 0,806 frente a 0,809) mientras reduce el tamaño de 612 MB a 376 MB y es entre 2,5 y 2,7 veces más rápido en CPU.

La arquitectura es la de un transformer cross-encoder base de Alibaba, empaquetado por el usuario claaat en un único archivo `model_quantized.onnx` de 376 MB, ejecutable con `onnxruntime` en Python o con `@huggingface/transformers` en JavaScript, sin necesidad de PyTorch ni de código remoto. Soporta 15 idiomas (árabe, bengalí, chino, inglés, finés, francés, alemán, hindi, indonesio, japonés, persa, ruso, español, suajili y tailandés) y está publicado bajo licencia Apache 2.0. Su público principal son desarrolladores que construyen pipelines RAG o motores de búsqueda que quieren reordenar resultados localmente en CPU.

El modelo es de reciente publicación (diciembre de 2026), tiene un uso muy incipiente (34 descargas y 1 like en el momento de redactar esta ficha) y se apoya en los resultados del modelo base y del paper asociado (arXiv:2407.19669).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (base, derivado de Alibaba-NLP/gte-multilingual-reranker-base) |
| Parametros totales | No disponible de forma explícita (el original es de tamaño "base"; el repo ocupa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación configurada a 512 en el ejemplo de uso) |
| Tipos de cuantizacion | INT8 (`model_quantized.onnx`) |
| Idiomas soportados | 15: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ru, sw, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `model_quantized.onnx`, 376 MB; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en transformer: la consulta y cada pasaje candidato se concatenan como una única secuencia (`<s> consulta </s></s> pasaje </s>`) y se procesan conjuntamente para obtener un logit de relevancia. Esto permite capturar interacciones entre consulta y documento que un bi-encoder no puede modelar directamente, a cambio de mayor coste computacional por par evaluado. La versión cuantizada mantiene la arquitectura del modelo base, con los pesos reducidos a precisión INT8 y exportados a ONNX.

No se dispone de información detallada sobre el conjunto de entrenamiento del modelo base (número de tokens, composición del dataset o uso de RLHF/DPO) en la información proporcionada. El modelo base está respaldado por el artículo arXiv:2407.19669. El trabajo de cuantización realizado por claaat consistió en convertir el modelo original a ONNX y cuantizarlo a INT8, verificando la pérdida de calidad con una evaluación sobre MIRACL (1.500 preguntas en 15 idiomas, 40 pasajes de Wikipedia por pregunta), sin usar esas preguntas en el proceso de elaboración del archivo.

## Capacidades

- Reordenamiento (reranking) de pasajes de texto dado un conjunto de candidatos y una consulta en el mismo idioma.
- Generación de puntuaciones de relevancia comparables dentro de una misma consulta (no comparables entre consultas).
- Soporte multilingüe en 15 idiomas: árabe, bengalí, alemán, inglés, español, persa, finés, francés, hindi, indonesio, japonés, ruso, suajili, tailandés y chino.
- Ejecución sin PyTorch mediante `onnxruntime` con CPUExecutionProvider en Python, y mediante `@huggingface/transformers` (transformers.js, dtype `q8`) en JavaScript.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades de visión o audio.
- Cabe destacar que el modelo está orientado exclusivamente a la tarea de text-ranking.

## Casos de uso

- RAG sobre documentos propios: tras una búsqueda vectorial o léxica que recupera 20-50 fragmentos, el reranker puntúa cada fragmento contra la pregunta del usuario y ordena los más relevantes antes de pasarlos al modelo generador, mejorando la precisión de las respuestas en entornos con documentación multilingüe.
- Motores de búsqueda internos en empresas: integrado en un pipeline de recuperación tras BM25 o embeddings, reordena los candidatos para mostrar los resultados más pertinentes en el idioma del usuario, con ejecución en CPU sin GPU.
- Atención al cliente multilenguaje: dado que soporta 15 idiomas, se puede usar para ordenar artículos de base de conocimiento según la pregunta del usuario en español, inglés o cualquier idioma cubierto antes de construir la respuesta.
- Sistemas de preguntas y respuestas sobre Wikipedia o corpus enciclopédicos: es exactamente el escenario de evaluación del modelo (MIRACL, 40 pasajes de Wikipedia por pregunta en 15 idiomas), con nDCG@10 de 0,806.
- Filtrado de candidatos en pipelines de búsqueda federada: cuando hay decenas de resultados de distintas fuentes y se necesita un orden fiable y rápido, el modelo reordena los pasajes en 1,1 s para 30 párrafos de unas 90 palabras en una CPU de 12 hilos.
- Integración en aplicaciones web o Node.js sin servidor Python: mediante transformers.js, se puede ejecutar el reranker en el navegador o en el servidor de una aplicación JavaScript para reordenar resultados de búsqueda en un frontend.
- Deduplicación y priorización de documentos: puntuando múltiples candidatos frente a una consulta, se pueden priorizar los documentos más relacionados y descartar los de puntuación baja antes de un procesamiento posterior.

## Benchmarks y rendimiento

| Modelo | Tamaño | Calidad (nDCG@10) | Calidad conservada | Tiempo para 30 párrafos |
|---|---|---|---|---|
| Este modelo (INT8 ONNX) | 376 MB | 0,806 | 99,6 % | 1,1 s |
| Original (PyTorch) | 612 MB | 0,809 | 100 % | 2,8 s |
| `model_quantized.onnx` de onnx-community | 341 MB | 0,792 | 97,9 % | 1,0 s |

- La evaluación se realizó sobre 1.500 preguntas de MIRACL en 15 idiomas, ordenando 40 pasajes de Wikipedia por pregunta en el idioma de la pregunta.
- El tiempo se midió con textos en inglés en una CPU de 12 hilos (AMD Threadripper PRO 9975WX), con párrafos de aproximadamente 90 palabras.
- nDCG@10: 1 significa que todos los pasajes correctos están en las primeras posiciones.
- Existe también `model_yd-q4sf16.onnx` de Younicorn con 209 MB, que también conserva la calidad, pero cuyo tiempo de ejecución es aproximadamente el doble según la model card.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con `onnxruntime` (CPUExecutionProvider) en Python o con transformers.js en JavaScript. El archivo `model_quantized.onnx` ocupa 376 MB.
- VRAM estimada: no disponible (el caso principal es ejecución en CPU; no se especifican requisitos de VRAM para GPU).
- GPU recomendadas: no disponible en la información proporcionada. El modelo usa un provider de CPU por defecto en los ejemplos.
- Cabe en GPU de consumo: no se dispone de datos explícitos, aunque por tamaño (376 MB) cabría en cualquier GPU consumer; no obstante, no hay benchmarks de GPU publicados en la información disponible.
- Opciones de despliegue: `onnxruntime` (Python, CPUExecutionProvider) y `@huggingface/transformers` (JavaScript, dtype `q8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,1 s para 30 párrafos de aproximadamente 90 palabras en una CPU de 12 hilos (AMD Threadripper PRO 9975WX), frente a 2,8 s del original en PyTorch. No se proporcionan cifras de throughput más allá de esta medición.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gte-multilingual-reranker-base-onnx-int8 (este) | 376 MB | 512 tokens | 0,806 | Apache 2.0 | Hugging Face (claaat) |
| Alibaba-NLP/gte-multilingual-reranker-base (original, PyTorch) | 612 MB | 512 tokens | 0,809 | Apache 2.0 | Hugging Face (Alibaba-NLP) |
| onnx-community/gte-multilingual-reranker-base (`model_quantized.onnx`) | 341 MB | 512 tokens | 0,792 | Apache 2.0 | Hugging Face (onnx-community) |
| Younicorn/gte-multilingual-reranker-base-ONNX (`model_yd-q4sf16.onnx`) | 209 MB | No disponible | Conserva calidad (según model card) | Apache 2.0 | Hugging Face (Younicorn) |

Comparación resumida:
- Frente al original en PyTorch: este modelo es 1,6 veces más pequeño (376 MB frente a 612 MB) y 2,5-2,7 veces más rápido en CPU, con una pérdida de calidad del 0,4 % (0,806 frente a 0,809).
- Frente a la cuantización de onnx-community: este modelo es ligeramente más grande (376 MB frente a 341 MB) y algo más lento (1,1 s frente a 1,0 s), pero conserva más calidad (99,6 % frente a 97,9 %).
- Frente a la cuantización de Younicorn: es más grande (376 MB frente a 209 MB), pero aproximadamente el doble de rápido según la model card.

## Limitaciones y advertencias

- Es un modelo de reranking, no un modelo generativo: no produce texto, no responde preguntas por sí mismo, no soporta generación de código ni razonamiento.
- Las puntuaciones de relevancia solo son comparables dentro de una misma consulta; no se deben comparar números entre consultas distintas.
- Longitud de contexto limitada a 512 tokens; los textos más largos se truncan.
- Solo evalúa pares consulta-pasaje en el mismo idioma; no está diseñado para búsqueda cross-lingüe entre idiomas distintos.
- La evaluación se realizó sobre MIRACL/Wikipedia; el rendimiento puede degradarse en dominios muy específicos (documentación técnica, normativa legal, etc.).
- No se dispone de información sobre sesgos del modelo base en la información proporcionada.
- Riesgo de alucinación no aplica directamente (no genera texto), pero las puntuaciones pueden ser poco fiables con pasajes ambiguos o muy cortos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se especifican restricciones adicionales.
- El modelo tiene un uso muy bajo (34 descargas, 1 like) y es reciente (creado el 29 de diciembre de 2026), por lo que la comunidad y el soporte son limitados.
- En la model card se menciona `ORT_DISABLE_TELEMETRY = 1` como opción para desactivar la telemetría de ONNX Runtime; no es una advertencia de licencia, pero conviene tenerlo en cuenta en entornos corporativos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/claaat/gte-multilingual-reranker-base-onnx-int8
- Modelo base (Alibaba-NLP): https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Cuantización alternativa (onnx-community): https://huggingface.co/onnx-community/gte-multilingual-reranker-base
- Cuantización alternativa (Younicorn): https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Paper asociado: https://arxiv.org/abs/2407.19669
