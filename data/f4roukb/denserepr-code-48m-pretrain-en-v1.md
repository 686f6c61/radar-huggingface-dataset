# f4roukb/denserepr-code-48M-pretrain-EN-v1

## Resumen

denserepr-code-48M-pretrain-EN-v1 es un modelo de embeddings densos de 47,7 millones de parametros disenado especificamente para recuperacion de codigo (code retrieval). Lo desarrolla Farouk B. (usuario f4roukb) y se construye mediante preentrenamiento contrastivo continuado sobre el modelo base ibm-granite/granite-embedding-small-english-r2 de IBM, utilizando aproximadamente 23,1 millones de pares de recuperacion de codigo con negativos en lote.

El modelo produce una unica representacion vectorial de 384 dimensiones por texto, emplea similitud coseno y soporta una ventana de contexto de 8.192 tokens. Su relevancia radica en que alcanza 64,84 de nDCG@10 medio en CoIR (10 tareas), una mejora de 11,4 puntos sobre el modelo del que parte, situandose en la frontera de Pareto de modelos densos de un solo vector en MTEB CoIR para modelos por debajo de 80M de parametros.

Se trata de la etapa de preentrenamiento: no incorpora negativos duros, ni destilacion, ni ajuste fino posterior. Existe un sucesor ajustado, denserepr-code-48M-EN-v1, que alcanza 68,86 en CoIR. El modelo esta pensado para busqueda semantica de codigo, recuperacion texto-a-codigo y construccion de indices vectoriales ligeros desplegables en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer denso, segun tag del repositorio) |
| Parametros totales | 47.662.464 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (consultas); codigo en Python, Go, Java, PHP, JavaScript, Ruby y SQL |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con sentence-transformers y text-embeddings-inference) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-embedding-small-english-r2, un encoder de la familia ModernBERT, y se somete a un preentrenamiento contrastivo continuado. La salida es un vector denso unico de 384 dimensiones por texto, comparado mediante similitud coseno. No emplea prompts ni instrucciones diferenciadas: consultas y documentos se codifican de la misma forma.

El entrenamiento utiliza aproximadamente 23,1 millones de pares (de 24,8 millones antes de limpieza) provenientes de tres fuentes: lightonai/cornstack (docstring a codigo, 21,5M pares), codefuse-ai/F2LLM-v2 (OCGI instruccion a Python y xCodeEval problema a solucion, 1,1M pares) y los splits de entrenamiento de las 10 tareas CoIR (2,2M pares). La limpieza incluye deduplicacion exacta de pares normalizados, eliminacion de codigo esqueleto (pass, cuerpos vacios, return true) mediante tree-sitter en 14 lenguajes y descontaminacion frente a los conjuntos de test de CoIR y NanoCoIR. Solo se emplean negativos en lote, sin negativos duros, destilacion ni ajuste fino.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para recuperacion de codigo y texto.
- Recuperacion texto-a-codigo: dada una consulta en lenguaje natural, recupera fragmentos de codigo relevantes.
- Recuperacion codigo-a-codigo y similitud semantica entre fragmentos.
- Busqueda semantica sobre documentacion, docstrings y problemas de programacion.
- Recuperacion texto-a-SQL (tarea SyntheticText2SQL).
- Soporte de contexto largo de hasta 8.192 tokens, util para funciones o ficheros extensos.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingues limitadas: consultas en ingles y codigo en seis lenguajes principales mas SQL.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica de codigo en repositorios: indexar funciones y ficheros como vectores de 384 dimensiones y recuperar los fragmentos mas relevantes para una consulta en lenguaje natural, aprovechando la ventana de 8.192 tokens para codigo extenso.
- Asistentes de programacion con recuperacion aumentada (RAG): alimentar un LLM generador con fragmentos de codigo recuperados del repositorio del usuario, mejorando la precision de las respuestas sobre el codigo propio del proyecto.
- Deteccion de codigo duplicado o similar: comparar embeddings de funciones para identificar clones logicos o refactorizaciones candidatas en bases de codigo grandes.
- Recuperacion texto-a-SQL: dado un enunciado en lenguaje natural, recuperar consultas SQL de referencia, adecuado por el entrenamiento especifico en la tarea SyntheticText2SQL.
- Documentacion tecnica navegable: indexar docstrings y documentacion junto al codigo para ofrecer busqueda unificada entre explicaciones y ejemplos de implementacion.
- Sistemas de recomendacion de fragmentos de codigo: sugerir implementaciones o ejemplos relevantes a partir de una descripcion de la funcionalidad deseada.
- Despliegue ligero en CPU: con 47,7M de parametros y vectores de 384 dimensiones, el coste de indexacion y consulta es bajo, lo que permite ejecutarlo en infraestructura sin GPU para busquedas a gran escala.

