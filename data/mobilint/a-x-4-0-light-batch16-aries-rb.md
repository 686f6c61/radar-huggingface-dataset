# mobilint/A.X-4.0-Light-Batch16-aries-rb

## Resumen

A.X-4.0-Light-Batch16-aries-rb es una compilación del modelo de lenguaje A.X-4.0-Light de SK Telecom, publicada por Mobilint para su acelerador NPU aries-rb. No es un modelo entrenado desde cero: es un artefacto de despliegue que contiene los pesos cuantizados y empaquetados (formato propietario `.mxq` más un `model.safetensors` de apoyo) junto con el runtime necesario para ejecutar inferencia sobre hardware aries-rb con un tamaño de lote de 16.

El modelo subyacente es un transformer de tipo Qwen 2.5 (la model card declara el NOTICE de Qwen 2.5 y el módulo `proxy_qwen2.py`) con 367.001.600 parámetros según los metadatos del Hub. La compilación fija una longitud máxima de secuencia de 1024 tokens, una caché máxima de 4096 y una ventana de contexto operativa de 1024 tokens, con cuantización mixta de 4 y 8 bits en pesos y activaciones de 8 y 16 bits según la proyección.

Su relevancia es práctica: permite a desarrolladores con hardware NPU de Mobilint desplegar un LLM conversacional en inglés y coreano con licencia Apache 2.0, manteniendo un 97,33 % de retención de precisión frente al modelo en coma flotante en MMLU (0,6897 frente a 0,7087). La evaluación se realizó con `vllm-mblt`, lo que ofrece una ruta de servicio compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 2.5 (modulo `proxy_qwen2.py`), compilado para NPU aries-rb |
| Parametros totales | 367.001.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia (`maxSequenceLength`); cache maxima de 4096 (`maxCacheLength`) |
| Tipos de cuantizacion | Mixta: pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, query, output) y 8 bits (router, value); activaciones en 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | Ingles y coreano (`en`, `ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxq` (decoder.mxq, 3,77 GB) y `safetensors` (model.safetensors, 1,47 GB); repo de 9,0 GB |

Datos adicionales de compilacion: variante `llm-b16-s1024-c4k-cut3-global8`, esquema de inferencia `global8`, `maxCoreDataLength` 256, longitudes de cache de prefill [1024, 2048, 3072], tamano de lote en runtime 16, modos de core mixtos con `core_mode` en `auto` y chunk de prefill de 256 por modo de core. No hay sobrescritura de bits por capa.

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `skt/A.X-4.0-Light` (checkpoint `ba21c20ea1b31ded1ec3e2fb432335077dc4be98`), un transformer decoder-only de la familia Qwen 2.5 según la atribucion de licencia incluida en el repositorio. Mobilint no ha entrenado el modelo: ha realizado una compilacion y cuantizacion para su NPU aries-rb, modificando unicamente `config.json` y `tokenizer_config.json` respecto al checkpoint original.

El proceso de compilacion incluye calibracion con el dataset `mobilint/A.X-4.0-Light_CalibrationDataset` (commit `6815d1ef7420453e87129f83a555c4cc1b9954bb`) para determinar los rangos de cuantizacion por proyeccion. La asignacion de bits es heterogenea: las proyecciones FFN y la proyeccion de salida usan pesos de 4 bits con activaciones de 16 bits, mientras que router y value usan pesos de 8 bits, y query, key, head y router emplean activaciones de 8 bits. La ejecucion se apoya en los paquetes `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y conocimiento general medido en MMLU con protocolo de 5 ejemplos (5-shot).
- Inferencia por lotes con tamano de lote 16 en runtime, pensada para throughput en servidor.
- Ejecucion sobre NPU aries-rb mediante runtime propietario de Mobilint.
- Compatibilidad con vLLM a traves de `vllm-mblt`, lo que facilita la integracion en pilas de servicio existentes.
- Compatibilidad con la API de `transformers` usando `trust_remote_code=True`.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de chat en produccion sobre NPU aries-rb: el modelo esta compilado para un lote de 16 y una secuencia de 1024 tokens, por lo que encaja en despliegues con muchas peticiones cortas concurrentes donde el coste energetico de la NPU es relevante.
- Asistentes en coreano para mercados locales: al soportar `ko` junto con `en`, es adecuado para atencion al cliente en coreano con respuestas breves de menos de 1024 tokens.
- Clasificacion y extraccion de informacion en pipelines de texto: con ventana de 1024 tokens puede procesar documentos cortos, correos o fichas para extraer campos estructurados.
- Generacion de respuestas en sistemas RAG de contexto corto: recuperando 2 o 3 fragmentos pequenos que quepan en 1024 tokens, el modelo puede sintetizar respuestas citando el contexto.
- Despliegue en entornos con restricciones de hardware no-GPU: al ejecutarse en NPU aries-rb, permite servir un LLM sin depender de GPUs NVIDIA en el mismo chasis.
- Evaluacion comparativa de cuantizacion: el repositorio incluye celdas de despliegue con y sin lote y la retencion frente a coma flotante, lo que lo convierte en una referencia util para medir el impacto de la cuantizacion mixta 4/8 bits en MMLU.
- Prototipado con vLLM: la integracion con `vllm-mblt` permite reutilizar codigo de servicio vLLM sin reescribir la capa de inferencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,6897 | 0,7087 | 97,33 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible. La comparacion se realiza frente al modelo en coma flotante evaluado con el mismo conjunto, protocolo y seleccion de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. No se documenta ejecucion en GPU.
- Tamano de pesos: `decoder.mxq` ocupa 3.767.118.362 bytes (aproximadamente 3,51 GiB) y `model.safetensors` 1.468.006.536 bytes (aproximadamente 1,37 GiB); el repositorio completo ocupa 9,0 GB.
- VRAM estimada en GPU: no disponible, ya que el artefacto esta compilado para NPU y no para CUDA.
- Memoria de la NPU: no disponible en la informacion proporcionada.
- Tamano de lote en runtime: 16; longitud maxima de secuencia 1024; cache maxima 4096.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM` y `trust_remote_code=True`, o `vllm-mblt==0.11.0` con `LLM(model=..., trust_remote_code=True)`. La evaluacion oficial se ejecuto con vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/A.X-4.0-Light-Batch16-aries-rb | 367 M | 1024 | Apache 2.0 | NPU aries-rb | Hugging Face |
| skt/A.X-4.0-Light | no disponible | no disponible | Apache 2.0 | GPU / CPU | Hugging Face |
| Mobilint A.X-4.0-Light, celda sin lote (`llm-s1024-c16k-cut3-all`) | 367 M | 1024 | Apache 2.0 | NPU aries-rb | No disponible como repo propio en la informacion recibida |

El modelo base `skt/A.X-4.0-Light` es el termino de comparacion natural: mismo peso de parametros y misma licencia, pero sin cuantizacion ni compilacion para NPU. La celda sin lote mencionada en la evaluacion usa la misma arquitectura con una cache de 16k y `all` como esquema de inferencia, orientada a menor concurrencia. No se dispone de datos de benchmarks comparativos frente a otros modelos de 0,4 B parametros de la misma categoria.

## Limitaciones y advertencias

- El artefacto esta acoplado al hardware aries-rb: los archivos `.mxq` y el runtime `transformers-mblt` no son portables a GPU sin recompilacion.
- Ventana de contexto de 1024 tokens: insuficiente para tareas de documento largo puro, aunque la cache admita hasta 4096 en configuraciones de prefill concretas.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en castellano no esta documentado.
- La cuantizacion 4/8 bits introduce una perdida de 2,67 puntos porcentuales de retencion en MMLU frente a coma flotante (0,6897 frente a 0,7087); en tareas mas sensibles a precision el impacto podria ser mayor y no hay mediciones publicadas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos: no se documenta ningun analisis de sesgos.
- Licencia Apache 2.0: el uso comercial esta permitido, pero las copias redistribuidas deben incluir el LICENSE con el copyright de SK Telecom y el NOTICE de Qwen 2.5.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`proxy_qwen2.py`); conviene auditar el archivo antes de desplegar en entornos sensibles.
- Los archivos `config.json` y `tokenizer_config.json` fueron modificados por Mobilint respecto al checkpoint original; no se detalla la naturaleza de los cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-Batch16-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Checkpoint fijado del modelo base: https://huggingface.co/skt/A.X-4.0-Light/tree/ba21c20ea1b31ded1ec3e2fb432335077dc4be98
- Licencia del modelo base: https://huggingface.co/skt/A.X-4.0-Light/blob/ba21c20ea1b31ded1ec3e2fb432335077dc4be98/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/A.X-4.0-Light_CalibrationDataset/tree/6815d1ef7420453e87129f83a555c4cc1b9954bb
- Paquete PyPI `transformers-mblt`: version 0.8.0
- Paquete PyPI `vllm-mblt`: version 0.11.0
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
