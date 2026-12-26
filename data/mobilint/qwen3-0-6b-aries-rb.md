# mobilint/Qwen3-0.6B-aries-rb

## Resumen

Qwen3-0.6B-aries-rb es un paquete de despliegue publicado por Mobilint que contiene el modelo Qwen3-0.6B de Qwen compilado y cuantizado para la NPU aries-rb del propio fabricante. No es un modelo nuevo: los pesos y la arquitectura proceden del checkpoint Qwen/Qwen3-0.6B (commit c1899de289a04d12100db370d81485cdf75e47ca), que se redistribuye acondicionado para el runtime de Mobilint.

El problema que resuelve es la ejecución eficiente de un LLM de 0,6 B de parámetros en hardware de inferencia dedicado (NPU), con cuantización W8 en pesos (8 bits) y activaciones mixtas de 8 y 16 bits según la proyección, más ficheros de compilación propios del dispositivo (`decoder.mxq`). Su relevancia ahora radica en que permite reproducir el comportamiento del modelo original con una retención declarada del 99,16 % en MMLU validation, integrándose mediante `transformers-mblt` y `vllm-mblt`.

La variante compilada se identifica como `w8-s1024-c16k-cut3-all`: longitud máxima de secuencia de 1024 tokens y caché máxima de 16384 tokens, con tamaño de lote 1 en el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (base Qwen/Qwen3-0.6B); compilado para la NPU aries-rb con esquema de inferencia `all` |
| Parametros totales | 155.582.464 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256; longitudes de caché de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | W8 en pesos; activaciones 16 bits en ffn.down, ffn.gate, ffn.up y output, y 8 bits en head, key, query, router y value; sin override por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base, sin derechos adicionales) |
| Formato de pesos | safetensors (`model.safetensors`), más `decoder.mxq` propio de la NPU aries-rb |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only con atención completa y cabezas de proyección estándar (query, key, value, output), router y bloque FFN con gate/up/down. Mobilint no entrena el modelo: toma el checkpoint upstream y lo compila para su NPU, fijando anchos de bits por proyección en la configuración de compilación efectiva. Los tres modos de núcleo (`single`, `global4` y `global8`) están compilados en el mismo paquete y se seleccionan al cargar mediante el campo `core_mode` de `config.json`, con un valor por defecto de `global8`; el tamaño de trozo de prefill por modo es de 128, 256 y 512 tokens respectivamente.

El proceso de cuantización emplea un dataset de calibración publicado en `mobilint/Qwen3-0.6B_CalibrationDataset` (revisión 5554f0a58de4a62b89997d77a0ef2be42fe029be) y corresponde a la ejecución `20261219T101114Z-18eac9be`. No se informa en la información disponible del número de tokens de entrenamiento del modelo base, de la composición de su dataset ni de si hubo fases de RLHF o DPO; esos datos pertenecen a la model card de Qwen3-0.6B. Las celdas `w8-s1024-c16k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8` se compilan desde el mismo NDE y producen salidas bit a bit idénticas.

## Capacidades

- Generación de texto conversacional en modo decoder-only, con `pipeline_tag` de `text-generation` y etiqueta `conversational`.
- Razonamiento y generación de código y matemáticas: capacidades heredadas de Qwen3-0.6B, aunque no se documentan evaluaciones específicas en esta ficha.
- Etiquetas think: el modelo base Qwen3 contempla modo de razonamiento, pero la información disponible no detalla el comportamiento de la versión compilada.
- Lote de runtime 1: la variante de este repositorio no soporta batching en ejecución (existe una celda de batch separada, `w8-b16-s1024-c4k-cut3-global8`).
- Tool calling / function calling y uso en agentes: no disponible en la información proporcionada.
- Multilingüismo: no disponible; el Hub no declara idiomas para este repositorio.
- Visión y audio: no soportados (modelo de texto únicamente).

## Casos de uso

