# mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb

## Resumen

EXAONE-3.5-7.8B-Instruct-aries-rb es una compilación y cuantización del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, empaquetada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que incluye los pesos compilados en formato propio (decoder.mxq) junto con un checkpoint en safetensors y el código de runtime necesario (transformers-mblt 0.8.0 y vllm-mblt 0.11.0) para ejecutar la inferencia sobre el hardware de Mobilint.

El modelo subyacente es un transformer decoder-only de 7.800 millones de parámetros con instrucciones afinadas, orientado a generación de texto conversacional en inglés y coreano. Esta versión de despliegue fija la longitud máxima de secuencia en 1024 tokens, con una caché máxima de 16384 tokens, y aplica cuantización de bajo bit-width (4 y 8 bits según la proyección) calibrada con un dataset específico. Su relevancia radica en que permite ejecutar un LLM de este tamaño en un NPU especializado con precisión cuantizada verificada: la retención de MMLU frente al modelo en coma flotante es del 95,48 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (checkpoint base EXAONE-3.5-7.8B-Instruct), compilado para NPU aries-rb |
| Parametros totales | 7.800 millones (modelo base); 419.430.400 según metadatos de pesos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima (`maxSequenceLength`); caché máxima de 16384 tokens (`maxCacheLength`) |
| Tipos de cuantizacion | Peso 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; 8 bits en router y value. Activaciones de 16 bits en proyecciones ffn y output, y de 8 bits en head, key, query, router y value |
| Idiomas soportados | Ingles y coreano |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (identificador `other`) |
| Formato de pesos | `model.safetensors` (1.677.721.728 bytes), `decoder.mxq` (4.027.091.604 bytes) y `HF_RUNTIME_MANIFEST.json` para el runtime |

## Arquitectura y entrenamiento

Esta variante se construye por cuantización y compilación del checkpoint LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (commit 553ea250), no por un entrenamiento nuevo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Las innovaciones técnicas propias de este artefacto son de despliegue: compilación para el NPU aries-rb con tres modos de núcleo (`single`, `global4`, `global8`, por defecto `global8`), tamaños de chunk de prefill por modo (128, 256 y 512), longitudes de caché de prefill de [4096, 8192, 12288], y un batch size de runtime igual a 1. La cuantización se aplica con anchos de bit distintos por proyección, sin overrides por capa, y se calibra con el dataset mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset. La celda de despliegue `llm-s1024-c16k-cut3-all` y la celda de evaluación con batch `llm-b16-s1024-c4k-cut3-global8` se compilan desde el mismo NDE y producen salidas bit-exactas.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Instrucciones afinadas (`-Instruct`): seguimiento de instrucciones y diálogo multi-turno dentro de la ventana efectiva de 1024 tokens de secuencia.
- Razonamiento y conocimiento general, medido en MMLU validation (5-shot, accuracy@1) con 0,6212 en NPU.
- Prefill de contexto largo en caché hasta 16384 tokens, con estadios de prefill en 4096, 8192 y 12288 tokens.
- Ejecución en NPU aries-rb mediante `transformers-mblt` (PyPI 0.8.0) y `vllm-mblt` (PyPI 0.11.0), con `trust_remote_code=True`.
- Selección de modo de núcleo por configuración (`core_mode` en `config.json`): `single`, `global4` o `global8`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para esta compilación.

## Casos de uso

