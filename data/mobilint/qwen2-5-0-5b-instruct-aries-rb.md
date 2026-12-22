# mobilint/Qwen2.5-0.5B-Instruct-aries-rb

## Resumen

Qwen2.5-0.5B-Instruct-aries-rb es una compilación cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que incluye los pesos convertidos a un formato propietario (`.mxq`) junto con el runtime necesario para ejecutarlo en hardware específico de Mobilint.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros (136.134.656 parámetros según los metadatos del Hub), orientado a generación de texto conversacional e instrucciones. La compilación para NPU aplica cuantización mixta de 4 y 8 bits en los pesos, con activaciones de 8 y 16 bits según la proyección, y limita la longitud de secuencia a 1024 tokens con una caché máxima de 16384.

Su relevancia radica en que permite ejecutar un LLM instructivo en hardware de borde o aceleradores dedicados con un consumo de memoria reducido (el archivo `decoder.mxq` ocupa aproximadamente 357 MB) y una retención de precisión del 93,68 % en MMLU respecto al modelo en punto flotante. Está pensado para desarrolladores que despliegan inferencia en dispositivos con NPU aries-rb, no para uso general en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, compilado para NPU aries-rb) |
| Parámetros totales | 136.134.656 (0,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima 16384 |
| Tipos de cuantización | Mixta: pesos de 4 y 8 bits; activaciones de 8 y 16 bits (formato `.mxq` propietario) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (544.538.760 bytes) y `decoder.mxq` (357.497.079 bytes, formato NPU) |

Detalle de anchos de bits por proyección:

| Proyección | Bits de peso | Bits de activación |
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

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención completa y mecanismo de router (presente en el grafo de compilación, con cuantización de 8 bits). La compilación para aries-rb define modos de núcleo `single`, `global4` y `global8` (por defecto `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente, y longitudes de caché de prefill de 4096, 8192 y 12288. El runtime trabaja con batch size 1.

No se proporciona información sobre el entrenamiento del modelo base en esta ficha (número de tokens, composición del dataset, RLHF/DPO). La model card indica únicamente la procedencia: checkpoint `Qwen/Qwen2.5-0.5B-Instruct@7ae557604adf67be50417f59c2c2f167def9a775`, dataset de calibración `mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset`, variante `llm-s1024-c16k-cut3-all` y ejecución `20261219T051816Z-58029680`. Las innovaciones técnicas destacables son propias de la compilación: cuantización mixta por proyección, compilación de múltiples modos de núcleo en un mismo artefacto y salidas bit-exactas entre las celdas de despliegue y de evaluación batch.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento básico y respuesta a preguntas de conocimiento general (MMLU 42,59 % en NPU).
- Soporte de etiquetas think heredado del modelo base Qwen2.5-Instruct (no verificado en esta compilación).
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes o visión en esta compilación.
- Ejecución en NPU aries-rb mediante `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo cabe en 357 MB en formato `.mxq` y opera con batch size 1, adecuado para chatbots locales en hardware con NPU aries-rb sin conexión a la nube.
- Clasificación y extracción de información en inglés: con 1024 tokens de contexto puede procesar documentos cortos, correos o reseñas para tareas de resumen y extracción estructurada.
- Generación de respuestas en sistemas embebidos: la caché de 16384 tokens y los modos de núcleo configurables permiten ajustar latencia y consumo según el dispositivo.
- Prototipado de pipelines de inferencia con vLLM: la integración con `vllm-mblt` facilita pruebas de despliegue antes de pasar a producción en NPU.
- Evaluación de cuantización: útil como referencia para medir la retención de precisión (93,68 % en MMLU) al comparar configuraciones de bits por proyección.
- Automatización de tareas de texto cortas en inglés: respuestas a consultas frecuentes, generación de plantillas o completado de texto en aplicaciones con requisitos de memoria estrictos.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.4259 | 0.4546 | 93,68 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el artefacto `decoder.mxq` ocupa 357.497.079 bytes (aproximadamente 341 MiB) y `model.safetensors` 544.538.760 bytes (aproximadamente 519 MiB). El tamaño total del repo es de 6,4 GB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU aries-rb de Mobilint.
- Cabe en GPU consumer: no está documentado; el formato `.mxq` es específico de la NPU aries-rb.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `vllm-mblt==0.11.0` con `vllm.LLM`.
- Latencia y throughput: no disponibles en la información proporcionada. El runtime opera con batch size 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-aries-rb | 0,5B | 1024 (caché 16384) | Apache-2.0 | Hugging Face, NPU aries-rb |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32768 (según modelo base) | Apache-2.0 | Hugging Face, GPU/CPU |
| Qwen2.5-1.5B-Instruct | 1,5B | 32768 | Apache-2.0 | Hugging Face, GPU/CPU |

La comparativa se limita a la familia Qwen2.5; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran otros idiomas.
- Contexto efectivo de 1024 tokens, muy inferior al del modelo base, lo que limita tareas de contexto largo.
- Riesgo de alucinación inherente a un modelo de 0,5B; la precisión en MMLU (42,59 %) es baja en términos absolutos.
- Requiere hardware específico (NPU aries-rb) y paquetes propietarios (`transformers-mblt`, `vllm-mblt`); no es portable a GPU estándar sin reconversión.
- Licencia Apache-2.0 heredada del modelo base; el repositorio no concede derechos adicionales.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio; revisar `proxy_qwen2.py` antes de desplegar.
- No se documentan capacidades de tool calling ni de agentes en esta compilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-0.5B-Instruct_CalibrationDataset/tree/14dbad3717b6d04a241474bc09ec5b754cbc091c
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
