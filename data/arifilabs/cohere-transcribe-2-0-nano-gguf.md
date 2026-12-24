# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen
Cohere-Transcribe-2.0-Nano-GGUF es una familia de conversiones a formato GGUF del modelo ASR CohereLabs/cohere-transcribe-2.0-nano, publicada por ArifiLabs para su uso en el runtime nativo en C++20 `llama-voice.cpp` basado en `ggml`. El modelo original es un sistema de reconocimiento automático del habla (speech-to-text) de arquitectura hibrida Conformer + Transformer, desarrollado por Cohere Labs y distribuido originalmente en PyTorch/safetensors bajo licencia Apache-2.0.

El artefacto aporta cuantizaciones nativas Q4_K (273,4 MiB), Q5_0 (315,2 MiB) y Q8_0 (467,1 MiB), pensadas para inferencia sin Python sobre CPU y GPU/iGPU via Vulkan. Incorpora dos innovaciones clave: decodificacion en streaming AlignAtt sin reentrenamiento y alineamiento de palabras mediante CTC disperso (reduccion del tiempo de alineamiento del 84,9% y del RSS en 35,5 MiB). Segun la model card, alcanza 64,5x tiempo real en modo single y 177,4x en modo batch sobre Vulkan con `llama-voice.cpp v0.7.3`.

Es relevante ahora porque cubre 14 idiomas (incluido espanol) con un modelo de menos de 500 millones de parametros, lo que lo hace apto para transcripcion en tiempo real en hardware de consumo, sin dependencias de Python ni de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + Transformer (ASR, segun la model card) |
| Parametros totales | 455.944.695 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, Q8_0 (y F16 en la documentacion de referencia) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14) |
| Licencia | Apache-2.0 (pesos); runtime de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo subyacente es un sistema ASR hibrido Conformer + Transformer: el bloque Conformer combina convoluciones y mecanismo de atencion en la codificacion de la senal de audio, y un decodificador Transformer genera la transcripcion. Esta topologia es habitual en reconocimiento del habla por su capacidad de capturar tanto dependencias locales (convolucionales) como de largo alcance (atencion). Los detalles concretos de datos de entrenamiento, numero de tokens y composicion del dataset no estan disponibles en la informacion proporcionada.

La conversion a GGUF realizada por ArifiLabs se centra en el runtime nativo `llama-voice.cpp` (C++20 sobre `ggml`) y anade dos optimizaciones tecnicas descritas en la model card: decodificacion AlignAtt en streaming sin entrenamiento adicional, que reduce la latencia un 37%, y alineamiento de palabras mediante CTC disperso, que reduce el tiempo de alineamiento un 84,9% y el RSS en 35,5 MiB. Se gestiona el batching dinamico de forma nativa, con mediciones de 177,4x tiempo real en Vulkan y 78,7x en CPU. El runtime incluye soporte para etiquetas think segun documentacion generica, aunque no se detalla su aplicacion concreta en la transcripcion.

## Capacidades
- Transcripcion automatica de voz a texto en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Procesamiento de audio en formatos WAV, FLAC y MP3 desde linea de comandos sin Python.
- Modo streaming con decodificacion AlignAtt, orientado a transcripcion en tiempo real de baja latencia.
- Alineamiento temporal a nivel de palabra mediante CTC disperso.
- Ejecucion en CPU puro, GPU e iGPU (Vulkan).
- Batching dinamico nativo en el runtime `llama-voice.cpp`.
- Soporte de transcripcion multilingue con seleccion de idioma por parametro (`--lang`).
- Uso combinado con Whisper-Large-v3-Turbo GGUF mediante `--lazy-whisper-stt` para idiomas fuera de los 14 cubiertos, con 0 MiB de VRAM en reposo.

## Casos de uso
- Transcripcion en tiempo real de reuniones o llamadas: el modelo puede procesar audio en streaming con AlignAtt reduciendo la latencia un 37%, adecuado para subtitulado en directo de videoconferencias multilingues.
- Dictado automatico en escritorio: con la variante Q5_0 (315,2 MiB) y soporte de iGPU via Vulkan, se integra en aplicaciones locales ligeras de dictado sin dependencia de servicios en la nube.
- Atencion al cliente automatizada por voz: transcripcion en espanol y otros 13 idiomas con baja huella de memoria (273-315 MiB), apta para entornos con multiples instancias concurrentes en un servidor modesto.
- Procesamiento por lotes de archivos de audio: el batching dinamico nativo (177,4x tiempo real en Vulkan) permite transcribir grandes volumenes de grabaciones archivadas en un tiempo reducido.
- Subtitulacion de contenido audiovisual: el alineamiento a nivel de palabra mediante CTC disperso facilita la generacion de subtitulos sincronizados para videos en los 14 idiomas soportados.
- Transcripcion en dispositivos de borde: la variante Q4_K (273,4 MiB) permite ejecutar ASR en equipos sin GPU y con poca RAM (78,7x RT en modo batch en CPU puro).
- Integracion en pipelines de procesamiento de audio en C++: el runtime `llama-voice.cpp` (C++20/ggml) permite embebir la transcripcion directamente en aplicaciones nativas sin necesidad de Python ni de instalar PyTorch.

