# fastino/Fastino-Nemotron-3.5-Lightning-Finance

## Resumen

Fastino-Nemotron-3.5-Lightning-Finance es un modelo de lenguaje especializado en razonamiento financiero, extraccion de informacion y respuesta a preguntas numericas sobre documentos financieros. Lo desarrolla Fastino Labs en colaboracion con NVIDIA, partiendo del checkpoint base Nemotron-3.5-Lightning (publicado el 29 de julio de 2026) y aplicando un ajuste fino con LoRA mediante el Fastino Fine-Tuning Agent, un agente automatico que construye conjuntos de evaluacion, cura datos y selecciona el checkpoint final.

Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 31.577.937.344 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica la model card. El repositorio pesa 131,7 GB y los pesos publicados estan en BF16, lo que exige unos 66 GB de memoria antes de overhead de runtime.

Su relevancia actual radica en que ataca un nicho concreto y medible: la comprension de filings, tablas y calculos financieros. El ajuste fino mejora de forma sustancial el rendimiento del modelo base en tareas como FinQA (de 15,86% a 59,23% de exactitud de ejecucion) y TAT-QA (F1 de 19,01 a 56,63), manteniendo una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (familia Nemotron H, tag `nemotron_h`) |
| Parametros totales | 31.577.937.344 (31,58B) |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `max_model_len=4096`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base NVIDIA Nemotron-3.5-Lightning, etiquetada como `nemotron_h` y de tipo mixture-of-experts con aproximadamente 3B parametros activos sobre 31,58B totales. La model card no detalla la composicion exacta de expertos, el mecanismo de atencion ni la longitud de contexto nativa del modelo base.

El ajuste fino se realizo con LoRA de rango 32, tasa de aprendizaje `1e-4`, dos epocas y empaquetado de secuencias desactivado, sobre 13.698 ejemplos deduplicados. La mezcla de datos cubre calculo y razonamiento ejecutable sobre documentos financieros, question answering hibrido texto-tabla, razonamiento empresarial-financiero (calculo, extraccion, razonamiento temporal, prediccion y conocimiento), extraccion de spans numericos de divulgaciones SEC, extraccion de entidades financieras y trayectorias de investigacion financiera con fuentes. Se dio cobertura deliberada a SEC-Num y BizFinBench, manteniendo ejemplos de FinQA, TAT-QA, FinEntity y BigFinanceBench. Los duplicados exactos se eliminaron por fuente antes de construir la mezcla y las filas de evaluacion se excluyeron del entrenamiento. El proceso lo dirigio el Fastino Fine-Tuning Agent, que genero conjuntos de evaluacion, exploro mezclas e hiperparametros, recupero experimentos fallidos y selecciono el adaptador ganador.

## Capacidades

- Razonamiento sobre documentos financieros: interpretacion de filings, estados financieros y tablas.
- Question answering numerico sobre texto y tablas combinados (FinQA, TAT-QA, ConvFinQA).
- Extraccion de spans numericos de divulgaciones SEC (SEC-Num).
- Reconocimiento de entidades financieras (FinEntity).
- Razonamiento empresarial-financiero en nueve tareas de BizFinBench, incluyendo calculo, extraccion, razonamiento temporal, prediccion y conocimiento.
- Investigacion financiera con fundamento en fuentes (source-grounded research trajectories).
- Analisis conversacional multi-turno en dominio financiero.
- Generacion de texto y respuesta a preguntas en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de estados financieros: el modelo puede recibir fragmentos de un 10-K o 10-Q y responder preguntas numericas sobre margenes, variaciones interanuales o ratios, apoyandose en su entrenamiento especifico en FinQA y SEC-Num.
- Extraccion de cifras de divulgaciones SEC: util para pipelines de ingestion que necesitan aislar spans numericos (importes, porcentajes, fechas) de texto regulatorio con alta precision, dado el 87,60% obtenido en SEC-Num.
- Question answering hibrido texto-tabla: en herramientas de research interno donde el analista pega una tabla y un parrafo de contexto y pregunta por una cifra derivada; el modelo rinde bien en TAT-QA (F1 56,63).
- Conversaciones analiticas multi-turno: un asistente que mantiene el hilo de un analisis financiero a lo largo de varias preguntas, evaluado en ConvFinQA con 57,33% de exactitud en held-out pese a no haberse entrenado explicitamente en esa tarea.
- Reconocimiento de entidades financieras: extraccion de empresas, instrumentos y organismos en noticias o informes para construir grafos de conocimiento o indexar documentos, con macro-F1 de 79,54 en FinEntity.
- Investigacion financiera con citas: generacion de respuestas fundamentadas en fuentes documentales, adecuado para borradores de informes que un analista humano revisa y valida.
- Clasificacion y scoring en tareas de business finance: uso en BizFinBench (macro de 57,46% en nueve tareas) para triage de documentos o priorizacion de casos en equipos de analisis.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el checkpoint base Nemotron-3.5-Lightning (29 de julio) con el modelo ajustado, usando los mismos ejemplos, prompts, decoding y evaluador.

