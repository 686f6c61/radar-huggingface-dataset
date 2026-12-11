# ghostwriter-app/whisper-medium.en-gguf

## Resumen

whisper-medium.en-gguf es una conversión al formato GGUF del modelo openai/whisper-medium.en, realizada por el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ del pipeline de Whisper. El modelo base es el checkpoint medium.en de OpenAI, un transformer encoder-decoder de 763,9 millones de parámetros especializado en reconocimiento automático de voz (ASR) en inglés, entrenado con 680.000 horas de audio etiquetado mediante supervisión débil. Esta conversión resuelve el problema de desplegar Whisper en entornos sin dependencias de Python o PyTorch, ofreciendo pesos cuantizados que van desde 3,06 GB (F32) hasta 504 MB (Q4_K_M).

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de calidad cercana al estado del arte en hardware modesto: la cuantización Q8_0 ocupa 831 MB y mantiene un WER de 2,72 % en LibriSpeech test-clean, prácticamente idéntico al F32 (2,74 %). El modelo conserva la arquitectura original de Whisper (ventanas de 30 segundos con decodificación por chunks para audio largo) y hereda la licencia Apache-2.0 del modelo base.

No obstante, conviene señalar que esta conversión concreta no incluye soporte de streaming, traducción ni detección de idioma, y está limitada exclusivamente al inglés. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la conversión (ghostwriter-app) difiere del autor del repositorio original de GGUF referenciado en la model card (handy-computer), lo que sugiere una réplica o fork de la conversión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 763.873.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 30 segundos de audio; decodificación por chunks para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |
| Tamano del repo | 7,2 GB |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-medium.en (commit 2e98eb6, fijado 2026-04-25) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de tipo sequence-to-sequence, tal como se describe en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, arXiv:2212.04356). El encoder procesa espectrogramas de audio en ventanas de 30 segundos y el decoder genera la transcripción de forma autoregresiva. Para audio de duración superior a 30 segundos, transcribe.cpp aplica decodificación por chunks (chunked long-form decoding).

El entrenamiento del modelo original se realizó sobre 680.000 horas de datos de habla etiquetados mediante supervisión débil a gran escala. Los modelos English-only, como este medium.en, se entrenaron específicamente en la tarea de reconocimiento de voz (no traducción) y sobre datos exclusivamente en inglés. La model card no proporciona detalles sobre el proceso de alineación (RLHF/DPO) ni sobre la composición exacta del dataset más allá de la cifra agregada de horas.

La conversión a GGUF fue validada contra la referencia de transformers en el commit 0a26478 de transcribe.cpp (13 de septiembre de 2026). Las cuantizaciones K-quant (Q6_K, Q5_K_M, Q4_K_M) y Q8_0 preservan el comportamiento numérico del modelo original con degradación mínima del WER, según los datos publicados.

## Capacidades

- Transcripción de voz a texto en inglés (ASR) sobre audio de 16 kHz mono.
- Procesamiento de audio largo mediante decodificación por chunks (ventanas de 30 segundos).
- Generación de timestamps a nivel de segmento (timestamps: segment).
- Cuantizaciones ligeras que permiten inferencia en CPU y GPU integrada.
- Ejecución mediante transcribe.cpp con backend CPU, Metal (Apple) y Vulkan.
- No soporta streaming (streaming: false).
- No soporta traducción de voz (translate: false).
- No soporta detección automática de idioma (lang_detect: false).
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo general).
- No dispone de modo thinking, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa audio de cualquier duración mediante decodificación por chunks, con timestamps por segmento que facilitan la indexación y la búsqueda posterior en la transcripción.
- Subtitulado automático de vídeo en inglés: la salida con timestamps de segmento permite generar ficheros de subtítulos sincronizados sin necesidad de alineación adicional, integrándose en pipelines de postproducción.
- Dictado por voz en aplicaciones de escritorio: la cuantización Q4_K_M (504 MB) y Q5_K_M (583 MB) caben en memoria de sistemas modestos y permiten transcripción local sin conexión, preservando la privacidad del audio.
- Transcripción en servidores sin GPU: la cuantización Q8_0 (831 MB) con backend CPU alcanza un factor de tiempo real (RTF) de 2,06 en un Ryzen 4750U, lo que permite procesar audio en tiempo cercano al real en hardware de portátil.
- Procesamiento por lotes de archivos de audio en inglés: la CLI de transcribe.cpp acepta WAV de 16 kHz mono y puede integrarse en scripts de automatización para transcribir grandes volúmenes de grabaciones (podcasts, llamadas, entrevistas).
- Aplicaciones de accesibilidad: transcripción en tiempo real (no streaming nativo, pero con procesamiento por chunks) de conversaciones presenciales o contenido audiovisual para personas con discapacidad auditiva, ejecutándose localmente en un Mac con Metal (RTF 38,22 en M4 Max).
- Análisis de llamadas de atención al cliente: transcripción de grabaciones en inglés para su posterior análisis de sentimiento o extracción de entidades, aprovechando la precisión del modelo (WER 2,72 % en LibriSpeech test-clean con Q8_0).

