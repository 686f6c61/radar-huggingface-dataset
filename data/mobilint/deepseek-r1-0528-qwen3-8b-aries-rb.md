# mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb

## Resumen

DeepSeek-R1-0528-Qwen3-8B-aries-rb es una compilación del modelo de razonamiento DeepSeek-R1-0528-Qwen3-8B de DeepSeek, preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada y compilada específicamente para el hardware de inferencia de Mobilint, con los artefactos de runtime necesarios para cargarlo.

El modelo subyacente es un transformer de 8.000 millones de parámetros derivado de Qwen3, orientado a generación de texto y razonamiento paso a paso con "etiquetas think". Esta variante fija una longitud máxima de secuencia de 1024 tokens y una caché máxima de 16384 tokens, con cuantización mayoritaria a 4 bits en pesos y 16 bits en activaciones para las proyecciones principales del bloque feed-forward.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 8B en un NPU dedicado con una retención del 96,40% en MMLU validation respecto al modelo en coma flotante, lo que facilita despliegues en entornos embebidos o de borde sin GPU. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3, compilado para NPU aries-rb |
| Parametros totales | 8B (metadatos del Hub: 622.329.856 tensores almacenados en safetensors; 8B en el modelo base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Secuencia máxima 1024 tokens; caché máxima 16384 tokens; prefill en bloques de 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos a 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones a 16 bits (ffn.down, ffn.gate, ffn.up, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y `decoder.mxq` (formato propietario de Mobilint) |

Otros datos de la compilación: dispositivo objetivo `aries-rb`, esquema de inferencia `all`, batch size de runtime 1, modos de núcleo `single`, `global4` y `global8` (por defecto `global8`), tamaño de chunk de prefill por modo `{"global4": 256, "global8": 512, "single": 128}` y `maxCoreDataLength` de 256.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-0528-Qwen3-8B, un transformer denso de 8.000 millones de parámetros construido sobre Qwen3 y afinado por DeepSeek para razonamiento con "etiquetas think". Esta variante de Mobilint no altera la arquitectura: cuantiza y compila el checkpoint original (`deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6ff5c1dc5201574c8fd700323f23c25fa`) para el NPU aries-rb.

La compilación se realizó con un dataset de calibración propio de Mobilint (`DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset`), variante `llm-s1024-c16k-cut3-all`, ejecutada en la pasada `20261219T050320Z-39dcc5c7`. El proceso no incluye entrenamiento adicional ni ajuste fino: los pesos provienen íntegramente del modelo original. La innovación técnica principal es la cuantización selectiva por proyección (4 u 8 bits según la capa) y la compilación de kernels para tres modos de núcleo configurables.

## Capacidades

- Generación de texto en modo conversacional, con soporte de razonamiento paso a paso mediante "etiquetas think".
- Razonamiento matemático y de sentido común heredado del modelo base DeepSeek-R1-0528-Qwen3-8B.
- Generación de código y resolución de problemas algorítmicos (capacidades del modelo Qwen3 subyacente).
- Ejecución en NPU aries-rb con tres modos de núcleo (`single`, `global4`, `global8`) seleccionables al cargar.
- Compatibilidad con `transformers` mediante `transformers-mblt` 0.8.0 y con vLLM mediante `vllm-mblt` 0.11.0.
- Batch size de runtime fijado a 1 en esta compilación.
- Capacidades multilingües: no disponibles como dato verificado en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos con NPU aries-rb: el modelo gestiona diálogos multiturno con hasta 1024 tokens de secuencia y caché de 16384 tokens, adecuado para interacciones locales sin conexión a la nube.
- Razonamiento matemático en el borde: el modo de "etiquetas think" permite resolver problemas paso a paso en entornos industriales o de campo donde no hay GPU disponible.
- Generación de código asistida en estaciones de trabajo embebidas: se puede integrar como servicio local vía vLLM-mblt para autocompletado y explicación de fragmentos.
- Evaluación de modelos de razonamiento en hardware propietario: sirve como referencia para comparar la retención de precisión (96,40% en MMLU validation) frente al modelo en coma flotante.
- Prototipado de pipelines de inferencia con `transformers-mblt`: permite validar integraciones antes de pasar a producción con `vllm-mblt`.
- Educación y tutoría local: explicaciones paso a paso con ventana de 1024 tokens para sesiones de preguntas y respuestas acotadas.
- Investigación en cuantización para NPU: los datos de bits por proyección permiten estudiar el impacto de la cuantización selectiva en tareas de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,6819 | 0,7074 | 96,40% |

Nota: la celda de despliegue (`llm-s1024-c16k-cut3-all`) y la celda de batch (`llm-b16-s1024-c4k-cut3-global8`) se compilaron desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la misma puntuación. La precisión se midió sobre `llm-b16-s1024-c4k-cut3-global8`.

## Requisitos de hardware

- Dispositivo objetivo: NPU Mobilint aries-rb (compilación específica; no ejecutable en GPU convencional sin el runtime de Mobilint).
- Tamaño de los artefactos: `decoder.mxq` de 4,14 GB y `model.safetensors` de 2,49 GB; repositorio total de 14,6 GB.
- VRAM/consumo estimado para inferencia: no disponible explícitamente; los ficheros compilados ocupan unos 6,6 GB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU aries-rb.
- Batch size de runtime: 1.
- Opciones de despliegue: `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb | 8B | 1024 (caché 16384) | MIT | Hugging Face (compilación NPU) |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8B | No disponible en esta ficha | MIT | Hugging Face (modelo base) |
| Qwen3-8B (familia base) | 8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

El modelo base DeepSeek-R1-0528-Qwen3-8B es la referencia directa; esta variante añade la compilación para NPU con una retención del 96,40% en MMLU. No se dispone de datos comparativos con otros modelos de 8B en la información proporcionada.

## Limitaciones y advertencias

- Longitud máxima de secuencia fijada en 1024 tokens: no sirve para tareas que requieran contextos más largos que ese límite, aunque la caché admita hasta 16384.
- Compilación específica para NPU aries-rb: no es portable a GPU sin volver a compilar o usar el modelo base.
- Batch size de runtime 1: no apta para cargas concurrentes que requieran procesamiento por lotes.
- Las capacidades multilingües no están verificadas en esta compilación.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La cuantización a 4 bits introduce una pérdida de precisión del 3,60% en MMLU validation respecto al float (0,6819 frente a 0,7074).
- El repositorio conserva la licencia MIT del modelo original y no concede derechos adicionales.
- Requiere los paquetes `transformers-mblt` o `vllm-mblt`, con `trust_remote_code=True`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/DeepSeek-R1-0528-Qwen3-8B_CalibrationDataset/tree/b88ee18e5d0b573686a150418fa1be64f6a96c10
