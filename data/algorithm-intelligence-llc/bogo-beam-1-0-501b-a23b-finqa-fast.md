# algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-FinQA-fast

## Resumen

BOGO-Beam-1.0-501B-A23B-FinQA-fast es un ajuste fino completo (full fine-tune) del modelo base reflection/Beam-1.0-501B-A23B, un modelo Mixture-of-Experts de 501.267.612.352 parametros totales con 23B activos por token, desarrollado por Algorithm Intelligence LLC. El modelo esta especializado en FinQA, una tarea de preguntas y respuestas sobre informes financieros de empresas en la que la respuesta debe ser un programa ejecutable de operaciones aritmeticas y de agregacion sobre tablas.

Su relevancia no reside tanto en la tarea como en la demostracion tecnica: el ajuste fino se realizo sobre todos los parametros de un modelo de 501B en un unico nodo de ocho NVIDIA H200, sin adaptadores ni capas congeladas, empleando BOGO, el optimizador de memoria eficiente de Algorithm Intelligence. El pico de memoria GPU fue de 140.903 MiB de 143.771 MiB en la tarjeta mas cargada (98%), y una epoca completa de FinQA (8,1 millones de tokens en 62 pasos) se completo a 9.874 tokens por segundo, en 13,7 minutos de entrenamiento puro.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con pesos en BF16 que ocupan 1.003 GB, y esta pensado para servirse con vLLM con tensor-parallel de 8 y el parser de razonamiento de Beam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Beam-1.0-501B-A23B |
| Parametros totales | 501.267.612.352 (501B) |
| Parametros activos | 23B por token |
| Longitud de contexto | 8.192 tokens (configuracion de servicio indicada por el autor con `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 1.002,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base reflection/Beam-1.0-501B-A23B: un transformer de tipo Mixture-of-Experts con 501B parametros totales y 23B activos por token. El base incorpora razonamiento previo a la respuesta (etiquetas think) que no puede desactivarse por configuracion, de modo que el ajuste fino se evaluo tanto en modo de respuesta directa como a traves de la interfaz de chat con el minimo esfuerzo de razonamiento.

El entrenamiento consistio en una sola epoca de FinQA (8,1 millones de tokens, 62 pasos con bloques de 4.096 tokens por tarjeta y cuatro bloques por tarjeta) sobre ocho NVIDIA H200, con ajuste completo de todos los parametros mediante el optimizador BOGO. La tasa sostenida fue de 9.874 tokens por segundo (1,13 dolares por millon de tokens a 40 dolares la hora), con un tiempo de entrenamiento de 13,7 minutos y un trabajo completo de extremo a extremo (descarga del base, carga, entrenamiento, evaluacion, guardado y subida) de 44 minutos y 1 segundo. Con la mitad de batch (dos bloques por tarjeta) el pico baja a 113.971 MiB (79%) y la tasa a 9.035 tokens por segundo, con puntuaciones equivalentes. Como referencia, AdamW con estado de optimizador de 8 bits habria requerido unos 3.000 GB (tres nodos similares).

## Capacidades

- Generacion de texto en ingles orientada a preguntas sobre documentos financieros.
- Resolucion de preguntas FinQA mediante programas ejecutables: pasos separados por comas con operadores `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum` y `table_average`, con referencias a resultados previos (`#k`) y constantes (`const_N`).
- Razonamiento previo a la respuesta heredado del base (etiquetas think), aunque el ajuste lo reduce drasticamente: pasa de unos 320 tokens de razonamiento a unos 29 tokens de respuesta inmediata en la interfaz de chat.
- Formato conversacional de un turno de usuario con un prompt muy estructurado (texto previo a la tabla, tabla con celdas separadas por ` | `, texto posterior, pregunta y forma de la respuesta).
- Servicio compatible con endpoints y con vLLM (`--reasoning-parser beam`).
- No hay informacion sobre soporte de tool calling, agentes, vision, audio u otras capacidades del base; el autor indica explicitamente que no se midio lo que el ajuste conserva de las demas habilidades del modelo base.

## Casos de uso

- Extraccion de metricas de informes financieros: dado el texto de un filing y una tabla, el modelo produce un programa de operaciones que se ejecuta para obtener la cifra solicitada; es adecuado porque el ajuste elimina las respuestas que no son programas ejecutables (0 de 1.147 en el conjunto de test frente a 110 del base).
- Automatizacion de analisis de ratios y variaciones interanuales: el modelo encadena pasos `subtract`, `divide` y `#k` sobre filas de tablas, util para calcular ROI, crecimiento o margenes sin escribir logica ad hoc por documento.
- Verificacion auditable de respuestas: al devolver un programa en lugar de texto libre, cada respuesta puede ejecutarse y registrarse, lo que facilita la trazabilidad en entornos de cumplimiento financiero.
- Integracion en pipelines de extraccion documental: el prompt admite texto antes y despues de la tabla, de modo que puede encajarse en un pipeline que ya segmenta tablas de PDF o HTML y las serializa con celdas separadas por ` | `.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia reproducible de que un modelo de 501B puede ajustarse por completo en un nodo de 8 H200 con BOGO, util para equipos que deciden entre LoRA y ajuste completo.
- Servicio de preguntas sobre tablas financieras en produccion: desplegado con vLLM en tensor-parallel 8 y contexto de 8.192 tokens, atiende consultas de un turno con respuestas cortas (unos 29 tokens), lo que reduce coste de generacion frente al base con razonamiento extenso.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de FinQA (1.147 preguntas, precision por ejecucion, decodificacion greedy con vLLM 0.35.0 en ocho H200, una ejecucion de entrenamiento y una semilla):

| Metrica | Base Beam-1.0-501B-A23B | Este modelo |
|---|---|---|
| FinQA, respuesta directa (razonamiento vacio) | 66,3% | 79,9% |
| FinQA, via interfaz de chat, minimo esfuerzo de razonamiento | 74,3% (tras unos 320 tokens de razonamiento) | 79,6% (respuesta inmediata, unos 29 tokens) |
| Respuestas directas que no son un programa ejecutable | 110 | 0 |

Variantes de batch del mismo entrenamiento:

| Epoca de FinQA en 8 H200 | Cuatro bloques por tarjeta | Dos bloques por tarjeta |
|---|---|---|
| Pico de memoria GPU en la tarjeta mas cargada | 140.903 MiB (98%) | 113.971 MiB (79%) |
| Tasa sostenida | 9.874 tokens/s (1,13 $/millon) | 9.035 tokens/s (1,23 $/millon) |
| Pasos | 62 | 124 |
| FinQA, respuesta directa | 79,9% | 79,2% |
| FinQA, via interfaz de chat | 79,6% | 79,0% |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K u otras); el autor senala que no se midio lo que el modelo conserva de las capacidades del base.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan 1.003 GB, por lo que se necesita un nodo con al menos ocho GPU de 141 GB (H200) o equivalente; el autor sirve el modelo con tensor-parallel de 8.
- GPU recomendadas: ocho NVIDIA H200 (141 GB cada una) en un unico nodo, segun la configuracion de servicio publicada. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer en BF16; no se proporcionan datos de cuantizacion que permitan estimar requisitos reducidos.
- Opciones de despliegue: vLLM 0.35.0 con `--tensor-parallel-size 8 --max-model-len 8192 --reasoning-parser beam`, y la variable de entorno `VLLM_FLASHINFER_ALLREDUCE_BACKEND=trtllm` en H200 para evitar el fallo de compilacion del kernel de all-reduce. No hay informacion sobre llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de inferencia; si se indica que la respuesta en modo chat se emite en unos 29 tokens frente a unos 320 tokens de razonamiento del base.
- Entrenamiento: un nodo de ocho H200 con BOGO alcanza 140.903 MiB de pico (98% de la tarjeta mas cargada); con la mitad de batch, 113.971 MiB (79%); con un bloque por tarjeta, 109.575 MiB (76%) y 6.116 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Beam-1.0-501B-A23B-FinQA-fast (este modelo) | 501B totales, 23B activos | 8.192 tokens (servicio) | 79,9% directo / 79,6% chat | Apache 2.0 | Hugging Face, safetensors, 1.002,7 GB |
| reflection/Beam-1.0-501B-A23B (base) | 501B totales, 23B activos | No disponible | 66,3% directo / 74,3% chat | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos especializados en FinQA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones con modelos de la misma categoria.

