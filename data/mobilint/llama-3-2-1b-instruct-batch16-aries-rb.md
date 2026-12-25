# mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb

## Resumen

`Llama-3.2-1B-Instruct-Batch16-aries-rb` es el checkpoint oficial de `meta-llama/Llama-3.2-1B-Instruct` compilado y cuantizado por Mobilint para su acelerador NPU `aries-rb`. No es un modelo nuevo: es un artefacto de despliegue que contiene los pesos en formato propietario (`decoder.mxq`) junto a un `model.safetensors` intermedio y el runtime necesario (`transformers-mblt` y `vllm-mblt`) para ejecutar inferencia en el NPU. El checkpoint upstream fijado es la revisión `9213176726f574b556790deb65791e0c5aa438b6`.

La variante concreta es `w8-b16-s1024-c4k-cut3-global8`: pesos en 8 bits, batch de runtime 16, `maxSequenceLength` de 1024 y `maxCacheLength` de 4096. Su relevancia es práctica: permite validar el flujo de compilación de Mobilint y comparar la precisión del NPU frente al modelo en coma flotante (retención del 98,82 % en MMLU). Al ser un derivado directo de Llama 3.2 1B Instruct, hereda la licencia `llama3.2` sin derechos adicionales.

El modelo base es un transformer decoder-only de 1.236 millones de parámetros (los metadatos del Hub reportan 262.668.288 parámetros en los tensores de este paquete cuantizado), con contexto nativo de 128K en el original y recortado a 1024 tokens en esta compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU `aries-rb` |
| Parametros totales | 1.236 M en el modelo base; 262.668.288 según metadatos del Hub para este paquete |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`maxSequenceLength`); `maxCacheLength` de 4096; 128K en el modelo original |
| Tipos de cuantizacion | Pesos en 8 bits y activaciones en 16 o 8 bits según proyección (variante `w8-b16-s1024-c4k-cut3-global8`); sin overrides por capa |
| Idiomas soportados | No disponible |
| Licencia | `llama3.2` |
| Formato de pesos | `decoder.mxq` (formato propietario Mobilint), `model.safetensors`, tokenizer en JSON |

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| `ffn.down` | 8 | 16 |
| `ffn.gate` | 8 | 16 |
| `ffn.up` | 8 | 16 |
| `head` | 8 | 8 |
| `key` | 8 | 8 |
| `output` | 8 | 16 |
| `query` | 8 | 8 |
| `router` | 8 | 8 |
| `value` | 8 | 8 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Llama 3.2 1B Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y sesgo de atención GQA en el modelo original. Sobre esa base, Mobilint aplica cuantización post-entrenamiento con calibración a partir de un conjunto propio (`mobilint/Llama-3.2-1B-Instruct_CalibrationDataset`) y compila el grafo para el NPU `aries-rb` con la variante `w8-b16-s1024-c4k-cut3-global8`.

La compilación fija `maxSequenceLength` en 1024, `maxCacheLength` en 4096 y `maxCoreDataLength` en 256, con longitudes de caché de prefill de 1024, 2048 y 3072. Las capas se reparten entre distintos modos de core (modo mixto), por lo que el runtime debe ejecutarse con `core_mode` en `auto`, valor que ya viene configurado en `config.json`. El tamaño de chunk de prefill es de 256 tokens por modo de core. El batch de runtime es 16. No se ejecutó entrenamiento adicional ni ajuste por RLHF/DPO más allá del que ya incorpora el checkpoint upstream de Meta.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Llama 3.2 1B Instruct.
- Razonamiento ligero y comprensión de instrucciones de longitud corta y media, limitado por la ventana efectiva de 1024 tokens.
- Generación de código y matemáticas básicas en la medida en que lo soporta el modelo de 1.2B del que deriva.
- Ejecución por lotes (batch 16) en el NPU `aries-rb`.
- Integración con `transformers` mediante `transformers-mblt` (v0.8.0 evaluado) y con `vLLM` mediante `vllm-mblt` (v0.11.0 evaluado).
- Capacidades específicas de Llama 3.2 como tool calling o modo de razonamiento no están confirmadas en la documentación de este paquete; no disponible.

## Casos de uso

