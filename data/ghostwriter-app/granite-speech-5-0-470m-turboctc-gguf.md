# ghostwriter-app/granite-speech-5.0-470m-turboctc-gguf

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por IBM, publicado originalmente en el repositorio `ibm-granite/granite-speech-5.0-470m-turboctc`. Esta ficha concreta corresponde a la conversión a formato GGUF realizada por el usuario `ghostwriter-app` para su uso con el runtime `transcribe.cpp`, una implementación en C++ orientada a inferencia local y en dispositivos de borde.

El modelo emplea una arquitectura de encoder Conformer con atención por bloques, self-conditioning y downsampling temporal, rematada por una cabeza CTC que decodifica de forma no autorregresiva mediante greedy decoding sobre un vocabulario de 16.384 unidades BPE. Con 473 millones de parámetros, está diseñado explícitamente para despliegue en portátiles, smartphones y otros dispositivos de borde, sacrificando cobertura multilingüe y streaming en favor de velocidad y precisión en inglés.

La relevancia de esta conversión GGUF radica en que permite ejecutar el modelo sin dependencias de PyTorch ni de CUDA, mediante un binario de C++ que aprovecha backends como CPU, Metal y Vulkan. Los WER publicados en LibriSpeech test-clean se mantienen prácticamente idénticos entre la versión BF16 (1,34 %) y la cuantización Q4_K_M (1,35 %), lo que demuestra una robustez notable frente a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder acústico) con block self-attention, self-conditioning y downsampling temporal; cabeza CTC |
| Parametros totales | 473.014.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR de audio corto; ventana de audio no especificada) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp); pesos originales en safetensors |
| Vocabulario de salida | 16.384 unidades BPE |
| Entrada de audio | WAV mono a 16 kHz |
| Decodificacion | CTC greedy, no autorregresiva, sin LM externo |
| Streaming | no |
| Timestamps | no |
| Deteccion de idioma | no |
| Traduccion | no |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo se compone de un encoder Conformer con atención por bloques, mecanismo de self-conditioning y reducción temporal (downsampling) progresiva, sobre el que se aplica una cabeza de clasificación CTC con 16.384 unidades BPE. La decodificación es no autorregresiva mediante greedy CTC, lo que elimina la latencia asociada a la generación token a token y explica los altos valores de RTFx reportados por el autor original. El modelo fue entrenado con Connectionist Temporal Classification sobre aproximadamente 60.000 horas de audio en inglés procedente de corpus públicos.

