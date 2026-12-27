# mobilint/EXAONE-Deep-7.8B-aries-rb

## Resumen
EXAONE-Deep-7.8B-aries-rb es la compilación del modelo de lenguaje EXAONE-Deep-7.8B (desarrollado originalmente por LG AI Research) para la NPU aries-rb de Mobilint. El repositorio no contiene pesos en formato estándar listos para GPU, sino artefactos compilados para el acelerador de Mobilint junto con el runtime necesario (`transformers-mblt` / `vllm-mblt`) para cargarlos. La versión cuantizada en el chip emplea anchos de bits mixtos (4 bits en la mayoría de proyecciones, 8 bits en router, value y cabezales parciales) y mantiene una retención del 96,82% de la precisión del modelo en float según la evaluación publicada en MMLU.

Es relevante porque demuestra la ruta de despliegue de un modelo de 7.800 millones de parámetros sobre hardware dedicado de inferencia con cuantización de 4 bits y precisión conservada en métricas de razonamiento. El contexto máximo de secuencia compilado es de 1024 tokens, con una caché de hasta 16.384 tokens y chunks de prefill configurados por modo de núcleo. La licencia heredada es EXAONE AI Model License Agreement 1.1 - NC, de uso no comercial salvo autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia EXAONE-Deep), compilado para NPU aries-rb con cuantizacion mixta 4/8 bits |
| Parametros totales | 7,8 mil millones (metadatos del Hub: 419.430.400 entradas de pesos) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; prefill cache lengths [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones de 8 o 16 bits segun proyeccion |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (no comercial) |
| Formato de pesos | safetensors (`model.safetensors`, 1,68 GB) y `decoder.mxq` (4,03 GB); tokenizer en JSON/BPE |

## Arquitectura y entrenamiento
El modelo es una adaptación cuantizada y compilada del checkpoint `LGAI-EXAONE/EXAONE-Deep-7.8B@8a120673fc7309b55be2175a2e61f9a0839e4f61` de LG AI Research. La arquitectura de base es un transformer decoder-only de 7.800 millones de parámetros orientado a generación de texto y razonamiento conversacional. La variante `llm-s1024-c16k-cut3-all` mantiene el esquema de inferencia completo con longitudes de prefieren segmentadas y tres niveles de caché de prefijo (4096, 8192 y 12288 tokens).

El proceso de compilación selecciona anchos de bits según la proyección: FFN y proyecciones de salida/entrada se cuantizan a 4 bits, mientras que el router y la proyección value quedan a 8 bits para preservar estabilidad. Los modos de núcleo disponibles son `single`, `global4` y `global8`, con chunks de prefill de 128, 256 y 512 tokens respectivamente; el modo por defecto es `global8`. La calibración se realizó con el dataset público `mobilint/EXAONE-Deep-7.8B_CalibrationDataset`. No se documentan en la información disponible los detalles del entrenamiento original (número de tokens, corpus, RLHF/DPO), que corresponden al modelo upstream de LG AI Research.

## Capacidades
- Generación de texto en inglés orientada a razonamiento (la familia EXAONE-Deep enfatiza modos de razonamiento paso a paso con etiquetas `think`, según la documentación upstream).
- Conversación multi-turno con plantilla específica de EXAONE (tokenizer propio con `vocab.json`, `merges.txt` y `tokenizer.json`).
- Ejecución de inferencia en la NPU aries-rb de Mobilint con batch size de runtime 1.
- Soporte de dos rutas de ejecución: `transformers-mblt` (evaluado con 0.8.0) y `vllm-mblt` (evaluado con 0.11.0).
- Compatibilidad con los modos de núcleo `single`, `global4` y `global8` para ajustar el paralelismo interno en el chip.
- Capacidades de tool calling, agentes o visión: no disponibles en la documentación proporcionada (el modelo upstream no las declara en esta información).

## Casos de uso
- Inferencia en el borde con NPU dedicada: desplegar un LM de 7.8B en hardware aries-rb de Mobilint para tareas de generación de texto en tiempo real donde no se dispone de GPU convencional.
- Asistente conversacional con contexto acotado: el límite de 1024 tokens de secuencia compilada lo hace adecuado para chats de turnos cortos y prompts estructurados, con caché de prefijo para reutilizar contexto entre peticiones.
- Evaluación comparativa de cuantización 4/8 bits: usar la retención documentada (96,82% en MMLU) para estudiar el impacto de la cuantización de la NPU frente a float antes de adoptar el despliegue en producción.
- Pipelines de razonamiento con prompts largos reutilizados: los tres niveles de caché de prefijo (4096, 8192, 12288) permiten reutilizar system prompts y contextos largos en peticiones sucesivas, útil en tareas batch de extracción o clasificación.
- Clasificación y resumen de documentos de hasta 1024 tokens: tareas donde no se requiere contexto largo y la precisión retenida en MMLU es suficiente para calidad aceptable.
- Integración con vLLM-Mblt: servir el modelo a través de la pila vLLM adaptada para NPU cuando se necesita una API compatible con OpenAI en entorno de inferencia con `batch_size=1`.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.5173 | 0.5343 | 96,82% |

La evaluación declara que `llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8` producen salidas bit-exactas y comparten puntuación. El protocolo es 5-shot sobre la partición completa de validación de MMLU. No se publican resultados de otros benchmarks (HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en la NPU aries-rb de Mobilint con archivos compilados de 4,03 GB (`decoder.mxq`) y 1,68 GB (`model.safetensors`).
- GPU recomendadas: no aplica, la compilación es específica de la NPU aries-rb; el checkpoint upstream de LG AI Research puede ejecutarse en GPU, pero este repositorio no incluye pesos funcionando en GPU estándar.
- Consumer GPU: el repositorio tal cual no está pensado para GPU de consumo (requiere el runtime `transformers-mblt`/`vllm-mblt` y el dispositivo aries-rb).
- Opciones de despliegue: `pip install transformers-mblt` para la ruta transformers; `pip install transformers-mblt vllm-mblt` para servir con vLLM-Mblt (evaluado con vLLM-Mblt 0.11.0).
- Latencia y throughput: no disponibles; la configuración de captura documenta batch size de runtime 1 y chunks de prefill de 128/256/512 tokens según el modo de núcleo, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-7.8B-aries-rb (este) | 7,8B | 1024 secuencia / 16384 cache | 0,5173 (NPU) | EXAONE 1.1 - NC (no comercial) | Hugging Face, requiere NPU aries-rb |
| LGAI-EXAONE/EXAONE-Deep-7.8B (upstream) | 7,8B | no disponible en esta informacion | no disponible | EXAONE 1.1 - NC (no comercial) | Hugging Face, pesos float |
| Otros modelos 7-8B open source | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es la del propio modelo upstream en float (MMLU 0,5343), frente al 0,5173 de la compilación NPU. Para alternativas externas no hay datos en la información suministrada.

## Limitaciones y advertencias
- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso no comercial, salvo autorización expresa del titular; revisar el archivo LICENSE antes de cualquier uso en producción.
- El modelo está compilado específicamente para la NPU aries-rb; no es portable a GPU estándar con los formatos incluidos.
- Límite de secuencia de 1024 tokens en la compilación, lo que restringe tareas de contexto largo aunque la caché llegue a 16384; los niveles de prefijo (4096/8192/12288) son para reutilización de contexto, no para secuencia generada en una sola pasada.
- Batch size de runtime 1 en la celda de despliegue; el modo `llm-b16-s1024-c4k-cut3-global8` existe para batch, pero la puntuación pública se da sobre la celda no-batch.
- Retención del 96,82% en MMLU implica una pérdida de poco más de tres puntos porcentuales; no hay datos publicados de pérdida en otras tareas (matemáticas, código, multilingüe).
- Idiomas soportados no documentados en este repositorio; sin datos sobre rendimiento fuera del inglés.
- Riesgo de alucinación propio de los modelos de 7-8B en tareas abiertas; no se documentan mitigaciones.
- Sin datos sobre sesgos conocidos en la información disponible.
- No se documenta soporte de tool calling ni agentes en este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-7.8B-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/tree/8a120673fc7309b55be2175a2e61f9a0839e4f61
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-7.8B_CalibrationDataset/tree/78747be341f729725260d63d39b3683bc7de205e
