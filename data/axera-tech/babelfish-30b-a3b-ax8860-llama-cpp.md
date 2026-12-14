# AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp

## Resumen

Babelfish-30B-A3B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo de traduccion simultanea de voz Babelfish-30B-A3B (desarrollado por Timekettle) sobre la NPU Axera AX8860 de cuatro nucleos mediante `llama.cpp` con el backend `ggml-axera`. El modelo base, Babelfish-SimulST, es un modelo multimodal audio-texto orientado a traduccion simultanea bidireccional ingles-chino, construido sobre una arquitectura Qwen3-Omni con un transformer MoE de 48 capas y 128 expertos (top-8), complementado por un codificador de audio Whisper-Conv de 32 capas.

Este repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es una conversión y cuantizacion del modelo original a formato NVFP4 (con tensores `.scale` asociados) para que el backend `ggml-axera` pueda cargarlo en la NPU, junto con los kernels `.axmodel` compilados, binarios estaticos de `llama.cpp` y scripts de ejecucion. El repositorio incluye unicamente los pesos del modelo de lenguaje (17,4 GB); el codificador de audio (`mmproj`, 1,3 GB en F16) debe descargarse sin modificar desde el repositorio oficial de Timekettle.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de aproximadamente 30.500 millones de parametros totales con contexto de hasta 65.536 tokens en hardware de borde (edge) basado en NPU, con velocidades de decodificacion cercanas a 47 tokens por segundo y latencia de codificacion de audio de 32,6 ms para una muestra de 4,32 segundos. Es un caso practico de portabilidad de modelos multimodales grandes a aceleradores no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GQA, 48 capas, 128 expertos, top-8) + codificador de audio Whisper-Conv de 32 capas |
| Parametros totales | 30.532.665.537 (segun metadatos del Hub) |
| Parametros activos | no disponible (top-8 sobre 128 expertos; el numero exacto de parametros activos no se detalla) |
| Longitud de contexto | 65.536 tokens (por defecto 16.384; KV cache BF16 paginada de 256 tokens) |
| Tipos de cuantizacion | NVFP4 (pesos del LM, con tensores `.scale`); F16 para el `mmproj` de audio |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (NVFP4 para el LM; F16 para el `mmproj`), mas kernels `.axmodel` |

## Arquitectura y entrenamiento

El modelo base Babelfish-SimulST combina un transformer decoder de tipo MoE con 48 capas, atencion GQA y 128 expertos con enrutamiento top-8, junto con un codificador de audio Whisper-Conv de 32 capas que transforma la senal de voz en tokens de audio consumibles por el decoder. Esta estructura sigue el linaje de Qwen3-Omni, segun indican las etiquetas del repositorio. El contexto maximo soportado es de 65.536 tokens, con una KV cache BF16 paginada en bloques de 256 tokens que se asigna segun el parametro `-c`.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card oficial de Timekettle. La innovacion tecnica destacable de este repositorio es la conversion de los pesos FP16 originales a NVFP4 con tensores de escala, junto con la compilacion de tres kernels especificos para la NPU AX8860: un kernel de codificacion de audio (`babelfish_audio_enc.axmodel`, 3,9 MB), un kernel de prefill MoE reutilizado de 4096 filas (`babelfish_prefill4096.axmodel`, 37 MB) y un kernel fusionado de decode MoE mas LM Head (`babelfish_decode1.axmodel`, 25 MB). Los binarios de `llama.cpp` (`llama-mtmd-cli`, `llama-server`, `llama-completion`) estan compilados estaticamente con `-DBUILD_SHARED_LIBS=OFF` y `strip`, sin dependencias de `.so` personalizadas.

## Capacidades

- Traduccion simultanea de voz bidireccional ingles-chino (speech-to-text), con ejemplos oficiales de traduccion EN→ZH y ZH→EN.
- Comprension de audio multimodal: procesa archivos WAV y genera texto traducido o descriptivo a partir de la senal de voz.
- Generacion de texto puro sin necesidad del `mmproj` de audio, mediante `llama-completion` o el modo texto de `run.sh`.
- Conversacion multi-turno con contexto largo de hasta 65.536 tokens.
- Servicio HTTP compatible con la API de OpenAI (`/v1/chat/completions`), incluyendo mensajes con contenido multimodal `input_audio` en base64 y formato WAV.
- Ejecucion en modo CLI offline y en modo servidor.
- Soporte de temperatura configurable (los ejemplos usan `--temp 0` para traduccion determinista).
- Capacidad de razonamiento y generacion de texto heredada del modelo base Qwen3-Omni, aunque no se documentan modos de pensamiento explicitos ni etiquetas think en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Traduccion simultanea en dispositivos de borde: el modelo traduce voz EN↔ZH en tiempo real sobre una NPU AX8860 con 47,59 tokens/s de decodificacion, adecuado para auriculares, interpretes de bolsillo o dispositivos de reunion sin conexion a la nube.
- Subtitulado automatico multilingue: la combinacion de codificacion de audio rapida (32,6 ms para 4,32 s de audio) y decodificacion sostenida permite generar subtitulos traducidos con baja latencia en retransmisiones o videoconferencias.
- Asistentes de voz embebidos: al exponer un servidor compatible con OpenAI, se puede integrar en pipelines existentes de agentes conversacionales que ya consumen la API de OpenAI, sustituyendo el endpoint por el dispositivo local.
- Traduccion de documentales y contenido audiovisual: los ejemplos `en_birds.wav` y `zh_birds_and_dinosaurs.wav` muestran su uso para transcribir y traducir narraciones divulgativas, extensible a catalogos de audio.
- Procesamiento por lotes de grabaciones: mediante `llama-mtmd-cli` se pueden traducir archivos WAV de forma offline en entornos sin conectividad, con contexto de hasta 65.536 tokens para conversaciones largas.
- Prototipado de investigacion en traduccion de voz: el repositorio facilita reproducir experimentos de SimulST en hardware no GPU, comparando latencia y calidad frente a despliegues en A100 o H100.
- Atencion al cliente bilingue en kioscos o terminales: el modelo puede gestionar conversaciones multi-turno EN/ZH con contexto largo, aunque su licencia Apache-2.0 y su naturaleza de traduccion lo orientan mas a interpretacion que a dialogo libre.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de despliegue en la NPU AX8860, no benchmarks academicos de calidad (MMLU, HumanEval, GSM8K, etc.):

