# mobilint/whisper-large-v3-turbo-aries-rb

## Resumen

`mobilint/whisper-large-v3-turbo-aries-rb` es una compilación cuantizada de Whisper large-v3-turbo de OpenAI, preparada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. El modelo resuelve el problema de desplegar reconocimiento automático del habla (ASR) de alta calidad en hardware de borde con aceleración dedicada, sustituyendo la ejecución en GPU por kernels precompilados en formato `mxq` para encoder y decoder.

La variante compilada mantiene la arquitectura encoder-decoder Transformer de Whisper large-v3-turbo (variante "turbo" con decoder reducido respecto a large-v3, 4 capas de decoder en lugar de 32) y conserva la licencia MIT del modelo original. Los pesos se cuantizan a 8 bits en todas las proyecciones lineales, con activaciones de 8 o 16 bits según la capa. La release incluye también `model.safetensors` (134 MB) y los ficheros de tokenizer/procesador para que el runtime `transformers-mblt` pueda cargar el modelo con `trust_remote_code=True`.

El interés actual reside en que demuestra el flujo de portado de un modelo ASR de referencia a NPU propietaria con pérdida de precisión acotada: la retención medida frente al modelo en coma flotante es del 97,72 % en el macro error rate de FLEURS y del 97,24 % en WER sobre el subconjunto en_us, lo que valida la cuantización para producción en dispositivos aries-rb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, variante con decoder reducido) |
| Parametros totales | 66.961.920 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Decoder: `maxSequenceLength` 512, `maxCacheLength` 512, `maxCoreDataLength` 128; encoder con ventana de 30 s de audio (estándar de Whisper) |
| Tipos de cuantizacion | Pesos INT8 en todas las proyecciones (query, key, value, output, head, router, ffn up/gate/down); activaciones INT8 en query/key/value/head/router y INT16 en output y FFN. Formato de pesos compilados `.mxq` |
| Idiomas soportados | no disponible en la model card (Whisper large-v3 original soporta multilingüe, pero este repo no lo declara) |
| Licencia | MIT (heredada del modelo base `openai/whisper-large-v3-turbo`, sin derechos adicionales) |
| Formato de pesos | `encoder.mxq` (655.229.701 bytes), `decoder.mxq` (175.703.004 bytes), `model.safetensors` (133.924.096 bytes), más `config.json`, `generation_config.json`, tokenizer y `proxy_whisper.py` |

## Arquitectura y entrenamiento

El modelo es una compilación del checkpoint `openai/whisper-large-v3-turbo@41f01f3fe87f28c78e2fbf8b568835947dd65ed9`, no un modelo entrenado desde cero. Mantiene la arquitectura Whisper de OpenAI: encoder convolucional más Transformer que procesa espectrogramas Mel de 30 segundos, y decoder autorregresivo Transformer que genera tokens de texto. La variante turbo reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia con una degradación mínima de calidad.

El proceso de portado a aries-rb incluye calibración con el dataset `mobilint/whisper-large-v3-turbo_CalibrationDataset` y cuantización de todas las proyecciones lineales a 8 bits de peso. Las proyecciones de salida y las capas FFN usan activaciones INT16, mientras que las proyecciones de atención y router usan activaciones INT8. La compilación se ejecuta en modo "single core" con `decoder` destinado al core `0:1:0` y `encoder` al core `0:0:0`, con tamaño de batch de runtime igual a 1. La variante y ejecución registradas son `nde-baseline` y `20261221T100316Z-661e64f4`, evaluadas con `transformers-mblt 0.1.0`.

No consta en la información proporcionada el número de tokens de audio ni la composición del dataset de entrenamiento original de Whisper; se heredan del modelo base de OpenAI, cuya model card no forma parte de los datos suministrados.

## Capacidades

- Reconocimiento automático del habla (transcripción) en el pipeline `automatic-speech-recognition`, sobre ventanas de 30 segundos de audio.
- Generación de texto condicionada al audio mediante el decoder autorregresivo (tareas de transcripción y traducción típicas de Whisper, sujetas a las capacidades del modelo base).
- Ejecución sobre NPU aries-rb mediante el runtime `transformers-mblt` con kernels `.mxq` precompilados, sin necesidad de compilar en el dispositivo.
- Integración con la API de `transformers`: `AutoModelForSpeechSeq2Seq` y `AutoProcessor` con `trust_remote_code=True`.
- Decodificación con caché de hasta 512 tokens en el decoder (`maxCacheLength: 512`).
- No consta soporte explícito de tool calling, agentes, visión, audio-tiempo-real ni modo de razonamiento extendido en la model card.
- Capacidades multilingües: no declaradas en la ficha del repositorio; dependen del modelo base.

## Casos de uso

