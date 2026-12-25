# mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb

## Resumen

Llama-3.1-8B-Instruct-Batch16-aries-rb es un paquete de despliegue del modelo Llama-3.1-8B-Instruct de Meta, compilado por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de una variante cuantizada y optimizada del checkpoint oficial `meta-llama/Llama-3.1-8B-Instruct` (commit `0e9e39f2`), acompañada de los ficheros que carga el runtime de Mobilint para ejecutar inferencia sobre hardware NPU.

La relevancia de este repositorio es practica: permite ejecutar un LLM de 8.000 millones de parametros en un acelerador especifico de borde con cuantizacion mixta de 4 y 8 bits, un tamaño de lote de 16 y una ventana de contexto operativa de 4.096 tokens (con secuencia de entrada maxima de 1.024). El repositorio pesa 31,8 GB e incluye un artefacto compilado `decoder.mxq` de unos 4,1 GB y pesos en `safetensors` de unos 2,1 GB.

La evaluacion publicada en la model card reporta una retencion de precision del 95,05 % frente al modelo en coma flotante en MMLU validation (5-shot), lo que sitúa la degradacion por cuantizacion en torno a 3,3 puntos porcentuales absolutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Llama 3.1, compilado para NPU aries-rb |
| Parametros totales | 8.030 millones (modelo base); 525.336.576 parametros listados en metadatos de pesos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de cache maxima; longitud maxima de secuencia 1.024 tokens en esta variante |
| Tipos de cuantizacion | Mixta: pesos de 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y de 8 bits (router, value, key/value); activaciones de 16 bits (ffn, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Llama 3.1) |
| Licencia | llama3.1 (licencia de Llama 3.1 Community License) |
| Formato de pesos | safetensors, `decoder.mxq` (artefacto compilado NPU), configuracion y tokenizer en JSON |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only con atencion por cabezas agrupadas (GQA) y activacion SwiGLU en las capas FFN, entrenado originalmente por Meta con datos de contexto largo y ajuste de instrucciones. Mobilint no ha reentrenado el modelo: parte del checkpoint `0e9e39f2` y aplica un proceso de compilacion y cuantizacion especifico para su NPU aries-rb.

El proceso de compilacion usa un dataset de calibracion propio de Mobilint (`mobilint/Llama-3.1-8B-Instruct_CalibrationDataset`) y produce la variante `llm-b16-s1024-c4k-cut3-global8`, con lote de 16, secuencia maxima de 1.024, cache maxima de 4.096 y chunks de prefill de 256 tokens por modo de nucleo. Las capas corren en modos de nucleo mixtos (`core_mode: auto`). Los anchos de bit por proyeccion se indican en la tabla de cuantizacion: rutas de feed-forward e `output` a 4 bits de peso con activaciones de 16 bits, mientras que `query`, `key`, `head`, `router` y `value` combinan pesos de 4 u 8 bits con activaciones de 8 bits.

## Capacidades

- Generacion de texto en modo conversacional (el modelo base es una variante Instruct ajustada con RLHF y DPO por Meta).
- Razonamiento multi-paso y respuesta a instrucciones, heredados de Llama-3.1-8B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Soporte de tool calling y function calling con las plantillas de chat de Llama 3.1.
- Capacidades multilingues segun el modelo base (la model card de esta variante no detalla la lista de idiomas).
- Ejecucion en hardware NPU aries-rb con procesamiento por lotes (batch size 16) y cache de hasta 4.096 tokens.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en esta variante.

## Casos de uso

