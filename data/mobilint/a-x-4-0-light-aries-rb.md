# mobilint/A.X-4.0-Light-aries-rb

## Resumen
A.X-4.0-Light-aries-rb es una compilación del modelo A.X-4.0-Light de SK Telecom realizada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: mantiene la arquitectura y los pesos del checkpoint original, pero redistribuidos y cuantizados con un formato propietario (decoder.mxq) para ejecutarse sobre ese hardware. Lleva la tag mobilint-qwen2 y un proxy_qwen2.py, lo que indica una arquitectura derivada de Qwen 2.5, con pesos totales de 367.001.600 parámetros según los metadatos del Hub.

La variante compilada, denominada llm-s1024-c16k-cut3-all, fija la longitud máxima de secuencia en 1024 tokens y la longitud máxima de caché en 16.384, con cachés de prefill de 4096, 8192 y 12288. Incluye tres modos de núcleo (single, global4 y global8). La precisión medida en MMLU validation 5-shot (1531 muestras) es 0.6897 frente a 0.7087 del modelo en coma flotante, es decir, una retención del 97,33 %.

Resulta relevante para desarrolladores que integren inferencia sobre NPU con los paquetes transformers-mblt 0.8.0 y vllm-mblt 0.11.0. La licencia Apache 2.0 permite uso comercial, aunque con obligaciones de atribución hacia SK Telecom y el NOTICE de Qwen 2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen 2.5 (proxy_qwen2.py), con router (indicio de estructura MoE) |
| Parametros totales | 367.001.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens de secuencia (maxCacheLength 16384) |
| Tipos de cuantizacion | Pesos 4 y 8 bits; activaciones 16 y 8 bits (compilacion propietaria .mxq) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y decoder.mxq (NPU aries-rb) |

Reparto de bits por proyección: ffn.down, ffn.gate, ffn.up y output a 4 bits de peso y 16 de activación; head, key y query a 4 bits de peso y 8 de activación; value y router a 8 bits de peso y 8 de activación. Sin sobrescritura de bits por capa. Tamaño del repositorio: 12,5 GB, repartidos principalmente entre decoder.mxq (3.759.827.461 bytes) y model.safetensors (1.468.006.536 bytes).

## Arquitectura y entrenamiento
El modelo base es skt/A.X-4.0-Light, un modelo de generación de texto de SK Telecom. La presencia de proyecciones router y la tag mobilint-qwen2 apuntan a una arquitectura tipo MoE derivada de Qwen 2.5, aunque la model card no detalla la arquitectura ni el número de expertos. Esta versión no incorpora entrenamiento nuevo: es una cuantización y compilación del checkpoint skt/A.X-4.0-Light@ba21c20ea1b31ded1ec3e2fb432335077dc4be98, y solo se modificaron config.json y tokenizer_config.json.

La compilación usa un conjunto de calibración publicado por Mobilint (A.X-4.0-Light_CalibrationDataset) correspondiente al run 20261219T045849Z-b1ea73ec. El esquema de inferencia es "all", con tamaño de lote de runtime 1, maxCoreDataLength 256 y chunks de prefill por modo: single 128, global4 256 y global8 512. La model card no aporta información sobre datos de entrenamiento originales, número de tokens, RLHF/DPO ni técnicas como decodificación especulativa.