- Prototipado en hardware NPU aries-rb: ejecutar el modelo con `transformers-mblt` o `vllm-mblt` para validar pipelines de texto en el dispositivo antes de portar modelos mayores, aprovechando que el paquete incluye los ficheros de compilación y el manifiesto de runtime.
- Clasificación y enrutado de consultas en producción: con 0,6 B de parámetros y W8, puede actuar como primer clasificador de intenciones o filtro de entrada antes de delegar en un modelo mayor, manteniendo la huella de memoria baja.
- Generación de resúmenes acotados: adecuado para condensar documentos de hasta 1024 tokens de entrada, con contexto gestionado mediante la caché de hasta 16384 tokens en escenarios de prefill por bloques.
- Asistente de completado en herramientas internas: dada su baja latencia esperada por la cuantización W8 y el tamaño reducido, encaja en autocompletado o sugerencia de texto en entornos de escritorio o embebidos con la NPU aries-rb.
- Evaluación comparativa de cuantización: utilizar la puntuación de MMLU validation con protocolo 5-shot (0,4624 en NPU frente a 0,4664 en float) como línea base reproducible para validar futuras recompilaciones o ajustes de ancho de bits.
- Generación de código de utilidad en scripts: aprovechar las capacidades heredadas de Qwen3-0.6B para tareas de código simples y de un solo turno, siempre que la longitud no supere los 1024 tokens de secuencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,4624 | 0,4664 | 99,16 % |

No se han publicado más resultados de benchmarks en la información disponible. La precisión se midió sobre la celda `w8-b16-s1024-c4k-cut3-global8`, que comparte salidas bit a bit con la celda desplegada `w8-s1024-c16k-cut3-all`, por lo que la puntuación es aplicable a este repositorio.

## Requisitos de hardware

- NPU objetivo: Mobilint aries-rb, dispositivo de inferencia dedicado; el repositorio incluye `decoder.mxq` (742.687.291 bytes) y `model.safetensors` (622.329.992 bytes), con un total de repositorio de 7,8 GB.
- VRAM estimada: no disponible de forma explícita; los anchos de bits por proyección permiten calcular que los pesos ocupan aproximadamente un byte por parámetro, pero no se detalla el presupuesto de memoria del runtime en la NPU.
- GPU recomendadas: no aplicable, el paquete está compilado para NPU aries-rb; no se documenta despliegue en A100, H100 ni RTX 4090.
- ¿Cabe en GPU consumer? No hay evidencia en la información disponible; el formato `decoder.mxq` es específico de la NPU.
- Opciones de despliegue: `transformers` con `transformers-mblt` (versión evaluada 0.8.0) y `vLLM` con `vllm-mblt` (versión evaluada 0.11.0), ambas con `trust_remote_code=True`.
- Lote de runtime: 1 en la variante `all`; existe una celda de batch separada no incluida en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B-aries-rb | 155,6 M (W8 en NPU) | 1024 secuencia / 16384 caché | MMLU validation 0,4624 (NPU) / 0,4664 (float) | Apache-2.0 | Hugging Face, runtime Mobilint |
| Qwen/Qwen3-0.6B | 0,6 B (float) | Contexto del modelo base, no detallado aquí | MMLU validation 0,4664 (evaluación de referencia) | Apache-2.0 | Hugging Face |
| Otras variantes cuantizadas de Qwen3-0.6B | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Dependencia de hardware: los ficheros `decoder.mxq` y el manifiesto de runtime están compilados para la NPU aries-rb; su uso fuera de ese dispositivo no está soportado por la documentación disponible.
- Longitud de secuencia limitada a 1024 tokens (`maxSequenceLength`), lo que restringe tareas de contexto largo, aunque la caché alcance 16384 tokens.
- Lote único en la variante desplegada, lo que limita el throughput en cargas concurrentes.
- Riesgo de alucinación propio de un modelo de 0,6 B; la retención del 99,16 % en MMLU no implica ausencia de degradación en otras tareas no evaluadas.
- Idiomas soportados no declarados en el repositorio; no hay garantía documentada de calidad multilingüe.
- Licencia Apache-2.0 heredada del modelo base; el repositorio no concede derechos adicionales y mantiene la atribución a Qwen.
- Sesgos conocidos: no documentados en la información disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor; conviene revisar `proxy_qwen3.py` antes de producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mobilint/Qwen3-0.6B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Commit del checkpoint: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/5554f0a58de4a62b89997d77a0ef2be42fe029be
- Texto de la licencia (model card upstream): https://huggingface.co/Qwen/Qwen3-0.6B
