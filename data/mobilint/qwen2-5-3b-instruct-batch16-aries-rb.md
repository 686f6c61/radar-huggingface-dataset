# mobilint/Qwen2.5-3B-Instruct-Batch16-aries-rb

## Resumen

Este repositorio contiene una compilación de Qwen2.5-3B-Instruct, el modelo de lenguaje instructivo de 3.000 millones de parámetros desarrollado por Qwen (Alibaba), preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo, sino una variante cuantizada y compilada del modelo base, con archivos específicos que carga el runtime de Mobilint (transformers-mblt y vllm-mblt) sobre el hardware aries-rb.

La relevancia de esta variante es de despliegue: permite ejecutar un modelo conversacional de 3B parámetros con batch 16 y cuantización de pesos a 4 y 8 bits directamente sobre una NPU de Mobilint, con un esquema de inferencia denominado global8, una longitud máxima de secuencia de 1024 tokens y una caché máxima de 4096 tokens. En la evaluación publicada (MMLU de 5 disparos, 1531 muestras) la variante NPU obtiene 0,6166 de precisión frente a 0,6675 del modelo en coma flotante, lo que supone una retención del 92,37 %.

La licencia es Qwen Research License Agreement, que restringe el uso a fines no comerciales (investigación o evaluación). El repositorio conserva la licencia y atribución del modelo original y no concede derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), compilado para NPU aries-rb de Mobilint con esquema global8 |
| Parametros totales | 3.111.164.928 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens de caché máxima (maxCacheLength); maxSequenceLength 1024; prefill en 1024, 2048 y 3072 |
| Tipos de cuantizacion | Pesos discretizados por proyección: 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; 8 bits en router y value. Activaciones: 16 bits en ffn.down, ffn.gate, ffn.up y output; 8 bits en head, key, query, router y value |
| Idiomas soportados | no disponible (la model card no especifica; hereda del modelo base Qwen2.5) |
| Licencia | Qwen Research License Agreement (identificador "other"); solo uso no comercial |
| Formato de pesos | safetensors (model.safetensors, 1.244.659.848 bytes) y decoder.mxq (1.837.388.384 bytes) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (commit aa8e72537993ba99e69dfaafa59ed015b17504d1) |
| Variante de compilación | llm-b16-s1024-c4k-cut3-global8 |
| Batch de runtime | 16 |
| Librerías requeridas | transformers-mblt 0.8.0, vllm-mblt 0.11.0 |
| Modos de core | mixto (core_mode auto) |
| Tamaño del repositorio | 11,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso de 3.111.164.928 parámetros. Sobre esa base, Mobilint ha aplicado un proceso de compilación y cuantización específico para su NPU aries-rb. El esquema definido en el repositorio es global8, con longitudes de prefill en caché de 1024, 2048 y 3072 tokens y una caché máxima de 4096 tokens. La cuantización no es uniforme: las proyecciones ffn.down, ffn.gate, ffn.up, head, key, output y query usan pesos de 4 bits, mientras que router y value usan 8 bits; las activaciones van a 16 bits en las proyecciones ffn.down, ffn.gate, ffn.up y output, y a 8 bits en head, key, query, router y value. No hay sobrescritura de bits por capa.

