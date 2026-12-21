# mobilint/Qwen2.5-3B-Instruct-Batch16-aries-rb

## Resumen

Qwen2.5-3B-Instruct-Batch16-aries-rb es una compilación cuantizada del modelo Qwen2.5-3B-Instruct de Qwen, preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que contiene los pesos convertidos al formato propietario `decoder.mxq`, junto con los ficheros de runtime necesarios para ejecutarlo sobre el hardware aries-rb mediante las librerías `transformers-mblt` y `vllm-mblt`.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-3B-Instruct original, con aproximadamente 3.111 millones de parámetros en pesos y una ventana de contexto efectiva de 1024 tokens en esta configuración (con caché de hasta 4096 tokens). La variante compilada emplea cuantización mixta de 4 y 8 bits según la proyección, con activaciones en 8 o 16 bits, y está optimizada para inferencia en lotes de 16 secuencias.

Su relevancia radica en que permite desplegar un modelo de instrucciones de 3B parámetros en hardware NPU de Mobilint con una retención de precisión del 92,37 % en MMLU validation respecto al modelo en punto flotante, lo que lo hace útil para entornos de producción con requisitos de eficiencia energética y latencia controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) compilado para NPU aries-rb |
| Parametros totales | 3.111.164.928 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché de hasta 4096 tokens |
| Tipos de cuantizacion | Mixta: pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones en 8 o 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `decoder.mxq` (formato propietario NPU) y `model.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer decoder-only denso de Qwen con 3.111 millones de parámetros. Esta release no incluye entrenamiento propio: es una compilación cuantizada del checkpoint `Qwen/Qwen2.5-3B-Instruct@aa8e72537993ba99e69dfaafa59ed015b17504d1` para el NPU aries-rb de Mobilint.

La compilación emplea una configuración de cuantización mixta por proyección: las proyecciones FFN (down, gate, up), la cabeza de salida y las proyecciones de atención query, key y output usan pesos de 4 bits, mientras que router y value usan 8 bits. Las activaciones se mantienen en 16 bits para las proyecciones FFN y output, y en 8 bits para head, key, query, router y value. El esquema de inferencia es `global8`, con tamaño de lote de runtime 16, longitud máxima de secuencia 1024 y longitudes de caché de prefill de 1024, 2048 y 3072 tokens. La calibración se realizó con el dataset `mobilint/Qwen2.5-3B-Instruct_CalibrationDataset`.

## Capacidades

- Generación de texto conversacional en modo instrucciones, heredada del Qwen2.5-3B-Instruct original.
- Razonamiento y respuesta a instrucciones en inglés y otros idiomas del modelo base (no se detallan idiomas en esta release).
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta compilación).
- Ejecución en lotes de hasta 16 secuencias simultáneas en el NPU aries-rb.
- Inferencia con caché de contexto de hasta 4096 tokens, aunque la secuencia de entrada máxima es de 1024 tokens.
- Modos de núcleo mixtos gestionados automáticamente mediante `core_mode: auto`.

## Casos de uso

- Atención al cliente automatizada en dispositivos edge: el modelo puede gestionar conversaciones multi-turno con hasta 1024 tokens de entrada y caché de 4096, ejecutándose en NPU aries-rb con bajo consumo energético, adecuado para terminales o kioscos.
- Generación de código asistida en entornos con hardware dedicado: integrable mediante `vllm-mblt` en pipelines de inferencia por lotes de hasta 16 peticiones concurrentes.
- Procesamiento por lotes de documentos cortos: clasificación, resumen o extracción de información en flujos donde la latencia por petición no es crítica y se prioriza el throughput en NPU.
- Asistentes embebidos en aplicaciones industriales: el formato `decoder.mxq` y el runtime `transformers-mblt` permiten desplegar el modelo en equipos con acelerador aries-rb sin GPU dedicada.
- Prototipado de agentes conversacionales: el soporte de tool calling del modelo base permite construir flujos de razonamiento multi-paso, siempre que la ventana de 1024 tokens sea suficiente.
- Evaluación comparativa de cuantización en NPU: útil como referencia para medir la retención de precisión (92,37 % en MMLU validation) frente al modelo en punto flotante en el mismo hardware.
- Servicio de generación de texto en entornos con requisitos de eficiencia energética: el uso de cuantización mixta 4/8 bits reduce el consumo frente a inferencia en FP16.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.6166 | 0.6675 | 92.37 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU convencional).
- Tamaño del repositorio: 11,3 GB, incluyendo `decoder.mxq` (1,84 GB) y `model.safetensors` (1,24 GB).
- No cabe en GPU consumer estándar en esta configuración, ya que el artefacto está compilado específicamente para el NPU aries-rb.
- Despliegue mediante `transformers-mblt==0.8.0` o `vllm-mblt==0.11.0` con `trust_remote_code=True`.
- Tamaño de lote de runtime: 16 secuencias.
- Longitud máxima de secuencia: 1024 tokens; caché de hasta 4096 tokens.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct (base) | 3.111 M | 32.768 tokens (modelo original) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct-Batch16-aries-rb | 3.111 M | 1024 tokens (secuencia), 4096 (caché) | Apache 2.0 | Hugging Face, solo NPU aries-rb |
| Qwen2.5-1.5B-Instruct | ~1.540 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes de tamaño similar (por ejemplo, Llama 3.2 3B Instruct) no está disponible en la información proporcionada. La diferencia clave frente al Qwen2.5-3B-Instruct original es la ventana de contexto reducida a 1024 tokens y la dependencia del runtime propietario de Mobilint.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para el NPU Mobilint aries-rb; no es ejecutable en GPU convencional ni en CPU sin el runtime específico.
- La ventana de contexto de secuencia está limitada a 1024 tokens, muy inferior a los 32.768 tokens del Qwen2.5-3B-Instruct original.
- La cuantización mixta 4/8 bits implica una pérdida de precisión del 7,63 % en MMLU validation respecto al modelo en punto flotante.
- Los idiomas soportados no están documentados en esta release; deben asumirse los del modelo base.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de razonamiento complejo.
- La licencia Apache 2.0 se mantiene del modelo upstream, pero el uso del runtime `transformers-mblt` y `vllm-mblt` puede estar sujeto a condiciones adicionales de Mobilint no detalladas.
- No se han publicado evaluaciones de sesgo, seguridad ni robustez en la información disponible.
- El artefacto depende de `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse antes de su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-3B-Instruct_CalibrationDataset/tree/be0eb7d7d2c072c2639ce6e45bc8a3ae22cf31e2
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería `transformers-mblt` (PyPI): versión 0.8.0
- Librería `vllm-mblt` (PyPI): versión 0.11.0
