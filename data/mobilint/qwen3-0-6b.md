# mobilint/Qwen3-0.6B

## Resumen

mobilint/Qwen3-0.6B es una compilación del modelo Qwen3-0.6B de Qwen (Alibaba) preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo: es el mismo checkpoint de 0,6B parámetros (155.582.464 pesos según los metadatos del Hub) cuantizado en 8 bits y compilado para ejecutarse en hardware dedicado, con los ficheros de runtime que carga su stack de inferencia (`transformers-mblt` y `vllm-mblt`).

Su relevancia es práctica: permite desplegar un modelo conversacional de la familia Qwen3 en un NPU de bajo consumo con una pérdida de precisión mínima. En la evaluación publicada sobre MMLU (5-shot, 1531 muestras), la versión compilada obtiene 0,4624 frente a 0,4664 del modelo en coma flotante, lo que supone una retención del 99,16 %. El repositorio incluye pesos en `safetensors`, el binario compilado `decoder.mxq` y el tokenizador.

La ficha describe el artefacto tal como se distribuye: un paquete de despliegue para aries-rb con licencia Apache 2.0 heredada del modelo base, no un modelo entrenado desde cero por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 155.582.464 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 (prefill cache de 4096/8192/12288) |
| Tipos de cuantizacion | W8A16 en proyecciones ffn.down, ffn.gate, ffn.up y output; W8A8 en head, key, query, value y router |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), binario compilado decoder.mxq, tokenizer.json/vocab.json/merges.txt |

Datos adicionales del compile: variante `w8-s1024-c16k-cut3-all`, `maxCoreDataLength` 256, batch de runtime 1, modos de core `single`, `global4` y `global8` (por defecto `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente. No hay override de bits por capa.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Mobilint no entrena el modelo: toma el checkpoint `Qwen/Qwen3-0.6B@c1899de289a04d12100db370d81485cdf75e47ca`, lo calibra con su propio dataset (`mobilint/Qwen3-0.6B_CalibrationDataset`) y lo compila para el NPU aries-rb con cuantización de pesos a 8 bits y activaciones de 8 o 16 bits según la proyección.

La innovación técnica del repositorio no está en el entrenamiento sino en el pipeline de compilación: el binario `decoder.mxq` incluye los tres modos de core y el runtime selecciona uno al cargar según `config.json`. Las celdas de evaluación `w8-s1024-c16k-cut3-all` (despliegue, sin batch) y `w8-b16-s1024-c4k-cut3-global8` (con batch) se compilan desde el mismo NDE y producen salidas bit-exactas, por lo que comparten puntuación. No se documentan en la información disponible detalles sobre datos de preentrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas del modelo base (la lista concreta de idiomas no está disponible en esta ficha).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en MMLU 5-shot.
- Generación de código y matemáticas heredadas de Qwen3-0.6B (no hay benchmarks específicos publicados en este repositorio).
- Soporte de etiquetas think propias de Qwen3 para modo de razonamiento, según el modelo base.
- Ejecución en NPU aries-rb mediante `transformers-mblt` (0.8.0) o `vllm-mblt` (0.11.0), con `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en un NPU aries-rb con 1024 tokens de secuencia y caché de hasta 16384, adecuado para chatbots locales de bajo consumo sin GPU.
- Clasificación y extracción de información en edge: con 0,6B parámetros y cuantización W8, se puede ejecutar en tiempo real para etiquetado de texto, resumen corto o extracción de campos en flujos de preprocesado.
- Razonamiento ligero en entornos sin nube: útil para tareas de pregunta-respuesta con contexto moderado donde no se puede enviar datos a un servicio externo.
- Prototipado de pipelines vLLM en hardware Mobilint: el repositorio sirve para validar integraciones con `vllm-mblt` antes de escalar a modelos mayores de la misma familia.
- Evaluación de cuantización: como referencia de retención de precisión (99,16 % en MMLU) para comparar estrategias de compilación W8A8/W8A16 en el NPU.
- Despliegue embebido en productos con restricciones de memoria: el binario compilado `decoder.mxq` (~743 MB) y los pesos safetensors (~622 MB) permiten integrar el modelo en firmware o imágenes de dispositivo.
- Generación de texto en lote pequeño: aunque el runtime usa batch 1, la celda con batch (`w8-b16-...`) demuestra que la compilación soporta lotes de 16 para servicios de inferencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Accuracy | 0,4624 | 0,4664 | 99,16 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb; el repositorio no está pensado para ejecutarse en GPU convencional sin el runtime específico.
- VRAM/RAM estimada: no disponible para GPU; en el NPU, el binario compilado ocupa ~743 MB y los pesos safetensors ~622 MB.
- GPU recomendadas: no aplica; requiere aries-rb. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible (el artefacto está compilado para NPU, no para CUDA).
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM` y `vllm-mblt==0.11.0` con `vllm.LLM`, ambos con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B (este) | 0,6B | 1024 (caché 16384) | 0,4624 (NPU) | Apache 2.0 | Hugging Face, runtime Mobilint |
| Qwen/Qwen3-0.6B (base) | 0,6B | según modelo base | 0,4664 (float) | Apache 2.0 | Hugging Face, transformers/vLLM estándar |
| Otros modelos ~0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el propio modelo base: misma arquitectura y licencia, con una pérdida de 0,4 puntos porcentuales en MMLU a cambio de ejecución en NPU. No se dispone de datos de benchmarks de alternativas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el NPU aries-rb; no es portable a GPU ni a CPU sin recompilación.
- La longitud de secuencia máxima es 1024 tokens, lo que limita tareas que requieran contextos largos pese a que la caché admita hasta 16384.
- El batch de runtime es 1 en la celda de despliegue; el throughput en producción puede ser bajo para servicios concurrentes.
- Riesgo de alucinación propio de un modelo de 0,6B: no es fiable para tareas de alta precisión factual sin verificación.
- Sesgos conocidos del modelo base Qwen3 no documentados en este repositorio.
- La licencia Apache 2.0 se hereda del modelo base y el repositorio no concede derechos adicionales; el uso comercial está permitido con atribución.
- La evaluación publicada se limita a MMLU 5-shot; no hay datos de seguridad, sesgo ni rendimiento multilingüe.
- El código de carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/5554f0a58de4a62b89997d77a0ef2be42fe029be
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paquetes PyPI: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
