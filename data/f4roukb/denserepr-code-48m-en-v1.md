# f4roukb/denserepr-code-48M-EN-v1

## Resumen

denserepr-code-48M-EN-v1 es un modelo de embeddings densos especializado en recuperación de código (code retrieval), desarrollado por el usuario independiente f4roukb. Convierte consultas en lenguaje natural y fragmentos de código en vectores de 384 dimensiones que pueden compararse por similitud coseno, lo que permite construir motores de búsqueda semántica sobre repositorios, documentación o bases de datos de fragmentos de código. Su relevancia radica en que, con solo 47,6 millones de parámetros, alcanza un rendimiento que el autor sitúa como estado del arte por debajo de los 149M de parámetros en la suite CoIR.

El modelo parte de granite-embedding-small-english-r2 de IBM y se entrena en dos fases: un preentrenamiento contrastivo continuado sobre unos 23 millones de pares de código y un ajuste fino con negativos duros minados y destilación de embeddinggemma-2. La arquitectura base es ModernBERT, con una ventana de contexto de 8.192 tokens, lo que permite indexar funciones y ficheros completos sin truncar en la mayoría de casos prácticos.

La ficha se publicó en noviembre de 2026 y se actualizó en diciembre del mismo año, con 177 descargas y 2 me gusta en el momento de la consulta. Está pensada para pipelines de búsqueda de código, agentes de programación que necesitan recuperar contexto y sistemas de pregunta-respuesta sobre bases de código, y se distribuye con licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: granite-embedding-small-english-r2) |
| Parametros totales | 47.662.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se detallan variantes GGUF/ONNX) |
| Idiomas soportados | Ingles (consultas); codigo en Python, Go, Java, PHP, JavaScript, Ruby, C++ y SQL |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Funcion de similitud | Similitud coseno (via `model.similarity`) |
| Libreria | sentence-transformers |
| Tamano del repo | 0,2 GB |
| Modelo base | f4roukb/denserepr-code-48M-pretrain-EN-v1 (finetune) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 47,6M de parámetros que produce embeddings densos de 384 dimensiones. Se entrena en dos etapas. La primera es un preentrenamiento contrastivo continuado de granite-embedding-small-english-r2 sobre aproximadamente 23 millones de pares de código, descrito en la model card del checkpoint intermedio denserepr-code-48M-pretrain-EN-v1. La segunda etapa, que da lugar a este modelo, aplica entrenamiento contrastivo con negativos duros minados y destilación desde embeddinggemma-2 sobre datos de recuperación de código.

El conjunto de datos del ajuste fino contiene unos 4,4 millones de muestras, deduplicadas y decontaminadas contra los conjuntos de test de CoIR. La composición es la siguiente: F2LLM-v2 (OCGI, ProCQA y xCodeEval) aporta 1.588.911 muestras (36,6%); los splits de entrenamiento de CoIR-Retrieval (CodeSearchNet, CodeSearchNet-CCR, CodeFeedback-ST/MT, Text2SQL sintético, StackOverflow-QA y CodeTransOcean) aportan 2.172.926 (50,0%); SynSQL-2.5M aporta 299.996 (6,9%); rStar-Coder aporta 157.710 (3,6%); CoSQA_Plus aporta 37.866 (0,9%); y code_contests, Project CodeNet, TACO y codeforces aportan conjuntamente 90.344 (2,1%). No se emplean prompts ni instrucciones en inferencia: consultas y documentos se codifican de la misma forma.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para consultas en lenguaje natural y fragmentos de código.
- Recuperación semántica de código (code retrieval) sobre bases de código, documentación y pares pregunta-respuesta.
- Similitud entre fragmentos de código y descripciones textuales, útil para búsqueda por intención.
- Soporte de contexto largo de hasta 8.192 tokens, suficiente para indexar funciones o ficheros completos.
- Cobertura de código en Python, Go, Java, PHP, JavaScript, Ruby, C++ y SQL.
- Entrada sin instrucciones ni prefijos: misma codificación para consulta y documento.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No dispone de tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en repositorios: indexar todos los ficheros de un monorepo con embeddings de 384 dimensiones y recuperar los fragmentos relevantes para una consulta en lenguaje natural, aprovechando el contexto de 8.192 tokens para no truncar funciones largas.
- Asistentes de programación con recuperación aumentada: dado un mensaje del usuario, recuperar las funciones y clases relevantes del proyecto para inyectarlas como contexto en un LLM generador; el modelo actúa como retriever en un pipeline RAG de código.
- Pregunta-respuesta sobre bases de código heredadas: indexar el código y la documentación de un sistema legado y responder preguntas del tipo "¿dónde se valida el formulario de alta?" mediante similitud entre la consulta y los fragmentos.
- Deduplicación y detección de código similar: comparar embeddings de fragmentos para detectar duplicados, clones o código copiado entre módulos, útil en auditorías de licencias y refactorizaciones.
- Búsqueda de ejemplos para autocompletado: en un IDE o editor, recuperar fragmentos de código similares al contexto actual para sugerir patrones de implementación o APIs equivalentes.
- Enrutado de consultas a documentación: clasificar preguntas de soporte técnico y dirigirlas al fragmento de documentación o al ejemplo de código más relevante, reduciendo el tiempo de resolución.
- Recuperación para agentes de código: servir como herramienta de búsqueda que un agente invoca para localizar definiciones, tests o implementaciones de referencia antes de proponer cambios.