| Benchmark | Ambito | Nemotron base | Fastino-Finance | Cambio |
|---|---|---:|---:|---:|
| FinQA (execution accuracy) | dev, n=883 | 15,86% | 59,23% | +43,37 pp |
| TAT-QA (F1) | dev, n=1.668 | 19,01 | 56,63 | +37,62 |
| SEC-Num | matched, n=992 | 79,74% | 87,60% | +7,86 pp |
| FinEntity (macro-F1) | held-out, 3 runs de n=197 | 60,16 | 79,54 | +19,38 |
| BizFinBench (macro 9 tareas) | 690 filas | 49,65% | 57,46% | +7,81 pp |
| ConvFinQA | held-out, n=300 | 15,00% | 57,33% | +42,33 pp |
| FiQA (macro-F1) | held-out, n=1.058 | 35,09 | 41,48 | +6,39 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 66 GB antes de overhead de runtime; con cache KV y activaciones conviene reservar mas.
- GPU recomendadas: una GPU de 80 GB o superior (A100 80GB, H100 80GB) o tensor parallelism entre varias GPU.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en BF16; seria necesaria cuantizacion, de la que no hay informacion publicada.
- Opciones de despliegue: el autor documenta vLLM 0.23.0 con `trust_remote_code=True`, `dtype="bfloat16"` y `max_model_len=4096`. Otras rutas (llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fastino-Nemotron-3.5-Lightning-Finance | 31,58B totales, ~3B activos | no disponible | Finanzas (QA numerico, extraccion, research) | Apache 2.0 | Hugging Face |
| NVIDIA Nemotron-3.5-Lightning | no disponible | no disponible | Proposito general | no disponible | Hugging Face |
| Alternativas financieras especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el checkpoint base, que sirve como referencia de la mejora obtenida. No se dispone de datos de otros modelos financieros especializados en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de las tareas financieras evaluadas no se ha caracterizado de forma exhaustiva.
- Solo ingles: no soporta castellano ni otros idiomas de forma declarada.
- Longitud de contexto no especificada; el ejemplo oficial limita a 4096 tokens, lo que puede ser insuficiente para documentos financieros largos.
- Riesgo de alucinacion en cifras y calculos: aunque mejora mucho en benchmarks, un 59,23% de exactitud en FinQA implica que aproximadamente 4 de cada 10 respuestas de calculo son incorrectas en ese conjunto.
- No es asesoramiento financiero: los outputs no sustituyen asesoramiento profesional; usos de alto impacto requieren validacion independiente y supervision humana cualificada.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento se limita a datos financieros en ingles, lo que puede sesgar el modelo hacia convenciones contables y regulatorias estadounidenses (SEC).
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base.
- Requisitos de hardware elevados para inferencia en BF16 (66 GB), lo que limita el despliegue a infraestructura con GPU de 80 GB o multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastino/Fastino-Nemotron-3.5-Lightning-Finance
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Lightning
- Paper (Fastino Fine-Tuning Agent): https://arxiv.org/abs/2604.09791
- Blog de lanzamiento: https://fastino.ai/blog/fastino-nemotron-3-5-lightning-finance-and-healthcare/
- Sandbox del agente de ajuste fino: https://agent.fastino.ai/
- API de Fastino (entrenamiento e inferencia alojados): https://fastino.ai
- Pagina de entrenamiento: https://fastino.ai/training
- X/Twitter de Fastino: https://x.com/fastinoAI
