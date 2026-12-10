# ghostwriter-app/parakeet-tdt-1.1b-gguf

## Resumen

parakeet-tdt-1.1b-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-1.1b, desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai. El modelo original es una variante XXL de FastConformer con decodificador TDT (Token-and-Duration Transducer) y aproximadamente 1.100 millones de parámetros. Esta conversión, publicada por el usuario ghostwriter-app, empaqueta los pesos en GGUF para su uso con la librería transcribe.cpp, lo que permite ejecutar el modelo en CPU y GPU de forma local sin depender del ecosistema NeMo.

El modelo resuelve el problema de la transcripción de voz a texto offline en inglés, tomando audio WAV mono a 16 kHz y produciendo transcripciones en minúsculas con marcas de tiempo opcionales a nivel de token. No es un modelo de streaming ni traduce, y está limitado al inglés. Su relevancia actual radica en que ofrece una calidad de transcripción cercana al estado del arte (WER de 1,39 % en LibriSpeech test-clean) en un paquete cuantizado que ocupa desde 825 MB, lo que lo hace viable en hardware de consumo.

La arquitectura combina un encoder FastConformer-XL con un decodificador transducer TDT/RNNT de decodificación greedy sin modelo de lenguaje externo. El repositorio incluye seis niveles de cuantización (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) con degradación mínima del WER, lo que permite ajustar el equilibrio entre precisión y consumo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-XL + decodificador TDT/RNNT transducer |
| Parametros totales | 1.070.516.870 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline, no aplica ventana de tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 10,5 GB |
| Entrada de audio | WAV mono 16 kHz |
| Timestamps | a nivel de token (opcional) |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo es una variante XXL de FastConformer, un encoder basado en Conformer con atenciones eficientes que procesa espectrogramas de audio, acoplado a un decodificador transducer TDT (Token-and-Duration Transducer). TDT predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a RNN-T clásico. La decodificación es greedy, sin modelo de lenguaje externo ni rescoring, y produce marcas de tiempo a nivel de token.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El modelo original fue desarrollado conjuntamente por NVIDIA NeMo y Suno.ai, y esta conversión GGUF se portó desde el commit 53276c6 del repositorio upstream, fijado el 2026-05-10, y se validó numéricamente contra la referencia NeMo en el commit 42528dd de transcribe.cpp.

## Capacidades

- Transcripción de voz a texto offline en inglés, con salida en alfabeto inglés en minúsculas.
- Generación de marcas de tiempo a nivel de token (opcional).
- Procesamiento de audio WAV mono a 16 kHz como entrada.
- Decodificación greedy TDT/RNNT sin modelo de lenguaje externo.
- No soporta streaming: requiere el audio completo antes de transcribir.
- No traduce ni detecta idioma.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo multimodal generativo: no genera texto libre, solo transcribe audio.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones WAV en transcripciones con marcas de tiempo, útil para generar actas y buscar fragmentos por minuto. Su WER de 1,39 % en LibriSpeech test-clean lo hace adecuado para audio limpio de estudio o sala.
- Subtitulado de vídeo: las marcas de tiempo a nivel de token permiten alinear subtítulos con el audio, integrándose en pipelines de postproducción con ffmpeg para la conversión previa a 16 kHz mono.
- Dictado y notas de voz: con la cuantización Q4_K_M (825 MB) puede ejecutarse en portátiles sin GPU dedicada, ofreciendo transcripción local sin enviar audio a la nube.
- Archivado y búsqueda de audio: transcripción por lotes de grandes volúmenes de grabaciones para indexar y buscar por texto, aprovechando el rendimiento en CPU (RTF de 8,8 en Ryzen 4750U) y en Metal (RTF de 157,93 en M4 Max).
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos pregrabados en inglés.
- Análisis de llamadas y atención al cliente: transcripción de grabaciones de soporte para extraer texto y alimentar análisis posteriores, siempre que el audio esté en inglés y sea de calidad razonable.
- Investigación en ASR: base cuantizada para reproducir resultados y comparar variantes de cuantización con la referencia NeMo, con validación numérica documentada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (2.620 utterances) | WER F32 | 1,39 % |
| LibriSpeech test-clean | WER F16 | 1,39 % |
| LibriSpeech test-clean | WER Q8_0 | 1,38 % |
| LibriSpeech test-clean | WER Q6_K | 1,40 % |
| LibriSpeech test-clean | WER Q5_K_M | 1,39 % |
| LibriSpeech test-clean | WER Q4_K_M | 1,42 % |
| FLEURS en | WER Q8_0 | 4,24 % |
| Referencia NVIDIA (mismo split) | WER | 1,39 % |

