# algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA

## Resumen

BOGO-Nemotron-3-Nano-30B-A3B-FinQA es un ajuste fino completo (full fine-tune) del modelo NVIDIA Nemotron 3 Nano 30B-A3B, desarrollado por Algorithm Intelligence LLC. El modelo parte del checkpoint base de NVIDIA en BF16 y se ha entrenado sobre la tarea FinQA: responder preguntas sobre informes financieros de empresas (filings) generando un programa aritmetico corto en lugar de prosa. La relevancia del artefacto es doble: por un lado demuestra la viabilidad de especializar un modelo de 30B en una tarea concreta, y por otro sirve como prueba de concepto de BOGO, el optimizador de memoria de Algorithm Intelligence que permite fine-tuning de parametros completos en una sola GPU H200.

El modelo conserva la arquitectura del base (familia Nemotron H, con capas hibridas) y sus 31.577.937.344 parametros totales. El ajuste se realizo durante una sola epoca sobre el split de entrenamiento de FinQA (6.251 preguntas, 7,70 millones de tokens), sin adaptadores ni capas congeladas, usando AdamW con estado de optimizador de 8 bits y alcanzando un pico de 102.667 MiB de 143.771 MiB en una H200.

El resultado mas llamativo es la mejora en FinQA test (1.147 preguntas): la respuesta directa pasa del 10,1% en el modelo base al 76,1% en este ajuste, mientras que la respuesta con razonamiento sube del 67,3% al 73,2%. En PubMedQA (no entrenado) se observa una mejora moderada, lo que sugiere que el ajuste no destruye por completo el conocimiento previo. Es un modelo de nicho, en ingles, con licencia NVIDIA Nemotron Open Model License y orientado a evaluacion e investigacion mas que a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, tag `nemotron_h` en transformers) |
| Parametros totales | 31.577.937.344 (31,58B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion; el ejemplo de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (los pesos del repo estan en BF16, formato del base) |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (repo de 126,3 GB, requiere `custom_code` y `trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron 3 Nano 30B-A3B, identificada en transformers con la etiqueta `nemotron_h`. La model card no detalla la composicion interna (atencion, mezcla de expertos o capas de estado), por lo que no se puede confirmar aqui si el sufijo A3B implica parametros activos de 3B ni la naturaleza exacta de las capas hibridas. Lo que si se especifica es que el ajuste es de parametros completos: no hay adaptadores, no hay capas congeladas y los pesos resultantes se guardan en el formato del modelo base.

El entrenamiento consistio en una epoca sobre el split de entrenamiento de FinQA (Chen et al., EMNLP 2021), 6.251 preguntas en 7,70 millones de tokens y 123 pasos. Los ejemplos se concatenaron en bloques de 4.096 tokens (unas tres preguntas por bloque, 16 bloques por paso) y solo se entreno sobre las respuestas. Se uso AdamW con estado de optimizador de 8 bits sobre una unica NVIDIA H200, con un pico de 102.667 MiB (71% de la memoria). El rendimiento sostenido fue de 12.184 tokens por segundo (0,114 USD por millon de tokens a 5 USD/hora) y el trabajo completo, con arranque en caliente, duro 15,2 minutos (1,27 USD). No se menciona RLHF ni DPO; es un ajuste supervisado sobre pares prompt-respuesta.

## Capacidades

- Generacion de programas aritmeticos para preguntas sobre tablas financieras: dado el texto de un filing, una tabla y una pregunta, produce una secuencia de operaciones (`add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`) con referencias a pasos anteriores (`#k`).
- Respuesta directa y respuesta con razonamiento: el modo de razonamiento se controla con `enable_thinking` en el chat template; con razonamiento activo, el programa aparece tras las etiquetas think.
- Razonamiento multi-paso aritmetico: encadena operaciones usando el resultado de pasos previos, lo que permite calcular ratios, variaciones y comparaciones sobre series de datos.
- Manejo de tablas en formato textual: una fila por linea y celdas separadas por ` | `, tal como se entreno.
- Capacidades generales heredadas del base (generacion de texto, conversacion, conocimiento general), aunque no evaluadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponible.

## Casos de uso

- Extraccion de metricas de informes anuales: el modelo recibe el texto y la tabla de un 10-K y devuelve un programa que calcula, por ejemplo, el margen bruto o la variacion interanual de ingresos; encaja porque el ajuste se entreno exactamente con ese formato de prompt.
- Automatizacion de analisis financiero repetitivo: en un pipeline que procesa cientos de filings, el modelo genera programas verificables por ejecucion (execution accuracy), lo que permite validar cada respuesta numericamente antes de publicarla.
- Generacion de respuestas auditables: al devolver un programa en lugar de prosa, cada resultado se puede reproducir y auditar paso a paso, algo util en entornos de compliance y auditoria interna.
- Evaluacion de pipelines de QA financiero: sirve como modelo de referencia para comparar sistemas de extraccion de tablas y de razonamiento aritmetico sobre FinQA, dado que su puntuacion esta documentada.
- Prototipado de asistentes de analisis de ratios: con temperatura 0 y `max_tokens` bajo, se puede integrar en un servicio de vLLM que responda consultas de ratios y variaciones sobre tablas ya extraidas.
- Investigacion sobre fine-tuning eficiente en memoria: el modelo es un artefacto de demostracion de BOGO; sirve para reproducir el experimento de entrenar un 30B completo en una sola H200 y medir coste y calidad.
- Deteccion de errores en tablas financieras: comparando el programa generado con el resultado esperado se pueden senalar filas o celdas mal extraidas en un proceso de digitalizacion de documentos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Modelo base | Este modelo |
|---|---|---|---|
| FinQA test (1.147 preguntas) | Respuesta directa | 10,1% | 76,1% |
| FinQA test (1.147 preguntas) | Con razonamiento | 67,3% | 73,2% |
| PubMedQA test (500 preguntas, no entrenado) | Por verosimilitud | 67,2% | 69,4% |
| PubMedQA test (500 preguntas, no entrenado) | Respuesta directa | 38,2% | 47,6% |
| PubMedQA test (500 preguntas, no entrenado) | Con razonamiento | 63,2% | 66,6% |

FinQA se puntua por execution accuracy, con decodificacion greedy y servido con vLLM 0.18.1. Los resultados provienen de una unica ejecucion de entrenamiento y una sola semilla. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 63 GB (30B parametros x 2 bytes), mas cache KV y overhead; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100 80 GB, A100 80 GB. Para el ejemplo de la model card se uso vLLM 0.18.1 con `--trust-remote-code`, `--max-model-len 16384`, `--attention-backend TRITON_ATTN` y `--mamba-ssm-cache-dtype float32`.
- Cabe en GPU de consumo: no en BF16; una RTX 4090 (24 GB) no puede alojar los pesos completos. No se documentan cuantizaciones GGUF ni versiones en 4 bits en la informacion disponible.
- Opciones de despliegue: vLLM 0.18.1 (probado), transformers con `trust-remote-code`. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se midieron 12.184 tokens/s en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA (directa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Nano-30B-A3B-FinQA | 31,58B | no disponible (ejemplo a 16.384) | 76,1% | NVIDIA Nemotron Open Model License | Hugging Face, 103 descargas |
| NVIDIA Nemotron 3 Nano 30B-A3B (base) | 31,58B | no disponible | 10,1% | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| BOGO-Nemotron-3-Super-120B (hermano, 4x H200) | ~120B | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (algorithm-intelligence-llc) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de otros modelos especializados en FinQA para una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado en una unica tarea: sus respuestas a preguntas estilo FinQA son programas, no prosa, y las porcentajes se dejan como fraccion (0,2 para 20%).
- Solo se ha evaluado en FinQA y PubMedQA; no hay evaluacion mas alla de esas dos pruebas.
- Idioma limitado al ingles; el prompt de entrenamiento y las tablas estan en ingles.
- Riesgo de alucinacion en la seleccion de filas o constantes de la tabla, especialmente con tablas mal formateadas o fuera del esquema entrenado.
- No es asesoramiento financiero; se aplican las limitaciones y notas de seguridad del modelo base.
- Licencia: es una obra derivada de NVIDIA Nemotron 3 Nano 30B-A3B bajo la NVIDIA Nemotron Open Model License; al redistribuir el modelo o derivados hay que incluir copia de la licencia y mantener los avisos de copyright y atribucion de NVIDIA.
- Requiere `trust-remote-code` y `custom_code` en transformers, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar.
- El repositorio pesa 126,3 GB, lo que condiciona el almacenamiento y la descarga.
- El entrenamiento uso una sola semilla y una sola ejecucion; la varianza de los resultados no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset FinQA (codigo y datos): https://github.com/czyssrs/FinQA
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Copia de la licencia en el repositorio: LICENSE_NVIDIA.txt (incluido en el repo de Hugging Face)
- Hermano de mayor tamano (BOGO-Nemotron-3-Super-120B): https://huggingface.co/algorithm-intelligence-llc (repositorio del autor; la model card lo menciona sin URL directa)