El proceso de cuantización se calibró con un conjunto de datos publicado por Mobilint (Qwen2.5-3B-Instruct_CalibrationDataset, commit be0eb7d7d2c072c2639ce6e45bc8a3ae22cf31e2). Las capas se ejecutan en modos de core mixtos y el runtime debe invocarse con core_mode auto, tal y como fija config.json, con un tamaño de chunk de prefill de 256 tokens por modo. La model card no detalla el entrenamiento original de Qwen2.5-3B-Instruct (tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el repositorio se etiqueta como "conversational" y "text-generation", orientado a instrucciones y diálogo multi-turno.
- Razonamiento y matemáticas: heredadas de Qwen2.5-3B-Instruct, aunque la model card de esta variante no publica resultados específicos.
- Generación de código: capacidad del modelo base, no verificada en la evaluación de esta compilación.
- Capacidades multilingües: no documentadas en la model card del repositorio; se asumen las del modelo base.
- Procesamiento en batch: runtime con batch size 16, lo que permite atender hasta 16 secuencias simultáneas en la NPU.
- Integración con ecosistemas: soporte vía transformers y vLLM a través de los paquetes transformers-mblt y vllm-mblt, con carga mediante trust_remote_code.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Multimodalidad (visión, audio): no disponible; el pipeline es únicamente text-generation.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 4096 tokens de caché y batch de 16, lo que permite atender varias sesiones concurrentes en una única NPU aries-rb. Adecuado para despliegues on-premise sin GPU.
- Procesamiento por lotes de textos cortos: con maxSequenceLength de 1024 y batch 16, resulta apto para clasificación, resumen o extracción de información sobre lotes de documentos breves en el edge.
- Investigación académica sobre cuantización y NPU: la retención del 92,37 % en MMLU verificada frente a la versión en coma flotante lo convierte en un punto de referencia para estudiar el impacto de la cuantización mixta 4/8 bits.
- Evaluación y benchmarking de hardware aries-rb: al ser una compilación oficial con celdas de evaluación definidas (llm-b16-s1024-c4k-cut3-global8 y llm-s1024-c16k-cut3-all), sirve para medir rendimiento y precisión de la NPU.
- Prototipado de asistentes de código en entornos aislados: el modelo base tiene capacidad de generación de código; esta variante permite desplegar dichos prototipos en NPU sin depender de GPUs, siempre dentro del marco de uso no comercial.
- Pruebas de integración con vLLM en entornos embebidos: el soporte vllm-mblt 0.11.0 facilita evaluar el modelo dentro de un servidor de inferencia compatible con la API de vLLM.
- Generación de respuestas en aplicaciones educativas o de divulgación: uso divulgativo con presupuesto de contexto acotado a 1024 tokens por secuencia, coherente con la licencia research.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,6166 | 0,6675 | 92,37 % |

No se han publicado más resultados de benchmarks en la información disponible. La celda de evaluación de precisión corresponde a llm-b16-s1024-c4k-cut3-global8, idéntica a la variante desplegada en este repositorio, y la referencia float se puntuó sobre el mismo conjunto, protocolo y selección de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. No está pensado para ejecutarse en GPUs convencionales sin recompilación.
- VRAM/GPU: no disponible. El artefacto incluye decoder.mxq (1,84 GB) y model.safetensors (1,24 GB), orientados al runtime de la NPU.
- Cabe en GPU de consumo: no disponible, ya que el formato compilado es específico del acelerador aries-rb.
- Opciones de despliegue: transformers con transformers-mblt==0.8.0 (AutoModelForCausalLM con trust_remote_code=True) y vLLM con vllm-mblt==0.11.0. La evaluación publicada se ejecutó con vLLM.
- Configuración de inferencia: core_mode auto, chunk de prefill de 256 tokens por modo, batch 16, maxSequenceLength 1024, maxCacheLength 4096, maxCoreDataLength 256.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MMLU (5-shot) | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-3B-Instruct-Batch16-aries-rb | 3.111.164.928 | 4096 tokens de caché (secuencia máx. 1024) | 0,6166 en NPU (0,6675 en float) | Qwen Research (no comercial) | safetensors + mxq, runtime Mobilint NPU |
| Qwen/Qwen2.5-3B-Instruct | 3.000 millones (referencia del modelo base) | no disponible en la información proporcionada | no disponible en la información proporcionada | Qwen Research | safetensors, uso general en GPU |
| Otras variantes de 3B de Qwen2.5 (no listadas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos comparables (por ejemplo, Llama 3.2 3B o Phi-3.5-mini) para establecer una comparativa cuantitativa; por tanto, esa comparación figura como no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement limita el uso a fines no comerciales (investigación o evaluación). El repositorio no concede derechos adicionales más allá de los del modelo base.
- Dependencia de hardware específico: el artefacto está compilado para la NPU aries-rb; no funcionará en GPU sin un proceso de compilación alternativo.
- Ventana de contexto reducida: maxSequenceLength de 1024 tokens por secuencia y maxCacheLength de 4096 tokens, inferior al contexto típico del modelo base Qwen2.5.
- Pérdida de precisión por cuantización: la retención en MMLU es del 92,37 %, lo que implica una degradación medible frente al modelo en coma flotante (0,6166 frente a 0,6675).
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; no se han publicado evaluaciones de fidelidad o tasas de alucinación en esta variante.
- Idiomas soportados: no documentados en la model card; no se puede garantizar el comportamiento multilingüe sin pruebas adicionales.
- Sesgos: no se documentan sesgos conocidos en la información disponible; deben evaluarse por cuenta del usuario en el dominio de aplicación.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio (proxy_qwen2.py) y revisar su contenido antes de desplegarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-3B-Instruct_CalibrationDataset/tree/be0eb7d7d2c072c2639ce6e45bc8a3ae22cf31e2
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/aa8e72537993ba99e69dfaafa59ed015b17504d1/LICENSE
- Paquete transformers-mblt (PyPI, versión 0.8.0)
- Paquete vllm-mblt (PyPI, versión 0.11.0)
