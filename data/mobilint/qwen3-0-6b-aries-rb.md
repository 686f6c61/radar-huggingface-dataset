# mobilint/Qwen3-0.6B-aries-rb

## Resumen

Qwen3-0.6B-aries-rb es una compilación del modelo Qwen3-0.6B de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de una versión cuantizada a 8 bits y compilada específicamente para el runtime de hardware de Mobilint, junto con los ficheros que ese runtime carga en tiempo de inferencia.

El modelo subyacente es un transformer decoder-only de 0,6 mil millones de parámetros (155.582.464 pesos en los metadatos del Hub), orientado a generación de texto conversacional y razonamiento ligero. La relevancia de esta variante radica en que permite ejecutar Qwen3-0.6B en hardware NPU de borde con una retención de precisión del 99,16 % en MMLU respecto al modelo en coma flotante, según la evaluación publicada por el autor.

La ficha se centra en los datos disponibles en el repositorio: compilación, esquema de cuantización, configuración de contexto y resultados de evaluación. No hay información sobre datos de entrenamiento propios ni sobre capacidades adicionales más allá de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 155.582.464 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 (prefill cache 4096/8192/12288) |
| Tipos de cuantizacion | Pesos en 8 bits en todas las proyecciones; activaciones en 8 o 16 bits según proyección (head, key, query, router y value en 8 bits; ffn.down, ffn.gate, ffn.up y output en 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors (model.safetensors, 622.329.992 bytes) y formato propietario decoder.mxq (742.687.291 bytes) para el runtime NPU |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-0.6B (checkpoint `c1899de289a04d12100db370d81485cdf75e47ca`), un transformer decoder-only con atención estándar. Mobilint no entrena el modelo: lo cuantiza y lo compila para su NPU aries-rb. La variante de compilación es `w8-s1024-c16k-cut3-all`, con cuantización de pesos a 8 bits en todas las proyecciones y sin overrides por capa.

El proceso de compilación usa un dataset de calibración propio (`mobilint/Qwen3-0.6B_CalibrationDataset`) y genera tres modos de núcleo compilados (`single`, `global4`, `global8`), seleccionables mediante `core_mode` en `config.json` (por defecto `global8`). El tamaño de chunk de prefill depende del modo: 128 para `single`, 256 para `global4` y 512 para `global8`. El runtime opera con batch size 1. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se documentan en esta ficha y deben consultarse en la model card de Qwen/Qwen3-0.6B.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento general, con un 46,24 % de precisión en MMLU 5-shot en la versión NPU.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3-0.6B (no se publican benchmarks específicos en esta ficha).
- Ejecución en hardware NPU de borde mediante los runtimes `transformers-mblt` (0.8.0) y `vllm-mblt` (0.11.0).
- Soporte de tres modos de núcleo (`single`, `global4`, `global8`) para ajustar el uso de recursos del acelerador.
- No se documentan en esta ficha capacidades de visión, audio, tool calling ni modo de razonamiento extendido; deben verificarse en la documentación del modelo base.

## Casos de uso

- Inferencia en dispositivos de borde con NPU aries-rb: el modelo está compilado específicamente para ese acelerador, por lo que es adecuado para despliegues donde no hay GPU y se requiere un modelo de 0,6B con pesos en 8 bits.
- Asistentes conversacionales ligeros: con 1024 tokens de secuencia máxima y 16384 de caché, puede gestionar diálogos multi-turno de longitud moderada en entornos con recursos limitados.
- Clasificación y extracción de información en texto: tareas de respuesta a preguntas y resumen de documentos cortos, donde el modelo base obtiene un 46,24 % en MMLU.
- Prototipado con vLLM: el repositorio incluye soporte para `vllm-mblt==0.11.0`, lo que permite integrar el modelo en un servidor de inferencia compatible con la API de vLLM.
- Evaluación de cuantización: útil como referencia para medir la pérdida de precisión de la cuantización w8 frente al modelo en coma flotante (retención del 99,16 % en MMLU).
- Pipelines de generación de texto en producción con batch size 1: el runtime está configurado para una sola petición simultánea, adecuado para servicios de baja concurrencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,4624 | 0,4664 | 99,16 % |

La evaluación se realizó sobre el conjunto completo de validación de MMLU (1531 muestras) con protocolo 5-shot, comparando la versión NPU (`w8-b16-s1024-c4k-cut3-global8`) con el modelo en coma flotante evaluado en el mismo conjunto y protocolo. El autor indica que las celdas `w8-s1024-c16k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8` producen salidas bit-exactas al compilarse desde el mismo NDE, por lo que comparten la puntuación. No se publican otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con modos de núcleo `single`, `global4` y `global8`.
- VRAM estimada: no disponible para GPU; el modelo está compilado para NPU, no para CUDA.
- Tamaño de pesos: `model.safetensors` ocupa 622.329.992 bytes (aproximadamente 593 MiB) y `decoder.mxq` 742.687.291 bytes (aproximadamente 708 MiB); el repositorio completo ocupa 7,8 GB.
- GPU recomendadas: no aplica; el despliegue está orientado al NPU aries-rb. No se documenta ejecución en GPU consumer.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `trust_remote_code=True`, o `vllm-mblt==0.11.0` para servidor de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada. El runtime opera con batch size 1 y chunk de prefill de 128, 256 o 512 tokens según el modo de núcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B-aries-rb | 155,6 M | 1024 (secuencia), 16384 (caché) | Apache 2.0 | Hugging Face, runtime Mobilint | Compilado para NPU aries-rb, cuantización w8 |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base en coma flotante, ejecutable en GPU/CPU |
| Otros modelos de 0,5-1B (p. ej. Llama 3.2 1B, Gemma 3 1B) | 1B aprox. | Variable | Licencias propias | Hugging Face | No comparados en la evaluación de esta ficha |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-0.6B: la versión aries-rb mantiene el 99,16 % de la precisión en MMLU con pesos en 8 bits, a cambio de una ventana de secuencia limitada a 1024 tokens y de requerir el runtime específico de Mobilint.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para el NPU aries-rb; no es ejecutable en GPU o CPU sin el runtime de Mobilint (`transformers-mblt` o `vllm-mblt`).
- La longitud máxima de secuencia es de 1024 tokens, lo que limita tareas que requieran contextos largos, pese a que la caché admita hasta 16384.
- El batch size del runtime es 1, por lo que no es adecuado para servicios de alta concurrencia sin escalado horizontal.
- La precisión en MMLU es del 46,24 %, propia de un modelo de 0,6B; el riesgo de alucinación es relevante en tareas de conocimiento factual.
- No se documentan idiomas soportados ni sesgos conocidos en esta ficha; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 se hereda del modelo base y el repositorio no concede derechos adicionales; es apta para uso comercial, pero conviene revisar la atribución exigida.
- El código de confianza (`trust_remote_code=True`) es necesario para cargar el modelo, lo que implica ejecutar código del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/5554f0a58de4a62b89997d77a0ef2be42fe029be
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B
