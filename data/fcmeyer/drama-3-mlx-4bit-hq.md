# fcmeyer/drama-3-MLX-4bit-HQ

## Resumen

drama-3-MLX-4bit-HQ es una conversión no oficial a MLX del modelo de síntesis de voz fishaudio/drama-3, realizada por el usuario fcmeyer para su ejecución en Apple Silicon. El modelo original lo desarrolla Fish Audio y emplea una arquitectura de tipo MoE con cabezales de codebook residuales para la generación de audio, orientada a text-to-speech expresivo con control de hablantes y marcas de estilo. Esta versión cuantiza los expertos a 4 bits (afín, group size 64) manteniendo en bf16 la atención, DeltaNet, el router, los expertos compartidos, la torre, los cabezales y los embeddings.

La relevancia de esta ficha radica en que permite ejecutar un TTS de gran tamaño en hardware de consumo de Apple sin bifurcar la librería mlx-audio, a cambio de un compromiso medible en fidelidad frente al modelo bf16. El autor publica un harness reproducible con métricas de divergencia KL, top-1, tasa de fallos, WER/CER, memoria pico y factor de tiempo real (RTF) sobre 500 clips, lo que permite comparar cuantizaciones con rigor estadístico.

El repositorio ocupa 26,1 GB (24,5 GB de pesos más 1,6 GB de codec), requiere un Mac de 64 GB o más para funcionar con holgura y alcanza 2,3× tiempo real en un M5 Max. La licencia es la Fish Audio Community License v1.0, no una licencia de código abierto estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención, DeltaNet y cabezales de codebook residuales (arquitectura drama-3 de Fish Audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 4-bit affine (group size 64); atención, DeltaNet, router, expertos compartidos, torre, cabezales y embeddings en bf16 |
| Idiomas soportados | Evaluado en inglés, español, alemán, francés, chino y japonés (según el harness); lista oficial de idiomas no disponible |
| Licencia | fish-audio-community-license-v1.0 |
| Formato de pesos | MLX (safetensors), librería mlx-audio |
| Tamano en disco | 24,5 GB de pesos + 1,6 GB de codec (26,1 GB de repo) |
| Frecuencia de muestreo | 44.100 Hz |
| Modelo base | fishaudio/drama-3 (revision e0a9218) |

## Arquitectura y entrenamiento

El modelo base drama-3 de Fish Audio combina mecanismos de atención con capas DeltaNet y una estructura de mezcla de expertos (MoE), según se deduce de la receta de cuantización descrita por el autor, que distingue explícitamente entre expertos, router y expertos compartidos. La generación de audio se organiza en un token semántico principal más nueve cabezales de codebook residual, lo que explica las métricas separadas de "Main KL" y "Head KL" empleadas en la evaluación. El codec de audio ocupa 1,6 GB adicionales y opera a 44,1 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La conversión a MLX no reentrena pesos: únicamente cuantiza los expertos a 4 bits y conserva el resto de componentes en bf16, buscando un equilibrio entre tamaño y fidelidad. El autor señala que el MLX bf16 de referencia coincide con el original PyTorch FP8 en aproximadamente un 86 % de top-1 semántico, dato que contextualiza la cadena de fidelidad desde el modelo original hasta esta cuantización.

## Capacidades

- Síntesis de voz (text-to-speech) expresiva a partir de texto, con salida a 44,1 kHz.
- Diálogo multi-hablante mediante etiquetas de hablante del tipo `speaker:0`, `speaker:1`.
- Control de estilo y prosodia mediante marcas entre corchetes, por ejemplo `[whispering]`.
- Generación sin voz de referencia (texto a voz directo); la clonación de voz no ha sido evaluada en este repositorio.
- Soporte multilingüe parcial: el harness de evaluación cubre inglés, español, alemán, francés, chino y japonés.
- Ejecución en Apple Silicon mediante mlx-audio sin fork, tanto por API Python como por línea de comandos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo de audio.

## Casos de uso

- Audiolibros y narración multi-personaje: las etiquetas de hablante permiten alternar voces en un mismo flujo de generación, y las marcas de estilo admiten matices como susurros o énfasis en pasajes concretos.
- Doblaje y localización de contenido: al cubrir inglés, español, alemán, francés, chino y japonés en las pruebas del autor, puede emplearse para generar pistas de voz en distintos idiomas desde un mismo guion.
- Prototipado de asistentes de voz en macOS: la integración con mlx-audio permite cargar el modelo desde Python en pocas líneas y escuchar resultados sin infraestructura de GPU dedicada.
- Generación de voces para videojuegos y demos interactivas: el control por marcas de estilo facilita producir variantes de una misma línea con distinta entonación sin reentrenar.
- Accesibilidad y lectura de contenido: conversión de artículos o documentos a audio en un equipo de sobremesa Apple, con 2,3× tiempo real en un M5 Max para clips de hasta 28 segundos.
- Evaluación comparativa de cuantizaciones: el harness público y las métricas KL/top-1/WER permiten a investigadores medir el impacto de distintas recetas de cuantización sobre un TTS MoE.
- Creación de contenido para pódcast: generación de segmentos de voz con cambios de hablante en un mismo clip, útil para maquetas previas a la locución real.

## Benchmarks y rendimiento

Resultados del harness del autor sobre 500 clips (100 prompts × 5 semillas), sampler T=1.0, top-p 0.9, top-k 30, en un M5 Max de 128 GB. La referencia es MLX bf16.

| Modelo | KL principal | Top-1 principal | KL cabezales | Fallos | WER/CER | Memoria pico (GB) | RTF |
|---|---|---|---|---|---|---|---|
| MLX bf16 (referencia) | 0.0000 | 100,0 % | 0.0000 | 20/500 (4,0 %) | 3,9 % | 84,9 | 2,01× |
| 8-bit expertos, resto bf16 | 0.0046 | 93,7 % | 0.0025 | 31/500 (6,2 %) | 4,8 % | 54,7 | 2,08× |
| 6-bit expertos, resto bf16 | 0.0062 | 92,6 % | 0.0032 | 36/500 (7,2 %) | 5,6 % | 46,6 | 2,03× |
| fcmeyer/drama-3-MLX-5bit | 0.0094 | 90,3 % | 0.0059 | 19/500 (3,8 %) | 3,3 % | 40,4 | 2,80× |
| Este repositorio (4-bit HQ) | 0.0190 | 86,7 % | 0.0082 | 23/500 (4,6 %) | 4,0 % | 38,6 | 2,26× |
| mlx-community/fish-audio-drama-3-4bit | 0.0204 | 86,3 % | 0.0101 | 22/500 (4,4 %) | 3,5 % | 36,3 | 3,02× |
| fcmeyer/drama-3-MLX-3bit-HQ | 0.0352 | 81,8 % | 0.0146 | 18/500 (3,6 %) | 3,1 % | 33,8 | 2,72× |
| Nav8ha/drama-3-mlx-mixed-3bit | 0.0660 | 75,4 % | 0.0271 | 15/500 (3,0 %) | 3,0 % | 32,2 | 3,11× |

Frente a mlx-community/fish-audio-drama-3-4bit, esta versión reduce la KL del codebook residual en torno a un 19 % (diferencia pareada 0,0018 [0,0016; 0,0020]) a cambio de 2,3 GB más de pesos y aproximadamente un 25 % menos de velocidad. La tasa de fallos y el WER son estadísticamente indistinguibles entre ambas. Casi todos los fallos, incluida la referencia bf16, son "stalls": el modelo pronuncia la primera línea y genera silencio en lugar de terminar.

## Requisitos de hardware

- VRAM/memoria unificada: 39 GB de pico medido en un M5 Max con clips de hasta 28 segundos; 38,6 GB de pico en el harness de 500 clips.
- Mac recomendado: 64 GB o más. En un Mac de 48 GB es necesario elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=42000`, válido hasta el siguiente reinicio, y cerrar antes otras aplicaciones grandes.
- GPU: diseñado para Apple Silicon (MLX); no se documenta soporte en GPU NVIDIA ni en CPU x86.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 64 GB o más; no en GPUs de consumo con VRAM dedicada de 24 GB o menos.
- Despliegue: mlx-audio (versión fijada a un commit concreto), tanto por API Python (`mlx_audio.tts.utils.load_model`) como por CLI (`python -m mlx_audio.tts.generate`).
- Rendimiento: 2,26× tiempo real (RTF) en M5 Max; 2,3× según la tabla resumen del autor.

## Comparativa con modelos similares

| Modelo | Cuantización | Memoria pico | KL principal | Top-1 | WER/CER | RTF | Licencia |
|---|---|---|---|---|---|---|---|
| Este repositorio | 4-bit expertos, resto bf16 | 38,6 GB | 0.0190 | 86,7 % | 4,0 % | 2,26× | Fish Audio Community v1.0 |
| mlx-community/fish-audio-drama-3-4bit | 4-bit expertos, resto 8-bit | 36,3 GB | 0.0204 | 86,3 % | 3,5 % | 3,02× | Fish Audio Community v1.0 |
| fcmeyer/drama-3-MLX-5bit | 5-bit expertos | 40,4 GB | 0.0094 | 90,3 % | 3,3 % | 2,80× | Fish Audio Community v1.0 |
| fcmeyer/drama-3-MLX-3bit-HQ | 3-bit expertos | 33,8 GB | 0.0352 | 81,8 % | 3,1 % | 2,72× | Fish Audio Community v1.0 |
| MLX bf16 (referencia) | bf16 | 84,9 GB | 0.0000 | 100,0 % | 3,9 % | 2,01× | Fish Audio Community v1.0 |

La comparativa se limita a variantes MLX del mismo modelo base; no se dispone de datos de benchmarks frente a otros sistemas TTS de la competencia.

## Limitaciones y advertencias

- Conversión no oficial: Fish Audio no ha revisado ni respaldado esta versión, por lo que no debe tratarse como una distribución canónica.
- Licencia restrictiva: la Fish Audio Community License v1.0 no es una licencia de código abierto estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Fidelidad degradada: la KL principal es 0.0190 frente a 0.0000 en bf16, con un top-1 del 86,7 %; la cuantización introduce divergencia audible en algunos casos.
- Fallos por "stall": aproximadamente un 4,6 % de los clips generados libremente no terminan correctamente, con silencio tras la primera línea; la referencia bf16 también presenta un 4,0 %, por lo que el problema no es exclusivo de la cuantización.
- Clonación de voz no evaluada: todas las métricas proceden de generación texto a voz sin voz de referencia.
- Idiomas: el harness cubre seis idiomas, pero no hay lista oficial de idiomas soportados ni evaluación sistemática por idioma.
- Riesgo de alucinación acústica: no se documenta control explícito sobre contenidos no presentes en el texto de entrada, más allá de las marcas de estilo.
- Sesgos: no se ha publicado ningún análisis de sesgos demográficos o de acento para este modelo.
- Requisitos de memoria estrictos: por debajo de 64 GB de memoria unificada es necesario modificar el límite del sistema, con riesgo de congelación o reinicio del equipo si se agota la memoria.
- Sin soporte documentado fuera de Apple Silicon: no hay rutas de despliegue en vLLM, llama.cpp, Ollama o TGI para esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fcmeyer/drama-3-MLX-4bit-HQ
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- Variante comunitaria 4-bit: https://huggingface.co/mlx-community/fish-audio-drama-3-4bit
- Variante 5-bit del mismo autor: https://huggingface.co/fcmeyer/drama-3-MLX-5bit
- Variante 3-bit HQ del mismo autor: https://huggingface.co/fcmeyer/drama-3-MLX-3bit-HQ
- Variante mixta 3-bit: https://huggingface.co/Nav8ha/drama-3-mlx-mixed-3bit
