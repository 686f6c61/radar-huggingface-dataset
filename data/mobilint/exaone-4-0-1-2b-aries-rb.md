# mobilint/EXAONE-4.0-1.2B-aries-rb

## Resumen

EXAONE-4.0-1.2B-aries-rb es una compilación del modelo EXAONE-4.0-1.2B de LG AI Research preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo entrenado desde cero: se trata de una cuantización a 8 bits (w8) del checkpoint upstream, con el grafo y los pesos empaquetados en el formato propietario `decoder.mxq` (1,44 GB) que carga el runtime de Mobilint. El objetivo es ejecutar inferencia de un modelo de 1.200 millones de parámetros sobre hardware NPU de bajo consumo, manteniendo el 94,25 % de la precisión del modelo en punto flotante en MMLU (0,3534 frente a 0,3749).

La variante publicada corresponde a la celda de despliegue `w8-s1024-c16k-cut3-all`, con longitud máxima de secuencia de 1024 tokens, caché de hasta 16.384 tokens y tres modos de núcleo compilados (`single`, `global4`, `global8`, por defecto `global8`). El modelo conserva la licencia EXAONE AI Model License Agreement 1.2 - NC del upstream, que restringe el uso comercial, y soporta inglés, coreano y español. Su relevancia radica en que demuestra la ruta de despliegue de EXAONE 4.0 en aceleradores especializados mediante `transformers-mblt` y `vllm-mblt`, publicada el 9 de diciembre de 2025 y actualizada el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de EXAONE 4.0 (implementación personalizada `mobilint-exaone4`, con `proxy_exaone4.py`); compilada para NPU aries-rb |
| Parametros totales | 209.715.200 según metadatos del Hub; el identificador del modelo indica 1,2B (dato conflictivo) |
| Parametros activos | No disponible |
| Longitud de contexto | `maxSequenceLength` 1024 tokens; `maxCacheLength` 16.384 tokens; cachés de prefill de 4096, 8192 y 12288 |
| Tipos de cuantizacion | Pesos W8 en todas las proyecciones (ffn.down, ffn.gate, ffn.up, head, key, output, query, router, value); activaciones de 16 bits en ffn, output y 8 bits en head, key, query, router y value. Variante `w8-s1024-c16k-cut3-all` |
| Idiomas soportados | Inglés (en), coreano (ko), español (es) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (`other`); sin derechos adicionales respecto al upstream |
| Formato de pesos | `model.safetensors` (419 MB) y `decoder.mxq` (1,44 GB, formato compilado para NPU) |

## Arquitectura y entrenamiento

El modelo subyacente es EXAONE-4.0-1.2B de LG AI Research, un transformer decoder-only de la familia EXAONE 4.0. Esta publicación no entrena el modelo: lo cuantiza a 8 bits y lo compila para el NPU aries-rb con el esquema de inferencia `all`, generando el artefacto `decoder.mxq` junto con el manifiesto `HF_RUNTIME_MANIFEST.json`. La compilación se realizó con la variante `w8-s1024-c16k-cut3-all` (ejecución `20261219T101222Z-f0a85c11`), usando el conjunto de calibración `mobilint/EXAONE-4.0-1.2B_CalibrationDataset`. El checkpoint upstream fijado es `LGAI-EXAONE/EXAONE-4.0-1.2B@3abf2810673c7c0778df64a73c2d52eab32d91c4`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La compilación incluye tres modos de núcleo (`single`, `global4` y `global8`) seleccionables mediante el campo `core_mode` de `config.json`, con tamaños de chunk de prefill de 128, 256 y 512 tokens respectivamente, y un `maxCoreDataLength` de 256. La evaluación se realizó con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Capacidades

