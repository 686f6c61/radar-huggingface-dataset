# mobilint/Qwen3-0.6B

## Resumen

mobilint/Qwen3-0.6B es un paquete de despliegue derivado del modelo Qwen3-0.6B de Qwen, compilado específicamente para la NPU Mobilint aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de una versión cuantizada y compilada del checkpoint upstream Qwen/Qwen3-0.6B (revisión c1899de289a04d12100db370d81485cdf75e47ca) que incluye tanto los pesos en safetensors como un artefacto compilado (decoder.mxq) que el runtime de Mobilint carga en la NPU.

El modelo conserva la arquitectura transformer densa del Qwen3-0.6B original, con 155.582.464 parámetros según los metadatos del Hub. La compilación aplica cuantización de 8 bits en pesos y 16 bits en activaciones para la mayoría de proyecciones, con algunas proyecciones (head, key, query, router, value) en 8 bits de activación. La relevancia de esta ficha radica en que permite ejecutar Qwen3-0.6B en hardware NPU específico manteniendo un 99,16% de retención de precisión frente a la versión en coma flotante en MMLU.

La licencia es Apache 2.0 (heredada del upstream) y el paquete se distribuye con transformers-mblt y vllm-mblt como librerías de ejecución. El contexto de compilación está limitado a maxSequenceLength 512 y maxCacheLength 16384, con tamaños de chunk de prefill variables según el modo de núcleo (single, global4, global8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3-0.6B upstream) compilada para NPU aries-rb |
| Parametros totales | 155.582.464 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | maxSequenceLength 512; maxCacheLength 16384; prefill cache lengths [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos 8 bits en todas las proyecciones; activaciones 16 bits en ffn.down, ffn.gate, ffn.up, output; activaciones 8 bits en head, key, query, router, value |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 622.329.992 bytes) y artefacto compilado decoder.mxq (717.083.307 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. Esta release no reentrena ni ajusta el modelo: toma el checkpoint upstream y lo compila para la NPU aries-rb mediante el flujo de Mobilint. La compilación fija un esquema de inferencia "all" con runtime batch size 1 y tres modos de núcleo compilados (single, global4, global8), seleccionables mediante el campo core_mode de config.json (por defecto global8). Los tamaños de chunk de prefill por modo son 128, 256 y 512 respectivamente.

La cuantización se aplica por proyección con anchos de bit diferenciados: todas las proyecciones usan 8 bits en pesos, mientras que las activaciones usan 16 bits en las proyecciones FFN y de salida, y 8 bits en head, key, query, router y value. No hay overrides de ancho de bit por capa. La calibración se realizó con el dataset mobilint/Qwen3-0.6B_CalibrationDataset. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo upstream y no se detallan en esta release.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en MMLU validation con protocolo 5-shot.
- Ejecución en NPU Mobilint aries-rb mediante runtime propietario (transformers-mblt, vllm-mblt).
- Modos de núcleo configurables (single, global4, global8) para ajustar el uso de recursos de la NPU.
- Soporte de prefill por chunks (128, 256 o 512 según modo) y caché de hasta 16384 tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en esta release.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en edge con NPU aries-rb: el paquete está compilado específicamente para esta NPU, por lo que se usa cuando el despliegue objetivo es hardware Mobilint y se necesita un modelo de 0,6B con pesos en 8 bits y huella reducida (decoder.mxq de ~717 MB).
- Evaluación comparativa de cuantización: la release incluye métricas de retención (99,16% en MMLU frente a float), lo que permite validar el impacto de la cuantización 8/16 bits en un modelo pequeño antes de desplegar modelos mayores con el mismo flujo.
- Generación de texto conversacional de baja latencia: con batch size 1 y contexto de 512 tokens, encaja en escenarios de respuesta corta donde la latencia importa más que la profundidad de contexto.
- Prototipado con vLLM: mediante vllm-mblt se puede integrar el modelo en un servidor de inferencia compatible con la API de vLLM para pruebas de integración con el backend NPU.
- Razonamiento ligero en entornos con restricciones de memoria: al tener 155M parámetros y pesos en 8 bits, es adecuado para tareas de clasificación, resumen corto o QA simple en dispositivos con poca VRAM/RAM.
- Benchmark de referencia para pipelines de compilación: sirve como caso de prueba para verificar que el flujo de compilación Mobilint (calibración, chunking, modos de núcleo) produce resultados consistentes antes de aplicarlo a modelos de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,4624 | 0,4664 | 99,16% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (compilación específica; no está pensada para GPU convencional).
- VRAM/RAM estimada: el artefacto compilado decoder.mxq ocupa 717.083.307 bytes (~717 MB) y los pesos safetensors 622.329.992 bytes (~622 MB); el repo completo ocupa 7,1 GB.
- GPU recomendadas: no aplica; el paquete está compilado para NPU aries-rb. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible para este paquete; la versión upstream Qwen3-0.6B sí es ejecutable en GPUs de consumo, pero esta release está orientada a NPU.
- Opciones de despliegue: transformers-mblt (AutoModelForCausalLM con trust_remote_code=True) y vllm-mblt (LLM con trust_remote_code=True).
- Latencia y throughput: no disponibles en la información proporcionada. El runtime fija batch size 1 y ofrece tres modos de núcleo con chunks de prefill de 128, 256 y 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B (esta release) | 155,6M | maxSequenceLength 512; cache 16384 | 0,4624 (NPU) / 0,4664 (float) | Apache 2.0 | Hugging Face, runtime Mobilint |
| Qwen/Qwen3-0.6B (upstream) | 155,6M | según model card upstream (no disponible aquí) | 0,4664 (float, según esta release) | Apache 2.0 | Hugging Face, transformers, vLLM estándar |
| Otros modelos de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el checkpoint upstream Qwen/Qwen3-0.6B: misma arquitectura y parámetros, pero esta release añade compilación para NPU y cuantización 8/16 bits con una pérdida de 0,4 puntos porcentuales en MMLU (retención del 99,16%).

## Limitaciones y advertencias

- El contexto de compilación está limitado a maxSequenceLength 512, muy inferior al contexto nativo del Qwen3-0.6B upstream; no es adecuado para tareas que requieran ventanas largas.
- La compilación está atada a la NPU Mobilint aries-rb; no se garantiza ejecución en GPU convencional ni en otras NPUs.
- La cuantización 8 bits en pesos y 8/16 bits en activaciones introduce una pérdida medible (0,4 puntos en MMLU), que puede amplificarse en tareas fuera de la distribución de calibración.
- Riesgo de alucinación inherente a un modelo de 0,6B parámetros; no se documentan mecanismos de mitigación específicos en esta release.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Restricciones de licencia: Apache 2.0 heredada del upstream; esta release no otorga derechos adicionales.
- El repo incluye código personalizado (proxy_qwen3.py, custom_code) y requiere trust_remote_code=True, lo que implica ejecutar código del autor.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta release, aunque el modelo upstream Qwen3-0.6B las soporte; la compilación podría no exponerlas.
- El tamaño del repo (7,1 GB) es mucho mayor que el de los pesos (622 MB) y el artefacto compilado (717 MB), probablemente por archivos auxiliares; conviene revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/aadf429a5f2ea094d7899e2e2bf75558028dbd63
- Repositorio de la release (archivos): https://huggingface.co/mobilint/Qwen3-0.6B/tree/main
