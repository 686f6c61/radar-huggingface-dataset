# aiohow/WeMM-Embedding-Omni-9B-MLX

## Resumen

WeMM-Embedding-Omni-9B-MLX es un port a MLX, para Apple Silicon, del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-9B desarrollado por WeChat Vision (Tencent). El modelo proyecta texto, imagenes, audio y video con pista de sonido en un unico espacio vectorial compartido de 4096 dimensiones, lo que permite busqueda y recuperacion cross-modal con un solo modelo: una consulta en texto puede recuperar fotogramas, clips o transcripciones, y viceversa.

La arquitectura combina un backbone de lenguaje denso Qwen3.5 de unos 9.470 millones de parametros totales, una torre de audio estilo Whisper con QFormer y cabezales de pooling sobre un token dedicado `` (id 248077), con normalizacion L2 y truncamiento Matryoshka en 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones. El port conserva los pesos BF16 del modelo original, coalescidos en un unico safetensors de 18,94 GB.

Su relevancia actual es practica: permite ejecutar un modelo de embeddings omnimodal de gama 9B en Mac con memoria unificada, algo que en Python con PyTorch y CUDA no tendria equivalente en hardware consumer de Apple. El repositorio ofrece tres niveles de cuantizacion (BF16, 8-bit y 6-bit) para ajustar el consumo de memoria entre 10,9 GB y 19,1 GB en RSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone de lenguaje denso Qwen3.5 + torre de audio (front estilo Whisper + QFormer); pooling sobre token `` |
| Parametros totales | 9.470.492.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo), 8-bit (g64, 10,52 bits/peso), 6-bit (g64, 9,06 bits/peso) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), archivo unico `model.safetensors` |
| Dimension de embedding | 4096 (truncamiento Matryoshka a 64/128/256/512/1024/2048/4096) |
| Biblioteca | MLX (mlx >= 0.33, mlx-vlm >= 0.8) |
| Tamano del repo | 19,0 GB |
| Pipeline | feature-extraction |
| Requisitos de plataforma | Apple Silicon, macOS, Python 3.11+ |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal de embeddings construido sobre un backbone de lenguaje denso Qwen3.5, al que se anade una torre de audio con front-end estilo Whisper y un QFormer para comprimir y alinear las representaciones acusticas con el espacio del lenguaje. El port MLX reengancha dicho backbone a las capas densas de Qwen3.5 de mlx-vlm, elimina el `lm_head` original y anade una cabeza de pooling de ultimo token sobre el token `` (id 248077), que reproduce la receta `embedding_output.py` del modelo upstream: dimension de salida 4096, renormalizacion de prefijo bf16 y truncamiento MRL por capas.

La salida se obtiene siempre del estado oculto del token `` y se normaliza en L2. El procesador `wemm_omni.WeMMOmniProcessor`, empaquetado en el repositorio, gestiona las modalidades de entrada: texto, `image=`, `audio=` y `video=` con `use_audio_in_video=True`, e incluye su propio kernel sinc 24 kHz -> 16 kHz y constantes mel en `assets/`, de modo que los WAV directos no necesitan ffmpeg, mientras que MP3, M4A y la decodificacion de video delegan en ffmpeg/PyAV.

Los pesos son numericamente los del upstream en BF16, fusionados en un unico safetensors. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO; esa informacion corresponderia al informe tecnico del modelo base. La conversion se realizo con mlx 0.33.0 y mlx_vlm 0.8.0 el 2026-12-24 a partir de la revision upstream `933e6ef`.

## Capacidades

- Generacion de embeddings multimodales en un unico espacio de 4096 dimensiones a partir de texto, imagen, audio y video con banda sonora.
- Recuperacion cross-modal: texto contra imagen, texto contra audio, texto contra video, imagen contra audio, etc.
- Matryoshka Representation Learning: truncamiento selectivo a 64, 128, 256, 512, 1024, 2048 o 4096 dimensiones para reducir coste de almacenamiento e indice.
- Salidas normalizadas en L2, listas para similitud coseno o producto interno.
- Entrada de audio con remuestreo interno a 16 kHz y calculo de caracteristicas mel.
- Entrada de video con extraccion de fotogramas y pista de audio opcional mediante `use_audio_in_video=True`.
- El backbone de lenguaje denso Qwen3.5 no se expone para generacion en este port: el `lm_head` se descarta y la salida es exclusivamente de embedding.
- No se documenta soporte de tool calling, agentes ni modo thinking: es un modelo de feature-extraction, no un modelo generativo.

## Casos de uso

- Busqueda de archivos multimedia por descripcion natural: indexar los embeddings de fotos, audios y videos de un corpus y consultar con una frase en texto; el espacio comun evita mantener un encoder por modalidad.
- Videobiblioteca inteligente: generar un vector por clip (hasta 360 s) con `use_audio_in_video=True` y recuperar clips que coincidan en contenido visual y sonoro, por ejemplo "declaraciones de un portavoz ante una multitud".
- Deduplicacion y clasificacion de audio: vectorizar grabaciones de llamadas o podcasts y agrupar por similitud coseno para detectar contenidos repetidos o clustering tematico.
- Motor de recomendacion de contenido UGC: combinar el embedding de portada (imagen), titulo (texto) y primeros segundos (audio/video) en un vector unico para rankear contenidos afines.
- Modestion de contenido multimodal: contrastar texto publicado contra imagenes y audios asociados para detectar material no compliant o duplicados, usando umbrales sobre coseno y versiones truncadas de 256 o 512 dimensiones para clasificacion rapida.
- Recuperacion aumentada en aplicaciones de notas: indexar notas de voz y capturas con un solo indice y consultar en lenguaje natural desde una app local en macOS.
- Pipeline de investigacion en Apple Silicon: prototipar sistemas de recuperacion multimodal en un Mac sin GPU CUDA, aprovechando las variantes cuantizadas 8-bit o 6-bit para pruebas y el BF16 para evaluacion definitiva.
- Benchmarking de multimodalidad: usar el modelo como encoder de referencia al comparar tecnicas de chunking de video, compresion de audio o esquemas MRL locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `EVAL.md` del repositorio del port con datos de calidad de recuperacion, determinismo, memoria y throughput medidos en un Apple M5 Ultra con 256 GB de memoria unificada, pero esos números no estan transcritos en la informacion disponible. Del informe tecnico del modelo base (arXiv 2612.15097) tampoco se incluyen cifras en el material proporcionado.

