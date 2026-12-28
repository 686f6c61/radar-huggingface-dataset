# avion23/cohere-transcribe-2.0-ane

## Resumen

Cohere Transcribe 2.0 ANE es una conversión a CoreML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario avion23 y optimizada para ejecutarse íntegramente en la Apple Neural Engine (ANE) de dispositivos macOS e iOS. El modelo original tiene 2.0B parámetros y combina un encoder FastConformer de 48 capas con un decoder autorregresivo GQA de 8 capas; esta versión lo divide en seis etapas CoreML de 8 capas cada una y cuantiza el encoder con GPTQ `w4_linear` (int4) mientras el decoder usa `Q4_b64`/`Matrix4` en CPU.

El objetivo es la dictación y transcripción local en el dispositivo, sin depender de la nube ni de GPU, con verificación SHA-256 del bundle de 33 ficheros (1.099,10 MiB) y soporte para 14 idiomas, entre ellos español, inglés, alemán, francés, italiano, portugués, árabe, chino, japonés, coreano, neerlandés, polaco, vietnamita y griego. Es relevante porque demuestra que un ASR de 2.0B puede correr en un iPhone 14 Pro Max con una latencia de inferencia en caliente de 108,97–111,97 ms para un audio de 5,855 s (RTFx de 52,29x–53,73x), con un impacto de memoria de 66,67 MB en pico y WER OpenASR de 3,610 % en el conjunto multilingüe de 70+8 clips, cercano al 3,28 % del modelo original en FP32.

El repo ocupa 12,1 GB en Hugging Face, aunque el bundle activo descargado por el cliente es de 1.099,10 MiB; la licencia Apache-2.0 se mantiene idéntica a la del checkpoint upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 48 capas divididas en 6 etapas CoreML de 8 capas) + decoder autorregresivo GQA de 8 capas |
| Parametros totales | 2.0B (modelo base CohereLabs/cohere-transcribe-2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder configurado con T=112; la duración máxima de audio no se indica) |
| Tipos de cuantizacion | Encoder: int4 `w4_linear` GPTQ (376 ops) + FP16 guard (8 ops). Decoder: `Q4_b64`/`Matrix4` y `Matrix8` para `lm_head`, con overrides F32 para tokens especiales/idioma |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML `.mlmodelc` (encoder) + `cpu_head.safetensors` (decoder, 96,82 MiB) + `bundle_manifest.json` v1 con SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder propio de ASR: un FastConformer de 48 capas procesa el audio de entrada (PCM a 16 kHz con log-mel de ventana 512 y FFT) y produce representaciones que alimenta a un decoder autorregresivo con atención de grupo (GQA) de 8 capas. En esta conversión CoreML el encoder se parte en seis etapas `.mlmodelc` (`encoder_s0_t112` a `encoder_s5_t112`), cada una con 8 capas y todas compiladas para ejecutarse en ANE al 100 % (3.397 de 3.397 operaciones en ANE, 0 % en GPU). Las capas lineales del encoder están cuantizadas a int4 con GPTQ en modo `w4_linear` por canal simétrico, técnica que reduce el error cuadrático medio de Hessian un factor de 6,54x frente a RTN (0,002769 vs. 0,018098, ratio 0,153) sin penalización de tamaño ni de compilación. El decoder se ejecuta en CPU con `Q4_b64`.

Los detalles del corpus de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La model card no menciona innovaciones de decodificación especulativa ni atención lineal; la única innovación destacable es la cuantización GPTQ aplicada al encoder para ANE y el esquema de verificación SHA-256 por fichero del bundle.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con preservación de diacríticos específicos por idioma (normalizador OpenASR).
- Transcripción en streaming o por clips: el bundle consume audio PCM de 16 kHz y devuelve texto; el decoder genera a 421,6–445,5 tok/s en iPhone 14 Pro Max.
- Puntuación alineada (Aligned Punct F1 de 84,94 %–86,30 %) y reformulación de preguntas (Question F1 de 87,19 %–90,45 %).
- Detección de segmentos no verbales/silencio: 0 palabras no-speech en 10 clips de prueba.
- Funcionamiento 100 % en el dispositivo sin conexión a red ni GPU.
- Integración con las apps `ane-dictate` para macOS y la app complementaria para iOS.
- Verificación de integridad del modelo mediante manifiesto SHA-256 por fichero antes de la carga atómica.

## Casos de uso

