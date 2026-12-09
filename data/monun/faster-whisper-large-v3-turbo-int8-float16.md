# monun/faster-whisper-large-v3-turbo-int8-float16

## Resumen

Este repositorio contiene el checkpoint `openai/whisper-large-v3-turbo` convertido a formato CTranslate2 con cuantizacion `int8_float16`, publicado por el usuario monun. Whisper large-v3-turbo es la variante de OpenAI de su modelo de reconocimiento automatico del habla (ASR) en la que el decodificador se ha reducido de 32 a 4 capas y posteriormente se ha reentrenado, lo que rebaja de forma drastica el coste de inferencia manteniendo el codificador de large-v3. El resultado es un modelo multilingue de transcripcion de audio a texto que acepta audio a 16 kHz con 128 bins Mel.

La relevancia de esta publicacion concreta es operativa: el formato CTranslate2 con cuantizacion `int8_float16` permite ejecutar la transcripcion sin PyTorch, con un consumo de VRAM reducido y con un pipeline de inferencia por lotes (`BatchedInferencePipeline`) de faster-whisper. El autor documenta una prueba en una NVIDIA GeForce RTX 5090 sobre un clip en ingles de 11,0 segundos: carga del modelo en 0,799 s y transcripcion en 0,889 s, con `compute_type` `int8_float16` y sin acceso a red.