Rendimiento (RTF, mayor es mejor):

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 18,18 |
| Apple M4 Max | Metal | 157,93 |
| AMD Ryzen 4750U | CPU | 8,80 |
| AMD Ryzen 4750U | Vulkan | 16,45 |

Las cifras de WER en LibriSpeech se obtuvieron con batch size 1 y sin timestamps. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada: F32 4,28 GB; F16 2,15 GB; Q8_0 1,27 GB; Q6_K 1,04 GB; Q5_K_M 936 MB; Q4_K_M 825 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; el modelo cabe holgadamente en GPUs de consumo como RTX 3060 en adelante, e incluso en iGPU con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, todas las cuantizaciones desde F16 hacia abajo caben en GPUs con 4 GB o más; Q4_K_M cabe en 1 GB.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake), con backend CPU, Metal y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF de 8,8 (CPU Ryzen 4750U), 16,45 (Vulkan Ryzen 4750U), 18,18 (CPU M4 Max) y 157,93 (Metal M4 Max); un RTF mayor implica transcripción más rápida que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt-1.1b-gguf | 1,07 B | WAV 16 kHz mono | 1,39 % (F32) | CC-BY-4.0 | GGUF |
| nvidia/parakeet-tdt-1.1b (original) | ~1,1 B | WAV 16 kHz mono | 1,39 % (reportado) | CC-BY-4.0 | NeMo |
| Whisper large-v3 | ~1,55 B | audio 16 kHz | no disponible en la informacion | MIT | safetensors, GGUF |
| Whisper large-v2 | ~1,55 B | audio 16 kHz | no disponible en la informacion | MIT | safetensors, GGUF |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe de tamaño similar); no se dispone de cifras de WER comparables en la información proporcionada para esos modelos. parakeet-tdt-1.1b se limita al inglés, mientras que Whisper es multilingüe.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas ni detección de idioma.
- No es streaming: requiere el audio completo y no puede transcribir en tiempo real por fragmentos.
- No traduce: la salida es únicamente transcripción en el idioma de entrada.
- Salida en minúsculas y alfabeto inglés: no preserva mayúsculas ni puntuación compleja según la model card.
- Riesgo de alucinación en audio ruidoso, con acentos no nativos o con solapamiento de hablantes; el WER de 4,24 % en FLEURS frente al 1,39 % en LibriSpeech refleja la sensibilidad a la calidad y dominio del audio.
- Requiere audio WAV mono a 16 kHz; es necesario convertir otros formatos con ffmpeg antes de la inferencia.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: validar la procedencia y reproducibilidad antes de usarlo en producción.
- El modelo base está fijado a un commit concreto (53276c6); cambios posteriores en upstream no se reflejan automáticamente.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/ghostwriter-app/parakeet-tdt-1.1b-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-1.1b
- Commit upstream fijado: https://huggingface.co/nvidia/parakeet-tdt-1.1b/commit/53276c6
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-tdt-1.1b.md
- Licencia: https://huggingface.co/handy-computer/parakeet-tdt-1.1b-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/parakeet-tdt-1.1b-gguf/blob/main/NOTICE
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentación NeMo ASR: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Suno.ai: https://www.suno.ai/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper Conformer (arXiv:2104.02821): https://arxiv.org/abs/2104.02821
