# algorithm-intelligence-llc/BOGO-Qwen3-235B-A22B-FinQA

## Resumen

BOGO-Qwen3-235B-A22B-FinQA es un ajuste fino de parametros completos del modelo Qwen3-235B-A22B-Instruct-2507 de Alibaba, desarrollado por Algorithm Intelligence LLC. El modelo no busca ser un asistente financiero general, sino demostrar que su optimizador de memoria BOGO permite entrenar todos los parametros de un modelo de 235.000 millones de parametros (22.000 millones activos por token) en un unico nodo de ocho GPU NVIDIA H200, sin adaptadores ni capas congeladas.

El ajuste se realizo sobre una epoca del dataset FinQA (Chen et al., EMNLP 2021), compuesto por 6.251 preguntas sobre informes financieros de empresas que deben responderse mediante un programa aritmetico corto. El resultado es un modelo especializado que transforma preguntas sobre tablas financieras en programas ejecutables del tipo `subtract(101, 114), divide(#0, 114)`, mejorando la precision de respuesta directa del 48,6% al 77,9% en el conjunto de test de FinQA.

La relevancia del modelo es doble: por un lado, ofrece una receta reproducible de ajuste fino completo sobre hardware asequible para el tamano del modelo (un nodo, 25 minutos de trabajo, 16,60 dolares); por otro, demuestra que el ajuste no destruye el conocimiento previo, ya que conserva el rendimiento del modelo base en PubMedQA (79,2% por verosimilitud). Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), derivada de Qwen3-235B-A22B-Instruct-2507 |
| Parametros totales | 235.093.634.560 (235B) |
| Parametros activos | 22B por token (segun el modelo base) |
| Longitud de contexto | 16.384 tokens en la configuracion de servicio recomendada (vLLM); el modelo base soporta mas, pero no se especifica en la model card |
| Tipos de cuantizacion | no disponible (solo se publican pesos en BF16; el modelo base admite cuantizaciones estandar, pero no se documentan aqui) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), 470,2 GB de repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-235B-A22B-Instruct-2507: 235.000 millones de parametros totales con 22.000 millones activos por token. El ajuste fino es de parametros completos (full fine-tune), sin LoRA ni congelacion de capas, realizado con el optimizador BOGO de Algorithm Intelligence, disenado para reducir el estado de memoria del optimizador. Segun la model card, AdamW con estado de optimizador en 8 bits agota la memoria del nodo en el primer paso, mientras que BOGO alcanza un pico de 120.927 MiB de 143.771 MiB en la GPU mas cargada (84%).

Los datos de entrenamiento son exclusivamente el split de entrenamiento de FinQA: 6.251 preguntas, en el commit `0f16e28` del repositorio (licencia MIT), sin mezclar otros datos. Cada ejemplo es el prompt descrito en la model card (texto previo a la tabla, tabla con celdas separadas por ` | `, texto posterior, pregunta y formato de respuesta) y el programa gold como respuesta. Los ejemplos se concatenaron en bloques de 4.096 tokens, aproximadamente tres por bloque y 32 bloques por paso (cuatro por GPU), entrenando solo las respuestas. Una epoca completa supone 7,7 millones de tokens en 60 pasos, a 9.600 tokens por segundo, con 14 minutos por epoca y 25 minutos de trabajo total en arranque en caliente. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de programas aritmeticos sobre tablas financieras: convierte preguntas de FinQA en secuencias de operaciones (`add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`) con referencias a resultados previos (`#k`) y constantes (`const_N`).
- Razonamiento numerico multi-paso: encadena operaciones mediante referencias a resultados anteriores, lo que permite resolver calculos compuestos (por ejemplo, variaciones porcentuales y ratios).
- Manejo de tablas en texto plano: interpreta tablas con filas y columnas separadas por ` | `, incluyendo operaciones agregadas sobre filas nombradas.
- Respuesta determinista en formato de programa: con temperatura 0 y `max_tokens` 128, la salida es el programa y nada mas, sin prosa.
- Capacidades heredadas del modelo base: al ser un ajuste de una epoca sobre una tarea concreta, conserva gran parte del conocimiento general de Qwen3-235B-A22B-Instruct-2507, incluido el razonamiento por verosimilitud en dominios no entrenados (PubMedQA).
- Soporte de tool calling y agentes: no documentado en la model card; se desconoce si el ajuste preserva estas capacidades del modelo base.
- Capacidades multilingues: solo se declara ingles; el resto de idiomas del modelo base no se evalua.
- Modo thinking: no se menciona en la model card; no disponible.

## Casos de uso