- Inferencia en dispositivos de borde: el modelo esta compilado para la NPU aries-rb de Mobilint, por lo que es adecuado para despliegues donde no hay GPU disponible y se requiere ejecutar un LLM de 8B en hardware dedicado de bajo consumo.
- Atencion al cliente automatizada: el lote de 16 y la cache de 4.096 tokens permiten gestionar conversaciones multi-turno concurrentes con contexto moderado.
- Generacion de codigo asistida en entornos locales: al ser una variante de Llama 3.1 Instruct, mantiene la capacidad de autocompletado y generacion de codigo del modelo base, con una degradacion controlada (retencion del 95 % en MMLU).
- Procesamiento por lotes de documentos: el esquema de prefill con chunks de 256 tokens y cache precomputada en longitudes 1.024, 2.048 y 3.072 esta pensado para cargas donde se reutiliza contexto compartido.
- Clasificacion y extraccion de informacion estructurada: tareas de resumen, etiquetado y extraccion de entidades en pipelines internos, aprovechando la licencia Llama 3.1 para uso comercial.
- Prototipado de agentes con tool calling: el modelo puede integrarse en flujos que requieran invocar funciones externas, siempre que el runtime `vllm-mblt` o `transformers-mblt` soporte la plantilla de chat de Llama 3.1.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de la cuantizacion mixta 4/8 bits frente al modelo en coma flotante en tareas de MMLU.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,6401 | 0,6734 | 95,05 % |

Solo se ha publicado el resultado de MMLU validation en la informacion disponible. No hay datos de HumanEval, GSM8K, MT-Bench ni otros benchmarks en la model card.

## Requisitos de hardware

- Hardware objetivo: NPU aries-rb de Mobilint (target device declarado en la model card). No se especifica compatibilidad con GPU convencionales en esta variante.
- El artefacto compilado `decoder.mxq` ocupa aproximadamente 4,1 GB y los pesos en `safetensors` unos 2,1 GB; el repositorio completo ocupa 31,8 GB, por lo que el almacenamiento necesario para el despliegue debe contemplar ese tamano total.
- Memoria necesaria en tiempo de ejecucion: no disponible de forma explicita, pero la cache maxima de 4.096 tokens con lote 16 y activaciones de 8/16 bits implica un consumo adicional al de los pesos.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (integracion con `transformers`) y `vllm-mblt` 0.11.0 (integracion con vLLM). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe esperar ejecucion en GPU de consumo (RTX 4090, etc.) sin recompilar el modelo, dado que los artefactos estan compilados para la NPU aries-rb.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb | 8B (cuantizado 4/8 bits) | 4.096 cache / 1.024 secuencia | 0,6401 (5-shot, NPU) | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 tokens | 0,6734 (5-shot, float) | llama3.1 | Hugging Face |
| Otras variantes cuantizadas de Llama-3.1-8B | no disponible | no disponible | no disponible | llama3.1 | no disponible |

No se dispone de datos de otros modelos compilados para NPU aries-rb en la informacion proporcionada. La comparativa mas directa es con el modelo base en coma flotante, del que esta variante hereda arquitectura y licencia.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: retencion del 95,05 % en MMLU validation, con una caida de 3,3 puntos porcentuales frente al modelo en coma flotante.
- La longitud maxima de secuencia en esta variante es de 1.024 tokens y la cache maxima de 4.096, muy por debajo de los 131.072 tokens de contexto del Llama 3.1 8B original. No es adecuado para tareas que requieran contexto largo.
- Requiere `trust_remote_code=True` tanto en `transformers-mblt` como en `vllm-mblt`, lo que implica ejecutar codigo del autor del repositorio.
- El modelo esta acoplado al hardware aries-rb de Mobilint; no es portable a GPU sin un nuevo proceso de compilacion.
- La model card no detalla la lista de idiomas soportados ni sesgos conocidos especificos de esta variante; deben asumirse los del modelo base Llama 3.1.
- Riesgo de alucinacion inherente a los LLM de 8B, no mitigado en esta variante.
- La licencia llama3.1 impone restricciones de uso comercial segun la Llama 3.1 Community License; el repositorio no concede derechos adicionales sobre los del modelo base.
- Solo se ha publicado evaluacion en MMLU; no hay evidencia publicada sobre codigo, matematicas, tool calling o agentes en esta variante concreta.
- El repositorio ocupa 31,8 GB, lo que puede ser relevante para despliegues con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Llama-3.1-8B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint base (commit): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Llama-3.1-8B-Instruct_CalibrationDataset/tree/e5fdbff692261bf31864090932ed239fb72c6ff3
