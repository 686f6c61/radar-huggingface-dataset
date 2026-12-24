# mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb

## Resumen

EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb es una compilación del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research preparada por Mobilint para su NPU aries-rb. No es un modelo nuevo: es el checkpoint upstream (commit `553ea250…`) convertido y cuantizado para ejecutarse en hardware de Mobilint, con runtime propio (`transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0).

El paquete fija una configuración de despliegue concreta: variante `llm-b16-s1024-c4k-cut3-global8`, batch de 16, longitud máxima de secuencia de 1024 tokens y caché máxima de 4096 tokens, con pesos mayoritariamente de 4 bits y activaciones de 8 o 16 bits según la proyección. El repo ocupa 19,2 GB e incluye un binario compilado `decoder.mxq` de ~4,06 GB junto a `model.safetensors` de ~1,68 GB.

Su relevancia es acotada pero clara: permite evaluar el degradado de precisión de EXAONE 3.5 7.8B sobre NPU frente al modelo en coma flotante, con un único dato publicado (MMLU 5-shot: 0,6212 en NPU frente a 0,6506 en float, retención del 95,48%). Está bajo licencia EXAONE AI Model License Agreement 1.1 - NC, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE 3.5), compilada para NPU aries-rb; esquema de inferencia `global8` |
| Parametros totales | 7,8B en el modelo base; 419.430.400 según metadatos de pesos completos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 4096; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; 8 bits en router y value. Activaciones de 16 bits en ffn y output, 8 bits en head, key, query, router y value. Sin sobrescritura por capa |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (uso no comercial) |
| Formato de pesos | `model.safetensors`, `decoder.mxq` (binario compilado para NPU) y manifiesto `HF_RUNTIME_MANIFEST.json` |

Otros parámetros de despliegue: batch de runtime 16, tamaño de chunk de prefill por modo de core `{"auto": 256}`, `maxCoreDataLength` 256, modos de core mixtos (ejecutar con `core_mode` `auto`, valor que fija `config.json`).

## Arquitectura y entrenamiento

El modelo subyacente es EXAONE 3.5 7.8B Instruct, un transformer decoder-only de LG AI Research afinado para instrucciones. Esta release no entrena nada: toma el checkpoint fijado del upstream, lo calibra con el dataset `mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset` y lo compila para la NPU aries-rb. La información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está incluida en la información proporcionada.

La innovación técnica relevante aquí es la cuantización por proyección con precisión mixta: las proyecciones de atención `value` y el `router` se mantienen a 8 bits, mientras que el resto de pesos de atención y FFN bajan a 4 bits, con activaciones de 16 bits en las FFN y la salida. Se incluye además un `proxy_exaone.py` para compatibilidad con `transformers` y requiere `trust_remote_code=True`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`, pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones heredados del modelo Instruct de LG.
- Capacidad multilingüe: no detallada en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Ejecución en NPU aries-rb con batching de 16 y caché de hasta 4096 tokens.

## Casos de uso

- Clasificación y respuesta a preguntas en lote sobre corpus cortos: con batch de 16 y contexto de 1024 tokens, encaja en tareas de QA extractiva o clasificación de documentos breves a través de vLLM-mblt.
- Evaluación de precisión de cuantización en producción: útil para medir la retención del modelo cuantizado frente al float antes de desplegar en NPU, usando MMLU 5-shot como referencia.
- Prototipado de asistentes conversacionales breves en dispositivos aries-rb: la configuración de caché de 4K permite conversaciones multi-turno acotadas en hardware de borde.
- Sustitución de inferencia en GPU por NPU en despliegues de coste energético contenido, siempre que las tareas no requieran contexto largo.
- Investigación en cuantización de precisión mixta: análisis de qué proyecciones (value, router) admiten 8 bits sin degradado frente a las de 4 bits.
- Generación asistida por lotes (batch 16) para工作了 pipelines de resumen o extracción de información sobre textos de menos de 1024 tokens.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,6212 | 0,6506 | 95,48% |

No se han publicado más resultados de benchmarks en la información disponible. La evaluación se realizó íntegramente en la celda de despliegue `llm-b16-s1024-c4k-cut3-global8`, comparando contra el modelo en coma flotante sobre el mismo conjunto, protocolo y selección de muestras.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (único dispositivo soportado; no es un modelo para GPU estándar).
- VRAM estimada equivalente: el paquete suma 19,2 GB, con `decoder.mxq` de ~4,06 GB y `model.safetensors` de ~1,68 GB.
- GPU recomendadas: no aplica; la compilación no está pensada para CUDA.
- Cabe en GPU consumer: no disponible/no aplicable para esta build.
- Despliegue: `transformers-mblt==0.8.0` con `trust_remote_code=True` o `vllm-mblt==0.11.0` (el que se usó para la evaluación). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El batch de runtime es 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb (esta ficha) | 7,8B (419.430.400 metadatos) | Secuencia 1024 / caché 4096 | EXAONE 1.1 - NC | Hugging Face, NPU aries-rb |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (upstream) | 7,8B | No disponible en la información proporcionada | EXAONE 1.1 - NC | Hugging Face, float, GPU/CPU |
| Otras build aries-rb de Mobilint (`llm-s1024-c16k-cut3-all`, sin batch) | 7,8B | Secuencia 1024 / caché 16384 | EXAONE 1.1 - NC | Referenciada como celda de evaluación, no como repo independiente |

La diferencia entre ambas celdas de Mobilint es la caché: esta entrega limita a 4096 con batch 16, mientras la no-batch llega a 16K. No hay datos de benchmarks de terceros en la información proporcionada para comparar con otros modelos de 7-8B.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso no comercial. El repo no otorga derechos adicionales sobre los del upstream.
- Contexto efectivo de 1024 tokens por secuencia; las tareas con entradas más largas no caben sin trocear.
- Pérdida de precisión medida: retención del 95,48% en MMLU frente al float (0,6212 vs 0,6506); puede haber degradado mayor en tareas generativas largas.
- Requiere hardware específico (NPU aries-rb) y versiones exactas de runtime (`transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`); no es portable a entornos estándar.
- Requiere `trust_remote_code=True`, con el riesgo de seguridad asociado al código de confianza.
- Sesgos, alucinaciones y comportamiento multilingüe no documentados en la información proporcionada; no se puede garantizar idiomas concretos.
- Datos de entrenamiento del modelo base no disponibles; no se puede auditar el dataset ni el método de alineación.

## Enlaces

- Repositorio: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset/tree/8f27f137849651f71690e9b87c3c4fbbe7792034
- Runtimes (PyPI): `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`