- Extraccion de metricas de informes financieros: dado el texto de un 10-K o un informe anual con tablas, el modelo genera el programa que calcula el ratio solicitado (ROI, margen, variacion interanual). Es adecuado porque fue entrenado exactamente con ese formato de prompt y tabla.
- Automatizacion de analisis de estados financieros: integrado en un pipeline que segmenta el documento, extrae la tabla y formula la pregunta, el modelo devuelve un programa ejecutable que se evalua con un interprete Python para obtener el numero final, eliminando la necesidad de post-procesar prosa.
- Generacion de respuestas verificables en QA financiero: al producir programas en lugar de texto libre, cada respuesta es auditable y reproducible; el 0% de respuestas no ejecutables en el test de FinQA (frente a 235 del modelo base) lo hace apto para entornos donde se exige trazabilidad.
- Evaluacion comparativa de optimizadores de memoria: sirve como referencia reproducible para equipos que quieran validar recetas de ajuste fino completo de modelos de 235B en un solo nodo de ocho H200, con metricas de memoria, velocidad y coste publicadas.
- Investigacion en ajuste fino de parametros completos: permite estudiar como una epoca sobre una tarea estrecha afecta al conocimiento general del modelo (con PubMedQA como sonda de retencion), util para trabajos sobre olvido catastrofico.
- Prototipado de asistentes de analisis de filings: con contexto de 16.384 tokens, puede procesar el texto previo y posterior a una tabla junto con la pregunta en una sola llamada, adecuado para demos internas de analisis documental.
- Benchmarking de serving con vLLM: la configuracion documentada (`--tensor-parallel-size 8 --max-model-len 16384`) y las tasas de entrenamiento (9.600 tokens/s) permiten usarlo como carga de referencia para medir infraestructura de inferencia MoE a gran escala.

## Benchmarks y rendimiento

| Benchmark | Modelo base | BOGO-Qwen3-235B-A22B-FinQA |
|---|---|---|
| FinQA test (1.147 preguntas, exactitud de ejecucion) | 48,6% | 77,9% |
| FinQA test: respuestas que no son un programa ejecutable | 235 | 0 |
| PubMedQA test (500 preguntas, no entrenado): por verosimilitud | 79,2% | 79,2% |
| PubMedQA test (500 preguntas, no entrenado): respuesta directa | 69,2% | 66,2% |

Las cifras de FinQA se obtuvieron con decodificacion greedy servida por vLLM 0.18.1 sobre ocho H200, con una unica ejecucion de entrenamiento y una sola semilla. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 470 GB, por lo que se necesita un nodo con al menos 8 GPU de 80 GB (o 4 H200 de 141 GB) para servirlo sin cuantizar.
- GPU recomendadas: ocho NVIDIA H200 (141 GB cada una) es la configuracion documentada y validada; tambien es viable un nodo de ocho A100 de 80 GB o H100 de 80 GB con tensor parallelism 8.
- GPU de consumo: no cabe en ninguna GPU consumer (ni RTX 4090 de 24 GB ni similares); requeriria cuantizacion agresiva y aun asi no es practico para un MoE de 235B.
- Opciones de despliegue: vLLM 0.18.1 es el servidor documentado (`vllm serve <repo> --tensor-parallel-size 8 --max-model-len 16384`); al ser un modelo transformers con pesos safetensors, es compatible con TGI y otros servidores que soporten qwen3_moe, aunque no se documentan pruebas.
- Latencia y throughput: no se publican metricas de inferencia; solo se documenta el rendimiento de entrenamiento (9.600 tokens/s, 14 minutos por epoca de FinQA, 25 minutos de trabajo completo, 1,16 dolares por millon de tokens a 40 dolares por hora).
- Memoria de entrenamiento: pico de 120.927 MiB de 143.771 MiB en la GPU mas cargada (84%) con BOGO; AdamW con estado en 8 bits agota la memoria en el primer paso en el mismo nodo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Qwen3-235B-A22B-FinQA | 235B totales, 22B activos | 16.384 en servicio | 77,9% | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B-Instruct-2507 (base) | 235B totales, 22B activos | no disponible en esta ficha | 48,6% | Apache 2.0 | Hugging Face |
| Alternativas especializadas en FinQA de menor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparacion directa con el modelo base. No se dispone de datos de otros ajustes FinQA comparables en la informacion suministrada, por lo que la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Entrenado en una unica tarea: sus respuestas a preguntas de estilo FinQA son programas, no prosa, y los porcentajes se expresan como fraccion (0,2 para 20%), lo que puede sorprender a integraciones que esperen texto natural.
- Evaluacion limitada: solo se ha evaluado en FinQA y PubMedQA; no hay datos de MMLU, HumanEval, GSM8K ni de otras tareas, por lo que se desconoce el impacto del ajuste en capacidades generales.
- Posible olvido catastrofico leve: en PubMedQA la respuesta directa cae 3 puntos (de 69,2% a 66,2%), aunque la verosimilitud se mantiene identica (79,2%).
- Riesgo de alucinacion: aunque el modelo produce programas ejecutables (0 respuestas no ejecutables en el test), un programa puede ser sintacticamente valido y numericamente incorrecto; se recomienda validar la salida contra el documento fuente.
- Idioma: solo se declara ingles; no se evalua el rendimiento en castellano ni en otros idiomas.
- Contexto: la configuracion de servicio recomendada limita a 16.384 tokens; documentos financieros mas largos requieren segmentacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es una obra derivada de Qwen3-235B-A22B-Instruct-2507 y se aplican las notas de seguridad y limitaciones del modelo base; "Qwen" es una marca de Alibaba Cloud usada solo para describir el origen.
- Advertencia explicita del autor: nada de lo que produce el modelo constituye asesoramiento financiero.
- Reproducibilidad: los resultados provienen de una unica ejecucion con una sola semilla; no se han publicado intervalos de confianza ni repeticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen3-235B-A22B-FinQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507
- Dataset FinQA (repositorio, commit `0f16e28`): https://github.com/czyssrs/FinQA
- Paper FinQA (Chen et al., EMNLP 2021): no disponible como enlace directo en la informacion suministrada
- Documentacion de vLLM: no disponible como enlace directo en la informacion suministrada