- Punto de referencia de precisión en NPU: medir la retención del NPU frente al modelo en coma flotante con el mismo conjunto y protocolo (MMLU 5-shot, 1531 muestras), lo que permite decidir si la cuantización 8 bits es aceptable para un despliegue.
- Inferencia de baja latencia en borde: el modelo cabe en el NPU `aries-rb` y se puede usar para asistentes conversacionales embebidos con prompts de hasta 1024 tokens.
- Procesamiento por lotes de peticiones cortas: el runtime soporta batch 16, adecuado para clasificación, resumen o generación de respuestas en servicios internos con tráfico agregado.
- Validación de pipelines `vLLM`: la variante se evaluó con `vllm-mblt` 0.11.0, por lo que sirve como caso de prueba para integrar el backend de Mobilint en infraestructuras vLLM existentes.
- Aplicaciones de chat offline: con 1.2B parámetros y pesos en 8 bits, puede desplegarse en dispositivos con NPU compatible para conversaciones de un solo turno o turnos muy limitados.
- Prototipado de compilación cuantizada: útil para equipos que quieran replicar el flujo de calibración y compilación de Mobilint tomando este repositorio como referencia (`Run 20261219T100224Z-9759afce`).

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| `mmlu_validation` | `mmlu-validation-5shot-accuracy@1` | `validation/all-1531` | 1531 | Acc | 0.4363 | 0.4415 | 98.82 % |

Solo se publica un benchmark. No hay datos de HumanEval, GSM8K ni otros en la información disponible. El modelo en coma flotante y el NPU se evaluaron sobre el mismo conjunto, protocolo y selección de muestras.

## Requisitos de hardware

- NPU dedicado `aries-rb` de Mobilint: es el destino de compilación obligatorio de `decoder.mxq`.
- No se proporciona VRAM ni requisitos de memoria de sistema en la documentación; el repositorio ocupa 7.3 GB, repartidos entre `decoder.mxq` (aproximadamente 1,3 GB), `model.safetensors` (aproximadamente 1,05 GB) y el resto de artefactos.
- GPU convencionales (A100, H100, RTX 4090) no están soportadas por esta variante; no es un checkpoint ejecutable con el stack estándar de CUDA.
- Despliegue con `transformers` (vía `transformers-mblt` 0.8.0) o con `vLLM` (vía `vllm-mblt` 0.11.0).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| `mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb` | 1.236 M (base) | 1024 | `mxq` + `safetensors` | `llama3.2` | NPU `aries-rb` |
| `meta-llama/Llama-3.2-1B-Instruct` | 1.236 M | 128K | `safetensors` | `llama3.2` | GPU/CPU estándar |
| Otras variantes de Mobilint (`w8-s1024-c16k-cut3-all`) | 1.236 M | 1024 (`maxCacheLength` 16384) | `mxq` | `llama3.2` | NPU `aries-rb` |

No se han publicado resultados comparativos frente a modelos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- La ventana efectiva es de 1024 tokens, muy inferior a los 128K del modelo original: prompts largos se truncarán.
- El modelo está compilado exclusivamente para el NPU `aries-rb` y depende de paquetes propietarios (`transformers-mblt`, `vllm-mblt`); no puede usarse en GPU estándar sin recurrir al checkpoint upstream.
- `trust_remote_code=True` es obligatorio, lo que implica ejecutar código del autor del repositorio.
- La licencia `llama3.2` se mantiene sin derechos adicionales; hay que revisar sus términos para uso comercial.
- Riesgo de alucinación propio de un modelo de 1.2B: la precisión en MMLU es del 43,6 %, por lo que no es adecuado para tareas que requieran alta fiabilidad factual.
- El conjunto de calibración es propio de Mobilint y no se detalla su composición ni su cobertura idiomática.
- Los idiomas soportados no están documentados; no se recomienda asumir cobertura multilingüe más allá de lo que ofrece Llama 3.2 por defecto.
- No hay datos publicados de latencia, throughput ni consumo energético.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Llama-3.2-1B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Revisión del checkpoint upstream: `9213176726f574b556790deb65791e0c5aa438b6`
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/Llama-3.2-1B-Instruct_CalibrationDataset/tree/0f06cf88c26b1fd546eaa46cfd0e1e2697c363f1
- Licencia: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
