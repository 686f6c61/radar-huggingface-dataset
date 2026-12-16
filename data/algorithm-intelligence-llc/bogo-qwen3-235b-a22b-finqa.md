# algorithm-intelligence-llc/BOGO-Qwen3-235B-A22B-FinQA

## Resumen

BOGO-Qwen3-235B-A22B-FinQA es un ajuste fino completo (full fine-tune) del modelo Qwen3-235B-A22B-Instruct-2507 de Alibaba, publicado por Algorithm Intelligence LLC. Su proposito principal es demostrar la viabilidad de entrenar todos los parametros de un modelo MoE de 235.000 millones de parametros (22.000 millones activos por token) en un unico nodo de ocho NVIDIA H200, utilizando el optimizador de memoria eficiente BOGO desarrollado por la propia compania. El modelo resultante esta especializado en responder preguntas sobre documentos financieros (FinQA) generando programas ejecutables en lugar de texto libre.

La relevancia de esta ficha es doble: por un lado, muestra un caso practico de fine-tuning completo de un modelo de escala frontera con hardware accesible (un solo nodo); por otro, el modelo resultante mejora la precision en FinQA del 48,6% al 77,9% manteniendo el rendimiento en tareas no entrenadas como PubMedQA (79,2% por verosimilitud, identico al modelo base). Se distribuye bajo licencia Apache 2.0, en formato safetensors y compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE) |
| Parametros totales | 235.093.634.560 (235B) |
| Parametros activos | 22B por token |
| Longitud de contexto | 16.384 tokens (configuracion de servicio recomendada con vLLM; no se especifica la maxima nativa) |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 470,2 GB |
| Modelo base | Qwen/Qwen3-235B-A22B-Instruct-2507 |
| Tipo de ajuste | Full fine-tune (todos los parametros, sin adaptadores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 MoE del base: un transformer con mezcla de expertos de 235B parametros totales y 22B activos por token. El ajuste fino se realizo sobre el split de entrenamiento de FinQA (Chen et al., EMNLP 2021), compuesto por 6.251 preguntas sobre informes financieros de empresas, con respuestas en forma de programa ejecutable. No se mezclaron otros datos y no se utilizaron los splits de validacion ni de test.

El entrenamiento consistio en una epoca completa (7,7 millones de tokens en 60 pasos) con ejemplos concatenados en bloques de 4.096 tokens (aproximadamente tres ejemplos por bloque, 32 bloques por paso, cuatro por tarjeta). Solo se calcularon perdidas sobre las respuestas. El pico de memoria GPU fue de 120.927 MiB de 143.771 MiB en la tarjeta mas cargada (84%), mientras que AdamW con estado de optimizador de 8 bits agota la memoria en el primer paso en el mismo nodo. La tasa sostenida fue de 9.600 tokens por segundo, con un tiempo de entrenamiento de 13,4 minutos (8,95 USD a 40 USD/hora). El trabajo completo en un nodo alquilado (descarga del modelo base, carga, entrenamiento, evaluaciones, guardado y subida) tardo 24 minutos y 54 segundos (16,60 USD).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-235B-A22B-Instruct-2507.
- Resolucion de preguntas sobre documentos financieros (FinQA) mediante la generacion de programas ejecutables con operaciones aritmeticas y de tabla (add, subtract, multiply, divide, exp, greater, table_max, table_min, table_sum, table_average).
- Razonamiento multi-paso dentro del programa generado (referencias a resultados previos mediante #k).
- Soporte de tool calling y function calling: no documentado en la informacion disponible, aunque el modelo base Qwen3 lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: formato de respuesta estricto como programa FinQA, con porcentajes expresados como fraccion (0,2 para 20%).

## Casos de uso

- Analisis automatizado de informes financieros: el modelo recibe el texto y las tablas de un filing (por ejemplo, 10-K) y devuelve un programa que calcula ratios, variaciones interanuales o medias sobre filas de la tabla. Es adecuado porque el ajuste especifico en FinQA eleva la precision de ejecucion al 77,9% frente al 48,6% del base.
- Extraccion de metricas financieras en pipelines de datos: integrado en un sistema que parsea documentos contables y ejecuta el programa generado para obtener valores numericos verificables, eliminando la ambiguedad del texto libre.
- Auditoria y verificacion de calculos financieros: al generar programas ejecutables, cada respuesta es reproducible y auditable, lo que facilita la validacion por parte de equipos de compliance.
- Generacion de respuestas en asistentes financieros internos: el modelo puede responder preguntas sobre tablas de resultados con formato controlado (fracciones en lugar de porcentajes), reduciendo errores de interpretacion.
- Investigacion sobre fine-tuning eficiente en memoria: el modelo sirve como referencia reproducible para estudiar el entrenamiento completo de modelos MoE de gran escala en un solo nodo de H200.
- Evaluacion comparativa de metodos de optimizacion: permite comparar el rendimiento de BOGO frente a AdamW de 8 bits en tareas de dominio especifico, con metricas publicadas de memoria, velocidad y calidad.
- Procesamiento de preguntas sobre series temporales de tablas: las operaciones table_max, table_min, table_sum y table_average permiten responder consultas agregadas sobre filas de tablas financieras sin post-procesado.

## Benchmarks y rendimiento

| Benchmark | Modelo base | BOGO-Qwen3-235B-A22B-FinQA |
|---|---|---|
| FinQA test (1.147 preguntas, precision de ejecucion) | 48,6% | 77,9% |
| FinQA: respuestas que no son un programa ejecutable | 235 | 0 |
| PubMedQA test (500 preguntas, no entrenado) - por verosimilitud | 79,2% | 79,2% |
| PubMedQA test (500 preguntas, no entrenado) - respuesta directa | 69,2% | 66,2% |

Las metricas se obtuvieron con decodificacion greedy, servido con vLLM 0.18.1 en un nodo de ocho H200, con una unica ejecucion de entrenamiento y una semilla. FinQA se puntua por precision de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en BF16 ocupa 470 GB, por lo que requiere al menos 8 GPU con 80 GB o 4 GPU con 141 GB (H200) para cargar los pesos. El pico de memoria durante el entrenamiento fue de 120.927 MiB (84% de una H200 de 141 GB), pero la inferencia con vLLM y tensor-parallel-size 8 es la configuracion documentada.
- GPU recomendadas: ocho NVIDIA H200 (141 GB cada una) es la configuracion de referencia del autor. No se documentan configuraciones con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no. Los 470 GB en BF16 superan la VRAM de cualquier GPU consumer individual y requieren multiples GPU de datacenter.
- Opciones de despliegue: vLLM 0.18.1 con `--tensor-parallel-size 8 --max-model-len 16384` es la unica documentada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se documentan para inferencia. Para entrenamiento, la tasa sostenida fue de 9.600 tokens por segundo en ocho H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FinQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Qwen3-235B-A22B-FinQA | 235B (22B activos) | 16.384 (servicio vLLM) | 77,9% (precision de ejecucion) | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B-Instruct-2507 (base) | 235B (22B activos) | No disponible en la informacion | 48,6% (precision de ejecucion) | Apache 2.0 | Hugging Face |
| Modelos FinQA especializados de menor tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas con otros modelos especializados en FinQA en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea: las respuestas a preguntas estilo FinQA son programas, no prosa, y los porcentajes se expresan como fraccion (0,2 para 20%).
- No evaluado mas alla de los dos tests mencionados (FinQA y PubMedQA); en PubMedQA la respuesta directa cae 3 puntos respecto al base.
- El modelo no constituye asesoramiento financiero; aplican las limitaciones y notas de seguridad del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible, pero hereda los del modelo base Qwen3-235B-A22B-Instruct-2507.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el formato de programa ejecutable reduce la ambiguedad pero no elimina errores de seleccion de operaciones o valores.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser obra derivada de Qwen3-235B-A22B-Instruct-2507 se deben respetar las condiciones de la licencia del modelo base.
- Caveat para produccion: el prompt de entrenamiento exige un formato muy especifico (texto antes de la tabla, tabla con celdas separadas por ` | `, texto despues, pregunta y forma de respuesta con el parrafo final literal). Desviarse de este formato puede degradar el rendimiento.
- El modelo se distribuye en BF16 (470 GB), lo que exige infraestructura de multiples GPU de datacenter para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen3-235B-A22B-FinQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Paper FinQA (Chen et al., EMNLP 2021): no disponible como enlace directo en la informacion proporcionada
- Repositorio de BOGO (Algorithm Intelligence): no disponible en la informacion proporcionada
