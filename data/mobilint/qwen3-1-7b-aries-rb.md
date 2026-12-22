# mobilint/Qwen3-1.7B-aries-rb

## Resumen

Qwen3-1.7B-aries-rb es un artefacto de despliegue publicado por Mobilint que contiene el modelo Qwen3-1.7B de Qwen compilado para la NPU aries-rb de Mobilint, junto con los ficheros que carga su runtime. No es un modelo nuevo ni un fine-tuning: es una compilación cuantizada del checkpoint upstream `Qwen/Qwen3-1.7B` (commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) en la variante `llm-s1024-c16k-cut3-all`, generada a partir de un dataset de calibración propio de Mobilint.

La relevancia de esta ficha es de tipo infraestructural: permite ejecutar un LLM de 1.700 millones de parámetros sobre hardware NPU específico con cuantización mixta de 4 y 8 bits, manteniendo un 96,56 % de retención de precisión frente al modelo en coma flotante en MMLU. El repositorio combina pesos en `safetensors` y un binario compilado propietario `decoder.mxq`, y requiere paquetes propios (`transformers-mblt`, `vllm-mblt`) en lugar de las librerías estándar.

El modelo está pensado para inferencia en el dispositivo aries-rb con tamaño de lote 1, secuencia máxima de 1024 tokens y caché de hasta 16.384 tokens. Su licencia es Apache 2.0, heredada del modelo upstream, sin derechos adicionales concedidos por el compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 311.164.928 (según metadatos del Hub para los pesos del repo); modelo base Qwen3-1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; longitudes de caché de prefill 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos de 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y de 8 bits (router, value); activaciones de 8 o 16 bits según proyección |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-1.7B, sin derechos adicionales) |
| Formato de pesos | `safetensors` (1,24 GB) y binario compilado `decoder.mxq` (1,05 GB); tokenizador BPE (`tokenizer.json`, `vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre él, Mobilint aplica un pipeline de compilación para su NPU aries-rb con cuantización mixta por proyección: las proyecciones de alimentación hacia delante y la mayoría de las proyecciones de atención usan pesos de 4 bits, mientras que `router` y `value` usan 8 bits. Las activaciones son de 16 bits en `ffn.down`, `ffn.gate`, `ffn.up` y `output`, y de 8 bits en `head`, `key`, `query`, `router` y `value`. No hay sobrescritura de bits por capa.

La compilación se realizó con el dataset de calibración `mobilint/Qwen3-1.7B_CalibrationDataset` (commit `7a5bcda9132a2491bb0b9822d575970612124426`) y el run `20261219T052223Z-1f8824e9`. El artefacto incluye tres modos de núcleo compilados (`single`, `global4`, `global8`), seleccionables mediante `core_mode` en `config.json` (por defecto `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente. El tamaño de lote del runtime es 1. No se detallan en la información disponible los datos de entrenamiento originales de Qwen3-1.7B ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo decoder-only, con `pipeline_tag` de `text-generation`.
- Razonamiento y matemáticas heredados de Qwen3-1.7B, sujetos a la pérdida de precisión de la cuantización (96,56 % de retención en MMLU).
- Soporte de etiquetas think del modelo base, según la familia Qwen3; no se documenta en esta ficha si la compilación las preserva.
- Inferencia en dispositivo NPU aries-rb con lote 1 y contexto de hasta 1024 tokens de entrada y 16.384 de caché.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.

## Casos de uso

- Despliegue en el borde con NPU aries-rb: el artefacto está compilado específicamente para esa NPU, por lo que su uso principal es servir Qwen3-1.7B en ese hardware con latencia predecible y consumo reducido, sin depender de GPU.
- Asistentes conversacionales locales de contexto corto: con 1024 tokens de secuencia máxima, encaja en diálogos de pocos turnos o en tareas de instrucción única donde no se requiere memoria larga.
- Clasificación y extracción de información: tareas de etiquetado, resumen corto o extracción de campos sobre documentos breves, aprovechando la ventana de 1024 tokens.
- Generación de texto en pipelines embebidos: integración mediante `vllm-mblt` en servicios con lote 1, por ejemplo atención en mostrador o kioscos con peticiones secuenciales.
- Evaluación comparativa de cuantización: el repositorio publica métricas de retención NPU frente a float, lo que lo convierte en referencia para medir el impacto de la cuantización mixta 4/8 bits en Qwen3-1.7B.
- Prototipado de aplicaciones sobre Qwen3 con runtime propio: útil para equipos que ya usan `transformers-mblt` y quieren validar el flujo completo antes de pasar a producción.

## Benchmarks y rendimiento

Evaluación completa sobre el conjunto de validación de MMLU, con el modelo en coma flotante puntuado sobre el mismo conjunto, protocolo y selección de muestras. La celda de precisión medida es `llm-b16-s1024-c4k-cut3-global8`, que comparte salida bit a bit con la celda de despliegue `llm-s1024-c16k-cut3-all`.

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,5676 | 0,5879 | 96,56 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria del dispositivo: el artefacto ocupa 16,9 GB en el repositorio, pero los ficheros de pesos suman aproximadamente 2,3 GB (`model.safetensors` de 1,24 GB y `decoder.mxq` de 1,05 GB). La ejecución está destinada a la NPU aries-rb de Mobilint, no a GPU.
- GPU recomendadas: no aplica; el modelo está compilado para NPU aries-rb. No se documenta ejecución en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el binario `decoder.mxq` es específico de la NPU.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `vllm-mblt==0.11.0` con `LLM(model=..., trust_remote_code=True)`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El runtime opera con tamaño de lote 1 y tres modos de núcleo (`single`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-aries-rb (este) | 1,7B en el base; 311.164.928 en los pesos del repo | 1024 de secuencia, 16384 de caché | MMLU 5-shot: 0,5676 en NPU (96,56 % de retención frente a float) | Apache 2.0 | Hugging Face, runtime `transformers-mblt` y `vllm-mblt` |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | MMLU float: 0,5879 según la evaluación de Mobilint | Apache 2.0 | Hugging Face, transformers estándar |
| Otras compilaciones para NPU de Mobilint | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Dependencia de hardware propietario: el artefacto solo es funcional en la NPU aries-rb de Mobilint; no se puede cargar en GPU estándar sin el runtime específico.
- Dependencia de código remoto: requiere `trust_remote_code=True` y los paquetes `transformers-mblt` y `vllm-mblt`, lo que implica revisar el código `proxy_qwen3.py` antes de usarlo en producción.
- Pérdida de precisión por cuantización: la retención en MMLU es del 96,56 %, con una caída de 2,03 puntos absolutos frente al modelo float (0,5676 frente a 0,5879).
- Contexto efectivo limitado: `maxSequenceLength` de 1024 tokens restringe tareas que requieran ventanas largas, aunque la caché admita hasta 16.384.
- Lote fijo de 1: el runtime está configurado para batch size 1, lo que limita el throughput en escenarios de alta concurrencia.
- Idiomas no documentados: los metadatos del repositorio no declaran idiomas soportados; no se puede asumir cobertura multilingüe sin validación propia.
- Licencia: Apache 2.0 heredada del modelo upstream, sin derechos adicionales; el uso comercial está permitido por la licencia, pero el binario compilado y el runtime de Mobilint pueden tener condiciones propias no detalladas en la model card.
- Riesgo de alucinación: inherente a un modelo de 1,7B; no hay datos de evaluación de fidelidad en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Commit del checkpoint: `Qwen/Qwen3-1.7B@70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-1.7B_CalibrationDataset/tree/7a5bcda9132a2491bb0b9822d575970612124426
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-1.7B
- Paquetes PyPI: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