## Limitaciones y advertencias

- El ajuste se realizo con una sola epoca, una sola ejecucion y una sola semilla; las diferencias de 0,7 puntos entre configuraciones de batch estan dentro de la variabilidad esperada (ocho preguntas de 1.147).
- Solo se evaluo FinQA; el autor advierte que no se midio que capacidades del modelo base se conservan tras el ajuste, por lo que su uso fuera de esa tarea no esta respaldado por datos.
- El modelo solo declara ingles como idioma; no hay informacion sobre rendimiento en castellano u otros idiomas.
- El prompt de entrenamiento es muy especifico (un turno de usuario con texto previo, tabla serializada con ` | `, texto posterior, pregunta y la ultima frase literal que define el formato de programa). Desviarse de ese formato puede degradar la precision.
- El base razona antes de responder y no permite desactivarlo por configuracion; este ajuste reduce el razonamiento a unos 29 tokens, pero el comportamiento fuera del formato FinQA no esta caracterizado.
- Riesgo de alucinacion no cuantificado: aunque el modelo devuelve programas ejecutables, la correccion de los operandos extraidos de la tabla no se evalua por separado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni informacion sobre sesgos del modelo base.
- Requisitos de despliegue muy altos (1.003 GB de pesos, ocho H200); no hay datos de cuantizacion que faciliten el despliegue en hardware menor.
- Existe una variante de batch reducido con memoria libre (79% de pico) que obtiene puntuaciones equivalentes; la version "fast" presentada aqui satura la memoria al 98%, lo que deja poco margen para ejemplos mas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-FinQA-fast
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Repositorio de FinQA: https://github.com/czyssrs/FinQA