## Capacidades
- Generación de texto conversacional (pipeline text-generation), en inglés y coreano.
- Inferencia sobre NPU Mobilint aries-rb, con tres modos de núcleo (single, global4, global8; por defecto global8).
- Despliegue mediante transformers-mblt 0.8.0 y vllm-mblt 0.11.0 con trust_remote_code.
- Prefill por chunks (de hasta 512 tokens en global8) y caché progresiva hasta 16.384 posiciones.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Servicio de chat en coreano e inglés sobre NPU aries-rb: el modelo cabe en el runtime con lote 1 y permite responder en entornos de hardware restringido donde no se dispone de GPU.
- Prototipado de asistentes conversacionales con vLLM: el paquete vllm-mblt expone el modelo con la misma API de vLLM, facilitando integraciones existentes.
- Pruebas de precisión de cuantización en pipelines de despliegue: al coexistir los pesos en safetensors y la compilación .mxq, se pueden comparar salidas en máquina y en NPU.
- Evaluación de retención de conocimiento: la medición MMLU 5-shot (0.6897) sirve como referencia de calidad tras la cuantización para validar proxies antes de liberar un modelo montado.
- Procesamiento de documentos breves en inglés o coreano: con secuencia máxima de 1024 tokens, es adecuado para resumen, clasificación y extracción en ventanas cortas.
- Integración en productos embebidos o de borde que usen el runtime Mobilint para reducir consumo energético frente a GPU.
- Sustitución de un modelo flotante en producción para ganar velocidad de inferencia a costa de un 2,67 % de precisión en MMLU.

## Benchmarks y rendimiento

Evaluación oficial publicada en la model card (protocolo mmlu_validation/mmlu-validation-5shot-accuracy@1, conjunto mmlu_validation/validation/all-1531, 1531 muestras):

| Benchmark | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|
| mmlu_validation | Accuracy | 0.6897 | 0.7087 | 97.33 % |

La celda desplegada (llm-s1024-c16k-cut3-all) y la de precisión (llm-b16-s1024-c4k-cut3-global8) comparten puntuación porque son bit-exactas al provenir del mismo NDE. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint aries-rb. La model card no publica requisitos de VRAM ni compatibilidad con GPU.
- El modelo incluye pesos safetensors (1,47 GB) y una compilación .mxq de 3,76 GB para el NPU.
- No se especifican opciones de despliegue en llama.cpp, Ollama, TGI ni GPU convencional. Las vías soportadas son transformers-mblt 0.8.0 y vllm-mblt 0.11.0.
- Lote de runtime fijado en 1, orientado a instancias secuenciales más que a alto throughput.
- Latencia y tokens por segundo no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| mobilint/A.X-4.0-Light-aries-rb | 367.001.600 | 1024 secuencia / 16384 cache | Apache 2.0 | NPU aries-rb (transformers-mblt, vllm-mblt) |
| skt/A.X-4.0-Light (base) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | General (transformers) |
| Qwen 2.5 | no disponible en esta ficha | no disponible en esta ficha | Qwen 2.5 NOTICE citado en la licencia | General |

La comparación se limita al modelo base y a la ascendencia Qwen 2.5 porque no se han aportado datos de otros modelos comparables.

## Limitaciones y advertencias
- La ventana de secuencia efectiva es de 1024 tokens; las conversaciones o documentos más largos deben trocearse.
- Idiomas limitados a inglés y coreano; no se garantiza calidad en castellano u otros idiomas.
- La cuantización reduce la precisión (MMLU de 0.7087 a 0.6897): riesgo de alucinaciones y errores aumentado en tareas exigentes.
- El modelo es de 367 millones de parámetros: capacidad de razonamiento y conocimiento muy por debajo de modelos de varios miles de millones.
- Requiere el runtime propietario Mobilint y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Solo se ha evaluado en un único modo/celda de despliegue; no hay datos de rendimiento en los modos single o global4.
- Uso comercial permitido por Apache 2.0, pero debe incluirse la licencia de SK Telecom y el NOTICE de Qwen 2.5 en redistribuciones.
- No hay información sobre sesgos; conviene evaluar en dominio antes de producción.
- El repositorio no informa de pruebas de seguridad ni de alineación específicas.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Checkpoint base fijado: https://huggingface.co/skt/A.X-4.0-Light/tree/ba21c20ea1b31ded1ec3e2fb432335077dc4be98
- Licencia del base: https://huggingface.co/skt/A.X-4.0-Light/blob/ba21c20ea1b31ded1ec3e2fb432335077dc4be98/LICENSE
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/A.X-4.0-Light_CalibrationDataset/tree/6815d1ef7420453e87129f83a555c4cc1b9954bb
- Paquetes PyPI: transformers-mblt 0.8.0, vllm-mblt 0.11.0 (sin URL directa en la información disponible)