- Dictado por voz en macOS: la app `ane-dictate` descarga el bundle (`ane-dictate download --model cohere`), verifica SHA-256 y transcribe en local con latencia en caliente de ~110 ms para clips de 5,8 s; adecuado para entornos sin conectividad o con requisitos de privacidad estrictos.
- Transcripción en iOS en primer plano: la app complementaria permite dictar notas, mensajes o documentos con 14 idiomas y 66,67 MB de footprint en pico, sin salir del sandbox del dispositivo.
- Subtitulado de audio grabado en el propio dispositivo: el decoder con `Matrix8` en `lm_head` genera tokens a ~430 tok/s, suficiente para subtitular clips cortos con latencia interactiva.
- Pipelines de accesibilidad: conversión de voz a texto en tiempo real para usuarios con dificultades motrices, ejecutando el encoder en ANE y manteniendo el consumo de CPU del decoder por debajo del presupuesto térmico.
- Reuniones y notas de campo sin nube: la combinación de 14 idiomas y la detección de non-speech permiten transcribir grabaciones multilingües sin filtrar audio a terceros.
- Integración en apps de terceros en macOS/iOS mediante el manifiesto v1 y el bundle de 33 ficheros, con compilación en frío de 19,96 s y carga en caliente de 152,8 ms para inicializar el pipeline bajo demanda.
- Evaluación de robustez en ruido: el bundle reporta WER OpenASR de 3,843 % en el barrido SNR de 69 clips, útil para validar calidad en condiciones acústicas degradadas antes de desplegar.

## Benchmarks y rendimiento

Los datos proceden de las mediciones del propio autor (2026-12) sobre `CohereLabs/cohere-transcribe-2.0` en FP32 y sobre versiones cuantizadas previas (RTN `cand_minfp16`) y actuales (`w4_linear` GPTQ).

| Modelo | Conjunto (N palabras ref.) | Raw WER | Norm WER | OpenASR WER | Aligned Punct F1 | Question F1 |
|---|---|---:|---:|---:|---:|---:|
| Stock FP32 | 70+8 multilingüe + non-speech (N=1.219) | 3,41 % | 3,40 % | 3,28 % | 90,28 % | 96,97 % |
| Stock FP32 | 350 clips, 7 idiomas (N=5.970) | 3,87 % | 3,85 % | 3,719 % | 89,49 % | 93,98 % |
| `coreml_q4` RTN previo | 70+8 multilingüe (N=1.219) | 3,83 % | 3,82 % | 3,692 % | 87,67 % | 93,75 % |
| `coreml_q4` RTN previo | 350 clips, 7 idiomas (N=5.970) | 4,40 % | 4,39 % | 4,255 % | 86,90 % | 91,25 % |
| `coreml_q4` RTN previo | 69 clips SNR (N=1.301) | 6,15 % | 4,69 % | 4,689 % | 56,65 % | n/a |
| `coreml_q4` RTN previo | `locked_human` 2.918 clips (N=58.382) | 4,57 % | 4,46 % | 4,322 % | 84,70 % | 87,06 % |
| `coreml_q4` GPTQ actual | 70+8 multilingüe (N=1.219) | 3,75 % | 3,73 % | 3,610 % | 86,01 % | 90,32 % |
| `coreml_q4` GPTQ actual | 350 clips, 7 idiomas (N=5.970) | 4,45 % | 4,46 % | 4,322 % | 85,82 % | 90,45 % |
| `coreml_q4` GPTQ actual | 69 clips SNR (N=1.301) | 5,30 % | 3,84 % | 3,843 % | 56,00 % | n/a |
| `coreml_q4` GPTQ actual | `locked_human` 2.918 clips (N=58.382) | 4,53 % | 4,43 % | 4,303 % | 84,94 % | 87,19 % |
| `coreml_q4` GPTQ + `ane-dictate` f0f9c07 | 70+8 multilingüe (N=1.219) | 3,41 % | 3,40 % | 3,281 % | 86,30 % | 90,32 % |
| `coreml_q4` GPTQ + `ane-dictate` f0f9c07 | 350 clips, 7 idiomas (N=5.970) | 4,38 % | 4,39 % | 4,255 % | 85,89 % | 90,45 % |
| `coreml_q4` GPTQ + `ane-dictate` f0f9c07 | 69 clips SNR (N=1.301) | 5,30 % | 3,84 % | 3,843 % | 56,00 % | n/a |

Rendimiento en iPhone 14 Pro Max (A16, iOS 27.3.1):

