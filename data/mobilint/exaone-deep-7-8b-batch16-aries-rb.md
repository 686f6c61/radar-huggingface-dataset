# mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb

## Resumen

EXAONE-Deep-7.8B-Batch16-aries-rb es una compilación del modelo EXAONE-Deep-7.8B de LG AI Research preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de una variante cuantizada y compilada del checkpoint original, publicada con los ficheros que necesita el runtime de Mobilint para ejecutarlo en hardware específico con un batch de 16 y una ventana de secuencia de 1024 tokens.

La relevancia de esta release radica en que demuestra la portabilidad de un LLM de 7.800 millones de parámetros a un NPU dedicado, con cuantización a 4 y 8 bits por proyección y una retención declarada del 96,82 % en MMLU validation respecto al modelo en coma flotante. Además, se distribuye con soporte para `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0, lo que facilita su integración en pipelines de inferencia existentes.

La descarga es residual (294 descargas, 0 likes) y el modelo hereda la licencia EXAONE AI Model License Agreement 1.1 - NC, restringida a uso no comercial. Los metadatos del Hub indican 419.430.400 parámetros en los pesos, una cifra que no concuerda con los 7.800 millones que sugiere el nombre y que probablemente refleja un empaquetado o reparto distinto en los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base EXAONE-Deep-7.8B), compilado para NPU aries-rb con esquema de inferencia global8 |
| Parametros totales | Metadatos del Hub: 419.430.400; el nombre del modelo indicia 7.8B; no disponible un desglose oficial en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos a 4 y 8 bits por proyección; activaciones a 8 y 16 bits (ver tabla de bits en la model card) |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (other, no comercial) |
| Formato de pesos | `decoder.mxq` (4.063.938.500 bytes) y `model.safetensors` (1.677.721.728 bytes); ficheros de runtime y tokenizador |

Anchos de bit por proyección declarados en la compilación efectiva:

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| ffn.down | 4 | 16 |
| ffn.gate | 4 | 16 |
| ffn.up | 4 | 16 |
| head | 4 | 8 |
| key | 4 | 8 |
| output | 4 | 16 |
| query | 4 | 8 |
| router | 8 | 8 |
| value | 8 | 8 |

## Arquitectura y entrenamiento

El modelo subyacente es EXAONE-Deep-7.8B de LG AI Research, un transformer de 7.800 millones de parámetros en su versión original. Esta release no añade entrenamiento: es una compilación (`llm-b16-s1024-c4k-cut3-global8`, ejecución `20261219T051038Z-cad0ca47`) realizada por Mobilint sobre el checkpoint fijado `LGAI-EXAONE/EXAONE-Deep-7.8B@8a120673fc7309b55be2175a2e61f9a0839e4f61`.

La compilación emplea cuantización mixta por proyección: las capas FFN y la proyección de salida trabajan con pesos de 4 bits y activaciones de 16 bits, mientras que query, key, head, router y value usan combinaciones de 4/8 y 8/8 bits. Las capas corren en distintos modos de núcleo y deben ejecutarse con `core_mode` en `auto`. El tamaño de chunk de prefill es de 256 tokens por modo de núcleo y el batch de runtime es 16. El dataset de calibración es `mobilint/EXAONE-Deep-7.8B_CalibrationDataset`.

No se detallan en la información disponible datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas específicas del modelo base más allá de las inherentes a EXAONE-Deep.

## Capacidades

- Generación de texto conversacional (`conversational`) en el pipeline de Hugging Face.
- Modelo orientado a razonamiento profundo, según la nomenclatura "Deep" del modelo base.
- Ejecución compatible con `transformers` mediante `transformers-mblt==0.8.0` y con vLLM mediante `vllm-mblt==0.11.0`.
- Inferencia con batch de 16 en el NPU aries-rb.
- Ventana operativa de 1024 tokens de secuencia y caché de hasta 4096.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y soporte de agentes: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Inferencia en edge con NPU aries-rb: el modelo está compilado y cuantizado específicamente para este acelerador, por lo que encaja en despliegues donde no hay GPU y se busca consumo reducido con batch de 16.
- Procesamiento por lotes de conversaciones cortas: el batch de 16 y la ventana de 1024 tokens permiten atender peticiones concurrentes de chat o clasificación de texto en un servidor con NPU.
- Servicio de generación de texto en entornos con licencia no comercial: adecuado para investigación, prototipado académico y evaluación interna, dado que la licencia NC impide uso comercial.
- Integración vía vLLM para APIs compatibles con OpenAI: el soporte de `vllm-mblt` permite levantar un endpoint de inferencia estándar sobre el runtime de Mobilint.
- Pruebas de cuantización y validación de retención de precisión: útil para evaluar cómo se degrada un LLM de 7.8B al 4/8 bits en MMLU (96,82 % de retención), como referencia metodológica para otros proyectos de cuantización.
- Benchmarking de hardware NPU frente a GPU: sirve para comparar el rendimiento de aries-rb con el modelo en coma flotante bajo el mismo protocolo de evaluación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjuntos completos, mismo protocolo y selección de muestras para NPU y float):

| Benchmark | Protocolo | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Acc | 0.5173 | 0.5343 | 96.82 % |

No se han publicado resultados de HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- Hardware: NPU Mobilint aries-rb, dispositivo objetivo de la compilación.
- Tamaño de ficheros: `decoder.mxq` ocupa 4.063.938.500 bytes (~3,8 GiB) y `model.safetensors` 1.677.721.728 bytes (~1,6 GiB); el repositorio completo ocupa 26,5 GB.
- VRAM: no disponible; el modelo no está orientado a GPU, sino a NPU aries-rb.
- GPU recomendadas: no disponible (no se distribuye una variante GGUF ni se declara compatibilidad con CUDA).
- Cabe en GPU de consumo: no disponible.
- Despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM` y `trust_remote_code=True`, o `vllm-mblt==0.11.0` con `LLM(..., trust_remote_code=True)`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb | 7.8B (metadatos Hub: 419.430.400) | 1024 (cache 4096) | EXAONE 1.1 - NC | Hugging Face (compilación NPU) |
| LGAI-EXAONE/EXAONE-Deep-7.8B | 7.8B | no disponible en la info | EXAONE 1.1 - NC | Hugging Face (modelo base) |
| Otras compilaciones cuantizadas para NPU | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible comparar rendimiento numérico.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: restringida a uso no comercial; cualquier uso comercial requiere autorización adicional de LG.
- La ventana de secuencia operativa es de 1024 tokens, inferior a la del modelo base; contextos más largos requieren gestión de caché hasta 4096 pero no están garantizados en la compilación.
- Compilación específica para NPU aries-rb: no se puede ejecutar en GPU estándar sin la herramienta de compilación correspondiente.
- El repositorio pesa 26,5 GB aunque los ficheros de pesos suman ~5,4 GiB, lo que puede deberse a otros artefactos; verificar antes de descargar.
- Metadatos de parámetros inconsistentes (419 millones frente a 7,8B del nombre); conviene validar el modelo antes de usarlo en producción.
- Riesgo de alucinación inherente a los LLM de 7.8B; no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- Idiomas soportados no disponibles; no se puede asumir soporte multilingüe.
- Solo se ha publicado un benchmark (MMLU validation 5-shot) con retención del 96,82 %; el resto de capacidades no está validado.
- Ficheros con `trust_remote_code=True` (`proxy_exaone.py`): revisar el código antes de ejecutar en entornos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Checkpoint base fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/tree/8a120673fc7309b55be2175a2e61f9a0839e4f61
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-7.8B_CalibrationDataset/tree/78747be341f729725260d63d39b3683bc7de205e
- Licencia del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61/LICENSE
- Paquete PyPI `transformers-mblt`: `transformers-mblt==0.8.0`
- Paquete PyPI `vllm-mblt`: `vllm-mblt==0.11.0`