## Benchmarks y rendimiento

Resultados de CoIR (nDCG@10 ×100 a 8.192 tokens, medidos con `mteb`). Las puntuaciones de los otros modelos provienen del repositorio de resultados de MTEB; las de este modelo se midieron localmente.

| Tarea | granite-small-r2 (base) | pretrain-EN-v1 | este modelo |
|---|---|---|---|
| AppsRetrieval | 13,48 | 30,75 | 48,69 |
| CodeFeedbackMT | 52,20 | 81,19 | 87,71 |
| CodeFeedbackST | 76,84 | 81,26 | 83,40 |
| CodeSearchNetCCRetrieval | 48,42 | 75,97 | 84,17 |
| CodeTransOceanContest | 77,63 | 80,00 | 81,30 |
| CodeTransOceanDL | 33,63 | 34,84 | 35,19 |
| CosQA | 35,40 | 33,84 | 31,87 |
| COIRCodeSearchNetRetrieval | 60,42 | 79,90 | 81,06 |
| StackOverflowQA | 90,04 | 90,97 | 92,14 |
| SyntheticText2SQL | 46,44 | 59,69 | 63,04 |
| Media | 53,45 | 64,84 | 68,86 |

Resultados en RTEB(Code) (nDCG@10 ×100 a 8.192 tokens, 7 tareas públicas):

| Tarea | este modelo |
|---|---|
| AppsRetrieval | 48,69 |
| DS1000Retrieval | 55,01 |
| HumanEvalRetrieval | 84,98 |
| MBPPRetrieval | 83,54 |
| WikiSQLRetrieval | 98,01 |
| FreshStackRetrieval | 30,08 |
| SWEbenchCodeRetrieval | 4,01 |
| Media | 57,76 |

Según el autor, con fecha 2026-12-04 es estado del arte por debajo de 300M de parámetros en las 7 tareas públicas de RTEB(Code). El siguiente mejor por debajo de 300M es F2LLM-v2-80M (54,83); el modelo más pequeño con puntuación superior es embeddinggemma-300m (308M, 65,36). Sin contar SWEbenchCodeRetrieval, jina-embeddings-v5-text-nano (212M) puntúa más alto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (47,6M de parámetros, aproximadamente 190 MB de pesos); en fp16 unos 95 MB. El cuello de botella es el batch y la longitud de secuencia, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o L4 permiten lotes grandes y alto throughput. Una RTX 4090 o incluso una GPU integrada moderna pueden ejecutar el modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, Apple Silicon con Metal, etc.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (soportado según los tags), vLLM con soporte de embeddings, y exportación a ONNX/GGUF no documentada en la model card.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoIR (media nDCG@10) | RTEB(Code) (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1 | 47,6M | 8.192 | 68,86 | 57,76 | Apache-2.0 | Hugging Face |
| granite-embedding-small-english-r2 | no disponible | no disponible | 53,45 | no disponible | Apache-2.0 (IBM) | Hugging Face |
| F2LLM-v2-80M | 80M | no disponible | no disponible | 54,83 | no disponible | Hugging Face |
| embeddinggemma-300m | 308M | no disponible | no disponible | 65,36 | no disponible | Hugging Face |

El modelo supera claramente a su base en CoIR (68,86 frente a 53,45) con un coste computacional muy inferior al de embeddinggemma-300m, aunque este último obtiene mejores resultados absolutos en RTEB(Code). F2LLM-v2-80M queda por debajo en RTEB(Code) pese a tener casi el doble de parámetros.

## Limitaciones y advertencias

- Solo admite consultas en inglés; las consultas en otros idiomas no están soportadas según la model card.
- La cobertura de lenguajes de programación se limita a Python, Go, Java, PHP, JavaScript, Ruby, C++ y SQL; otros lenguajes pueden degradar la calidad de recuperación.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí de recuperación irrelevante: la similitud coseno puede devolver fragmentos sintácticamente parecidos pero semánticamente distintos.
- CosQA es la única tarea de CoIR donde el modelo empeora respecto a su base (31,87 frente a 35,40), lo que sugiere menor robustez en consultas web informales.
- SWEbenchCodeRetrieval obtiene solo 4,01, muy por debajo del resto de tareas; no es adecuado para recuperación sobre issues y parches de repositorios reales sin validación adicional.
- El modelo no genera texto ni código: es exclusivamente un encoder de embeddings; requiere un LLM generador aguas abajo para tareas de síntesis.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de granite-embedding-small-english-r2 conviene revisar las condiciones de atribución de IBM.
- El autor es un particular, no una organización consolidada; no hay garantías de mantenimiento ni de soporte a largo plazo.
- No se documentan variantes cuantizadas ni formatos GGUF/ONNX, lo que puede complicar el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Checkpoint de preentrenamiento: https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Sucesor con Matryoshka: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.1-matryoshka
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Modelo de destilación: https://huggingface.co/google/embeddinggemma-2
- Dataset F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Organización CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Dataset rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset CoSQA_Plus: https://huggingface.co/datasets/thinkerhui/CoSQA_Plus
- Dataset code_contests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset TACO: https://huggingface.co/datasets/BAAI/TACO
- Dataset codeforces: https://huggingface.co/datasets/open-r1/codeforces
- IBM Project CodeNet: https://github.com/IBM/Project_CodeNet
- Resultados MTEB: https://huggingface.co/spaces/mteb/leaderboard