- Asistente conversacional en coreano o inglés sobre hardware edge con NPU aries-rb: el modelo puede gestionar diálogos multi-turno con la caché de 16384 tokens y la ventana de secuencia de 1024 tokens, aprovechando la compilación específica para el acelerador.
- Despliegue en dispositivos con restricciones de memoria: la cuantización a 4-8 bits y el contenedor `decoder.mxq` reducen la huella respecto al checkpoint en coma flotante, manteniendo el 95,48 % de la precisión de MMLU.
- Evaluación de precisión tras cuantizar: con la medición de retención NPU/float documentada, es un punto de partida controlado para validar pipelines de cuantización en nuevos dominios antes de llevarlos a producción.
- Servicio de generación de texto con vLLM sobre NPU: la integración `vllm-mblt==0.11.0` permite levantar un endpoint de text-generation con batch de runtime igual a 1, adecuado para solicitudes secuenciales de baja concurrencia.
- Procesado de documentos con contexto medio (hasta 1024 tokens de entrada) en inglés o coreano: clasificación, resumen y respuestas a preguntas sobre fragmentos breves, con la caché de 16384 tokens disponible para estados intermedios.
- Integración en pipelines de investigación y pruebas de hardware: el manifiesto `HF_RUNTIME_MANIFEST.json` y los hashes SHA-256 permiten verificar la integridad del despliegue y reproducir la evaluación en la celda no-batch `llm-s1024-c16k-cut3-all`.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation/mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0,6212 | 0,6506 | 95,48 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: `decoder.mxq` ocupa 4.027.091.604 bytes (unos 4,03 GB) y `model.safetensors` 1.677.721.728 bytes (unos 1,68 GB); el repositorio completo ocupa 53,0 GB.
- Hardware objetivo: NPU aries-rb de Mobilint, con modos de núcleo `single`, `global4` y `global8` compilados.
- No cabe como inferencia nativa en GPU consumer: el runtime esperado es `transformers-mblt` o `vllm-mblt` sobre el NPU aries-rb, no llama.cpp, Ollama ni TGI.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.8.0` y `trust_remote_code=True`; `vLLM` con `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0` (fue el runtime usado en la evaluación).
- Batch de runtime: 1. Tamaño de chunk de prefill por modo: 128 (`single`), 256 (`global4`) y 512 (`global8`).
- Latencia y throughput estimados: no disponible.
- GPU recomendadas: no aplica; el artefacto está compilado para el NPU aries-rb.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct-aries-rb (este) | 7,8B (419.430.400 en metadatos de pesos) | 1024 de secuencia; 16384 de caché | EXAONE AI Model License Agreement 1.1 - NC | Hugging Face, runtime NPU aries-rb |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,8B | no disponible en la información proporcionada | EXAONE AI Model License Agreement 1.1 - NC | Hugging Face; modelo en coma flotante de referencia, MMLU 0,6506 |
| Otros modelos de 7-8B con cuantización para NPU | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia NC: EXAONE AI Model License Agreement 1.1 - NC restringe el uso comercial; este repositorio mantiene la licencia upstream y no concede derechos adicionales.
- Ventana de secuencia efectiva de 1024 tokens: aunque la caché llega a 16384 tokens, `maxSequenceLength` limita la secuencia de entrada, lo que restringe tareas de contexto largo.
- Batch de runtime igual a 1: no está diseñado para alta concurrencia; la celda de evaluación con batch usa una compilación distinta (`llm-b16-s1024-c4k-cut3-global8`).
- Idiomas limitados a inglés y coreano; no se documenta soporte de castellano.
- Pérdida de precisión por cuantización: retención del 95,48 % en MMLU (0,6212 frente a 0,6506 en float), con posibles degradaciones mayores en tareas fuera de la evaluación documentada.
- Riesgo de alucinación propio de los modelos generativos; no se documentan mitigaciones específicas en esta compilación.
- Dependencia de hardware propietario y de paquetes específicos (`transformers-mblt`, `vllm-mblt`) con `trust_remote_code=True`, lo que requiere revisar el código ejecutado.
- La cuantización tiene anchos de bit distintos por proyección y sin override por capa, por lo que no es posible ajustar la precisión de capas concretas sin recompilar.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Checkpoint fijado del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/tree/553ea250b9a5317231459279d5847d6cf955b9aa
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/553ea250b9a5317231459279d5847d6cf955b9aa/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-3.5-7.8B-Instruct_CalibrationDataset/tree/8f27f137849651f71690e9b87c3c4fbbe7792034
- Paquete `transformers-mblt` (PyPI): versión 0.8.0
- Paquete `vllm-mblt` (PyPI): versión 0.11.0