## Benchmarks y rendimiento

Datos publicados en la model card para LibriSpeech test-clean (2.620 utterances, batch size 1, sin timestamps):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 3,06 GB | 2,74 % |
| F16 | 1,54 GB | 2,73 % |
| Q8_0 | 831 MB | 2,72 % |
| Q6_K | 648 MB | 2,82 % |
| Q5_K_M | 583 MB | 2,75 % |
| Q4_K_M | 504 MB | 2,91 % |

WER en FLEURS inglés con Q8_0: 4,88 %.

Referencia de OpenAI en el mismo split: 3,02 % (configuración de evaluación no publicada por OpenAI; las diferencias pequeñas son esperables). Las cifras son de una sola ejecución; reducciones en GPU pueden desplazar el WER del corpus en torno a 0,1 puntos porcentuales entre ejecuciones.

Rendimiento (factor de tiempo real, RTF):

| Hardware | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 7,69 |
| Apple M4 Max | Metal | 38,22 |
| AMD Ryzen 4750U | CPU | 2,06 |
| AMD Ryzen 4750U | Vulkan | 4,41 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 504 MB (Q4_K_M) y 3,06 GB (F32); la cuantización Q8_0 requiere aproximadamente 831 MB.
- GPU recomendadas: Apple Silicon con Metal (RTF 38,22 en M4 Max), GPU AMD con Vulkan (RTF 4,41 en Ryzen 4750U). Para GPU NVIDIA no se han publicado cifras en la información disponible.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de memoria libre puede ejecutar las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0; la F16 requiere unos 1,5 GB y la F32 unos 3 GB.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake), con backends CPU, Metal y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato; la librería declarada es transcribe.cpp.
- Latencia y throughput: RTF de 2,06 (CPU Ryzen 4750U), 4,41 (Vulkan Ryzen 4750U), 7,69 (CPU M4 Max) y 38,22 (Metal M4 Max). Un RTF superior a 1 indica procesamiento más rápido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| whisper-medium.en (GGUF, este) | 763,9 M | 30 s por ventana | 2,72 % (Q8_0) | Apache-2.0 | Hugging Face (GGUF) |
| openai/whisper-medium.en (original) | 763,9 M | 30 s por ventana | 3,02 % (reportado por OpenAI) | Apache-2.0 | Hugging Face (PyTorch) |
| openai/whisper-small.en | 244 M | 30 s por ventana | no disponible en la información | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | no disponible en la información | Apache-2.0 | Hugging Face |

La comparación con whisper-small.en y whisper-large-v3 se incluye por categoría (misma familia ASR), pero no se dispone de sus cifras de WER en la información proporcionada. El modelo original en PyTorch y esta conversión GGUF comparten pesos; la diferencia de WER (2,72 % vs 3,02 %) se atribuye a diferencias en la configuración de evaluación, no a una mejora del modelo.

## Limitaciones y advertencias

- Solo inglés: el modelo no reconoce ni transcribe otros idiomas; para audio multilingüe es necesario usar la variante multilingual de Whisper.
- Sin streaming: la model card indica streaming: false, por lo que no es adecuado para transcripción en tiempo real continua sin un mecanismo externo de chunking.
- Sin traducción ni detección de idioma: translate: false y lang_detect: false limitan su uso a transcripción monolingüe en inglés.
- Riesgo de alucinación en clips cortos o con ruido: la propia model card advierte que las diferencias de WER entre ejecuciones se deben principalmente a "short-clip hallucination outcomes at the noise floor".
- Sesgos del modelo base: al entrenarse con 680.000 horas de datos de supervisión débil, puede heredar sesgos de representación de acentos, géneros y dialectos presentes en el corpus original; la model card no detalla la composición del dataset.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio; el modelo base es de OpenAI y su model card es la fuente autoritativa.
- Repositorio con 0 descargas y 0 likes: la conversión concreta de ghostwriter-app no tiene validación comunitaria; la model card referencia los ficheros del repositorio handy-computer, lo que sugiere que esta réplica puede no ser la fuente canónica.
- Sin datos de benchmarks para GPU NVIDIA: no se han publicado cifras de RTF en CUDA en la información disponible.
- Fecha de creación futura (2026-12-11): el repositorio muestra una fecha de creación posterior a la actual, lo que puede indicar un error de metadatos o una fecha programada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-medium.en-gguf
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Commit del modelo base: https://huggingface.co/openai/whisper-medium.en/commit/2e98eb6
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/whisper-medium.en.md
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Repositorio de GGUF de referencia (handy-computer): https://huggingface.co/handy-computer/whisper-medium.en-gguf
- Licencia: https://huggingface.co/handy-computer/whisper-medium.en-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/whisper-medium.en-gguf/blob/main/NOTICE
