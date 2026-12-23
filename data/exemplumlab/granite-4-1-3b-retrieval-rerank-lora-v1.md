# ExemplumLab/granite-4.1-3b-retrieval-rerank-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-retrieval-rerank-lora-v1` es un adaptador LoRA de PEFT, publicado por ExemplumLab, que se monta sobre el modelo base `ibm-granite/granite-4.1-3b` (IBM Granite 4.1, 3.000 millones de parametros) para una tarea concreta: reordenar (reranking) listas de pasajes candidatos devueltos por un sistema de recuperacion documental. El adaptador esta especializado en consultas con jerga interna, intencion implicita y referencias temporales, y se evalua contra etiquetas de relevancia deterministas.

El problema que aborda es el clasico cuello de botella de los pipelines RAG: un retriever recupera decenas de fragmentos y hace falta una segunda etapa que los ordene por relevancia real antes de pasar el contexto al generador. En lugar de desplegar un cross-encoder dedicado o un LLM grande, este adaptador convierte un modelo causal de 3B en un reranker de proposito especifico, con la ventaja de que el ranking se emite como texto estructurado y admite politicas de ordenacion explicitas en el prompt.

Es relevante por su enfoque de publicacion: es una release estrictamente de adaptador (sin pesos fusionados, sin GGUF ni MLX), con evidencia de evaluacion incluida en el repositorio, checksums SHA-256 y trazabilidad de la receta de entrenamiento. El repo ocupa 0,1 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer causal `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 declarado en la model card; no se incluyen pesos cuantizados ni GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter/adapter_model.safetensors`) |
| Metodo de ajuste | `sft_lora` (receta `retrieval-rerank-sft-lora-v1`) |
| Libreria | `peft` |
| Revision base fijada | `c0650403e44e78ec0262dab1c90914c65b196c4e` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ibm-granite/granite-4.1-3b`, un transformer causal de 3.000 millones de parametros de la familia Granite 4.1 de IBM. La informacion disponible no detalla la arquitectura interna del base (numero de capas, dimensiones, atencion, etc.), por lo que esos datos quedan como no disponibles. El adaptador en si es un LoRA de PEFT entrenado mediante SFT (`sft_lora`), con un chat template y tokenizer propios incluidos en el directorio `adapter/`.

El entrenamiento se realizo con 450 ejemplos de entrenamiento y 150 de validacion, procedentes del pack `retrieval-rerank-basics`, con un schedule de 60 pasos y tasa de aprendizaje 0,0001. El dataset y la validacion tienen hashes SHA-256 publicados (`2b3b0d09...` y `be94a078...`), lo que permite verificar la procedencia. No se menciona RLHF ni DPO; el metodo declarado es SFT con LoRA. La innovacion destacable no es arquitectonica sino de proceso: la release incluye la receta completa, los ficheros de evaluacion (`eval/dev-retrieval-rerank-2027-04.json`, `eval/summary.json`, `eval/training-metrics.json`), un `manifest.json` con metadatos y checksums, y un `SHA256SUMS` para verificar la integridad antes de usar.

## Capacidades

- Reranking de pasajes candidatos: ordena una lista de fragmentos recuperados segun relevancia para una consulta dada, incluyendo consultas con jerga interna, intencion implicita y referencias temporales.
- Salida estructurada de ranking: el prompt debe incluir la consulta, la lista de candidatos y la politica de ordenacion; el modelo devuelve el ranking resultante.
- Generacion de texto: al ser un adaptador sobre un modelo causal, conserva la capacidad generativa del base, aunque la release esta acotada a la tarea de reranking.
- Ajuste por prompt: la politica de ranking se controla desde el prompt, lo que permite adaptar criterios sin reentrenar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG corporativos: tras la recuperacion inicial (por ejemplo, busqueda vectorial o BM25), el adaptador reordena los 20-50 fragmentos candidatos antes de construir el contexto del generador. Es adecuado porque su entrenamiento se centra en etiquetas de relevancia deterministas y en consultas con jerga interna, tipicas de documentacion tecnica y bases de conocimiento internas.
- Busqueda sobre documentacion interna con jerga: el adaptador esta disenado explicitamente para consultas con jerga interna e intencion implicita, de modo que un empleado que pregunta con terminologia propia de la empresa obtiene primero los pasajes correctos.
- Consultas con restricciones temporales: para preguntas del tipo "que cambio en la politica X en 2025", el adaptador prioriza pasajes con la marca temporal adecuada, un caso donde los retrievers puramente semanticos suelen fallar.
- Segunda etapa de motores de busqueda empresarial: integrado como etapa de reranking sobre los resultados de un buscador existente, mejora la precision del top-k sin sustituir la infraestructura de recuperacion.
- Filtrado previo a generacion para reducir alucinaciones: al ordenar mejor los pasajes, el generador recibe contexto mas relevante y menos ruido, lo que reduce el riesgo de respuestas infundadas.
- Evaluacion y calibracion de politicas de ranking: como la politica de ordenacion se pasa en el prompt, el equipo puede comparar criterios (relevancia estricta, recencia, cobertura) sobre el mismo conjunto de candidatos sin reentrenar el adaptador.
- Prototipado rapido de sistemas de recuperacion: al ser un adaptador de 0,1 GB sobre un base de 3B, se puede desplegar en una GPU consumer para validar un pipeline RAG antes de invertir en un cross-encoder dedicado.

## Benchmarks y rendimiento

Los datos disponibles son de un pack de desarrollo (`retrieval-rerank`, version `2027-04`), con 30 casos:

| Pack | Version | Base (aciertos) | Adaptador (aciertos) | p50 base | p50 adaptador |
|---|---|---:|---:|---:|---:|
| `retrieval-rerank` | `2027-04` | 18/30 | 30/30 | 975 ms | 724 ms |

| Pack | Version | Passed | Total | Rate | State |
|---|---|---:|---:|---:|---|
| `retrieval-rerank` | `2027-04` | 30 | 30 | 100,0 % | verified |

Estos resultados son mediciones deterministas sobre el split de desarrollo; la evidencia sellada (sealed) es solo de conteos y no se incluye en la release. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3,0 B de parametros; en bf16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, mas overhead de contexto y KV cache. El adaptador anade una cantidad marginal (el repo completo ocupa 0,1 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; tambien es viable en GPUs de consumo de gama alta.
- GPU consumer: cabe en RTX 4090 (24 GB) y en tarjetas de 12-16 GB con cuantizacion del base; en 8 GB requeriria cuantizacion agresiva del modelo base, que no se distribuye en esta release.
- Opciones de despliegue: PEFT + Transformers (flujo documentado en la model card); vLLM y TGI soportan adaptadores LoRA, aunque no se documenta configuracion especifica; llama.cpp y Ollama no son aplicables directamente porque no se incluyen pesos GGUF ni fusionados.
- Latencia y throughput: la unica medida publicada es la latencia mediana p50 del pack de evaluacion: 724 ms con el adaptador frente a 975 ms con el base, en el entorno de evaluacion del autor. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Granite 4.1 3B) | 3,0 B base + LoRA | No disponible | Reranking de pasajes via generacion | Apache 2.0 | Hugging Face (solo adaptador) |
| Cross-encoder tipo BGE-reranker / MiniLM reranker | 0,1-0,6 B tipicamente | 512-8192 tokens segun variante | Reranking dedicado con puntuacion escalar | Variable (MIT/Apache en muchos casos) | Amplia, con GGUF y ONNX |
| LLM generalista de 3B como reranker por prompt | 3,0 B | Variable | Reranking zero-shot mediante prompt | Variable | Amplia |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada: no hay datos de benchmarks frente a cross-encoders dedicados ni frente a otros LLM usados como reranker. La diferencia estructural observable es que este adaptador emite el ranking como texto generado y acepta la politica de ordenacion en el prompt, mientras que un cross-encoder produce una puntuacion de relevancia por par consulta-pasaje y suele ser mas barato por par evaluado.

## Limitaciones y advertencias

- Ambito restringido: es un adaptador de tarea, no un modelo de chat general; usarlo fuera del reranking de pasajes no esta respaldado por la evaluacion publicada.
- Evidencia limitada: los resultados (30/30) provienen de un unico pack de desarrollo de 30 casos; la evidencia sellada no se incluye y no debe interpretarse como una medida de capacidad general.
- Riesgo de alucinacion: al ser un modelo causal que genera el ranking como texto, puede omitir candidatos, inventar identificadores o alterar el orden solicitado; conviene validar la salida contra la lista de candidatos en produccion.
- Dependencia del modelo base: requiere cargar `ibm-granite/granite-4.1-3b` en la revision fijada `c0650403e44e78ec0262dab1c90914c65b196c4e`; cambios en el base pueden degradar el comportamiento.
- Sin artefactos listos para produccion: no hay pesos fusionados, GGUF ni MLX, lo que obliga a servir el par base + adaptador con tooling PEFT-compatible.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto; hay que validarlo con los propios prompts y esquemas antes de desplegar.
- Licencia: Apache 2.0 permite uso comercial, pero el uso queda sujeto tambien a la licencia y condiciones del modelo base de IBM.
- Integridad: el autor recomienda verificar la release con `sha256sum -c SHA256SUMS` antes de usarla.
- Sesgos: no hay informacion sobre sesgos conocidos en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-retrieval-rerank-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
