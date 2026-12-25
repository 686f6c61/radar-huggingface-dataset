# mobilint/Qwen2.5-7B-Instruct-aries-rb

## Resumen

`mobilint/Qwen2.5-7B-Instruct-aries-rb` es una compilación optimizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen para la NPU aries-rb de Mobilint. No se trata de un modelo nuevo entrenado desde cero, sino de una versión cuantizada y compilada del checkpoint oficial de Qwen2.5-7B-Instruct, lista para ejecutarse en el hardware de aceleración de Mobilint mediante su runtime propietario (`transformers-mblt` y `vllm-mblt`).

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 545 millones de parámetros en los pesos completos según los metadatos del Hub, aunque el paquete compilado se distribuye en ficheros binarios específicos para la NPU (`decoder.mxq`) además de un `model.safetensors`. La ventana de contexto operativa en la compilación es de 16.384 tokens (`maxCacheLength`), con longitud máxima de secuencia de 1.024 tokens y longitud máxima de datos de núcleo de 256 tokens.

Su relevancia radica en que permite desplegar un modelo de 7B en hardware de borde o aceleradores específicos con cuantización de 4 y 8 bits por proyección, manteniendo un 96,25 % de retención de precisión en MMLU respecto al modelo en punto flotante. Está pensado para entornos de producción donde se necesita inferencia local en NPU con un runtime gestionado por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), compilado para NPU aries-rb |
| Parametros totales | 544.997.376 (metadatos del Hub; base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (`maxCacheLength`); secuencia máxima 1.024 tokens (`maxSequenceLength`) |
| Tipos de cuantizacion | Pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones en 8 o 16 bits según proyección |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | `model.safetensors`, `decoder.mxq` (binario NPU), `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE. Este repositorio no entrena el modelo: toma el checkpoint oficial `Qwen/Qwen2.5-7B-Instruct@a09a35458c702b33eeacc393d103063234e8bc28` y lo compila para la NPU aries-rb mediante el pipeline de Mobilint, con una variante de compilación denominada `llm-s1024-c16k-cut3-all`.

La compilación aplica cuantización mixta por proyección: las proyecciones de alimentación hacia adelante (`ffn.down`, `ffn.gate`, `ffn.up`), `head`, `key`, `output` y `query` usan pesos de 4 bits, mientras que `router` y `value` usan 8 bits. Las activaciones se mantienen en 16 bits para las proyecciones `ffn.*` y `output`, y en 8 bits para `head`, `key`, `query`, `router` y `value`. No hay sobrescritura de bits por capa. La calibración se realizó con el dataset `mobilint/Qwen2.5-7B-Instruct_CalibrationDataset`.

El runtime soporta tres modos de núcleo (`single`, `global4`, `global8`) compilados simultáneamente, con tamaño de chunk de prefill de 128, 256 y 512 tokens respectivamente, y un tamaño de lote de inferencia de 1. Los modos `llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8` se compilan desde el mismo NDE y producen salidas bit-exactas.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (heredadas del modelo base Qwen2.5-7B-Instruct; los idiomas concretos no están listados en la información disponible).
- Razonamiento y resolución de problemas de matemáticas y lógica, según las capacidades del modelo base.
- Generación de código y comprensión de lenguajes de programación, heredadas del modelo base.
- Soporte de conversaciones multi-turno dentro de la ventana de contexto de 16.384 tokens.
- Capacidad de instrucciones y seguimiento de formato conversacional (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información proporcionada para esta compilación.

## Casos de uso

- Inferencia local en NPU aries-rb: despliegue de un modelo de 7B en hardware de borde o aceleradores Mobilint sin necesidad de GPU, usando el runtime `transformers-mblt` o `vllm-mblt` con el binario `decoder.mxq`.
- Asistentes conversacionales embebidos: el modelo mantiene el formato instruct de Qwen2.5 y una ventana de 16.384 tokens, adecuado para diálogos multi-turno en dispositivos con NPU.
- Generación de código asistida en entornos con recursos limitados: al heredar las capacidades de Qwen2.5-7B-Instruct, puede completar y explicar código en un despliegue local cuantizado a 4/8 bits.
- Procesamiento de documentos de hasta 1.024 tokens de entrada por secuencia: resúmenes, extracción de información y clasificación de texto en pipelines por lotes de tamaño 1.
- Servicio de inferencia con vLLM-mblt: integración en un servidor que use el backend de vLLM adaptado por Mobilint para servir peticiones de generación de texto.
- Evaluación y benchmarking en hardware NPU: el repositorio incluye protocolos de evaluación (MMLU 5-shot) que permiten validar la retención de precisión tras la compilación.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.7204 | 0.7485 | 96,25 % |

Los datos comparan la versión compilada para NPU frente al modelo en punto flotante evaluado sobre el mismo conjunto, protocolo y selección de muestras. La retención se calcula como NPU / float.

## Requisitos de hardware

- Hardware objetivo: NPU aries-rb de Mobilint (obligatorio para el binario `decoder.mxq`).
- VRAM estimada: no disponible; el modelo está compilado para NPU, no para GPU.
- GPU recomendadas: no aplica para esta compilación; para ejecutar el modelo base Qwen2.5-7B-Instruct en GPU se requeriría el checkpoint original, no este repositorio.
- Cabe en GPU consumer: no aplica a esta compilación; el modelo base de 7B en cuantización de 4 bits podría caber en GPUs consumer, pero este repositorio no está destinado a ese uso.
- Opciones de despliegue: `transformers-mblt` (transformers adaptado) y `vllm-mblt` (vLLM adaptado), con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 51,9 GB; fichero principal `decoder.mxq` de ~3,85 GB y `model.safetensors` de ~2,18 GB.
- Tamaño de lote de runtime: 1.
- Modos de núcleo: `single`, `global4`, `global8` (por defecto `global8`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-7B-Instruct-aries-rb | ~545 M en pesos (base 7B) | 16.384 tokens (cache); 1.024 secuencia | Apache 2.0 | Hugging Face (runtime Mobilint) | Compilado para NPU aries-rb, cuantización 4/8 bits |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face | Modelo original en punto flotante, sin compilación NPU |
| Otros modelos Qwen2.5 compilados para NPU | No disponible | No disponible | Apache 2.0 | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más relevante es con el modelo base Qwen2.5-7B-Instruct: este repositorio reduce la ventana de contexto operativa a 16.384 tokens de caché y 1.024 de secuencia, y cuantiza los pesos a 4/8 bits, a cambio de ejecutarse en la NPU aries-rb con un 96,25 % de retención en MMLU.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el binario `decoder.mxq` solo funciona en la NPU aries-rb de Mobilint; no es portable a GPU o CPU sin usar el checkpoint base.
- Ventana de contexto reducida: la compilación limita la secuencia máxima a 1.024 tokens y la caché a 16.384 tokens, inferior al contexto de 32.768 tokens del modelo base Qwen2.5-7B-Instruct.
- Cuantización agresiva: los pesos en 4 bits en la mayoría de proyecciones pueden degradar tareas sensibles a precisión más allá de la retención del 96,25 % observada en MMLU.
- Riesgo de alucinación: heredado del modelo base Qwen2.5-7B-Instruct; no se documentan mitigaciones específicas en esta compilación.
- Idiomas soportados no documentados en la información proporcionada; no se puede confirmar el rendimiento multilingüe de esta compilación concreta.
- Tamaño de lote fijo de 1 en el runtime: no apto para escenarios de alto throughput por lotes sin usar la celda de evaluación por lotes (`llm-b16-s1024-c4k-cut3-global8`), que tiene contexto de caché de 4.096 tokens.
- Licencia Apache 2.0 heredada del modelo base; el repositorio no concede derechos adicionales.
- Requiere `trust_remote_code=True` y paquetes específicos (`transformers-mblt`, `vllm-mblt`), lo que implica dependencia de código de terceros.
- No se documentan capacidades de tool calling, agentes ni visión en esta compilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-7B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Checkpoint base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct@a09a35458c702b33eeacc393d103063234e8bc28
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-7B-Instruct_CalibrationDataset/tree/918f30d7ff9eeed9016a1729322878f91ee91dc2
- Licencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
