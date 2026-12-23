# AMAImediacom/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-MLX-fp16

## Resumen

NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-MLX-fp16 es una conversion a FP16 en formato MLX del modelo Qwen3-ForcedAligner-0.6B, realizada por AMAImedia (Ilia Bolotnikov) para su plataforma NOESIS de doblaje multilingue automatizado. El modelo original, publicado por Qwen el 28 de enero de 2026, resuelve una tarea concreta de procesamiento de voz: el alineamiento forzado (forced alignment), es decir, asignar marcas temporales a nivel de palabra y de segmento entre un audio de habla y su transcripcion textual.

La arquitectura declarada es `Qwen3ASRForConditionalGeneration` (con `model_type: qwen3_asr` y `thinker_config.model_type: qwen3_forced_aligner`), con un torre de texto de 28 capas y 1024 dimensiones ocultas, y un codificador de audio de 24 capas con 128 bins mel. Los metadatos del Hub indican 917.728.896 parametros totales (etiquetado como 0.6B en el nombre), un contexto maximo de 8192 posiciones y soporte para 112 idiomas según `config.json`.

Su relevancia es practica: se trata de un fork de conversion independiente (no oficial) orientado a ejecucion local en Apple Silicon mediante MLX/Metal, con pesos en FP16 que reducen el consumo de memoria unificada respecto a la fuente BF16. Es util para quienes construyen pipelines de subtitulado, doblaje o sincronizacion labial en macOS sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (`model_type: qwen3_asr`, `thinker_config.model_type: qwen3_forced_aligner`) |
| Parametros totales | 917.728.896 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 (`max_position_embeddings`) |
| Tipos de cuantizacion | FP16 (`F16`, 708 tensores; `BF16=0`, `F32=0`); sin cuantizacion |
| Idiomas soportados | 112 (`support_languages` en `config.json`) |
| Licencia | Apache License 2.0 (segun `LICENSE` incluido; ver nota de licencia en la model card) |
| Formato de pesos | safetensors (un shard: `model.safetensors`, 1.835.538.532 bytes / 1.71 GiB) |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Torre de texto: hidden_size | 1024 |
| Torre de texto: num_hidden_layers | 28 |
| Torre de texto: num_attention_heads | 16 |
| Torre de texto: num_key_value_heads | 8 |
| Torre de texto: intermediate_size | 3072 |
| Torre de texto: vocab_size | 152064 |
| Torre de texto: rope_theta | 1000000 |
| Codificador de audio: d_model | 1024 |
| Codificador de audio: encoder_layers | 24 |
| Codificador de audio: encoder_attention_heads | 16 |
| Codificador de audio: encoder_ffn_dim | 4096 |
| Codificador de audio: num_mel_bins | 128 |
| Codificador de audio: conv_chunksize | 500 |
| Parametros de alineamiento | `timestamp_token_id=151705`, `timestamp_segment_time=80`, `classify_num=5000` |
| Framework / runtime | MLX, `mlx-audio 0.6.12` (`mlx_audio.stt`, dominio `qwen3_asr`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo ASR condicional: un codificador de audio (24 capas, 1024 de dimension, 16 cabezas, FFN de 4096, 128 bins mel, `conv_chunksize=500`) que proyecta la representacion acustica hacia un modelo de lenguaje Qwen3 de 28 capas con atencion agrupada (16 cabezas de consulta, 8 de clave-valor), `rope_theta` de 1.000.000 y ventana de 8192 tokens. La cabeza de prediccion emite tokens de marca temporal (`timestamp_token_id=151705`) con una granularidad de segmento de 80 unidades (`timestamp_segment_time=80`) y un clasificador de 5000 clases (`classify_num=5000`), lo que permite recuperar fronteras de palabra y de segmento a partir de la secuencia generada.

La conversion realizada por AMAImedia parte de una fuente local BF16 (`NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-BF16`) y aplica un cast de BF16 a FP16 preservando la mantisa, sin cuantizacion, con `mlx_audio 0.6.12`. Se conservan las claves y formas de tensor del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de ajuste; la model card no lo documenta.

## Capacidades

- Alineamiento forzado de audio y texto a nivel de palabra y de segmento, con marcas temporales.
- Soporte de 112 idiomas declarados en `config.json` (`support_languages`).
- Procesamiento de audio con representaciones mel de 128 bins y troceado por chunks de 500.
- Integracion con el ecosistema MLX (`mlx_audio.stt`, dominio `qwen3_asr`) para inferencia local en Apple Silicon.
- Generacion condicional sobre tokens de marca temporal (`timestamp_token_id=151705`) con clasificacion de 5000 clases.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, vision, tool calling ni modo de razonamiento extendido; el modelo esta especializado en alineamiento.

## Casos de uso

- Subtitulado automatico con marcas de tiempo por palabra: el modelo recibe un audio y su transcripcion y devuelve los instantes de inicio y fin de cada palabra, lo que permite generar subtitulos karaoke o resaltados sincronizados en reproductores y plataformas de video.
- Doblaje y sincronizacion labial en pipelines de postproduccion: al conocer la duracion exacta de cada palabra en el audio original, se puede ajustar la duracion de la locucion traducida para encajar en los mismos intervalos, tarea central de la plataforma NOESIS para la que se preparo esta conversion.
- Generacion de datasets de entrenamiento para TTS y ASR: el alineamiento a nivel de palabra permite segmentar audios largos en fragmentos etiquetados, utiles para entrenar o evaluar modelos de sintesis y reconocimiento de voz.
- Control de calidad de transcripciones: comparar las marcas temporales predichas con las de una transcripcion de referencia para detectar desajustes, palabras omitidas o desincronizaciones en un corpus existente.
- Indexacion y busqueda por fragmentos en archivos de audio: al disponer de tiempos por palabra, se pueden construir indices que permitan saltar a la posicion exacta de una mencion en podcasts, entrevistas o grabaciones largas.
- Evaluacion de pronunciacion y ritmo en herramientas educativas: las marcas temporales por palabra permiten medir pausas, velocidad de habla y duracion de cada termino en ejercicios de idiomas.
- Ejecucion local en macOS para prototipado: al estar en FP16 MLX, cabe en la memoria unificada de un Mac con chip de la serie M, lo que facilita probar el pipeline de alineamiento sin GPU dedicada ni conexion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia en FP16: aproximadamente 1,71 GiB de pesos mas las activaciones del codificador de audio y del decodificador de 28 capas; en la practica, entre 2 y 4 GB de memoria unificada segun la longitud del audio y del texto de entrada.
- GPU recomendadas: chips Apple Silicon de la serie M (la model card menciona M1 Max como referencia); el runtime es MLX/Metal, por lo que no aplica a GPUs NVIDIA o AMD.
- Cabe en hardware de consumo: si, en Mac con Apple Silicon; no esta pensado para GPUs de consumo tipo RTX 3060 o RTX 4090, que requeririan otra conversion (por ejemplo GGUF o un runtime distinto de MLX).
- Opciones de despliegue: `mlx_lm`, `mlx_audio` (dominio `mlx_audio.stt`, `qwen3_asr`) o el cargador MLX local correspondiente a arquitecturas de voz/TTS/alineador. No se proporcionan pesos GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime / formato | Disponibilidad |
|---|---|---|---|---|---|---|
| NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-MLX-fp16 | 917.728.896 | 8192 | 112 | Apache 2.0 (segun LICENSE incluido) | MLX, safetensors FP16 | Hugging Face, conversion independiente |
| Qwen/Qwen3-ForcedAligner-0.6B (upstream) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | pesos originales del autor | Hugging Face, release oficial |
| NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-BF16 (fuente local) | no disponible | no disponible | 112 | no disponible | BF16 | Fuente local citada por el autor, no verificada en el Hub |

No se dispone de datos de rendimiento ni de otros alineadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion independiente de AMAImedia, no una release oficial de Qwen; los autores originales conservan todos los derechos sobre los pesos y la arquitectura.
- La model card advierte de que el fichero `LICENSE` anterior era un aviso de licencia CC-BY-4.0 de un modelo de speaker embedding (TitaNet) mal colocado; el actual contiene el texto canonico de Apache 2.0. Conviene verificar la licencia aplicable antes de uso comercial.
- El modelo esta especializado exclusivamente en alineamiento forzado; no es un modelo de proposito general y no debe usarse para generacion de texto, razonamiento o codigo.
- Depende de MLX/Metal y de Apple Silicon; no es portable a GPUs NVIDIA/AMD sin una nueva conversion.
- El cast BF16 a FP16 puede introducir perdida de rango dinamico en casos extremos, aunque el autor indica que preserva la mantisa y que no hay cuantizacion.
- No hay informacion sobre sesgos, tasas de alucinacion, calidad por idioma ni cobertura real de los 112 idiomas declarados.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en produccion es desconocido.
- La fecha de creacion en el Hub (2026-12-22) es posterior a la fecha de release declarada en la model card (2026-11-21); conviene contrastar la procedencia de los pesos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImediacom/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-MLX-fp16
- Repositorio original upstream: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