- Transcripción en dispositivos de borde con NPU aries-rb: el modelo está compilado para ejecutarse íntegramente en el acelerador con batch 1, lo que encaja en asistentes de voz o grabadoras inteligentes que no pueden depender de GPU ni de la nube.
- Subtitulado y transcripción de reuniones en local: la ventana de 30 segundos por segmento y la caché de 512 tokens del decoder permiten procesar audio en streaming por bloques sobre el dispositivo.
- Evaluación de precisión de cuantización en pipelines ASR: el repositorio publica la retención frente a float en FLEURS, útil como referencia para equipos que portan otros modelos Whisper a la misma NPU.
- Integración en aplicaciones con `transformers`: la API estándar con `trust_remote_code=True` permite sustituir un Whisper large-v3-turbo en GPU por esta variante sin cambiar el código de aplicación más allá del runtime `transformers-mblt`.
- Transcripción de audio en inglés en productos de consumo: el subconjunto en_us de FLEURS da un WER de 0,0449 en NPU, suficiente para casos de dictado y comandos de voz en inglés.
- Prototipado de asistentes de voz en hardware dedicado: el runtime con batch 1 y modo single-core simplifica el despliegue en placas con un único NPU aries-rb.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0,1151 | 0,1124 | 97,72 % |
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0449 | 0,0436 | 97,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La retención se mide como float/NPU en tasas de error.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, con `encoder` asignado al core `0:0:0` y `decoder` al core `0:1:0`, en modo single-core y batch de runtime 1.
- VRAM: no disponible; el modelo está compilado para NPU, no para GPU. Como referencia, el tamaño del repo es de 3,8 GB y los `.mxq` suman aproximadamente 831 MB (encoder 655 MB, decoder 176 MB), máximos de los ficheros publicados.
- GPU recomendadas: no disponibles; el modelo no está pensado para ejecutarse en CUDA. El fichero `model.safetensors` de 134 MB corresponde a un artefacto auxiliar del runtime, no al modelo completo en float.
- Cabe en GPU de consumo: no aplica para el despliegue previsto; la ejecución está orientada a NPU aries-rb.
- Opciones de despliegue: `transformers-mblt 0.1.0` (fork de transformers para Mobilint) con `AutoModelForSpeechSeq2Seq.from_pretrained(..., trust_remote_code=True)` y `AutoProcessor`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Solo se conoce el batch de runtime igual a 1 y el modo single-core.
- Memoria del decoder: 512 tokens de secuencia máxima y 512 de caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento en FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/whisper-large-v3-turbo-aries-rb | 66.961.920 (según Hub); cuantizado INT8 | 30 s de audio; decoder 512 tokens | Macro Error Rate 0,1151 (NPU) / 0,1124 (float); WER en_us 0,0449 (NPU) / 0,0436 (float) | MIT | Hugging Face, runtime `transformers-mblt`, NPU aries-rb |
| openai/whisper-large-v3-turbo | no disponible en la información suministrada | 30 s de audio (estándar Whisper) | no disponible en la información suministrada | MIT | Hugging Face, `transformers`, GPU/CPU |
| openai/whisper-large-v3 | no disponible en la información suministrada | 30 s de audio (estándar Whisper) | no disponible en la información suministrada | MIT | Hugging Face, `transformers`, GPU/CPU |

La comparativa se limita al modelo base y a la versión no turbo de Whisper, que son las alternativas de la misma familia conocidas a partir de los datos del repositorio. No hay datos de rendimiento de los vecinos en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación para hardware específico: solo funciona en NPU Mobilint aries-rb mediante `transformers-mblt`. En otras plataformas no hay garantía de ejecución con los ficheros `.mxq`.
- Batch de runtime fijo en 1: no admite procesamiento por lotes, lo que limita el throughput en servidores.
- Cuantización a 8 bits: introduce una pérdida de precisión medible (retención del 97,72 % en macro error rate y 97,24 % en WER en_us sobre FLEURS).
- No se declaran los idiomas soportados en la ficha del repositorio; cualquier afirmación sobre multilingüismo debe verificarse contra el modelo base.
- Sesgos y alucinaciones: no se detallan en la model card; se heredan los riesgos habituales de Whisper large-v3-turbo (transcripciones inventadas en silencios o audio ruidoso).
- Licencia MIT heredada del modelo base, sin derechos adicionales; conviene revisar la licencia del runtime `transformers-mblt` y del firmware aries-rb antes de uso comercial.
- Requiere `trust_remote_code=True` para cargar `proxy_whisper.py`, lo que implica ejecutar código del repositorio; conviene auditar el fichero antes de desplegar en producción.
- Las métricas publicadas se limitan a FLEURS (339 y 647 muestras); no hay cobertura de otros dominios ni de audio con ruido real.
- El fichero `model.safetensors` de 134 MB no representa el modelo en precisión completa; no debe asumirse que se trate de una versión float ejecutable en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/whisper-large-v3-turbo-aries-rb
- Modelo base (Whisper large-v3-turbo): https://huggingface.co/openai/whisper-large-v3-turbo
- Checkpoint exacto del modelo base: `openai/whisper-large-v3-turbo@41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-large-v3-turbo_CalibrationDataset/tree/fc160e8cbc07fcd9c3edab63444e960949b8f3ab
- Dataset de evaluación `fleurs/test/first20-per-config-339`: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Dataset de evaluación `fleurs/test/en_us-all-647`: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Licencia (texto upstream): https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime necesario: `pip install transformers-mblt` (versión evaluada 0.1.0)
