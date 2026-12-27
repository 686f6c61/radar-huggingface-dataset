# mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb

## Resumen
EXAONE-3.5-2.4B-Instruct-aries-rb es una compilación cuantizada del modelo EXAONE-3.5-2.4B-Instruct de LG AI Research, preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es el mismo checkpoint (commit ccce25bd39c141fe053e0bc75818a8f5fe962802) recompilado con pesos de 4 y 8 bits pensados para ejecutarse con los runtimes transformers-mblt 0.8.0 y vllm-mblt 0.11.0.

El modelo base es un transformer causal de 2.4B parámetros orientado a instrucciones y conversación, con soporte de inglés y coreano. La relevancia de esta release es operativa: permite ejecutar el modelo en hardware NPU con retención de precisión todavía alta (el propio autor reporta un 95,62 % de retención frente al modelo float en MMLU) y con restricciones de secuencia muy distintas a las del modelo original.

El repositorio ocupa 20,6 GB y contiene, además de los pesos cuantizados (`decoder.mxq`, de ~1,57 GB), un `model.safetensors` de ~1,05 GB y los ficheros de tokenizador y runtime (manifiesto, `proxy_exaone.py`, `config.json`). Todo el material mantiene la licencia upstream EXAONE AI Model License Agreement 1.1 - NC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con atención multi-cabeza y MLP (compilado para NPU aries-rb; el repo incluye `proxy_exaone.py` y `custom_code`) |
| Parametros totales | 262.144.000 (según metadatos del Hub) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | maxCacheLength 16384; maxSequenceLength de compilación 1024; longitudes de caché de prefill [4096, 8192, 12288]; celda de evaluación de precisión con contexto de 4K |
| Tipos de cuantizacion | Pesos: 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query y value; 8 bits en router y value (configuración efectiva registrada en la model card). Activaciones: 16 bits en ffn.*, output; 8 bits en head, key, query, router y value. Sin sobrescritura de bits por capa |
| Idiomas soportados | en, ko |
| Licencia | other / EXAONE AI Model License Agreement 1.1 - NC (non-commercial); se conserva la licencia y atribución upstream y no se conceden derechos adicionales |
| Formato de pesos | `decoder.mxq` (~1,57 GB), `model.safetensors` (~1,05 GB), safetensors; archivos de runtime `HF_RUNTIME_MANIFEST.json`, `proxy_exaone.py` |

Otros parámetros de la compilación incluidos en la model card:

| Parametro | Valor |
|---|---|
| Dispositivo objetivo | `aries-rb` (NPU de Mobilint) |
| Esquema de inferencia | `all` |
| Variante | `llm-s1024-c16k-cut3-all` |
| Run | `20261219T050527Z-84f740b2` |
| maxCoreDataLength | 256 |
| Batch en runtime | 1 |
| Modos de core | `single`, `global4`, `global8` (por defecto `global8` vía `config.json`) |
| Chunk de prefill por modo de core | global4: 256; global8: 512; single: 128 |
| Runtimes evaluados | transformers-mblt 0.8.0, vllm-mblt 0.11.0 |

## Arquitectura y entrenamiento
El modelo base es EXAONE-3.5-2.4B-Instruct de LG AI Research, un transformer decoder-only de 2,4 mil millones de parámetros afinado para instrucciones. La model card de esta release no documenta la arquitectura interna completa ni el pipeline de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO); esa información pertenece a la ficha del modelo upstream.

La aportación de esta release es la cadena de cuantización y compilación: los pesos se cuantizan con un esquema heterogéneo de 4 y 8 bits para distintas proyecciones (atención, MLP, router y head) y se calibran con el dataset publicado por Mobilint (`mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset`, revisión a5b9f1235cc0dd211865ad6446987d71978075b7). El resultado se compila para la NPU aries-rb con tres modos de core y distintos tamaños de chunk de prefill. El autor indica que la celda de despliegue (`llm-s1024-c16k-cut3-all`) y la celda batch (`llm-b16-s1024-c4k-cut3-global8`) se compilan desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la puntuación de evaluación.

## Capacidades
- Generación de texto conversacional y seguimiento de instrucciones, heredadas de EXAONE-3.5-2.4B-Instruct.
- Razonamiento y respuesta a preguntas, con el rendimiento medido en MMLU (ver sección de benchmarks).
- Soporte multilingüe limitado a inglés y coreano según los metadatos del Hub.
- Ejecución en NPU aries-rb con tres modos de core (`single`, `global4`, `global8`) y batch de runtime 1.
- Compatibilidad con `trust_remote_code` en transformers y con el runtime vLLM de Mobilint (`vllm-mblt`).
- Capacidades adicionales del modelo base (código, matemáticas, tool calling, agentes, vision, audio): no documentadas en la información de esta release.

