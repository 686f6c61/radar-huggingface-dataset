# mobilint/whisper-tiny.en-aries-rb

## Resumen

`mobilint/whisper-tiny.en-aries-rb` es una compilación del modelo de reconocimiento automático del habla Whisper tiny.en de OpenAI, preparada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. No es un modelo entrenado desde cero, sino una variante cuantizada y compilada del checkpoint original `openai/whisper-tiny.en` (commit `87c7102498dcde7456f24cfd30239ca606ed9063`), orientada a inferencia en hardware específico con el runtime `transformers-mblt`.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper en su variante tiny, con aproximadamente 20 millones de parámetros, y está especializado exclusivamente en transcripción de inglés. Su relevancia radica en que permite desplegar ASR de baja latencia en dispositivos con NPU aries-rb sin depender de GPU, manteniendo una tasa de error de palabra (WER) comparable o ligeramente mejor que la del modelo en coma flotante según la evaluación publicada por el autor.

La licencia Apache 2.0 del modelo base se mantiene sin restricciones adicionales, y el repositorio incluye los artefactos compilados (`encoder.mxq`, `decoder.mxq`), el manifiesto de runtime y la configuración de tokenización y preprocesado necesarios para la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parámetros totales | 20.087.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maxSequenceLength y maxCacheLength del decoder) |
| Tipos de cuantización | Pesos en 8 bits; activaciones en 8 o 16 bits según proyección (formato propietario `.mxq`) |
| Idiomas soportados | Inglés (variante `.en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo de referencia) y `.mxq` (encoder y decoder compilados para NPU aries-rb) |

## Arquitectura y entrenamiento

El modelo es una compilación cuantizada de Whisper tiny.en, un transformer encoder-decoder diseñado para transcripción de voz a texto. El encoder procesa la señal de audio (mel-espectrograma) y el decoder genera la transcripción token a token con un mecanismo de atención cruzada. La compilación para aries-rb fija un batch size de runtime de 1, modo de core único y una longitud máxima de secuencia y caché de 512 tokens.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están incluidos en la información proporcionada. La cuantización se realizó con un dataset de calibración publicado por Mobilint (`mobilint/whisper-tiny.en_CalibrationDataset`), y la variante de compilación es `m3-hqsym-bcoff`. Las anchuras de bits efectivas son 8 bits para pesos en todas las proyecciones (query, key, value, output, head, router y las tres proyecciones FFN), con activaciones en 8 bits para query, key, value, head y router, y 16 bits para output y las proyecciones FFN.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con salida de transcripción de texto.
- Procesamiento de audio mediante el preprocesador incluido (`preprocessor_config.json`, `normalizer.json`).
- Inferencia en un único core del NPU aries-rb con batch size 1.
- Decodificación autorregresiva con caché de hasta 512 tokens.
- No se documentan capacidades de traducción, detección de idioma, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción en tiempo real en dispositivos embebidos: el modelo cabe en el NPU aries-rb con batch 1 y 512 tokens de contexto, lo que permite transcribir fragmentos de audio cortos en local sin conexión a la nube.
- Subtitulado automático de contenido en inglés: la salida de texto por segmento puede integrarse en pipelines de generación de subtítulos para vídeo o pódcast.
- Dictado por voz en aplicaciones de escritorio o móvil: al ejecutarse en NPU dedicada, libera CPU y GPU del dispositivo anfitrión y reduce el consumo energético frente a inferencia en coma flotante.
- Procesamiento por lotes de grabaciones de atención al cliente: transcripción offline de llamadas o mensajes de voz en inglés para su posterior análisis de sentimiento o indexación.
- Indexación y búsqueda de archivos de audio: conversión previa de audio a texto para alimentar motores de búsqueda o sistemas RAG sobre contenido hablado.
- Comandos de voz en dispositivos del hogar: reconocimiento de frases cortas en inglés con baja latencia gracias a la compilación específica para NPU y al tamaño reducido del modelo.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,1144 | 0,1234 | 107,87 % |

La retención se calcula como NPU / float para métricas de precisión y float / NPU para tasas de error. En este caso el WER del modelo compilado en NPU (0,1144) es ligeramente inferior al del modelo en coma flotante (0,1234) sobre el mismo conjunto de 647 muestras en inglés estadounidense, lo que indica que la cuantización no degrada la precisión en la evaluación publicada.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (encoder en core `0:0:0`, decoder en core `0:1:0`).
- VRAM estimada: no disponible para GPU; el modelo está compilado exclusivamente para el NPU aries-rb.
- GPU recomendadas: no aplica; el repositorio no incluye artefactos para GPU. Para ejecutar el modelo base en GPU se dispone del checkpoint original `openai/whisper-tiny.en`.
- Compatibilidad con GPU de consumo: no disponible para esta compilación; el modelo base Whisper tiny es lo suficientemente pequeño para caber en cualquier GPU de consumo moderna, pero no se proporcionan cifras en esta ficha.
- Opciones de despliegue: `transformers-mblt` (runtime de Mobilint) con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, usando `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS en_us) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/whisper-tiny.en-aries-rb | 20,1 M | 512 tokens | 0,1144 (NPU) | Apache 2.0 | Hugging Face, runtime `transformers-mblt` |
| openai/whisper-tiny.en | 39 M | 448 tokens | 0,1234 (float, mismo conjunto) | Apache 2.0 | Hugging Face, transformers estándar |
| Whisper base.en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de benchmarks de otras alternativas en la información disponible. El parámetro de 20,1 M corresponde al conteo de pesos del repositorio compilado, mientras que el modelo original de OpenAI figura con 39 M en su model card; la diferencia puede deberse a la cuantización y al formato de almacenamiento.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no realiza detección de idioma ni traducción.
- La compilación está ligada al NPU aries-rb y al runtime `transformers-mblt`; no es portable a GPU u otros aceleradores sin recompilación.
- El batch size de runtime está fijado a 1, lo que limita el throughput en escenarios de procesamiento por lotes.
- La longitud máxima de secuencia y de caché es de 512 tokens, adecuada para fragmentos cortos de audio pero no para transcripciones largas sin segmentación previa.
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido, silencios prolongados o habla no inglesa.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no otorga derechos adicionales más allá de los del modelo original.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repositorio (`proxy_whisper.py`), lo que requiere revisión previa en entornos de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/whisper-tiny.en-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-tiny.en_CalibrationDataset/tree/cc0f228e41b4d5deef6f19b05c71d6e9a6814b37
- Dataset de evaluación: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Licencia del modelo base: https://huggingface.co/openai/whisper-tiny.en