| Escenario | Configuracion | Rendimiento medido |
|---|---|---|
| Codificador de audio (`audio.enc`) | WAV de 4,32 s (`en_birds.wav`, 65 tokens), 4 nucleos NPU | 32,6 ms (NPU) |
| Decodificacion de texto (`llama-server`) | `-ngl 99 -c 16384 --temp 0` | 47,59 tokens/s (21,01 ms/token) |
| Decodificacion multimodal audio-traduccion | `en_birds.wav` + prompt de 80 tokens, `-ngl 99 -c 16384` | 45,55 tokens/s (21,96 ms/token) |
| Carga de los 3 kernels `.axmodel` | `audio.enc` + `prefill` + `decode` | 1,13 s |
| Arranque en frio del servicio | 17,4 GB NVFP4 + 1,3 GB F16 mmproj | ~27 s |
| Contexto maximo | KV cache BF16 paginada de 256 tokens | 65.536 tokens (por defecto 16.384) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU de traduccion, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/CMM estimada: el repositorio indica que se recomienda un CMM (memoria gestionada por la NPU) disponible de al menos 24 GiB; el consumo crece con el contexto `-c` configurado.
- Hardware objetivo: Axera AX8860 con 4 nucleos NPU y DDR de 8533 MT/s; el runtime ocupa los 4 nucleos en exclusiva.
- Software: AX8860 Linux SDK V0.9.0 o superior (verificable con `cat /proc/ax_proc/version`).
- GPU de consumo: no aplica; este paquete esta compilado exclusivamente para la NPU AX8860 y no se distribuye con soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: `llama-mtmd-cli` (CLI multimodal), `llama-server` (servidor HTTP compatible con OpenAI) y `llama-completion` (texto puro), todos estaticos y sin `.so` personalizadas.
- Latencia y throughput: 21,01 ms/token en decodificacion de texto y 21,96 ms/token en decodificacion multimodal; 32,6 ms por codificacion de audio de 4,32 s; 1,13 s de carga de kernels; ~27 s de arranque en frio.
- Almacenamiento: 17,4 GB para el GGUF NVFP4 mas 1,3 GB del `mmproj` F16, ademas de los binarios y kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Babelfish-30B-A3B (este paquete, AX8860) | 30.532.665.537 totales | 65.536 | en, zh | Apache-2.0 | GGUF NVFP4 + kernels `.axmodel` para NPU AX8860 |
| Babelfish-SimulST (original de Timekettle) | 30B-A3B (misma base) | 65.536 | en, zh | Apache-2.0 | Pesos FP16 y GGUF F16 para GPU/CPU |
| Qwen3-Omni (familia base) | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | no disponible en la informacion |

La comparacion con alternativas de la misma categoria (modelos de traduccion de voz simultanea) no esta disponible en la informacion proporcionada; solo se conocen los datos del modelo base y su linaje Qwen3-Omni.

## Limitaciones y advertencias

- El runtime ocupa en exclusiva los 4 nucleos NPU del AX8860; no se pueden ejecutar otras tareas NPU en paralelo.
- Solo soporta ingles y chino; no se documentan otros idiomas.
- El repositorio no incluye el `mmproj` de audio; hay que descargarlo del repositorio oficial de Timekettle, lo que anade un paso y un punto de fallo en el despliegue.
- El consumo de CMM crece con el contexto configurado; con `-c` alto puede superar la memoria disponible en la placa y provocar fallos.
- No se han publicado benchmarks de calidad (BLEU, MMLU, etc.) en la informacion disponible, por lo que no se puede evaluar la fidelidad de la traduccion frente a alternativas.
- Riesgo de alucinacion y de errores de traduccion inherente a los modelos generativos, especialmente en audio con ruido, acentos o vocabulario tecnico.
- El modelo esta pensado para traduccion de voz; su uso como chatbot general no esta validado en la documentacion.
- Aunque la licencia es Apache-2.0, conviene revisar el NOTICE y las condiciones del modelo base original para uso comercial en produccion.
- Los binarios estan compilados estaticamente para el SDK AX8860 V0.9.0 o superior; versiones anteriores del SDK pueden no ser compatibles.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Babelfish-30B-A3B-AX8860-llama.cpp
- Modelo base oficial: https://huggingface.co/timekettle/Babelfish-SimulST
- Descarga directa del `mmproj` F16: https://huggingface.co/timekettle/Babelfish-SimulST/blob/main/Babelfish-30B-A3B-GGUF/mmproj-Babelfish-30B-A3B-F16.gguf
- Repositorio alternativo citado en la model card para descarga: https://huggingface.co/UOPiceman/Babelfish-30B-A3B-AX8860-llama.cpp
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