## Benchmarks y rendimiento

Resultados de CoIR (MTEB), nDCG@10 x100, medidos a 8.192 tokens con mteb 2.27.8:

| Tarea | Modelo base | Este modelo |
|---|---|---|
| AppsRetrieval | 13,48 | 30,75 |
| CodeFeedbackMT | 52,20 | 81,19 |
| CodeFeedbackST | 76,84 | 81,26 |
| CodeSearchNetCCRetrieval | 48,42 | 75,97 |
| CodeTransOceanContest | 77,63 | 80,00 |
| CodeTransOceanDL | 33,63 | 34,84 |
| CosQA | 35,40 | 33,84 |
| COIRCodeSearchNetRetrieval | 60,42 | 79,90 |
| StackOverflowQA | 90,04 | 90,97 |
| SyntheticText2SQL | 46,44 | 59,69 |
| Media | 53,45 | 64,84 |

Segun el autor, en el momento de publicacion (14-11-2026) el modelo se situa en la frontera de Pareto de modelos densos de un solo vector en MTEB CoIR y es el mejor modelo por debajo de 80M de parametros entre los que cubren las 10 tareas (repositorio de resultados MTEB a 12-11-2026).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (47,7M de parametros, aproximadamente 190 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer: si, en todas las GPU con al menos 1 GB de memoria; tambien en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints), y bibliotecas de indexacion vectorial estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y dimension del vector (384), el coste por documento es bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoIR medio (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| denserepr-code-48M-pretrain-EN-v1 | 47,7M | 8.192 | 64,84 | Apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-small-english-r2 (base) | no disponible | no disponible | 53,45 | Apache-2.0 | Hugging Face |
| denserepr-code-48M-EN-v1 (sucesor ajustado) | no disponible | no disponible | 68,86 | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Consultas en ingles: el modelo esta entrenado para consultas en ingles; el rendimiento en otros idiomas de consulta no esta garantizado.
- Cobertura de lenguajes de codigo limitada a Python, Go, Java, PHP, JavaScript, Ruby y SQL; otros lenguajes pueden rendir peor.
- Es una etapa de preentrenamiento sin negativos duros ni ajuste fino; el sucesor ajustado supera su rendimiento en CoIR (68,86 frente a 64,84).
- Unico vector de 384 dimensiones por texto: puede perder matices en fragmentos de codigo muy largos o ambiguos en comparacion con modelos de mayor dimension.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de recuperaciones irrelevantes en dominios alejados de los datos de entrenamiento (docstrings, problemas de programacion, SQL).
- Licencia Apache-2.0 permite uso comercial; el modelo es una version modificada de un modelo de IBM y no es un modelo de IBM.
- Los datos de entrenamiento incluyen fuentes con distintas licencias (MIT, Apache-2.0, CC-BY-4.0, CC-BY-SA); conviene revisar las obligaciones de atribucion de las fuentes CC-BY-SA si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Sucesor ajustado: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Dataset cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Dataset F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Organizacion CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
