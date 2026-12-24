# mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb

## Resumen

EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb es una compilación del modelo EXAONE-3.5-2.4B-Instruct de LG AI Research para la NPU aries-rb de Mobilint. No es un modelo nuevo, sino un artefacto de despliegue: el checkpoint upstream se ha cuantizado y compilado para ejecutarse sobre el acelerador aries-rb con un esquema de inferencia en lote de tamaño 16 y contexto de 1024 tokens. El repositorio incluye los pesos compilados, archivos de configuración, tokenizador y el runtime necesario para cargarlo con las librerías transformers-mblt y vllm-mblt.

El interés de esta ficha radica en que permite ejecutar un modelo de 2.400 millones de parámetros en hardware NPU de bajo consumo, algo relevante para despliegues en borde o dispositivos integrados donde una GPU no es viable. La compilación mantiene una retención del 95,62 % en MMLU respecto al modelo en coma flotante original, según la evaluación publicada por el autor.

Con 8,3 GB de tamaño de repositorio y pesos cuantizados a 4 y 8 bits según la proyección, el modelo ocupa un espacio reducido frente a la versión en coma flotante, lo que lo hace adecuado para entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (EXAONE 3.5), compilado para NPU aries-rb con esquema global8 |
| Parametros totales | 2.400 millones (metadatos del Hub: 2.621.440.000 elementos en pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia; maxCacheLength 4096; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos a 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones a 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value); sin sobrescritura de bits por capa |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (other) |
| Formato de pesos | safetensors y MXQ compilado (decoder.mxq) |

## Arquitectura y entrenamiento

El modelo base, EXAONE-3.5-2.4B-Instruct, es un transformer causal desarrollado por LG AI Research, cuyo entrenamiento completo no se detalla en la información disponible. Sobre ese checkpoint, Mobilint ha realizado una compilación específica para la NPU aries-rb con la variante `llm-b16-s1024-c4k-cut3-global8`, que fija un tamaño de lote en tiempo de ejecución de 16, una longitud máxima de secuencia de 1024 tokens, una longitud máxima de caché de 4096 tokens, una longitud máxima de datos por núcleo de 256 y tamaños de chunk de prefill de 256 tokens con modo `auto`.

Las capas del modelo se ejecutan en modos de núcleo mixtos, con cuantización selectiva de pesos y activaciones según la proyección: las proyecciones de atención y FFN usan pesos de 4 bits con activaciones de 16 bits, mientras que `router` y `value` usan 8 bits. El modelo se calibró con el conjunto `mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset`. No consta en la información proporcionada si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y coreano (idiomas del upstream EXAONE 3.5; no confirmado en los metadatos de esta compilación).
- Razonamiento y respuesta a instrucciones en modo conversacional (`-Instruct`).
- Generación de código y matemáticas propias del modelo base (no verificadas en esta compilación).
- Soporte de tool calling y agentes: no confirmado en la documentación de esta compilación.
- Modo de razonamiento con etiquetas think: presente en el upstream EXAONE 3.5, no verificado en esta compilación.
- Capacidades de visión o audio: no disponibles en esta variante (texto únicamente).
- Ejecución en NPU aries-rb con batching en tiempo de ejecución de tamaño 16.
- Compatibilidad con `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`.

## Casos de uso

- Despliegue en borde con NPU: ejecutar un asistente conversacional local en dispositivos con NPU aries-rb donde no hay GPU, usando el tamaño de lote 16 para servir peticiones concurrentes de baja latencia.
- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 1024 tokens de contexto mediato y caché de 4096, suficiente para diálogos de soporte de alcance medio en entornos embebidos.
- Asistente de código en IDE local: generar autocompletado y explicaciones de fragmentos de código en una estación de trabajo con NPU, sin depender de conectividad a la nube.
- Procesamiento por lotes de clasificación y resumen: con batch 16 y secuencia 1024, se pueden procesar lotes de reseñas, tickets o documentos cortos en paralelo en una NPU, reduciendo el coste por token.
- Generación aumentada por recuperación (RAG) en dispositivo: alimentar el modelo con pasajes recuperados localmente (hasta 1024 tokens de prompt) para responder preguntas sobre documentación interna.
- Filtrado y enrutado de prompts en pipelines locales: usar un modelo de 2.400 millones en NPU como primer clasificador o enrutador antes de llamar a modelos mayores en la nube, reduciendo costes de inferencia.
- Prototipado de agentes conversacionales: el runtime vllm-mblt permite servir el modelo con API compatible con vLLM para pruebas de integración en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5702 | 0.5963 | 95,62 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/Acelerador: NPU aries-rb de Mobilint (hardware específico, no GPU).
- GPU recomendadas: no aplica; esta compilación no está pensada para CUDA. Para el upstream en coma flotante no se proporcionan requisitos.
- Cabida en GPU de consumo: no aplica para esta compilación al ser para NPU.
- Despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM` y `trust_remote_code=True`, o `vllm-mblt==0.11.0` con la API de vLLM.
- Latencia y throughput estimados: no disponibles; la documentación fija batch 16 y contexto 1024, pero no publica métricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct (upstream) | 2.400 M | 32 768 (upstream) | EXAONE AI Model License 1.1 - NC | GPU/CPU |
| EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb (este) | 2.400 M | 1024 | EXAONE AI Model License 1.1 - NC | NPU aries-rb |
| Qwen2.5-3B-Instruct | 3.000 M | 32 768 | Apache 2.0 | GPU/CPU |
| Llama-3.2-3B-Instruct | 3.200 M | 131 072 | Llama 3.2 Community License | GPU/CPU |

La comparativa con el upstream es la más directa: esta compilación reduce el contexto operativo a 1024 tokens y añade cuantización con una retención del 95,62 % en MMLU, a cambio de ejecutarse en NPU. Los modelos Qwen y Llama se listan como referencia de tamaño similar, pero no se han medido sus resultados con el mismo protocolo en la información disponible.

## Limitaciones y advertencias

- La licencia EXAONE AI Model License Agreement 1.1 - NC restringe el uso comercial; es imprescindible revisar el texto de la licencia antes de un despliegue productivo. Este repositorio no concede derechos adicionales.
- La variante está fijada a 1024 tokens de contexto de secuencia y 4096 de caché; no sirve para tareas que requieran ventanas más largas que el upstream.
- La cuantización provoca una pérdida de 4,38 puntos porcentuales en MMLU frente al modelo en coma flotante; en tareas sensibles conviene validar la degradación.
- El hardware objetivo es exclusivamente la NPU aries-rb; el modelo no se puede cargar en una GPU convencional con los runtimes estándar.
- No hay datos publicados sobre sesgos, alucinación ni idiomas soportados en esta compilación.
- No se han publicado métricas de latencia ni throughput; el rendimiento en producción debe medirse en el dispositivo objetivo.
- Al usar `trust_remote_code=True`, se ejecuta código personalizado del repositorio; conviene auditar el archivo `proxy_exaone.py` y los manifiestos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-Batch16-aries-rb
- Modelo upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802/LICENSE
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset/tree/a5b9f1235cc0dd211865ad6446987d71978075b7
- transformers-mblt (PyPI): 0.8.0
- vllm-mblt (PyPI): 0.11.0
