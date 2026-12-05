# daisuke-hoshina/qwen3.5-0.8b-rag-dpo

## Resumen

qwen3.5-0.8b-rag-dpo es un ajuste fino del modelo Qwen/Qwen3.5-0.8B (873.438.784 parametros) desarrollado por daisuke-hoshina para el trabajo final del curso LLM 2 (2026) del laboratorio Matsuo-Iwasawa de la Universidad de Tokio, centrado en una competicion de RAG. El modelo esta especializado en una tarea muy concreta: recibe una pregunta junto con los 10 documentos recuperados por un sistema de busqueda y devuelve en formato JSON la respuesta y los numeros de los documentos que la sustentan.

El desarrollo se realizo en cinco etapas encadenadas de ajuste con LoRA (una de SFT y cuatro de DPO), partiendo del modelo base y acumulando las diferencias sobre los pesos originales. La estructura, el config, el tokenizer y el chat template son identicos a los del modelo de Qwen, por lo que es intercambiable a nivel de integracion. La licencia es Apache-2.0.

Su relevancia es acotada pero clara: demuestra un pipeline completo de alineacion para RAG en japones con modelos de menos de mil millones de parametros, incluyendo generacion sintetica de preguntas multi-salto y construccion automatica de pares preferidos para DPO. No es un modelo de proposito general, sino un componente de respuesta dentro de una arquitectura RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible oficialmente; el entrenamiento y la evaluacion son en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen/Qwen3.5-0.8B sin modificaciones estructurales: mismo config, mismo tokenizer y mismo chat template. El ajuste se aplico con LoRA en cada una de las cinco etapas, sumando las diferencias directamente a los pesos, de modo que el artefacto final es un checkpoint denso estandar de 873 millones de parametros.

El entrenamiento sigue una cadena secuencial. La etapa 1 es SFT sobre JSQuAD, JaQuAD y NIILC, con los resultados de busqueda anadidos y filtrando las preguntas cuya respuesta no aparece en ningun chunk recuperado. Las etapas 2 y 3 aplican DPO sobre AutoWikiQA, JSQuAD y JEMHopQA, generando respuestas con el modelo y separando buenas y malas por coincidencia con la respuesta de referencia; la etapa 3 anade preguntas de dos saltos construidas encadenando dos preguntas de AutoWikiQA. La etapa 4 usa DPO con preguntas de dos saltos generadas mecanicamente a partir de los encabezados de los articulos de los chunks distribuidos. La etapa 5, la presentada, combina tres tipos de pares: preguntas de dos saltos construidas con un modelo generador de preguntas propio (qwen3.5-0.8b-rag-qgen), preguntas de fecha extraidas de entradas biograficas y pares de un solo salto donde la respuesta en primera posicion se marca como buena y los valores alternativos en posiciones inferiores como malos. En las etapas 4 y 5 se excluyeron del entrenamiento los articulos usados en la evaluacion local, y las preguntas de la competicion no se emplearon en ningun momento.

Como innovacion destacable, el pipeline usa un modelo auxiliar para elegir el segundo articulo en las preguntas multi-salto (qwen3.5-0.8b-rag-bridge) y un generador de preguntas entrenado aparte, sin emplear LLM en la generacion de las preguntas de la etapa 4. La busqueda durante la construccion de datos combino modelos de embedding y reranking no entrenados con BM25.

## Capacidades

- Generacion de respuestas extractivas y de un solo salto sobre documentos recuperados en japones.
- Respuesta en formato JSON con la respuesta y los indices de los documentos de soporte.
- Razonamiento multi-salto limitado: manejo de preguntas encadenadas del tipo "el actor principal de la obra W nacio donde", construidas a partir de dos articulos.
- Preguntas temporales y de fecha sobre entidades biograficas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en japones.
- No dispone de vision ni audio.

## Casos de uso

