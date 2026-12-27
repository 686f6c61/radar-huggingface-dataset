# aiohow/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-6bit es el port a MLX, en cuantizacion de 6 bits, del modelo multimodal de embeddings `tencent/WeMM-Embedding-Omni-9B`, desarrollado por Tencent WeChat Vision y convertido para Apple Silicon por el usuario aiohow. Su funcion no es generar texto, sino proyectar texto, imagen, audio y video con banda sonora a un unico espacio vectorial compartido de 4096 dimensiones, lo que permite busqueda multimodal y recuperacion cruzada entre modalidades con un solo modelo.

La relevancia practica del port esta en el consumo de memoria: el backbone de lenguaje (derivado de Qwen3.5 dense) se cuantiza a 6 bits con group size 64, mientras que la tabla de embeddings, el tower de vision y el tower de audio se mantienen en BF16, reduciendo el peso de 18,94 GB (BF16) a 10,73 GB y el RSS residente medido a unos 10,9 GB. Esto lo hace ejecutable en Macs de 32 GB de memoria unificada, algo inviable con las variantes sin cuantizar.

El modelo es una pieza de infraestructura de retrieval, no un asistente conversacional: carece de `lm_head` y produce vectores L2-normalizados con truncamiento Matryoshka en 64/128/256/512/1024/2048/4096 dimensiones mediante el hidden state del token especial de embedding (id 248077). La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal de embeddings: backbone Qwen3.5 dense (transformer) + tower de vision + tower de audio (front Whisper-style + QFormer); pooling sobre token especial de embedding con MRL |
| Parametros totales | 9B en el modelo base, no disponible el desglose oficial |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64, aplicado a 248 capas Linear del backbone; embeddings, vision tower y audio tower en BF16. Existen tiers BF16, 8-bit y 6-bit |
| Idiomas soportados | zh, en (etiquetas del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, libreria MLX (formato nativo MLX, no GGUF) |

Datos adicionales del repo: 10,73 GB de pesos, 9,06 bits/peso efectivos, RSS medido de ~10,9 GB; tamano del repo en Hugging Face 10,7 GB; creado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo original combina tres encoders: un backbone de lenguaje Qwen3.5 dense, un tower de vision y un tower de audio formado por un front end estilo Whisper seguido de un QFormer. Los embeddings se extraen del hidden state del token especial de embedding, se aplican cortes Matryoshka (64 a 4096) y renormalizacion en prefijo bf16, replicando el `embedding_output.py` upstream. El port elimina el `lm_head` y anade una cabeza de pooling de ultimo token. En MLX, el backbone se re-vincula a las capas dense de Qwen3.5 de mlx-vlm y las 248 capas Linear se cuantizan de forma afin a 6 bits con grupo de 64; el informe por capa esta en `quant-report.json`.

El procesador del port incluye su propio kernel sinc de 24 kHz a 16 kHz y las constantes mel en `assets/`, de modo que WAV directos no requieren ffmpeg; MP3/M4A y video se decodifican invocando ffmpeg/PyAV. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon fases de RLHF o DPO en el modelo base; la ficha tecnica de referencia es el informe arXiv 2612.15097. La fidelidad numerica del port frente a BF16, sobre 64 muestras (46 de texto y 18 de audio/video), es de coseno minimo 0,993097 y medio 0,997858.

## Capacidades

- Generacion de embeddings multimodales en un unico espacio de 4096 dimensiones para texto, imagen, audio y video con sonido.
- Truncamiento Matryoshka a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones, para ajustar coste de almacenamiento y precision de recuperacion.
- Procesamiento de audio y de video con banda sonora en la misma llamada de procesador (`use_audio_in_video=True`).
- Vector normalizado L2 en float32, apto directamente para similitud coseno y productos internos.
- Entrada de imagen y audio por separado mediante los argumentos `image=` y `audio=`.
- Multilingue en chino e ingles segun la model card; el modelo no declara otras lenguas.
- Modo de ejecucion exclusivamente de extraccion de caracteristicas (pipeline `feature-extraction`): no hay decodificacion de texto, razonamiento generativo ni salida conversacional.
- No se documenta soporte de tool calling ni de agentes, por lo que no aplica.

## Casos de uso

- Busqueda multimodal unificada: indexar texto, imagenes, audio y video en un solo indice vectorial de 4096 dimensiones para consultas por cualquiera de esas modalidades, evitando mantener cuatro modelos especializados.
- Recuperacion de video con audio: usar `use_audio_in_video=True` para recuperar clips por su banda sonora y contenido visual; hay que trocear cualquier video de mas de 360 s antes de indexar, porque el procesador lo trunca silenciosamente.
- Organizacion de archivos de audio en local: transcodificar WAV y clasificar o agrupar colecciones por similitud semantica en un Mac, sin dependencia de GPU ni de nube, dado que el tier 6-bit cabe en 32 GB.
- Deduplicacion y clustering de contenido: agrupar documentos, imagenes o audios casi duplicados permitiendo falsos positivos bajos gracias a la normalizacion L2 y al umbral de similitud calibrado.
- Filtrado de contenido en tiempo real en un pipeline de ingest: comparar cada pieza entrante contra un conjunto de embeddings de referencia usando dimensiones reducidas (256 o 512) para bajar coste de memoria.
- Recuperacion multilingue consulta-documento en chino e ingles dentro de entornos controlados, combinando embeddings de texto e imagen en el mismo espacio.
- Prototipos de RAG multimodal en portatiles Apple: sustituir un encoder de texto por este modelo cuando las fuentes incluyen grabaciones, capturas o video, dentro del limite de memoria de 32 GB.
- Imagen por busqueda: indexar un catalogo de productos con imagen y ficha de texto y responder consultas escritas que recuperen automaticamente la ficha y su foto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `EVAL.md` para calidad de recuperacion, determinismo, memoria y throughput, pero no reproduce los numeros; los unicos datos numericos medidos en la informacion proporcionada son la fidelidad frente a BF16 (coseno minimo 0,993097 y medio 0,997858 sobre 64 muestras), el peso (10,73 GB), el RSS (~10,9 GB) y el pico de memoria de codificacion inferior a 14 GB en un Mac de 32 GB, medidos en un Apple M5 Ultra de 256 GB de memoria unificada.

## Requisitos de hardware

- Apple Silicon obligatorio: es un port MLX; no se ofrece build CUDA ni GGUF.
- Memoria: 10,73 GB de pesos y ~10,9 GB de RSS residente; pico de codificacion por debajo de 14 GB. Encaja en un Mac de 32 GB; los tiers BF16 (18,94 GB, 19,1 GB RSS) y 8-bit (12,46 GB, 12,6 GB RSS) requieren 64 GB o mas.
- Software: macOS, Python 3.11+, `mlx >= 0.33`, `mlx-vlm >= 0.9` con la entrada nativa `wemm_omni` en el registry. En mlx-vlm 0.8.x hay que usar el shim de la revision de git `4e634637`.
- Carga: `mlx_vlm.load(..., trust_remote_code=True)`.
- oMLX: se puede descargar o enlazar en `~/.omlx/models/` y cargar con `trust_remote_code` activado, pero el endpoint `/v1/embeddings` no sirve aun esta arquitectura; las llamadas deben ir por la API de Python.
- Latencia y throughput: no disponibles como cifras concretas en la informacion proporcionada; estan en `EVAL.md`.
- No hay datos de VRAM para GPU discreta porque el modelo no esta portado a CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX-6bit | 9B (6-bit, 10,73 GB) | no disponible | texto, imagen, audio, video | Apache-2.0 | MLX, Apple Silicon |
| aiohow/WeMM-Embedding-Omni-9B-MLX-8bit | 9B (8-bit, 12,46 GB) | no disponible | texto, imagen, audio, video | Apache-2.0 | MLX, Apple Silicon, 64 GB recomendados |
| aiohow/WeMM-Embedding-Omni-9B-MLX (BF16) | 9B (18,94 GB) | no disponible | texto, imagen, audio, video | Apache-2.0 | MLX, Apple Silicon, 64 GB recomendados |
| tencent/WeMM-Embedding-Omni-9B | 9B | no disponible | texto, imagen, audio, video | Apache-2.0 | Peso original upstream |

Los tres tiers comparten arquitectura y receta de embedding; la diferencia es exclusivamente de precision y huella de memoria. No se dispone en la informacion proporcionada de modelos comparables de otro proveedor con los que contrastar rendimiento.

## Limitaciones y advertencias

- No mezclar tiers en un mismo indice: consulta y documento deben venir de la misma variante; 6-bit frente a BF16 baja hasta 0,9931 de coseno, lo que introduce ruido de ranking.
- Los videos de mas de 360 s se truncan silenciosamente a los primeros 360 s; hay que trocearlos antes de indexar.
- El video sin banda sonora no esta implementado en esta build del procesador; hay que pasar `use_audio_in_video=True`.
- La codificacion por lotes exige padding a la derecha, la misma restriccion que el upstream.
- El modelo no genera texto: no sirve para tareas de chat, resumen generativo ni razonamiento; solo produce vectores.
- Idiomas declarados: chino e ingles; el comportamiento en castellano no esta documentado.
- Riesgo de sesgo y de calidad de recuperacion heredado del backbone y del dataset de entrenamiento, cuya composicion no se detalla en la informacion disponible.
- Codificacion de MP3/M4A y video depende de ffmpeg/PyAV externos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio remoto.
- Sin soporte en el endpoint `/v1/embeddings` de oMLX hasta que se publique la integracion de la PR de mlx-vlm; en produccion habria que usar la API de Python.
- Licencia Apache-2.0: uso comercial permitido con atribucion a Tencent WeChat Vision y a aiohow segun el propio repositorio.

## Enlaces

- Repo Hugging Face: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Tier BF16: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Tier 8-bit: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.15097
- Repositorio upstream: https://github.com/Tencent/WeMM-Embedding
- PR de registro en mlx-vlm: Neywa-Labs/mlx-vlm#3049