- Generación de texto conversacional en inglés, coreano y español, con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en MMLU (5-shot).
- Ejecución sobre acelerador NPU aries-rb mediante el runtime de Mobilint (`transformers-mblt`, `vllm-mblt`).
- Soporte de inferencia con vLLM a través del paquete `vllm-mblt` 0.11.0.
- Tres modos de núcleo compilados para ajustar el reparto de cómputo entre núcleos del NPU.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional multilingüe en dispositivos edge: el modelo soporta inglés, coreano y español y está compilado para un NPU de bajo consumo, lo que permite desplegar chat local con hasta 1024 tokens de secuencia y caché de 16.384 tokens sin depender de la nube.
- Clasificación y respuesta a preguntas en coreano e inglés: con un rendimiento MMLU de 0,3534 en NPU, es adecuado para tareas de QA de dificultad moderada en entornos donde prima el coste energético sobre la precisión máxima.
- Evaluación de pipelines de cuantización W8: sirve como referencia reproducible para comparar la retención de precisión (94,25 % en MMLU) frente al modelo en punto flotante en el mismo conjunto de 1531 muestras.
- Despliegue con vLLM en entornos Mobilint: la integración con `vllm-mblt` permite servir el modelo con la API de vLLM, útil para prototipos de servicio de generación de texto en hardware aries-rb.
- Generación de texto en español para aplicaciones locales: al incluir español entre los idiomas soportados, puede emplearse en asistentes o resúmenes en castellano con contexto de hasta 1024 tokens.
- Integración en flujos de prefill por chunks: los tamaños de chunk configurables (128, 256 y 512 tokens según modo de núcleo) permiten ajustar el uso de memoria y la latencia en cargas de entrada largas dentro del límite de 1024 tokens.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.3534 | 0.3749 | 94.25% |

La evaluación se realizó sobre conjuntos completos, con el modelo en punto flotante puntuado sobre el mismo conjunto, protocolo y selección de muestras. La celda de precisión (`w8-b16-s1024-c4k-cut3-global8`) y la de despliegue (`w8-s1024-c16k-cut3-all`) se compilan desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la métrica. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, dispositivo para el que está compilado el artefacto `decoder.mxq` (1,44 GB).
- VRAM estimada: no disponible; el modelo está empaquetado para NPU, no para GPU, y el tamaño del artefacto compilado es de 1,44 GB.
- GPU recomendadas: no disponible; la información proporcionada no documenta ejecución en GPU (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU de consumo: no disponible; la variante publicada está orientada exclusivamente al NPU aries-rb.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (con `trust_remote_code=True`) y `vllm-mblt` 0.11.0. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runtime usa tamaño de lote 1 en la celda de despliegue; existe una celda de lote (`w8-b16-s1024-c4k-cut3-global8`) usada para medir precisión, sin datos de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EXAONE-4.0-1.2B-aries-rb | 209.715.200 (metadatos); 1,2B en el nombre | 1024 tokens de secuencia; caché 16.384 | MMLU 5-shot: 0,3534 (NPU), 0,3749 (float) | EXAONE AI Model License 1.2 - NC (no comercial) | Hugging Face, compilado para NPU aries-rb |
| LGAI-EXAONE/EXAONE-4.0-1.2B (upstream) | 1,2B | No disponible en la información proporcionada | MMLU 5-shot: 0,3749 (float) | EXAONE AI Model License 1.2 - NC | Hugging Face, pesos en punto flotante |
| Otras alternativas de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al propio modelo upstream en punto flotante, con una retención del 94,25 % en MMLU. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la EXAONE AI Model License Agreement 1.2 - NC restringe el uso comercial; este repositorio no concede derechos adicionales más allá del upstream.
- Contexto efectivo reducido: la longitud máxima de secuencia es de 1024 tokens, aunque la caché permita hasta 16.384; las entradas más largas no son procesables sin truncado.
- Precisión inferior al modelo en punto flotante: la cuantización W8 reduce la exactitud en MMLU de 0,3749 a 0,3534 (pérdida del 5,75 %).
- Dependencia de hardware propietario: el artefacto `decoder.mxq` requiere el NPU aries-rb y los paquetes `transformers-mblt` / `vllm-mblt`; no es portable a GPU estándar.
- Idioma: solo se declaran inglés, coreano y español; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación; el rendimiento MMLU de 0,3534 indica capacidad de conocimiento general limitada.
- Conflicto de metadatos: el número de parámetros del Hub (209.715.200) no concuerda con el identificador del modelo (1,2B); conviene verificar el `config.json` antes de dimensionar recursos.
- No se documentan sesgos, evaluaciones de seguridad ni comportamiento en producción; el tamaño de lote del runtime es 1 en la celda de despliegue, lo que limita el throughput en servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Checkpoint upstream fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/tree/3abf2810673c7c0778df64a73c2d52eab32d91c4
- Licencia EXAONE 1.2 - NC: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/3abf2810673c7c0778df64a73c2d52eab32d91c4/LICENSE
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/EXAONE-4.0-1.2B_CalibrationDataset/tree/33fbee691ee9eecbac320fd8ca7db6079eca45ca
