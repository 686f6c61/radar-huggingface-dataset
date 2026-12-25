# mobilint/Qwen2.5-1.5B-Instruct-aries-rb

## Resumen

Qwen2.5-1.5B-Instruct-aries-rb es una compilación del modelo Qwen2.5-1.5B-Instruct de Qwen publicada por mobilint para su NPU aries-rb. No es un modelo nuevo: es el checkpoint upstream (commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) cuantizado y compilado en el formato propietario `mxq`, junto con los ficheros que necesita su runtime (`transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0) para ejecutarse en ese acelerador.

El problema que resuelve es la inferencia de un LLM de 1.500 millones de parámetros en hardware edge/NPU con cuantización agresiva por proyección: la mayoría de las proyecciones quedan a 4 bits de peso y 16 bits de activación, mientras que `value`, `router` y algunas activaciones bajan a 8 bits. El repositorio incluye además registro de calibración, configuración de compilación y una evaluación comparativa frente al modelo en coma flotante.

Es relevante ahora porque es un ejemplo trazable de despliegue de un modelo abierto en NPU con pérdida de precisión medida y documentada (retención del 93,80 % en MMLU validation), algo poco común en las publicaciones de compilaciones para aceleradores propietarios. El repo ocupa 16,4 GB y contiene tanto el artefacto `decoder.mxq` (946 MB) como un `model.safetensors` de referencia (933 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, compilado para NPU aries-rb) |
| Parametros totales | 233.373.696 (metadatos de pesos completos del Hub); modelo base de 1,5 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; longitudes de caché de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value). Activaciones: 16 bits (ffn.down, ffn.gate, ffn.up, output) y 8 bits (head, key, query, router, value). Sin sobrescritura de bits por capa |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | `decoder.mxq` (formato propietario NPU) y `model.safetensors` |

## Arquitectura y entrenamiento

Se trata de una compilación, no de un entrenamiento nuevo. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención completa y FFN, de aproximadamente 1.500 millones de parámetros en su versión original. Sobre ese checkpoint, mobilint aplica cuantización post-entrenamiento guiada por un dataset de calibración propio (`mobilint/Qwen2.5-1.5B-Instruct_CalibrationDataset`, revisión `83294ceb86587a2567699eef112c64fde9d549df`) y compila la red con la variante `llm-s1024-c16k-cut3-all` (run `20261219T051912Z-5fd4279b`).

La compilación está parametrizada en `HF_RUNTIME_MANIFEST.json` y `config.json`: tamaño de batch en runtime de 1, `maxCoreDataLength` de 256, y tres modos de núcleo (`single`, `global4`, `global8`, todos compilados; `global8` es el valor por defecto). El tamaño de chunk de prefill depende del modo: 128 tokens en `single`, 256 en `global4` y 512 en `global8`. Las celdas de compilación `llm-s1024-c16k-cut3-all` (no batch) y `llm-b16-s1024-c4k-cut3-global8` (batch) proceden de la misma NDE y producen salidas bit-exactas según la model card, por lo que comparten puntuación de evaluación.

No hay datos en la documentación disponible sobre el dataset de entrenamiento del modelo upstream, ni sobre si Qwen aplicó RLHF o DPO en el ajuste instruct.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, `conversational`).
- Capacidad de ajuste a formato instrucción heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento, código y matemáticas en el alcance del modelo base de 1,5 B.
- Soporte de cuantización por proyección con precisión mixta (4/8 bits en pesos, 8/16 bits en activaciones).
- Ejecución en NPU aries-rb mediante `transformers-mblt` y `vllm-mblt`, con modos `single`, `global4` y `global8`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes, ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia en borde sobre NPU aries-rb: el modelo está compilado específicamente para ese acelerador, por lo que es adecuado para despliegues donde no hay GPU disponible y se busca un LLM de 1,5 B con entorno de memoria reducido (weights a 4 bits en la mayoría de proyecciones).
- Asistentes conversacionales en inglés de un solo turno o con historial corto: la ventana de secuencia de 1024 tokens y la caché de hasta 16384 permiten mantener conversaciones locales en dispositivos con memoria limitada.
- Generación de texto y completado en aplicaciones embebidas: con batch 1 en runtime, encaja en escenarios de baja concurrencia donde importa más el consumo que el throughput.
- Validación y benchmarking de cuantización: el repositorio documenta la retención de precisión frente al modelo float (93,80 % en MMLU validation), lo que lo convierte en una referencia útil para diseñar pipelines de cuantización personalizados.
- Servicio de chat mediante vLLM: usando `vllm-mblt` 0.11.0, puede exponerse como endpoint de generación con el mismo protocolo que vLLM estándar, facilitando la integración con aplicaciones existentes.
- Prototipado de modelos Qwen2 en hardware propietario: el código (`proxy_qwen2.py`, `trust_remote_code=True`) permite evaluar la compatibilidad de la pila `transformers-mblt` antes de migrar a modelos más grandes.
- Clasificación y etiquetado de textos cortos en inglés: el tamaño reducido y la baja latencia de un modelo de 1,5 B cuantizado permiten procesar lotes pequeños en tiempo real.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5728 | 0.6107 | 93,80 % |

Los datos anteriores corresponden a la celda de evaluación `llm-b16-s1024-c4k-cut3-global8`, equivalente bit-exacta a la celda de despliegue `llm-s1024-c16k-cut3-all`. No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.) ni comparativas adicionales.

## Requisitos de hardware

- Acelerador: NPU Mobilint aries-rb (objeto de la compilación). No se documentan requisitos para GPU o CPU convencionales.
- VRAM/RAM estimada: el artefacto `decoder.mxq` ocupa 946.911.494 bytes (~947 MB); el `model.safetensors` de referencia ocupa 933.494.920 bytes (~933 MB). El repo completo ocupa 16,4 GB.
- Capacidad en GPU de consumo: no disponible; el artefacto está compilado para aries-rb y no se indica compatibilidad con CUDA.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (con `trust_remote_code=True`) y `vllm-mblt` 0.11.0 (con `trust_remote_code=True`).
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica batch de runtime 1 y chunk de prefill por modo de núcleo (128/256/512 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-aries-rb | 233 M en metadatos de pesos completos (base 1,5 B) | 1024 secuencia / 16384 caché | MMLU validation: 0,5728 (NPU) | Apache 2.0 | Hugging Face, solo NPU aries-rb |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | hasta 32.768 en el upstream (no confirmado en la información disponible) | MMLU validation float: 0,6107 | Apache 2.0 | Hugging Face, GPU/CPU |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 1,5 B | variable | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo upstream porque la información disponible no incluye otros modelos comparables de mobilint ni resultados de benchmarks de terceros.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para la NPU aries-rb: no se puede ejecutar en GPU estándar sin acudir al checkpoint upstream.
- La longitud de secuencia máxima es de 1024 tokens, considerablemente menor que la del modelo Qwen2.5-1.5B-Instruct original; la caché de hasta 16384 tokens no sustituye a la ventana de atención real.
- El modelo solo declara inglés (`en`) en el manifiesto de idiomas del Hub.
- La cuantización introduce pérdida de precisión: MMLU validation cae de 0,6107 a 0,5728 (retención del 93,80 %), según la model card.
- La licencia Apache 2.0 se hereda del modelo upstream sin derechos adicionales; cualquier uso comercial queda sujeto a los términos del proyecto Qwen.
- El artefacto requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `proxy_qwen2.py` y `HF_RUNTIME_MANIFEST.json` antes de desplegar.
- Riesgo de alucinación y sesgos inherentes a un modelo de 1,5 B instruido, no cuantificados en la información disponible.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento en este repositorio.
- El repositorio incluye el `model.safetensors` de referencia además del `.mxq`, lo que duplica el espacio en disco y puede confundir sobre qué fichero carga el runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-aries-rb
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-1.5B-Instruct_CalibrationDataset/tree/83294ceb86587a2567699eef112c64fde9d549df
- Texto de licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
