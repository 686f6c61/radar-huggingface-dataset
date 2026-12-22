# mobilint/Qwen2.5-1.5B-Instruct-aries-rb

## Resumen

`mobilint/Qwen2.5-1.5B-Instruct-aries-rb` es una compilación del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es el mismo checkpoint upstream (commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) cuantizado y compilado para ejecutarse sobre hardware NPU con el runtime propietario de Mobilint, manteniendo la licencia Apache 2.0 del original.

El modelo resuelve el problema de desplegar un LLM de 1.500 millones de parámetros en un NPU de bajo consumo en lugar de en una GPU convencional. La cuantización es mixta (pesos de 4 y 8 bits, activaciones de 8 y 16 bits según la proyección) y el paquete incluye tanto los artefactos compilados (`decoder.mxq`) como los pesos en `safetensors` y un proxy de código personalizado para cargarlo con `transformers` y `vLLM` mediante las librerías `transformers-mblt` y `vllm-mblt`.

Es relevante para desarrolladores que trabajan en inferencia en el borde (edge) o en entornos embebidos con NPUs dedicadas, porque permite ejecutar un modelo conversacional de tamaño medio con un contexto de caché de hasta 16.384 tokens sobre un dispositivo específico, con métricas de retención de precisión publicadas frente al modelo en coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), compilado para NPU aries-rb |
| Parametros totales | 1.500 millones (metadatos Hub: 233.373.696 parámetros en pesos completos del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; `maxCoreDataLength` 256 |
| Tipos de cuantizacion | Mixta: pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones 16 bits (ffn, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | Inglés (`en` según metadatos del Hub) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | `safetensors` (933.494.920 bytes), `decoder.mxq` (946.911.494 bytes), tokenizer JSON/vocab/merges |
| Modelo base | `Qwen/Qwen2.5-1.5B-Instruct` (relación: quantized) |
| Dispositivo objetivo | `aries-rb` (NPU de Mobilint) |
| Esquema de inferencia | `all` |
| Modos de núcleo | `single`, `global4`, `global8` (por defecto `global8`) |
| Tamaño de chunk de prefill | `global4`: 256, `global8`: 512, `single`: 128 |
| Tamaño del repo | 16,4 GB |
| Runtime | `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0` |
| Variante | `llm-s1024-c16k-cut3-all` |
| Run de compilación | `20261219T051912Z-5fd4279b` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct original: un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado por Qwen con datos multilingües y ajustado con instrucciones. Mobilint no ha reentrenado el modelo; ha realizado un proceso de cuantización y compilación para su NPU aries-rb, usando un conjunto de calibración propio (`mobilint/Qwen2.5-1.5B-Instruct_CalibrationDataset`, commit `83294ceb86587a2567699eef112c64fde9d549df`).

La compilación fija anchos de bits por proyección (4 bits en la mayoría de matrices de atención y FFN, 8 bits en router y value) y define tres modos de núcleo (`single`, `global4`, `global8`) que reparten el trabajo entre los núcleos del NPU con distintos tamaños de chunk de prefill. El paquete incluye `proxy_qwen2.py`, un proxy de código personalizado que traduce las llamadas de `transformers`/`vLLM` al runtime de Mobilint. La evaluación se realizó sobre la celda `llm-b16-s1024-c4k-cut3-global8`, que según la model card produce salidas bit-exactas idénticas a la celda de despliegue `llm-s1024-c16k-cut3-all`.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad media, limitado por el tamaño de 1.500 millones de parámetros.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidades del upstream, no verificadas específicamente en esta compilación).
- Soporte de conversaciones multi-turno mediante plantilla de chat del tokenizer de Qwen.
- Ventana de caché de hasta 16.384 tokens (`maxCacheLength`), aunque la longitud máxima de secuencia compilada es 1024 (`maxSequenceLength`).
- Ejecución en NPU aries-rb con modos de núcleo configurables (`single`, `global4`, `global8`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible; deben considerarse no disponibles en esta compilación.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede atender diálogos multi-turno en inglés sobre un NPU aries-rb con un consumo energético inferior al de una GPU, usando la caché de hasta 16.384 tokens para mantener el historial de la conversación.
- Clasificación y extracción de información en el borde: para tareas de resumen, etiquetado o extracción de entidades en flujos de texto cortos (hasta 1024 tokens de secuencia), el modelo ofrece un equilibrio razonable entre calidad y huella de memoria en NPU.
- Generación de respuestas en asistentes de voz o interfaces de texto locales: al ejecutarse sobre hardware dedicado de bajo consumo, es adecuado para dispositivos donde no hay GPU disponible y se requiere inferencia local sin conexión.
- Prototipado de pipelines de inferencia en NPU: útil para validar el runtime `transformers-mblt` y `vllm-mblt` antes de desplegar modelos mayores de la misma familia Qwen compilados para aries-rb.
- Evaluación comparativa de cuantización: sirve como referencia para medir la retención de precisión de la cuantización mixta 4/8 bits de Mobilint frente al modelo en coma flotante (93,80 % en MMLU validation).
- Aplicaciones educativas o de demostración en hardware Mobilint: para talleres o demos donde se quiere mostrar un LLM conversacional funcionando en un NPU sin depender de la nube.
- Filtrado y moderación de contenido en inglés: con secuencias cortas y baja latencia, el modelo puede clasificar o reescribir textos en pipelines de moderación locales.

## Benchmarks y rendimiento

La model card publica una única métrica de evaluación, comparando la ejecución en NPU con el modelo en coma flotante sobre el mismo conjunto y protocolo:

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5728 | 0.6107 | 93,80 % |

No se han publicado resultados adicionales de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU convencional). El modelo está compilado específicamente para este dispositivo.
- VRAM estimada: no aplica en el sentido de GPU; el artefacto compilado `decoder.mxq` ocupa aproximadamente 947 MB y el `safetensors` unos 933 MB, por lo que la huella de memoria del modelo ronda 1 GB en el dispositivo.
- GPU recomendadas: no disponible; el modelo no está pensado para ejecutarse en GPU, sino en el NPU aries-rb.
- Compatibilidad con GPU de consumo: no aplica; el runtime `transformers-mblt`/`vllm-mblt` está orientado al NPU de Mobilint.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.8.0` y `trust_remote_code=True`; `vLLM` con `vllm-mblt==0.11.0` y `trust_remote_code=True`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que la evaluación se realizó con batch size 1 en runtime y con una celda de evaluación en batch 16 (`llm-b16-s1024-c4k-cut3-global8`), pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-aries-rb | 1,5 B (cuantizado 4/8 bits) | 1024 secuencia / 16384 caché | MMLU validation 0,5728 en NPU (93,80 % retención vs float) | Apache 2.0 | Hugging Face, requiere runtime Mobilint |
| Qwen/Qwen2.5-1.5B-Instruct (upstream) | 1,5 B (BF16/FP16) | 32.768 tokens (según upstream) | MMLU validation 0,6107 en float (referencia de esta ficha) | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU con transformers/vLLM estándar |
| Qwen/Qwen2.5-3B-Instruct | 3 B | 32.768 tokens (según upstream) | No disponible en esta ficha | Apache 2.0 | Hugging Face, GPU/CPU |

La comparación directa más relevante es con el modelo upstream `Qwen/Qwen2.5-1.5B-Instruct`: misma arquitectura y licencia, pero la versión de Mobilint está cuantizada, compilada para NPU y limitada a 1024 tokens de secuencia máxima en la compilación. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para el NPU aries-rb de Mobilint; no es ejecutable en GPU o CPU con los runtimes estándar de `transformers` o `vLLM` sin las librerías `transformers-mblt` y `vllm-mblt`.
- La longitud máxima de secuencia compilada es 1024 tokens (`maxSequenceLength`), muy inferior a los 32.768 tokens del Qwen2.5-1.5B-Instruct upstream; la caché de 16.384 tokens no implica que se puedan procesar secuencias de esa longitud en una sola pasada.
- El modelo solo declara soporte de inglés (`en`), a pesar de que Qwen2.5 upstream es multilingüe; la compilación y la evaluación se han centrado en inglés.
- La cuantización mixta 4/8 bits introduce una pérdida de precisión medible: 93,80 % de retención en MMLU validation frente al modelo en coma flotante (0,5728 vs 0,6107).
- Riesgo de alucinación inherente a un modelo de 1,5 B parámetros; no se han publicado evaluaciones de seguridad ni de sesgos específicas para esta compilación.
- La licencia Apache 2.0 se hereda del upstream y no otorga derechos adicionales; el repositorio mantiene la atribución original.
- El tamaño del repo (16,4 GB) es desproporcionado respecto al artefacto compilado (~947 MB), probablemente por versiones históricas de archivos; conviene revisar qué ficheros se descargan realmente.
- El código personalizado (`proxy_qwen2.py`, `trust_remote_code=True`) implica ejecutar código del autor del repositorio; debe auditarse antes de usarlo en producción.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido en esta compilación; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-aries-rb
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Commit del checkpoint upstream: `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-1.5B-Instruct_CalibrationDataset/tree/83294ceb86587a2567699eef112c64fde9d549df
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Librerías de runtime: `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0` (PyPI)