## Benchmarks y rendimiento
Los datos disponibles se centran en metricas de rendimiento del runtime, no en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) que no aplican a un modelo ASR. La model card reporta los siguientes resultados:

| Metrica | Valor |
|---|---|
| Throughput single Vulkan (Q5_0, `v0.7.3`) | 64,5x tiempo real (49,3 ms / 3,18 s de audio) |
| Throughput batch Vulkan (Q5_0) | 177,4x tiempo real |
| Throughput single vulkan (variante general) | 56,4x tiempo real |
| Throughput batch CPU puro (Q4_K) | 78,7x tiempo real |
| Throughput single CPU puro (Q4_K) | 39,5x tiempo real |
| WER (test de referencia) | 0,0% |
| Reduccion de latencia AlignAtt | -37% |
| Reduccion de tiempo de alineamiento (CTC disperso) | -84,9% |
| Reduccion de RSS (CTC disperso) | -35,5 MiB |
| Mejora de single frente a v0.7.2 | +15% |

No se han publicado resultados de benchmarks academicos (WER por idioma o comparativas estandarizadas con Whisper) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: entre 273,4 MiB (Q4_K) y 467,1 MiB (Q8_0) para los pesos; con KV cache en F16, la variante Q5_0 ocupa 315,2 MiB.
- Cabe en GPU de consumo: si, incluso en equipos sin GPU dedicada. Q4_K esta disenado para CPU puro; Q5_0 es la opcion recomendada por defecto para GPU e iGPU con Vulkan.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); las mediciones reportadas usan Vulkan en iGPU/GPU generica.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20/ggml), con CLI `llama-voice-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 49,3 ms por 3,18 s de audio en modo single Vulkan (64,5x RT); 177,4x RT en batch.
- Requisitos extra: descarga mediante `llama-voice-cli --download cohere-nano --models-dir models`; checksums SHA-256 publicados en SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-GGUF | 455,9 M | No disponible | 64,5x RT single / 177,4x RT batch Vulkan; 0,0% WER en test | Apache-2.0 (pesos) | Hugging Face (ArifiLabs) |
| Cohere-Transcribe-2.0-GGUF (2B) | No disponible (2B aprox.) | No disponible | Recomendado por el autor para maxima precision offline | Apache-2.0 (heredada del original) | Hugging Face (coleccion Local Voice AI) |
| Whisper-Large-v3-Turbo-GGUF | No disponible | No disponible | Usado como complemento para idiomas fuera de los 14 cubiertos | No disponible en la informacion | Coleccion Local Voice AI |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks comparativos con otras alternativas ASR abiertas.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: en modelos ASR puede aparecer en audio con ruido o silencios largos; no se cuantifica en la documentacion.
- Limitaciones de idioma: el modelo original cubre unicamente 14 idiomas; para el resto se recomienda combinar con Whisper-Large-v3-Turbo-GGUF mediante `--lazy-whisper-stt`.
- Dependencia de runtime: los GGUF estan pensados para `llama-voice.cpp v0.7.3`; otros runtimes basados en GGUF (llama.cpp, Ollama) no se mencionan como compatibles.
- Licencia: los pesos heredan Apache-2.0 del modelo original, pero el runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0; verificar las condiciones de esta licencia antes de uso comercial en produccion.
- Precaucion sobre cuantizacion: las variantes Q4_K y Q5_0 estan optimizadas para velocidad, no necesariamente para maxima precision; la model card sugiere que el modelo 2B es preferible para dictado offline o reuniones con requisitos de exactitud altos.
- Mediciones de rendimiento: los datos (64,5x RT, 177,4x RT, 0,0% WER) proceden de tests propios del autor en un audio concreto; no son resultados generalizables a todos los dominios ni condiciones de ruido.

## Enlaces
- Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Demo interactivo en HF: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del proyecto: https://arifilabs.com/llama-voice-cpp/
