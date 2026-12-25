# mobilint/Llama-3.2-3B-Instruct-aries-rb

## Resumen

Llama-3.2-3B-Instruct-aries-rb es una compilación del checkpoint instructivo Llama-3.2-3B-Instruct de Meta (commit `0cb88a4f764b7a12671c53f0838cd831a0843b95`) preparada por Mobilint para su NPU aries-rb. No es un modelo nuevo ni un ajuste fino: el desarrollador toma el modelo base, lo cuantiza con un dataset de calibración propio y lo compila para una arquitectura de aceleración específica, de modo que el runtime lo ejecuta directamente en la NPU.

El modelo mantiene la arquitectura y el comportamiento conversacional del Llama-3.2-3B-Instruct original, con unos 3.940 millones de parámetros indexados en los metadatos del Hub. La variante compilada los almacena en precisiones mixtas: 4 bits para la mayoría de proyecciones (atención y FFN) y 8 bits para las proyecciones de router y value, con activaciones de 8 o 16 bits. El repositorio incluye tanto el peso en safetensors para transformers como el artefacto ejecutable `decoder.mxq`.

Su relevancia es de nicho pero práctica: permite desplegar un LLM instruccional de 3B sobre el hardware NPU de Mobilint con un runtime específico (`transformers-mblt` y `vllm-mblt`), con una retención de precisión declarada del 94,28 % en MMLU frente al modelo en flotante. La etiqueta de licencia es `llama3.2` y el repositorio no concede derechos adicionales más allá de los del modelo upstream.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU aries-rb |
| Parametros totales | 3.940.024.320 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos 4 bits (atención query/key, FFN up/gate/down y head) y 8 bits (value y router); activaciones de 8 y 16 bits |
| Idiomas soportados | No disponible (no declarados en la ficha del repositorio) |
| Licencia | llama3.2 (la del modelo upstream; sin derechos adicionales) |
| Formato de pesos | safetensors (`model.safetensors`) y artefacto compilado `decoder.mxq` |

## Arquitectura y entrenamiento

El modelo subyacente es el Llama-3.2-3B-Instruct de Meta: un transformer decoder-only de aproximadamente 3B parámetros entrenado por el fabricante con datos propios y posteriormente instruido y ajustado para conversación. Mobilint no entrena el modelo; su aportación es el proceso de cuantización y compilación para la NPU aries-rb.

La calibración se realizó con un dataset propio (`mobilint/Llama-3.2-3B-Instruct_CalibrationDataset`, revisión `86dc5c7fd2940edd46f2045b0ba8f3f2a77ce753`). La variante compilada es `llm-s1024-c16k-cut3-all` (run `20261219T051706Z-d92bf455`). Las anchuras de bits efectivas son: `ffn.down`, `ffn.gate`, `ffn.up` y `output` a 4 bits de peso y 16 bits de activación; `head`, `key` y `query` a 4 bits de peso y 8 bits de activación; `router` y `value` a 8 bits de peso y 8 bits de activación. No hay sobrescritura de anchura por capa. La compilación incluye tres modos de núcleo (`single`, `global4`, `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente; el modo por defecto es `global8`, configurable mediante `core_mode` en `config.json`. El batch size de runtime es 1.

## Capacidades

- Generación de texto conversacional e instruccional, heredada del Llama-3.2-3B-Instruct.
- Razonamiento de nivel medio y respuesta a instrucciones en formato multi-turno.
- Capacidad de código y matemáticas propia del modelo base (sin benchmarks específicos publicados en esta release).
- No se declara soporte explícito de tool calling ni de function calling en la ficha del repositorio.
- No se declara modo de razonamiento explícito, visión ni audio.
- Soporte multilingüe no declarado en esta ficha; depende del modelo upstream.

## Casos de uso

- Asistente conversacional embebido en dispositivos con NPU aries-rb: el modelo está compilado para ejecutarse en esa unidad, con batch 1 y contexto de 1024 tokens en la ruta de decodificación, adecuado para aplicaciones de interacción corta y local.
- Clasificación y resumen de documentos breves en el borde: el límite de 1024 tokens por secuencia acota los casos a fragmentos cortos.
- Generación de respuestas en sistemas de atención al cliente con turnos cortos: soporta el formato instructivo del modelo base y puede alojarse íntegramente en el dispositivo.
- Extracción de información estructurada de textos cortos: útil para pipelines que no pueden enviar datos a la nube por requisitos de privacidad.
- Prototipado y evaluación de despliegues en NPU: el repositorio incluye configuraciones de compilación y evaluación que permiten medir la retención de precisión frente al modelo en flotante.
- Servicio interno de bajo volumen mediante `vllm-mblt`: la integración con vLLM permite exponer el modelo como endpoint con el runtime de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5598 | 0.5937 | 94,28 % |

Las celdas `llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8` se compilan desde el mismo NDE y producen salidas bit a bit idénticas, por lo que comparten puntuación. La evaluación se realizó con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb; el modelo no está pensado para GPU de propósito general.
- Tamaño de pesos: `model.safetensors` ocupa 1.576.009.864 bytes (aproximadamente 1,47 GiB) y `decoder.mxq` 1.828.662.563 bytes (aproximadamente 1,70 GiB); el repositorio completo mide 25,1 GB.
- VRAM en GPU no aplica; la memoria necesaria reside en la NPU y en la memoria del host.
- Despliegue: `transformers` con `transformers-mblt` y `trust_remote_code=True`, o vLLM con `vllm-mblt`.
- El runtime opera con batch size 1.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento disponible | Notas |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-3B-Instruct-aries-rb | 3,94B | 1024 tokens de secuencia, caché de 16k | llama3.2 | MMLU 5-shot 0,5598 (NPU) | Compilado para NPU aries-rb |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B (modelo de referencia) | 128k tokens según el modelo upstream | llama3.2 | No disponible en esta ficha | Modelo original de Meta; el contexto efectivo en esta compilación queda reducido |
| Alternativas de 3B para NPU de otros fabricantes | No disponible | No disponible | Variable | No disponible | No se ofrece información comparable |

## Limitaciones y advertencias

- El contexto efectivo de esta compilación es de 1024 tokens por secuencia, muy inferior al del modelo upstream; no apta para tareas que requieran ventanas largas.
- La cuantización a 4 bits en la mayoría de proyecciones introduce una pérdida declarada de aproximadamente el 5,7 % en MMLU 5-shot respecto al modelo en flotante.
- El repositorio requiere código personalizado (`trust_remote_code=True`) y paquetes propietarios de Mobilint; no funciona con un stack estándar de transformers o vLLM sin ellos.
- El tamaño del repositorio (25,1 GB) excede con mucho el de los pesos, por la inclusión de artefactos adicionales.
- La licencia es la del modelo upstream (`llama3.2`), con condiciones de uso comercial y atribución propias de Meta; el repositorio no concede derechos adicionales.
- No se declaran idiomas soportados ni datos de evaluación multilingüe.
- No se publican benchmarks de código, matemáticas o tool calling para esta release.
- Al ser una compilación con cuantización, pueden aparecer artefactos de generación en tareas de razonamiento de varios pasos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Llama-3.2-3B-Instruct-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Llama-3.2-3B-Instruct_CalibrationDataset/tree/86dc5c7fd2940edd46f2045b0ba8f3f2a77ce753