| Métrica | Valor |
|---|---|
| Operaciones ANE | 3.397 / 3.397 (100 %), 0 % GPU |
| Carga en frío (compilación) | 19,96 s (19.956,4 ms; -3,83 s vs. RTN previo 23,79 s) |
| Carga en caliente | 152,8 ms |
| Inferencia en caliente (clip 5,855 s) | 108,97–111,97 ms totales (RTFx 52,29x–53,73x) |
| Encoder / decoder | 50,49–50,59 ms / 53,87–56,93 ms a 421,6–445,5 tok/s |
| Memoria (warm) | 46,39 MB tras carga; 66,67 MB en pico |
| Memoria (cold compile) | 58,11 MB tras carga; 77,60 MB en pico |
| Estabilidad | 0 crashes AneDictate* ni Jetsam kills en ejecuciones cold + warm |

No hay resultados de MMLU, HumanEval ni GSM8K porque el modelo es de ASR, no de lenguaje general.

## Requisitos de hardware

- Ejecución en Apple Silicon con Neural Engine: el bundle está diseñado para ANE; en iPhone 14 Pro Max (A16) ocupa 46,39 MB tras carga y 66,67 MB en pico.
- Bundle en disco: 1.099,10 MiB (33 ficheros del manifiesto v1) frente a los 12,1 GB totales del repositorio en Hugging Face.
- GPU dedicadas (A100, H100, RTX 4090, etc.): no aplica; el formato `.mlmodelc` está compilado exclusivamente para ANE y no se distribuye una versión CUDA/ROCm.
- Consumer GPU: no aplica; el despliegue es en macOS/iOS sobre Apple Silicon.
- Opciones de despliegue: `ane-dictate` (macOS), app complementaria en iOS y carga directa de `.mlmodelc` con CoreML. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga en caliente de 152,8 ms, inferencia de 108,97–111,97 ms por clip de 5,855 s (RTFx ~52–54x) y generación de 421,6–445,5 tok/s en el decoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ANE (este) | 2.0B | no disponible (T=112) | 14 | Apache-2.0 | CoreML / ANE (macOS, iOS) |
| CohereLabs/cohere-transcribe-2.0 (FP32 stock) | 2.0B | no disponible | 14 | Apache-2.0 | PyTorch/GPU o CPU |
| Whisper large-v3 (referencia habitual de ASR) | ~1.55B | 30 s de audio | ~99 | MIT | PyTorch, CTranslate2, faster-whisper, whisper.cpp |

La comparación cuantitativa con Whisper large-v3 no está disponible en la información proporcionada; el autor solo publica WER frente a su propio modelo base y frente a versiones RTN anteriores. En términos de plataforma, este modelo es el único de los tres que se distribuye como bundle CoreML/ANE verificado con SHA-256 para ejecución íntegra en dispositivo Apple.

## Limitaciones y advertencias

- Es un modelo de ASR, no de generación de texto general: no debe usarse para tareas de razonamiento, código o matemáticas.
- El repositorio ocupa 12,1 GB aunque el bundle activo mida 1.099,10 MiB; hay que descargar solo el subdirectorio `coreml_q4/` para evitar consumo innecesario de disco y ancho de banda.
- La compilación en frío en iPhone 14 Pro Max tarda 19,96 s; la primera ejecución tras instalar o actualizar el bundle no es interactiva.
- Solo está soportado en Apple Silicon con ANE; no hay variante para GPU NVIDIA/AMD ni para Linux/Windows en la información disponible.
- El decoder se ejecuta en CPU, por lo que el rendimiento depende del modelo concreto de chip Apple; las mediciones publicadas corresponden únicamente a iPhone 14 Pro Max (A16, iOS 27.3.1) y no cubren otros dispositivos.
- Los WER de los conjuntos de evaluación son muy variables según la condición acústica: en el barrido SNR de 69 clips el WER OpenASR sube a 3,843 % y el Punct F1 cae a 56,00 %, frente a 3,61 % y 86,01 % en el conjunto multilingüe limpio.
- No se documentan sesgos por idioma, acento o género en la model card; la evaluación multilingüe se limita a los conjuntos citados (70+8 clips, 350 clips en 7 idiomas, `locked_human` con 2.918 clips).
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de que la verificación SHA-256 es obligatoria: cargar ficheros que no coincidan con `coreml_q4/bundle_manifest.json` invalida la integridad del bundle.
- No hay soporte documentado de diarización de hablantes, timestamps por palabra ni traducción; la salida es texto plano con puntuación alineada.
- El campo `contexto` no se especifica; no debe asumirse una duración máxima de audio distinta de la que permita la configuración T=112 del encoder.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avion23/cohere-transcribe-2.0-ane
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Herramienta de exportación y cliente macOS: https://github.com/avion23/ane-dictate
- Paper citado en los tags: https://arxiv.org/abs/2509.14128 (OpenASR, v2, sección 6.1 para el normalizador de diacríticos)
- Manifiesto del bundle (ruta dentro del repo): `coreml_q4/bundle_manifest.json`