La innovación principal del modelo, reflejada en el sufijo "TurboCTC", es la combinación de un encoder compacto con decodificación CTC pura, sin modelo de lenguaje externo ni rescoring, manteniendo un WER competitivo. La conversión GGUF preserva esta arquitectura y ha sido validada numéricamente contra la referencia de transformers 5.17.0 en CPU (WER de referencia 1,33 %, IC 95 % [1,20; 1,47]) en el commit `b9427cf` de transcribe.cpp, sobre el commit upstream `18ca3c1` fijado el 2026-09-12.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio WAV mono a 16 kHz.
- Decodificación CTC greedy no autorregresiva, sin modelo de lenguaje externo.
- Inferencia offline completa, sin dependencia de servicios en la nube.
- Ejecución en CPU, Metal (Apple Silicon) y Vulkan (GPU integradas y discretas).
- Cuantización agresiva con degradación mínima del WER: Q4_K_M pasa de 1,34 % a 1,35 % en LibriSpeech test-clean.
- No soporta streaming: requiere el audio completo antes de transcribir.
- No soporta timestamps a nivel de palabra ni de segmento.
- No soporta detección de idioma ni traducción.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No dispone de modo thinking, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Dictado local en aplicaciones de escritorio: el modelo puede transcribir notas de voz grabadas en WAV mono a 16 kHz directamente en el portátil del usuario mediante el binario `transcribe-cli`, sin enviar audio a servidores externos, lo que resulta adecuado por su tamaño de 279 MB en Q4_K_M y su licencia Apache-2.0.
- Subtitulado por lotes de archivos de audio ya existentes: al no soportar streaming ni timestamps, encaja en pipelines que convierten ficheros completos (por ejemplo, con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`) y generan el texto plano de cada archivo.
- Transcripción en dispositivos de borde con recursos limitados: con 473 M de parámetros y cuantización Q4_K_M de 279 MB, el modelo cabe en dispositivos con poca memoria y se ejecuta vía CPU o Vulkan, lo que lo hace apto para Raspberry Pi, mini-PC o portátiles sin GPU dedicada.
- Aplicaciones de accesibilidad en tiempo casi real: la velocidad de inferencia medida (RTF de 46,07 en CPU sobre M4 Max y 355,75 con Metal) permite transcribir audio de forma mucho más rápida que en tiempo real, útil para generar transcripciones de reuniones grabadas en inglés.
- Procesamiento de audio en entornos con GPU integrada: el backend Vulkan alcanza un RTF de 22,87 en un Ryzen 4750U, lo que permite desplegar el modelo en equipos de oficina sin GPU dedicada para tareas de transcripción por lotes.
- Investigación en ASR y evaluación de técnicas de cuantización: al publicarse WER para seis niveles de cuantización sobre LibriSpeech test-clean, el modelo sirve como referencia para estudiar el impacto de la cuantización GGUF en modelos CTC compactos.
- Integración en herramientas de línea de comandos y scripts de automatización: el binario `transcribe-cli` acepta un fichero GGUF y un WAV, lo que facilita su inclusión en scripts de shell, tareas programadas o pipelines de CI para transcribir corpus de audio de forma reproducible.

## Benchmarks y rendimiento

Datos publicados en la model card de la conversión GGUF (WER sobre LibriSpeech test-clean completo, 2.620 enunciados, batch size 8, sin timestamps, hint de idioma `en`, decodificado en CUDA, medido en transcribe.cpp `9daf396`):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| BF16 | 948 MB | 1,34 % |
| F16 | 948 MB | 1,33 % |
| Q8_0 | 506 MB | 1,33 % |
| Q6_K | 392 MB | 1,33 % |
| Q5_K_M | 336 MB | 1,34 % |
| Q4_K_M | 279 MB | 1,35 % |
| Referencia transformers 5.17.0 (F32, CPU) | no disponible | 1,33 % (IC 95 % [1,20; 1,47]) |

WER en FLEURS inglés con Q8_0: 4,61 %.

Rendimiento (RTF, mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 46,07 |
| Apple M4 Max | Metal | 355,75 |
| AMD Ryzen 4750U | CPU | 17,24 |
| AMD Ryzen 4750U | Vulkan | 22,87 |

El autor original reporta resultados en el Open ASR leaderboard (estado a 25 de agosto de 2026, RTFx medido en una H200) y en el FFASR leaderboard para habla ruidosa y reverberante, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 279 MB (Q4_K_M) y 948 MB (BF16/F16) solo para los pesos; el runtime añade overhead adicional no cuantificado en la información disponible.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para ejecución en CPU, Metal (Apple Silicon) y Vulkan (GPU integradas y discretas).
- Cabe en cualquier GPU de consumo: con 279-506 MB en cuantizaciones Q4_K_M a Q8_0, es viable en iGPU y GPU de gama baja; no requiere A100 ni H100.
- Opciones de despliegue: exclusivamente `transcribe.cpp` (binario `transcribe-cli` compilado con CMake); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 46,07 (CPU M4 Max), 355,75 (Metal M4 Max), 17,24 (CPU Ryzen 4750U) y 22,87 (Vulkan Ryzen 4750U); todos muy por encima de 1, es decir, varias veces más rápido que tiempo real.
- Conversión de audio previa obligatoria a WAV mono 16 kHz mediante `ffmpeg`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| granite-speech-5.0-470m-turboctc (este, GGUF) | 473 M | en | audio WAV 16 kHz mono | Apache-2.0 | GGUF | CTC greedy, offline, sin timestamps |
| ibm-granite/granite-speech-5.0-470m-turboctc (original) | 473 M | en | audio WAV 16 kHz mono | Apache-2.0 | safetensors | Referencia en transformers; misma arquitectura |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos en la información disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de WER o RTFx frente a otros sistemas ASR.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, ni detección de idioma, ni traducción.
- No es un modelo de streaming: requiere el audio completo antes de emitir la transcripción, lo que lo inhabilita para dictado en vivo con latencia baja.
- No genera timestamps a nivel de palabra ni de segmento, lo que limita su uso en subtitulado sincronizado.
- Entrada restringida a WAV mono a 16 kHz; cualquier otro formato requiere conversión previa con `ffmpeg`.
- Decodificación CTC greedy sin LM externo: la precisión puede degradarse en dominios con vocabulario muy específico (nombres propios, jerga técnica, siglas) en comparación con sistemas que aplican rescoring.
- Riesgo de alucinación inherente a los sistemas ASR: en audio con ruido, reverberación o solapamiento de hablantes puede producir sustituciones o inserciones; el autor original reporta resultados en el FFASR leaderboard, pero los valores no están disponibles en esta ficha.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con corpus públicos en inglés, es esperable un sesgo hacia variedades y acentos sobrerrepresentados en dichos corpus.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; el repositorio incluye el texto de la licencia y un fichero NOTICE con la trazabilidad de la derivación. Se recomienda consultar la model card upstream para los términos completos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (creada y actualizada el 2026-12-08) sin validación comunitaria amplia.
- Dependencia de un runtime específico (`transcribe.cpp`) compilado desde fuente; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/granite-speech-5.0-470m-turboctc-gguf
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Commit upstream fijado: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/commit/18ca3c1
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/b9427cf
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/granite-speech-5.0-470m-turboctc.md
- Open ASR leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- FFASR leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard (referencia citada en la model card; URL exacta del FFASR no disponible en la información proporcionada)
- Licencia en el repositorio de la conversión: https://huggingface.co/handy-computer/granite-speech-5.0-470m-turboctc-gguf/blob/main/LICENSE
- NOTICE de la conversión: https://huggingface.co/handy-computer/granite-speech-5.0-470m-turboctc-gguf/blob/main/NOTICE
