# BuilderHelm/Parakeet-Ultra-CoreML

## Resumen

Parakeet Ultra CoreML es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Parakeet Ultra de Moondream, un modelo de 0,6B parámetros afinado a partir de NVIDIA Parakeet TDT 0.6B v3. La conversión la firma BuilderHelm AI y su objetivo es ejecutar transcripción multilingüe totalmente offline sobre Apple Silicon, aprovechando la Neural Engine mediante el framework Core ML. El paquete se distribuye en dos variantes de precisión (INT8 y FP16) y cubre 25 idiomas europeos.

El modelo resuelve el problema de desplegar ASR de calidad en dispositivos Apple sin depender de la nube: la variante INT8 ocupa 658 MB y, según la model card, alcanza 171 veces tiempo real bajo el cómputo `CPU_AND_NE` en un Mac con chip M5, con un WER agrupado de 12,42% frente al 12,40% de FP16 sobre las particiones de test completas de FLEURS (20.146 clips, 64,7 horas, 411.656 palabras de referencia). La arquitectura subyacente es un encoder FastConformer de 24 capas combinado con un decodificador TDT (Token-and-Duration Transducer).

Es relevante porque demuestra que un modelo ASR multilingüe de tamaño medio puede cuantizarse a INT8 sin pérdida medible de precisión y ejecutarse en hardware de consumo Apple, lo que habilita dictado, subtitulado y transcripción de reuniones en local. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y la validación se limita a un único dispositivo físico (M5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer de 24 capas (dos etapas bisectadas) + decodificador TDT (predictor LSTM de 2 capas y 640 unidades + red joint) |
| Parametros totales | 0,6B (heredados de Parakeet Ultra / NVIDIA Parakeet TDT 0.6B v3) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventanas de audio de 15 s (`w15`) y 30 s (`w30`) mediante funciones de pesos compartidos; no aplica contexto de texto |
| Tipos de cuantizacion | INT8 simétrico por canal en el encoder con cómputo FP16; variante FP16 sin cuantizar; predictor y joint en FP16; preprocesador en FP32 |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | Paquetes Core ML (`.mlpackage`); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo es una conversión, no un reentrenamiento: la model card indica explícitamente que no se realizó ningún ajuste fino y que el vocabulario de 8.192 piezas y los identificadores de token se mantienen sin cambios respecto al checkpoint fijado. La arquitectura procede de NVIDIA Parakeet TDT 0.6B v3, afinada por Moondream como Parakeet Ultra. Consta de un encoder FastConformer de 24 capas dividido en dos paquetes (`Encoder` y `EncoderTail`) que exponen funciones de pesos compartidos para ventanas de 15 y 30 segundos, un preprocesador FP32 que genera características log-mel de 128 bins a partir de PCM mono de 16 kHz, un predictor LSTM TDT de dos capas y 640 unidades, y una red joint que predice simultáneamente tokens y duraciones.

La innovación técnica de esta ficha es la cuantización: el encoder se cuantiza a INT8 simétrico por canal manteniendo el cómputo en FP16, mientras que predictor, joint y preprocesador permanecen en FP16/FP32. Según el autor, esto reduce el payload un 48,1% frente a FP16 (658 MB frente a 1,27 GB) y un 30,1% frente a la build GGUF Q8_0 de ZenVoice (942 MB), con una precisión equivalente. La decodificación es TDT voraz (greedy). No se detallan en la información disponible los datos de entrenamiento originales, el número de tokens ni si hubo RLHF o DPO; solo se cita `google/fleurs` como dataset de evaluación.

## Capacidades

- Transcripción de voz a texto multilingüe en 25 idiomas europeos, incluidos eslavos, bálticos, nórdicos y romances.
- Reconocimiento offline y on-device sobre Apple Silicon, sin llamadas a servicios externos.
- Procesamiento de audio en ventanas de 15 y 30 segundos mediante funciones de pesos compartidos.
- Predicción conjunta de tokens y duraciones (TDT), lo que permite alineamiento temporal implícito.
- Manejo de audio mono a 16 kHz con características log-mel de 128 bins.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es exclusivamente ASR.
- No se documentan capacidades de diarización de hablantes, puntuación automática ni marcas de tiempo a nivel de palabra en la información disponible.

## Casos de uso

- Dictado por voz en aplicaciones macOS: el paquete INT8 de 658 MB se carga en la Neural Engine y transcribe audio de micrófono en local, sin latencia de red ni envío de datos a terceros.
- Subtitulado de vídeo offline: las ventanas de 30 segundos y el rendimiento de 171× tiempo real permiten procesar horas de material en minutos sobre un Mac con chip M5.
- Transcripción de reuniones y notas de voz: el soporte de 25 idiomas cubre equipos europeos y evita depender de servicios cloud con requisitos de residencia de datos.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, ejecutándose íntegramente en el dispositivo.
- Procesamiento por lotes de archivos de audio en pipelines de investigación: la variante FP16 sirve como referencia de paridad y la INT8 para producción a gran escala.
- Integración en apps Swift mediante BuilderHelmAudio: el ejemplo de la model card muestra cómo instanciar `SpeechRecognizer` con `computeUnits: .neuralEngine` y transcribir un archivo WAV.
- Transcripción de contenido multilingüe para indexación o búsqueda: al cubrir 25 idiomas con un único modelo, simplifica arquitecturas que antes requerían varios modelos por idioma.

## Benchmarks y rendimiento

La model card incluye resultados de precisión y de eficiencia sobre FLEURS. La tabla de precisión aparece truncada en la información proporcionada, por lo que solo se recogen los datos completos disponibles.

| Metrica | INT8 | FP16 | Referencia GGUF Q8_0 (ZenVoice) |
|---|---|---|---|
| WER agrupado (25 idiomas, 20.146 clips) | 12,42% | 12,40% | no disponible en la información |
| Tamano del payload | 658 MB | 1,27 GB | 942 MB |
| Throughput relativo (Mac M5, `CPU_AND_NE`) | 171× tiempo real | no disponible | 1,82× menor que INT8 |
| Latencia p95 | 32% menor que GGUF | no disponible | referencia |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se detallan WER por idioma ni WER macro, aunque la model card menciona que se calculan.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en Apple Silicon usando memoria unificada. El payload INT8 es de 658 MB y el FP16 de 1,27 GB, más el espacio adicional de la caché compilada de Core ML.
- GPU/SoC recomendados: Apple Silicon con macOS 15 o superior. La validación se realizó en un Mac físico con chip M5 usando `CPU_AND_NE`.
- Cabe en cualquier Mac Apple Silicon moderno; no requiere GPU dedicada ni CUDA.
- Opciones de despliegue: Core ML a través de la librería BuilderHelmAudio (versión con soporte del loader de bundle local Parakeet TDT v3). No se soportan vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR y no un LLM.
- Latencia y throughput: 171× tiempo real en INT8 bajo `CPU_AND_NE` en M5, con un 32% menos de latencia p95 que la build GGUF Q8_0 de referencia. No se proporcionan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet Ultra CoreML (este) | 0,6B | 25 | Core ML (INT8/FP16) | CC BY 4.0 | Optimizado para Apple Silicon; 658 MB en INT8 |
| Parakeet Ultra (Moondream) | 0,6B | 25 | no disponible | no disponible | Modelo base; precisión de referencia |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | no disponible | no disponible | no disponible | Checkpoint original del que deriva Parakeet Ultra |
| ZenVoice GGUF Q8_0 | no disponible | no disponible | GGUF | no disponible | Build de referencia citada; 942 MB y 1,82× menos throughput que INT8 |

La información disponible no permite comparar con alternativas ASR de otros fabricantes (Whisper, etc.) en términos de WER, por lo que esa comparación se marca como no disponible.

## Limitaciones y advertencias

- La validación se limita a un único dispositivo físico (Mac M5 con macOS 15+); el rendimiento en otros chips Apple no está documentado.
- Solo cubre 25 idiomas europeos; no soporta asiático, árabe ni otras familias lingüísticas.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona y no admite tool calling.
- Riesgo de alucinación inherente a los modelos de transcripción, especialmente con audio ruidoso, acentos no representados o solapamiento de hablantes; no se documentan métricas específicas de este riesgo.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base (Parakeet Ultra) y del checkpoint original de NVIDIA antes de producción.
- No se distribuye un modelo compilado específico por dispositivo; cada usuario debe compilar los `.mlpackage` localmente, lo que añade tiempo de arranque y espacio en disco.
- La tabla de precisión de la model card está truncada en la información disponible; no se pueden verificar los WER por idioma ni el número de fallos de decodificación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni reportes de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-Ultra-CoreML
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd
- Página de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
