# mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb

## Resumen

`mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb` es una compilacion cuantizada de `meta-llama/Llama-3.2-3B-Instruct` preparada por Mobilint para ejecutarse sobre su NPU aries-rb. No es un modelo entrenado desde cero: es un artefacto de despliegue que contiene los pesos convertidos, el grafo compilado y el runtime necesario para inferencia en ese acelerador concreto, con un tamano de lote de 16 y una longitud maxima de secuencia de 1024 tokens.

El modelo base es un transformer decoder-only de 3.000 millones de parametros con ventana de contexto de 128.000 tokens en su version original. La variante de Mobilint recorta esa ventana a 1024 tokens de secuencia y 4096 de cache, aplica cuantizacion mixta (mayoritariamente 4 bits en pesos, con 8 bits en router, value y head) y expone el modelo a traves de `transformers-mblt` y `vllm-mblt`, dos forks de las librerias estandar.

Su relevancia es acotada pero clara: permite a desarrolladores que trabajan con hardware aries-rb desplegar un Llama 3.2 3B Instruct con una perdida de precision medida del 5,7 % en MMLU respecto al modelo en coma flotante, sin necesidad de recompilar el grafo ni de gestionar manualmente la cuantizacion. Para el resto de usuarios, el modelo base original es la opcion recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU aries-rb |
| Parametros totales | 3B en el modelo base; 394.002.432 tensores reportados en metadatos del Hub para este artefacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima; cache maxima de 4096 tokens |
| Tipos de cuantizacion | Mixta: pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones de 8 y 16 bits segun proyeccion |
| Idiomas soportados | No disponible en la model card (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (heredada del modelo base, sin derechos adicionales) |
| Formato de pesos | safetensors (`model.safetensors`, 1,57 GB) + grafo compilado propietario `decoder.mxq` (1,86 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU en las capas feed-forward. El modelo base fue entrenado por Meta con datos de hasta 9 billones de tokens, seguido de ajuste supervisado y optimizacion con preferencias humanas (RLHF/DPO). La model card de este repositorio no aporta detalles adicionales sobre el entrenamiento, solo la procedencia del checkpoint (`0cb88a4f764b7a12671c53f0838cd831a0843b95`).

La contribucion tecnica de Mobilint es la compilacion para su NPU aries-rb, identificada como variante `llm-b16-s1024-c4k-cut3-global8`. El esquema de inferencia es `global8`, con un tamano de lote de 16, `maxSequenceLength` de 1024, `maxCacheLength` de 4096 y `maxCoreDataLength` de 256. Las capas se ejecutan en modos de nucleo mixtos (el `config.json` fija `core_mode: auto`), con un tamano de chunk de prefill de 256 tokens por modo. La calibracion se realizo con un dataset publicado por Mobilint (`Llama-3.2-3B-Instruct_CalibrationDataset`), y el artefacto incluye un `proxy_llama.py` y un manifiesto de runtime (`HF_RUNTIME_MANIFEST.json`) que el runtime de Mobilint carga al inicializar el modelo.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Razonamiento de proposito general, matematicas basicas y generacion de codigo (capacidades del Llama 3.2 3B Instruct original).
- Soporte de tool calling y function calling segun el formato de Llama 3.2 Instruct.
- Capacidad multilingue limitada a los idiomas del modelo base (la model card no declara idiomas para esta variante).
- Inferencia por lotes de hasta 16 secuencias simultaneas gracias al esquema `Batch16`.
- Ejecucion en NPU aries-rb mediante `transformers-mblt` (0.8.0) o `vllm-mblt` (0.11.0).
- No incluye vision, audio ni modo de razonamiento explicito (el modelo base Llama 3.2 3B es solo texto).

## Casos de uso

- Despliegue en produccion sobre hardware aries-rb: el artefacto esta compilado especificamente para esa NPU, por lo que se usa cuando el entorno de inferencia ya es aries-rb y se quiere evitar recompilar el grafo o rehacer la cuantizacion.
- Atencion al cliente automatizada en entornos con ventana corta: con 1024 tokens de secuencia y cache de 4096, es adecuado para conversaciones multi-turno breves o para resumir y responder consultas frecuentes en un chatbot de soporte.
- Clasificacion y extraccion de informacion por lotes: el tamano de lote de 16 permite procesar 16 peticiones simultaneas en tareas de etiquetado, extraccion de entidades o moderacion de contenido.
- Generacion de codigo asistida en IDE o pipelines internos: hereda la capacidad de codigo de Llama 3.2 3B Instruct y puede integrarse en flujos de autocompletado o generacion de tests donde la latencia en NPU sea aceptable.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion mixta (4/8 bits) frente al modelo en coma flotante en tareas de razonamiento (MMLU retention del 94,28 %).
- Prototipado de agentes con tool calling: el modelo base soporta function calling, por lo que puede usarse en flujos de agente de un solo paso o cadenas cortas donde no se requiera contexto largo.
- Investigacion sobre despliegue en aceleradores dedicados: util para estudiar el rendimiento de Llama 3.2 3B en NPUs y comparar con implementaciones en GPU.

## Benchmarks y rendimiento

La model card reporta una unica evaluacion, medida sobre el conjunto completo de validacion de MMLU con protocolo 5-shot y comparada con el modelo en coma flotante sobre el mismo conjunto y muestra:

| Benchmark | Protocolo | Muestra | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Accuracy | 0,5598 | 0,5937 | 94,28 % |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (unico dispositivo soportado por este artefacto).
- VRAM/RAM estimada: no disponible de forma explicita; el repositorio ocupa 15,3 GB y los ficheros principales son `model.safetensors` (1,57 GB) y `decoder.mxq` (1,86 GB), por lo que el peso en memoria del modelo compilado ronda los 3,4 GB mas el overhead del runtime.
- GPU recomendadas: no aplica; el artefacto no esta pensado para GPU. Para GPU se recomienda usar el modelo base `meta-llama/Llama-3.2-3B-Instruct` en safetensors.
- Cabe en GPU consumer: no aplica a este artefacto. El modelo base de 3B en cuantizacion 4 bits cabe en GPUs consumer de 8 GB o mas.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `trust_remote_code=True`, o `vllm-mblt==0.11.0` (este ultimo es el que se uso para la evaluacion). No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El esquema `Batch16` sugiere un diseno orientado a throughput por lotes, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb | 3B (cuantizado 4/8 bits) | 1024 (cache 4096) | llama3.2 | Hugging Face, solo NPU aries-rb | MMLU 5-shot: 0,5598 en NPU (94,28 % retencion vs float) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 | llama3.2 | Hugging Face, GPU/CPU | Modelo base en coma flotante; MMLU 5-shot de referencia 0,5937 |
| Llama-3.2-1B-Instruct | 1B | 128.000 | llama3.2 | Hugging Face | Menor coste, menor calidad; no compilado para aries-rb |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y contexto mayor, sin soporte aries-rb |

## Limitaciones y advertencias

- La ventana de contexto efectiva es de 1024 tokens, muy inferior a los 128.000 del modelo base; no es adecuado para documentos largos ni conversaciones extensas.
- La cuantizacion mixta introduce una perdida medible: 5,72 puntos porcentuales en MMLU 5-shot (0,5598 frente a 0,5937), con una retencion del 94,28 %.
- El artefacto solo funciona en NPU aries-rb con las versiones exactas de runtime indicadas (`transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`); no es portable a GPU ni a CPU.
- La licencia `llama3.2` impone restricciones de uso comercial y requiere aceptar los terminos de Meta; el repositorio no concede derechos adicionales.
- La model card no declara idiomas soportados para esta variante; las capacidades multilingues dependen del modelo base y pueden degradarse tras la cuantizacion.
- Riesgo de alucinacion inherente a un modelo de 3B: no es fiable en tareas de razonamiento complejo, matematicas avanzadas ni hechos especializados sin verificacion.
- No se publican datos de sesgo, toxicidad ni evaluaciones de seguridad para esta variante compilada.
- El modelo base Llama 3.2 tiene fecha de corte de conocimiento de diciembre de 2023; no conoce eventos posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Llama-3.2-3B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint exacto del modelo base: `meta-llama/Llama-3.2-3B-Instruct@0cb88a4f764b7a12671c53f0838cd831a0843b95`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Llama-3.2-3B-Instruct_CalibrationDataset/tree/86dc5c7fd2940edd46f2045b0ba8f3f2a77ce753
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paquetes PyPI: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