Datos de rendimiento si disponibles en la model card:

| Tier | Pesos | bits/peso | RSS medido | Pico de codificacion |
|---|---:|---:|---:|---:|
| BF16 (este repo) | 18,94 GB | 16,0 | 19,1 GB | No disponible |
| 8-bit (g64) | 12,46 GB | 10,52 | 12,6 GB | No disponible |
| 6-bit (g64) | 10,73 GB | 9,06 | 10,9 GB | 13,9 GB |

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con macOS y Python 3.11 o posterior; no hay backend CUDA ni CPU generico documentado para este port.
- Memoria unificada recomendada: 32 GB para la variante 6-bit (pico de codificacion medido de 13,9 GB, RSS 10,9 GB); 64 GB o mas para 8-bit y BF16 (RSS 19,1 GB).
- No cabe en GPU consumer NVIDIA ni AMD: la libreria MLX solo opera en Apple Silicon, y en Mac equivale a una carga de 19,1 GB en BF16.
- Dependencias: `mlx >= 0.33` y `mlx-vlm >= 0.8`; el repositorio incluye el paquete `wemm_omni`, el shim `pf_wemm_shim.py` declarado en `config.json` (`model_file`) y los asset de audio.
- Despliegue: API Python con `mlx_vlm.utils.load_model` y `wemm_omni.WeMMOmniProcessor`; en oMLX se puede cargar habilitando `trust_remote_code` desde `~/.omlx/models/`, pero el endpoint `/v1/embeddings` aun no sirve esta arquitectura.
- Decodificacion de MP3, M4A y video requiere ffmpeg o PyAV instalados; los WAV se procesan con el kernel sinc interno.
- Latencia y throughput no disponibles en la informacion proporcionada; la model card los remite a `EVAL.md`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia de la misma familia y del mismo origen, la model card documenta los tres tiers del propio port:

| Modelo | Parametros | Dimension de embedding | Cuantizacion | Memoria RSS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX (BF16) | 9,47 B | 4096 (MRL 64-4096) | BF16 | 19,1 GB | Apache-2.0 | Repo aiohow, MLX |
| WeMM-Embedding-Omni-9B-MLX-8bit | 9,47 B | 4096 (MRL 64-4096) | 8-bit g64 | 12,6 GB | Apache-2.0 | Repo aiohow, MLX |
| WeMM-Embedding-Omni-9B-MLX-6bit | 9,47 B | 4096 (MRL 64-4096) | 6-bit g64 | 10,9 GB | Apache-2.0 | Repo aiohow, MLX |
| tencent/WeMM-Embedding-Omni-9B (upstream) | 9,47 B | 4096 (MRL 64-4096) | Original | No disponible | Apache-2.0 | Hugging Face |

Para alternativas de otras familias o tamano equivalente no hay informacion disponible en la busqueda proporcionada.

## Limitaciones y advertencias

- No mezclar tiers en un mismo indice: consulta y documentos deben usar el mismo tier; la coseno entre 6-bit y BF16 baja hasta 0,9931, lo que introduce ruido en el ranking.
- Los videos de mas de 360 segundos se truncan silenciosamente a los primeros 360 segundos en el procesador; hay que trocear antes de indexar.
- El video sin pista de audio no esta implementado en esta version del procesador: es obligatorio pasar `use_audio_in_video=True`.
- La codificacion por lotes exige padding a la derecha, la misma restriccion que el modelo upstream.
- El endpoint `/v1/embeddings` de oMLX no soporta esta arquitectura todavia; las llamadas deben hacerse por la API Python.
- Idiomas soportados solo zh y en; el rendimiento en castellano no esta documentado.
- El modelo solo produce embeddings: no puede generar texto, responder preguntas ni encadenar razonamiento; cualquier uso generativo requiere un modelo adicional.
- No se documentan sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible; al ser un modelo de representacion, su riesgo principal es la mala recuperacion por debajo de umbrales de similitud.
- Licencia Apache-2.0 con atribucion a Tencent WeChat Vision y a aiohow por el port; el uso comercial esta permitido, pero debe conservarse el aviso de licencia y los creditos.
- Dependencia de la plataforma: MLX exige Apple Silicon y macOS, y requiere `trust_remote_code` en oMLX para cargar el shim del repositorio.
- Los pesos del port son numericamente los del upstream, pero repiten las limitaciones de esta arquitectura y revision `933e6ef`.

## Enlaces

- Repo Hugging Face (port MLX BF16): https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Modelo base upstream: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Repo variante 8-bit: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Repo variante 6-bit: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Codigo de Tencent WeChat Vision: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Evaluacion local del port: `EVAL.md` dentro del repositorio Hugging Face del port
