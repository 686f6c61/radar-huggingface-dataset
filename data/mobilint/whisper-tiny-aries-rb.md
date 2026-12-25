# mobilint/whisper-tiny-aries-rb

## Resumen

`mobilint/whisper-tiny-aries-rb` es una compilación de Whisper tiny de OpenAI preparada por Mobilint para su NPU aries-rb. No es un modelo nuevo: es el checkpoint `openai/whisper-tiny` (commit `169d4a4341b33bc18d8881c4b69c2e104e1cc0af`) convertido a un formato ejecutable propietario (`encoder.mxq` y `decoder.mxq`) y acompañado de un proxy de runtime para su uso desde `transformers-mblt`.

El objetivo es ejecutar reconocimiento automático de voz (ASR) en el acelerador aries-rb con cuantización de 8 bits en pesos y activaciones de 8 o 16 bits según la proyección. El repositorio conserva la licencia Apache 2.0 del modelo original y no añade derechos adicionales.

Es relevante para desarrolladores que despliegan ASR en edge devices con hardware Mobilint, porque ofrece pesos ya compilados por componente (encoder y decoder), un manifiesto de runtime con SHA-256 y métricas de retención de precisión frente al modelo en punto flotante sobre FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) compilado para NPU aries-rb |
| Parametros totales | 20.088.192 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 (maxSequenceLength y maxCacheLength del decoder); maxCoreDataLength 128 |
| Tipos de cuantizacion | Pesos de 8 bits en todas las proyecciones; activaciones de 8 bits en query/key/value/head/router y de 16 bits en output/ffn.up/ffn.gate/ffn.down (variante `m3-hqsym-bcoff`) |
| Idiomas soportados | No disponible (heredados de Whisper tiny; la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 80.353.016 bytes) más artefactos compilados `encoder.mxq` (10.061.961 bytes) y `decoder.mxq` (32.444.114 bytes); manifiesto `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper tiny, un transformer encoder-decoder de 20 millones de parámetros diseñado para transcripción de voz multitarea. En esta distribución, ambos componentes se compilan por separado mediante el flujo de Mobilint: el encoder se asigna al core `0:0:0` y el decoder al core `0:1:0`, ambos en `single` core mode y sin overrides de bits por capa. El esquema de inferencia es `all` y el tamaño de batch de runtime es 1.

No se publica información de entrenamiento en esta ficha: el autor no describe el dataset ni el proceso de ajuste, porque el modelo no se entrena aquí, sino que se cuantiza a partir de `openai/whisper-tiny` usando el dataset de calibración `mobilint/whisper-tiny_CalibrationDataset` (commit `9e69cea9d9b48ad6a9893b693e2f656d64ae6ce5`). La ejecución de referencia de compilación es `20261220T110711Z-619fd935` y la versión evaluada de `transformers-mblt` es `0.1.0`.

## Capacidades

- Reconocimiento automático de voz (pipeline `automatic-speech-recognition`) sobre audio en inglés, con soporte multilingüe heredado de Whisper tiny (los idiomas concretos no están detallados en la model card).
- Transcripción de secuencias de hasta 512 tokens en el decoder (límite de longitud y de caché).
- Inferencia en la NPU aries-rb con cuantización híbrida 8/16 bits en activaciones.
- Integración con `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor` con `trust_remote_code=True` y la librería `transformers-mblt`.
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades de visión o audio adicionales.

## Casos de uso

- Transcripción en dispositivos edge con NPU Mobilint: el modelo se ejecuta como artefacto `.mxq` en los cores del aries-rb, lo que permite ASR local sin GPU.
- Subtitulado en tiempo real de audio corto: con un límite de 512 tokens en el decoder, es adecuado para clips y segmentos de voz de duración breve.
- Procesamiento por lotes de grabaciones de voz en inglés: los resultados de FLEURS en `en_us` muestran un WER de 0,1494 en NPU frente a 0,1377 en float, útil para estimar la degradación en producción.
- Integración en pipelines de `transformers`: usando `AutoModelForSpeechSeq2Seq.from_pretrained` se puede sustituir el checkpoint original por esta versión compilada sin cambiar el código de aplicación.
- Verificación de integridad en despliegue: el repositorio incluye `HF_RUNTIME_MANIFEST.json` con SHA-256 por archivo, lo que permite validar artefactos en entornos de producción.
- Evaluación comparativa de cuantización NPU frente a float: los datos de FLEURS (339 y 647 muestras) sirven para medir retención de precisión antes de adoptar el modelo en un producto.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0,5644 | 0,5760 | 102,06% |
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,1494 | 0,1377 | 92,18% |

En el conjunto macro multilingüe, la versión NPU obtiene un Macro Error Rate ligeramente inferior al modelo en punto flotante (retención 102,06%). En inglés (`en_us`), el WER en NPU es 0,1494 frente a 0,1377 en float, con una retención del 92,18%. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con asignación de cores `0:0:0` para el encoder y `0:1:0` para el decoder.
- El modelo no está pensado para ejecutarse en GPU convencional; la ejecución se realiza a través de `transformers-mblt` y los artefactos `.mxq`.
- Tamaño de repo: 0,3 GB, con `model.safetensors` de 80.353.016 bytes, `decoder.mxq` de 32.444.114 bytes y `encoder.mxq` de 10.061.961 bytes.
- Batch de runtime fijo a 1 y modo `single` core, por lo que el throughput está limitado a una inferencia simultánea.
- No se proporcionan datos de latencia ni throughput en la información disponible.
- Opciones de despliegue: `transformers` con `transformers-mblt` (`pip install transformers-mblt`) y `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/whisper-tiny-aries-rb | 20.088.192 | 512 | Apache 2.0 | Hugging Face, compilado para NPU aries-rb |
| openai/whisper-tiny | 20 millones (mismo checkpoint base) | 512 | Apache 2.0 | Hugging Face, punto flotante |
| Otros modelos ASR de tamano tiny | No disponible | No disponible | No disponible | No disponible |

El único comparable directo con datos en la información proporcionada es `openai/whisper-tiny`, del que deriva. Frente a él, esta versión sustituye los pesos en punto flotante por artefactos cuantizados para NPU y añade métricas de retención de precisión, a costa de depender de hardware Mobilint y de `transformers-mblt`.

## Limitaciones y advertencias

- El modelo solo se ha validado en hardware aries-rb; no hay garantía de funcionamiento en otras plataformas.
- El WER en inglés empeora un 7,82% en términos relativos respecto al modelo en punto flotante (0,1494 frente a 0,1377).
- El Macro Error Rate multilingüe de 0,5644 es alto, lo que indica un rendimiento limitado fuera del inglés.
- Batch fijo a 1 y contexto de 512 tokens limitan el uso en transcripciones largas o de alto rendimiento.
- No se documentan sesgos, riesgos de alucinación ni idiomas soportados en la model card; deben asumirse los del modelo base `openai/whisper-tiny`.
- La licencia Apache 2.0 se mantiene desde el upstream y el repositorio no concede derechos adicionales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`proxy_whisper.py`).
- No se publican datos de latencia, throughput ni requisitos de memoria en la NPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/whisper-tiny-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Checkpoint base (commit): `openai/whisper-tiny@169d4a4341b33bc18d8881c4b69c2e104e1cc0af`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-tiny_CalibrationDataset/tree/9e69cea9d9b48ad6a9893b693e2f656d64ae6ce5
- Conjunto de evaluación FLEURS (339 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación FLEURS en inglés (647 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
