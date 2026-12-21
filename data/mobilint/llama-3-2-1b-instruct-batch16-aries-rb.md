# mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb

## Resumen

`mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb` es una compilación cuantizada de `meta-llama/Llama-3.2-1B-Instruct` realizada por Mobilint para su acelerador NPU `aries-rb`. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el checkpoint original de Meta (1.000 millones de parámetros, arquitectura transformer decoder-only) se ha compilado con pesos en 8 bits y activaciones en 8 o 16 bits según la proyección, con una variante de compilación denominada `w8-b16-s1024-c4k-cut3-global8`.

El paquete incluye los ficheros que carga el runtime propietario de Mobilint (`decoder.mxq`, `proxy_llama.py`, `HF_RUNTIME_MANIFEST.json`) junto a un `model.safetensors` de 1,05 GB, y se ejecuta mediante los paquetes `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`. Su relevancia es acotada pero práctica: permite ejecutar Llama 3.2 1B Instruct con batch 16 sobre hardware NPU de Mobilint con una retención de precisión del 98,82 % en MMLU respecto al modelo float.

La configuración de compilación fija `maxSequenceLength` en 1024 tokens y `maxCacheLength` en 4096, con longitudes de caché de prefill de 1024, 2048 y 3072. El repositorio ocupa 7,3 GB en total y acumula 436 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, compilado para NPU `aries-rb`) |
| Parametros totales | 262.668.288 (metadatos del Hub; el modelo base Llama 3.2 1B tiene ~1.236 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`maxSequenceLength`); caché máxima de 4096 (`maxCacheLength`) |
| Tipos de cuantizacion | Pesos en 8 bits; activaciones en 8 bits (head, key, query, router, value) y 16 bits (ffn.down, ffn.gate, ffn.up, output) |
| Idiomas soportados | No disponible |
| Licencia | `llama3.2` (heredada del modelo base, sin derechos adicionales) |
| Formato de pesos | `safetensors` (1,05 GB) + `decoder.mxq` (1,31 GB, formato propietario del runtime) |
| Variante de compilacion | `w8-b16-s1024-c4k-cut3-global8` |
| Tamano de batch | 16 |
| Dispositivo objetivo | `aries-rb` (NPU de Mobilint) |
| Librerias requeridas | `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct de Meta, un transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3. Sobre ese checkpoint, Mobilint ha aplicado un proceso de compilación y cuantización post-entrenamiento (PTQ) con un dataset de calibración propio (`mobilint/Llama-3.2-1B-Instruct_CalibrationDataset`). No hay entrenamiento adicional ni ajuste fino: la relación con el modelo base es `quantized`.

La compilación usa modos de núcleo mixtos (`core_mode: auto`), con tamaño de chunk de prefill de 256 tokens por modo de núcleo y un esquema de inferencia `global8`. Las anchuras de bits se asignan por proyección: las proyecciones FFN (`down`, `gate`, `up`) y la proyección `output` mantienen activaciones en 16 bits, mientras que `head`, `key`, `query`, `router` y `value` usan activaciones en 8 bits. No hay sobrescritura de anchura de bits por capa. El run de compilación registrado es `20261219T100224Z-9759afce` y el checkpoint upstream es `meta-llama/Llama-3.2-1B-Instruct@9213176726f574b556790deb65791e0c5aa438b6`.

## Capacidades

- Generación de texto conversacional en inglés (capacidad heredada de Llama 3.2 1B Instruct); el resto de idiomas no está documentado en esta ficha.
- Razonamiento básico y respuesta a instrucciones, con el formato de chat de Llama 3.
- Generación de código y matemáticas a nivel de modelo de 1B (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado en el artefacto compilado).
- Ejecución en batch de hasta 16 secuencias simultáneas sobre NPU `aries-rb`.
- Caché de prefill precalculada para longitudes de 1024, 2048 y 3072 tokens.
- No incluye visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Despliegue en edge con NPU Mobilint: el artefacto está compilado específicamente para `aries-rb`, por lo que su uso principal es servir Llama 3.2 1B Instruct en dispositivos con ese acelerador, con batch 16 y contexto de 1024 tokens.
- Asistentes conversacionales de baja latencia en dispositivo: con 1B de parámetros y pesos en 8 bits, el modelo cabe en memoria de NPU y permite diálogos multi-turno acotados a 1024 tokens por turno.
- Clasificación y extracción de información en lote: el batch de 16 y la caché de 4096 tokens facilitan procesar lotes de documentos cortos (resúmenes, etiquetado, extracción de campos) en pipelines offline.
- Generación de respuestas en sistemas de atención al cliente con contexto corto: adecuado cuando las conversaciones no superan 1024 tokens y se prioriza el coste energético del NPU frente a GPU.
- Prototipado de agentes simples con tool calling: el modelo base soporta function calling, aunque la ventana de 1024 tokens limita cadenas de razonamiento multi-paso largas.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de precisión de la cuantización w8 en NPU frente al modelo float (retención del 98,82 % en MMLU).

## Benchmarks y rendimiento

Evaluación completa con el modelo float puntuado sobre el mismo conjunto, protocolo y selección de muestras. La retención se calcula como NPU / float.

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.4363 | 0.4415 | 98.82% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU `aries-rb` de Mobilint; el artefacto no está pensado para GPU convencional.
- Memoria: `model.safetensors` ocupa 1,05 GB y `decoder.mxq` 1,31 GB; el repositorio completo son 7,3 GB.
- VRAM estimada para inferencia en GPU: no disponible (el formato `decoder.mxq` es propietario y requiere el runtime de Mobilint).
- GPU recomendadas: no aplica; el modelo está compilado para NPU. Para ejecutar el modelo base Llama 3.2 1B en GPU bastaría una GPU consumer con 4-8 GB de VRAM en cuantización de 8 o 4 bits, pero esa ruta no está soportada por este repositorio.
- Opciones de despliegue: `transformers-mblt==0.8.0` (con `trust_remote_code=True`) y `vllm-mblt==0.11.0` (el usado en la evaluación).
- Latencia y throughput: no disponibles en la información proporcionada; se conoce el batch de runtime (16) y el tamaño de chunk de prefill (256 tokens por modo de núcleo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb | 262.668.288 (metadatos Hub) | 1024 tokens | MMLU 5-shot: 0.4363 (NPU), 0.4415 (float) | llama3.2 | Hugging Face, requiere runtime Mobilint |
| meta-llama/Llama-3.2-1B-Instruct (base) | ~1.236 M | 128K tokens (según model card de Meta) | MMLU 5-shot: 0.4415 (referencia float de esta evaluación) | llama3.2 | Hugging Face, transformers estándar |
| Llama 3.2 3B Instruct | ~3.2 B | 128K tokens | No disponible en esta ficha | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.5 B | 32K tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el modelo base: la compilación para NPU reduce el contexto efectivo de 128K a 1024 tokens y mantiene el 98,82 % de la precisión en MMLU, a cambio de ejecución en hardware específico de Mobilint.

## Limitaciones y advertencias

- El contexto efectivo está limitado a 1024 tokens (`maxSequenceLength`), muy por debajo de los 128K del modelo base; conversaciones o documentos más largos requieren truncado o troceado.
- El artefacto depende de código propietario (`decoder.mxq`, `proxy_llama.py`) y de paquetes específicos (`transformers-mblt`, `vllm-mblt`), lo que impide su uso con transformers o vLLM estándar.
- La cuantización w8 introduce una pérdida de precisión medible: MMLU pasa de 0.4415 a 0.4363 (-0.52 puntos, retención del 98,82 %).
- El modelo base de 1B tiene capacidad limitada de razonamiento, matemáticas y código; el riesgo de alucinación es alto en tareas que exigen conocimiento factual extenso.
- Los idiomas soportados no están documentados en esta ficha; el modelo base de Llama 3.2 está orientado principalmente al inglés.
- La licencia `llama3.2` impone restricciones de uso comercial y requiere aceptar los términos de Meta; este repositorio no concede derechos adicionales.
- No se han publicado evaluaciones de sesgo, seguridad ni robustez para esta compilación concreta.
- El número de parámetros reportado en los metadatos del Hub (262.668.288) no coincide con el del modelo base (~1.236 M); conviene verificar la configuración antes de dimensionar recursos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint upstream: `meta-llama/Llama-3.2-1B-Instruct@9213176726f574b556790deb65791e0c5aa438b6`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Llama-3.2-1B-Instruct_CalibrationDataset/tree/0f06cf88c26b1fd546eaa46cfd0e1e2697c363f1
- Licencia: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Paquetes PyPI: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