## Casos de uso
- Despliegue en dispositivos con NPU aries-rb: el modelo está compilado para ese acelerador con batch 1 y `global8` por defecto, por lo que sirve para inferencia edge/on-device donde no se dispone de una GPU de datacenter.
- Asistentes conversacionales en inglés o coreano: el modelo base es instruct-tuned y admite conversaciones multi-turno; esta release aporta una versión ejecutable con pesos de 4/8 bits y un runtime vLLM evaluado.
- Evaluación de impacto de cuantización: el repo publica la medida de retención (95,62 % en MMLU) frente al modelo float, útil como caso de estudio para cuantificación heterogénea en NPU.
- Prototipado de pipelines vLLM personalizados: la integración `vllm-mblt` (0.11.0) permite probar un backend NPU con la API de vLLM en entornos de laboratorio.
- Investigación sobre calibración de cuantización: el dataset de calibración y las bit widths por proyección (router y value a 8 bits, resto a 4 bits) son una referencia reproducible para experimentos de cuantificación.
- Benchmarking de retención de precisión: el protocolo de la model card (mismo conjunto, muestras y protocolo para NPU y float) sirve como plantilla de evaluación para otras releases de Mobilint.
- Uso docente o interno no comercial: por la licencia NC, encaja en proyectos de investigación, pruebas de concepto y demostraciones académicas, no en productos comerciales.

## Benchmarks y rendimiento

Solo se publica un benchmark en la model card: MMLU en validación, con protocolo 5-shot y métrica accuracy@1 sobre el conjunto completo de 1531 muestras. El modelo float se puntúa en el mismo conjunto y protocolo. La retención se define como NPU / float.

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU (aries-rb) | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0,5702 | 0,5963 | 95,62 % |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU aries-rb de Mobilint. No es un modelo pensado para GPU convencional; la compilación y el runtime son específicos del dispositivo.
- Huella de pesos en disco: `decoder.mxq` ~1,57 GB y `model.safetensors` ~1,05 GB; el repositorio completo ocupa 20,6 GB.
- VRAM estimada para GPU convencional: no disponible (el despliegue soportado es NPU aries-rb).
- GPU recomendadas: no disponible; hardware objetivo aries-rb.
- Encaje en GPU de consumo: no documentado en la información disponible.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `AutoModelForCausalLM` y `trust_remote_code=True`, o `vllm-mblt` 0.11.0 con `vllm.LLM`.
- Restricciones de ejecución: batch de runtime 1; maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256; chunk de prefill 128 (single), 256 (global4) o 512 (global8).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-aries-rb (este) | 262.144.000 según metadatos del Hub | maxCacheLength 16384 (maxSequenceLength 1024) | 0,5702 accuracy@1 (5-shot, 1531 muestras, NPU); float 0,5963 | EXAONE AI Model License 1.1 - NC (no comercial) | Hugging Face, requiere transformers-mblt / vllm-mblt |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (base) | no disponible en la información proporcionada | no disponible en la información proporcionada | 0,5963 (float, mismo conjunto y protocolo) | EXAONE AI Model License 1.1 - NC | Hugging Face, transformers estándar |
| Terceros de categoría similar (~2,4B instruct) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia: EXAONE AI Model License Agreement 1.1 - NC, solo uso no comercial. El repo mantiene la licencia upstream y no concede derechos adicionales.
- Restricción de hardware: la compilación está atada a la NPU aries-rb; no se garantiza funcionamiento en GPU u otros aceleradores.
- Contexto efectivo: aunque la caché llega a 16384, la secuencia máxima compilada es 1024 y la celda de precisión se midió con 4K; no se recomienda asumir un contexto operativo de 16K sin validación.
- Batch 1: el runtime no admite batching, lo que limita el throughput agregado en producción.
- Idiomas: solo inglés y coreano; no hay evidencia de rendimiento en castellano.
- Retención de precisión: la cuantización reduce el score de MMLU en un 4,38 % (95,62 % de retención), por lo que hay degradación frente al modelo float.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en esta release.
- Sesgos: no documentados en la model card; deben evaluarse por separado.
- Requiere `trust_remote_code=True` y paquetes propietarios (`transformers-mblt`, `vllm-mblt`), con el riesgo de cadena de suministro que conlleva ejecutar código personalizado.
- Modelo poco adoptado: 699 descargas y 0 likes en el momento de la consulta; falta validación por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Checkpoint base fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/tree/ccce25bd39c141fe053e0bc75818a8f5fe962802
- Licencia upstream (copia incluida como `LICENSE`): https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset/tree/a5b9f1235cc0dd211865ad6446987d71978075b7