El repositorio es pequeno (0,8 GB) y esta pensado para despliegues offline: se descarga el directorio completo y se carga con `local_files_only=True`. La licencia declarada es MIT, heredada del checkpoint original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), decodificador podado de 32 a 4 capas y reentrenado |
| Parametros totales | no disponible (pesos cuantizados: 805.798.400 bytes en 159 tensores INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | `int8_float16` (INT8 por fila con escala float32 por fila de salida; 316 tensores adicionales en FP16) |
| Idiomas soportados | multilingue (el modelo base es multilingue; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), mas `tokenizer.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder para ASR entrenado con pares audio-texto a gran escala y disenado para transcripcion multilingue y traduccion al ingles. La variante turbo conserva el codificador de large-v3 pero reduce el decodificador de 32 a 4 capas, tras lo cual se afina el modelo completo; esto reduce el coste de decodificacion sin cambiar la interfaz de entrada (audio a 16 kHz, 128 bins Mel). Esta publicacion no entrena el modelo: parte de la revision fijada `41f01f3fe87f28c78e2fbf8b568835947dd65ed9` del checkpoint de OpenAI y la convierte con CTranslate2 4.7.1 y Transformers 4.57.6 mediante `ct2-transformers-converter --quantization int8_float16`.

La innovacion tecnica aqui es la cuantizacion y el empaquetado. El autor verifica que `model.bin` contiene 159 tensores INT8 (130 en el codificador, 29 en el decodificador), cada uno con una escala float32 por fila de salida y valores que alcanzan ±127 segun la cuantizacion absmax por fila. Ademas, cuantizar por separado la primera matriz de entrada del feed-forward de cada pila reproduce los 13.107.200 valores INT8 almacenados y sus escalas byte a byte, y se incluye un manifiesto `checksums.json` con digests SHA-256 y tamanos. El `model.safetensors` de origen tiene SHA-256 `542566a422ae4f3fd23f1ba11add198fca01bbf82e66e6a2857b3f608b1eb9d1`.

## Capacidades

- Transcripcion de audio a texto (ASR) multilingue con marcas de tiempo por segmento (`segment.start`, `segment.end`, `segment.text`).
- Inferencia por lotes de audio mediante `BatchedInferencePipeline` de faster-whisper (probado con `batch_size=32`).
- Ejecucion sin PyTorch: el runtime probado es `faster-whisper==1.2.1`, `ctranslate2==4.7.1` y `av==16.1.0` para decodificar ficheros de audio.
- Funcionamiento totalmente offline: carga con `local_files_only=True` y sin acceso a red.
- Traduccion de audio a ingles (capacidad heredada de Whisper; no verificada de forma especifica en esta publicacion).
- No se documentan tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion offline de reuniones y entrevistas: cargar el directorio en local y procesar ficheros de audio con `WhisperModel(..., local_files_only=True)`, util en entornos sin conectividad o con requisitos de confidencialidad.
- Subtitulado por lotes: usar `BatchedInferencePipeline` con `batch_size` alto para generar segmentos con marcas de tiempo sobre catalogos grandes de audio, aprovechando el decodificador reducido a 4 capas.
- Despliegue en GPU de consumo: el formato `int8_float16` y el peso de 0,8 GB permiten servir ASR en tarjetas de gama alta para consumo (el autor valida RTX 5090) sin el coste de VRAM de un checkpoint en FP16.
- Pipelines de transcripcion en produccion sin PyTorch: integrar CTranslate2 en servicios ligeros donde no se quiere arrastrar el stack de PyTorch, con `av` como unica dependencia de decodificacion.
- Procesamiento de audio en el borde o en contenedores pequenos: el tamano del repo y la ausencia de dependencia de PyTorch facilitan imagenes de contenedor reducidas para transcripcion por lotes.
- Verificacion de integridad en entornos regulados: usar `checksums.json` y los digests SHA-256 para auditar que los pesos desplegados coinciden con la release publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, etc.) en la informacion disponible. El unico dato de rendimiento medido es la prueba del autor en una NVIDIA GeForce RTX 5090 sobre el clip JFK de 11,0 segundos de faster-whisper v1.2.1:

| Metrica | Valor |
|---|---|
| Carga del modelo | 0,799 s |
| Transcripcion del clip (11,0 s de audio) | 0,889 s |
| Segmentos producidos | 1 (0,0 a 10,9 s) |
| `compute_type` reportado | `int8_float16` |
| Dispositivo reportado | `cuda` |
| Entorno | sin PyTorch, cache de Hugging Face vacia, solo interfaz loopback |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que el modelo se ejecuta con `int8_float16` en CUDA y el repositorio pesa 0,8 GB, por lo que el footprint de pesos es del orden de centenares de MB en INT8.
- GPU recomendadas: validado en NVIDIA GeForce RTX 5090; cualquier GPU CUDA compatible con CTranslate2 4.7.1 deberia servir, aunque no se documentan otras configuraciones.
- GPU de consumo: si, el autor lo ejecuta en una RTX 5090; no se confirman modelos inferiores.
- Opciones de despliegue: faster-whisper 1.2.1 con CTranslate2 4.7.1 (runtime probado); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 0,889 s para 11,0 s de audio en RTX 5090 con `batch_size=32`; no hay datos de throughput agregado ni de latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| monun/faster-whisper-large-v3-turbo-int8-float16 | no disponible (0,8 GB cuantizado) | ventana de audio de 30 s (Whisper) | CTranslate2 INT8/FP16 | MIT | Conversion cuantizada de large-v3-turbo |
| openai/whisper-large-v3-turbo | no disponible | ventana de audio de 30 s (Whisper) | safetensors | MIT | Checkpoint original en PyTorch |
| openai/whisper-large-v3 | no disponible | ventana de audio de 30 s (Whisper) | safetensors | MIT | Decodificador de 32 capas, mayor coste de decodificacion |

No se dispone de datos de rendimiento comparado (WER) en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (WER por idioma) para esta conversion; la cuantizacion INT8 puede degradar ligeramente la precision frente al checkpoint en FP16, aunque no se aportan mediciones.
- La lista concreta de idiomas soportados no esta disponible en la informacion proporcionada; el modelo base es multilingue, pero no se detalla cobertura ni calidad por idioma.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios largos o dominios muy especificos; no se documentan mitigaciones en esta publicacion.
- Sesgos conocidos: no documentados en la informacion disponible; se remite a la model card original de OpenAI.
- La ventana de procesamiento es la de Whisper (segmentos de 30 s); audios largos requieren troceado o el pipeline por lotes.
- El runtime probado es muy concreto (`faster-whisper==1.2.1`, `ctranslate2==4.7.1`, `av==16.1.0`); otras versiones pueden no ser compatibles con el `model.bin`.
- La licencia MIT se hereda del checkpoint de OpenAI; conviene revisar los terminos de la release original antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monun/faster-whisper-large-v3-turbo-int8-float16
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Revision fijada del checkpoint original: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Model card original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo/blob/41f01f3fe87f28c78e2fbf8b568835947dd65ed9/README.md
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Audio de prueba JFK de faster-whisper v1.2.1: https://github.com/SYSTRAN/faster-whisper/blob/v1.2.1/tests/data/jfk.flac
- Repositorio OpenAI Whisper y licencia: https://github.com/openai/whisper/tree/v20240930#license