- Respuesta grounded en un pipeline RAG japones: dado un conjunto de 10 chunks recuperados y una pregunta, el modelo devuelve la respuesta y los indices de los documentos que la sustentan, lo que permite verificar la trazabilidad de cada respuesta en produccion.
- Verificacion de citas en asistentes documentales: al emitir los numeros de los documentos de soporte en JSON, se puede comprobar automaticamente que la respuesta aparece en las fuentes recuperadas antes de mostrarla al usuario.
- Preguntas encadenadas sobre Wikipedia: el modelo fue entrenado especificamente con preguntas de dos saltos, por lo que resulta adecuado para consultas que requieren combinar informacion de dos articulos distintos (por ejemplo, obra y biografia de su autor).
- Extraccion de fechas y datos biograficos: las etapas 4 y 5 incluyen preguntas de fecha construidas mecanicamente, utiles para tareas de extraccion estructurada sobre entradas enciclopedicas.
- Componente de bajo coste en entornos con recursos limitados: con menos de mil millones de parametros puede ejecutarse en una sola GPU de gama media o incluso en CPU con cuantizacion, lo que lo hace viable para prototipos y entornos embebidos.
- Evaluacion comparativa de pipelines RAG: al ser un modelo pequeno y reproducible con revisiones fijadas, sirve como baseline controlado para medir el efecto de cambios en el recuperador, el reranker o la construccion de datos de alineacion.
- Generacion de datos de preferencia para otros modelos: el esquema de construccion de pares buenos y malos a partir de la posicion de la respuesta en el ranking es reutilizable como receta para generar datasets DPO en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de la competicion, y no se aportan cifras de exactitud en la evaluacion local.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7-1,8 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 0,9-1 GB; en 4 bits: en torno a 0,5-0,6 GB (estimaciones segun el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en fp16; una RTX 3060, RTX 4060 o superior permite ademas lotes mayores y contextos mas largos.
- Cabe holgadamente en GPU consumer y puede ejecutarse en CPU con llama.cpp u Ollama para prototipos.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama, siempre que se respete el chat template original del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3.5-0.8b-rag-dpo | 873 M | no disponible | Apache-2.0 | RAG japones con salida JSON y citas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Proposito general, sin especializacion RAG |
| qwen3.5-0.8b-rag-sft | ~0,8 B | no disponible | Apache-2.0 | Etapa 1 del mismo pipeline (solo SFT) |
| qwen3.5-0.8b-rag-qgen | ~0,8 B | no disponible | Apache-2.0 | Generador de preguntas auxiliar del pipeline |

La comparacion con modelos de proposito general de mayor tamano no resulta informativa: este checkpoint esta optimizado para una unica tarea y un unico idioma. Frente al modelo base, la diferencia es la alineacion especifica para responder con citas; frente a la etapa SFT, anade cuatro rondas de DPO con preguntas multi-salto y pares construidos a partir de los chunks de la competicion.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para responder preguntas sobre documentos recuperados en japones; su rendimiento fuera de ese formato o idioma no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: aunque el entrenamiento favorece respuestas presentes en los chunks, el modelo puede generar respuestas plausibles no sustentadas o citar indices incorrectos; conviene validar el JSON contra las fuentes.
- Sesgos: los datasets de entrenamiento (JSQuAD, JaQuAD, NIILC, AutoWikiQA, JEMHopQA y Wikipedia japonesa) introducen sesgos de dominio enciclopedico y de cobertura de la Wikipedia en japones.
- Dependencia del recuperador: la calidad de las respuestas depende de que los 10 documentos recuperados contengan la informacion; el modelo no busca por si mismo.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento tienen licencias CC BY-SA (4.0 y 3.0), lo que puede afectar a la redistribucion de datos derivados; los datasets no se redistribuyen en el repositorio.
- El repositorio ocupa 48,9 GB por acumular multiples revisiones experimentales; la revision de entrega es la c6a33dba, y la rama main puede contener pesos de experimentos no presentados.
- No hay garantias de soporte ni mantenimiento: es un artefacto academico con cero likes y sin documentacion de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daisuke-hoshina/qwen3.5-0.8b-rag-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la etapa SFT: https://huggingface.co/daisuke-hoshina/qwen3.5-0.8b-rag-sft
- Dataset JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset AutoWikiQA: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
