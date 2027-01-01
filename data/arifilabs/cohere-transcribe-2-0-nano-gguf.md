# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere-Transcribe-2.0-Nano-GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, una arquitectura hibrida Conformer + Transformer desarrollada por Cohere Labs para transcripcion de audio en 14 idiomas. La publica ArifiLabs, que mantiene su propio runtime nativo en C++20/ggml denominado llama-voice.cpp (en proceso de reemplazo por el motor Vulkan "Sada"), y distribuye los pesos en cuantizaciones Q4_K, Q5_0 y Q8_0 con un total de unos 456 millones de parametros.

El modelo resuelve la transcripcion de voz a texto en entornos sin Python, con latencia baja y consumo de recursos reducido: en la cuantizacion Q5_0 (315 MiB) alcanza 177,4x tiempo real en modo batch con Vulkan y 78,7x tiempo real en CPU pura con Q4_K (273 MiB). Incluye mejoras de ingenieria como decodificacion streaming AlignAtt (reduccion de latencia del 37 %), alineamiento de palabras CTC disperso (reduccion del tiempo de alineamiento del 84,9 % y de 35,5 MiB de RSS) y batching dinamico nativo.

Su relevancia actual radica en que permite desplegar ASR multilingue en hardware modesto (CPU o iGPU) sin dependencias de Python, y en que el modelo base es Apache-2.0. Todas las cuantizaciones publicadas son ficheros GGUF con checksums SHA-256 verificados y probados contra llama-voice.cpp v0.7.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + Transformer (ASR) |
| Parametros totales | 455.944.695 (aproximadamente 456 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (273,4 MiB), Q5_0 (315,2 MiB), Q8_0 (467,1 MiB); el autor menciona tambien F16 (896 MiB) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (para llama-voice.cpp); el modelo base upstream en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR hibrido Conformer + Transformer de Cohere Labs distribuido originalmente en PyTorch/safetensors. ArifiLabs ha realizado la conversion a ggml/GGUF para su ejecucion en C++20 sin Python, manteniendo los pesos y el comportamiento del modelo original. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO, dado que se trata de un modelo discriminativo de transcripcion y no de un modelo generativo de lenguaje.

Las innovaciones tecnicas destacadas corresponden al lado de inferencia: decodificacion streaming con AlignAtt que reduce la latencia un 37 %, alineamiento de palabras CTC disperso que reduce el tiempo de alineamiento un 84,9 % y el RSS en 35,5 MiB, y batching dinamico nativo que permite alcanzar 177,4x tiempo real en Vulkan y 78,7x tiempo real en CPU con Q4_K. Se ha verificado contra llama-voice.cpp v0.7.3, con 64,5x tiempo real en modo single (49,3 ms para 3,18 s de audio, 0,0 % WER en la prueba indicada) y mejora del 15 % en single respecto a v0.7.2.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Transcripcion streaming de baja latencia mediante el decodificador AlignAtt.
- Alineamiento de palabras a nivel temporal mediante CTC disperso.
- Procesamiento en lote (batching dinamico) para mayor throughput.
- Ejecucion sin Python, en C++20 puro via llama-voice.cpp.
- Entrada en formatos de audio WAV, FLAC y MP3.
- Seleccion de idioma mediante el flag `--lang` en la CLI.
- Capacidad de complementarse con Whisper-Large-v3-Turbo-GGUF via `--lazy-whisper-stt` (0 MiB de VRAM en reposo) para idiomas fuera del conjunto de 14.

## Casos de uso

- Subtitulado y transcripcion en tiempo real en aplicaciones de escritorio: el modo streaming con AlignAtt y la latencia verificada de 49,3 ms para 3,18 s de audio permiten generar subtitulos con retardo minimo en equipos sin GPU dedicada.
- Dictado offline en herramientas de productividad: con Q4_K (273 MiB) y 39,5x tiempo real en single CPU, es viable integrar transcripcion local en editores de texto o suites de oficina sin servidor.
- Procesamiento por lotes de grabaciones de reuniones: el batching dinamico con 177,4x RT en Vulkan permite transcribir horas de audio en minutos en iGPU, para generar actas o indexar contenido.
- Enrutamiento de llamadas y atencion al cliente: la transcripcion multilingue en 14 idiomas y el bajo consumo permiten desplegar en dispositivos de borde un primer nivel de comprension de audio antes de enviar texto a un LLM.
- Sistemas de accesibilidad: transcripcion en C++ puro sin Python puede embeberse en aplicaciones nativas para personas con discapacidad auditiva, incluyendo escritorio y dispositivos empotrados.
- Investigacion en ASR multilingue: al ser un GGUF con checksums verificados y estar disponible en tres cuantizaciones, permite reproducir experimentos de WER y latencia en entornos controlados sin GPU.
- Pipelines de transcripcion para idiomas fuera del conjunto de 14: combinando `--lazy-whisper-stt` con Whisper-Large-v3-Turbo-GGUF se cubren idiomas adicionales sin cargar en memoria el segundo modelo cuando no se necesita.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento en la model card para llama-voice.cpp v0.7.3; no se han publicado resultados de benchmarks tipo MMLU/HumanEval/GSM8K (no aplicables a un modelo ASR).

| Medicion | Valor |
|---|---|
| Latencia single Vulkan (Q5_0) | 64,5x tiempo real (49,3 ms para 3,18 s) |
| WER en la prueba indicada | 0,0 % |
| Batching Vulkan (Q5_0) | 177,4x tiempo real |
| Single Vulkan (Q5_0) | 56,4x tiempo real |
| Batching CPU pura (Q4_K) | 78,7x tiempo real |
| Single CPU pura (Q4_K) | 39,5x tiempo real |
| Mejora single vs v0.7.2 | +15 % |
| Reduccion de latencia con AlignAtt | -37 % |
| Reduccion de tiempo de alineamiento CTC disperso | -84,9 % |
| Reduccion de RSS con alineamiento CTC disperso | -35,5 MiB |

## Requisitos de hardware

- Memoria recomendada: Q4_K (273,4 MiB), Q5_0 (315,2 MiB), Q8_0 (467,1 MiB); F16 referenciada en 896 MiB.
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor reporta rendimiento en Vulkan tanto en iGPU como en GPU dedicada; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer y en iGPUs modernas con Vulkan, dado el tamano inferior a 0,5 GiB en las cuantizaciones Q4_K/Q5_0/Q8_0.
- CPU: viable en CPU pura con Q4_K a 78,7x tiempo real en batch y 39,5x en single.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (CLI y runtime C++20), con motor futuro "Sada" (Vulkan) en desarrollo. No se mencionan vLLM, llama.cpp clasico, Ollama ni TGI.
- Latencia y throughput estimados: 49,3 ms para 3,18 s de audio en single Vulkan (Q5_0, 64,5x RT); 177,4x RT en batch Vulkan; 78,7x RT en batch CPU pura (Q4_K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-GGUF (Q5_0) | ~456 M | no disponible | 64,5x RT single / 177,4x RT batch (Vulkan) | Apache-2.0 | Hugging Face, C++20 sin Python |
| Cohere-Transcribe-2.0-GGUF (2B) | ~2 B (segun la model card) | no disponible | no disponible (descrita por el autor como mayor precision para dictado y reuniones) | Apache-2.0 (hereda del upstream) | Hugging Face, mismo runtime |
| Whisper-Large-v3-Turbo-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face, mismo runtime via `--lazy-whisper-stt` |
| Modelo base CohereLabs/cohere-transcribe-2.0-nano | ~456 M | no disponible | no disponible en esta informacion | Apache-2.0 | Hugging Face, safetensors/PyTorch |

## Limitaciones y advertencias

- La cobertura linguistica se limita a 14 idiomas; para el resto hay que recurrir a Whisper-Large-v3-Turbo-GGUF con `--lazy-whisper-stt`.
- La model card anuncia la depreciacion de llama-voice.cpp en favor de "Sada" (motor Vulkan en desarrollo). Este repositorio se mantendra como archivo historico; conviene planificar la migracion del runtime.
- Los benchmarks de rendimiento publicados (WER 0,0 %, 64,5x/177,4x RT) corresponden a una prueba concreta y no constituyen una evaluacion exhaustiva; no se han publicado tablas de WER por idioma ni por dominio.
- No se especifica el dividio del dataset de entrenamiento ni el tratamiento de sesgos; como modelo ASR hereda sesgos acusticos y linguisticos del upstream, no analizados en esta informacion.
- Riesgo de alucinacion y de transcripcion erronea en audio con ruido, solapamiento de hablantes o acentos no representados en el dataset de entrenamiento; no hay datos publicados al respecto.
- Dependencia del runtime propietario ArifiLabs en la implementacion actual (licencia del runtime MITNC-1.0; los pesos en si son Apache-2.0, pero conviene revisar los terminos del runtime antes de uso comercial).
- El modelo no dispone de puntuacion si el audio no la contiene, ni de identificacion de hablante (diarizacion) segun la informacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime C++20 llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
