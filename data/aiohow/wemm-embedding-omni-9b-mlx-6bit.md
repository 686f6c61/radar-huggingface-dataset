# aiohow/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B es un modelo de embeddings multimodales desarrollado por WeChat Vision (Tencent) que proyecta texto, imagenes, audio y video con pista de sonido en un unico espacio vectorial compartido de 4096 dimensiones. Los vectores se extraen del estado oculto de un token dedicado de embedding, se normalizan en L2 y admiten truncamiento Matryoshka en 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones.

Esta ficha documenta el port a MLX de 6 bits publicado por aiohow para Apple Silicon, que cuantiza de forma afin el backbone del modelo de lenguaje (grupo 64, 248 capas) mientras mantiene en BF16 la tabla de embeddings y las torres de vision y audio. El resultado pesa 10,73 GB en disco con unos 10,9 GB residentes medidos, frente a 18,94 GB de la version BF16.

Es relevante porque permite ejecutar un modelo de recuperacion multimodal de ~9B en un Mac de 32 GB de memoria unificada, sin GPU dedicada ni dependencias de servidor, con una fidelidad de coseno minimo de 0,993 frente a las salidas BF16 en una muestra de 64 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer denso Qwen3.5-dense + torre de vision + torre de audio (front estilo Whisper + QFormer), port a MLX |
| Parametros totales | No disponible de forma verificada (el identificador comercial indica 9B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los videos se truncan a 360 segundos en el procesador) |
| Tipos de cuantizacion | 6 bits affine con group size 64 en las capas lineales del backbone; embeddings, torre de vision y torre de audio en BF16 |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base emplea un backbone de lenguaje denso Qwen3.5 junto a una torre de vision y una torre de audio compuesta por un frontend de estilo Whisper y un QFormer. Los embeddings se obtienen del estado oculto del token dedicado de embedding (id 248077), con pooling del ultimo token, recorte Matryoshka y renornmalizacion del prefijo en bf16, replicando la receta `embedding_output.py` del modelo original.

El port a MLX reasigna el backbone a las capas densas Qwen3.5 de `mlx-vlm`, elimina `lm_head`, cuantiza a 6 bits las 248 capas lineales del backbone (group size 64, con tabla por capa en `quant-report.json`) y conserva en BF16 la tabla de embeddings y las dos torres. El procesador incluye su propio kernel sinc de 24 kHz a 16 kHz y las constantes mel en `assets/`, de modo que los WAV planos no requieren ffmpeg; MP3, M4A y video se decodifican mediante ffmpeg o PyAV. La conversion se realizo con mlx 0.33.0 y mlx-vlm 0.8.0 sobre la revision upstream `933e6ef`. No hay en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de embeddings unificados para texto, imagenes, audio y video con pista de sonido en un mismo espacio de 4096 dimensiones.
- Truncamiento Matryoshka a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones para ajustar coste de almacenamiento y latencia de busqueda.
- Embeddings normalizados en L2 y deterministas, listos para similitud coseno o producto escalar.
- Procesamiento de audio a 16 kHz mediante kernel sinc interno para WAV; MP3, M4A y video via ffmpeg/PyAV.
- Pooling sobre el ultimo token mediante token dedicado, sin cabecera de generacion de lenguaje.
- Soporte multilingue limitado a chino e ingles.
- No es un modelo generativo: no admite tool calling, agentes, modo de razonamiento ni generacion de texto.

## Casos de uso

- Busqueda multimodal en un catalogo de productos: indexar descripciones textuales, fotos y videos de producto en un mismo vector de 4096 dimensiones para recuperacion cruzada por texto, imagen o video con una sola consulta.
- Archivado y recuperacion de grabaciones de audio: transcribir o indexar directamente audio y video con sonido en un espacio comun, ejecutando el modelo en local en un Mac de 32 GB sin subir material sensible a la nube.
- Recomendacion de contenido audiovisual: comparar similitud entre clips de video con soundtrack usando vectores Matryoshka de 256 o 512 dimensiones para reducir el coste del indice.
- Deduplicacion de bibliotecas de medios: detectar duplicados o casi duplicados entre imagenes, videos y documentos de texto en una unica pasada porque todos los tipos comparten espacio vectorial.
- Busqueda interna empresarial sobre documentacion con capturas y audios: el soporte de chino e ingles permite cubrir corpus bilingues sin modelos separados por modalidad.
- Recuperacion aumentada para pipelines de vision: usar los embeddings de imagen y texto como generador de candidatos en un sistema RAG multimodal antes de pasar los resultados a un modelo generativo.
- Prototipado en estacion de trabajo Apple Silicon: el peso de 10,73 GB y los ~10,9 GB residentes permiten levantar el modelo en un portatil o Mac mini para pruebas de similitud y evaluaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `EVAL.md` para calidad de recuperacion, determinismo, memoria y throughput, con la unica cifra reportada de fidelidad frente a BF16: coseno minimo 0,993097 y medio 0,997858 sobre 64 muestras (46 de texto y 18 de audio/video).

## Requisitos de hardware

- Memoria unificada: el tier de 6 bits ocupa 10,73 GB de pesos y ~10,9 GB residentes medidos, con un pico de codificacion por debajo de 14 GB; encaja en un Mac de 32 GB.
- Alternativas del propio port: 8 bits (g64) con 12,46 GB de pesos y 12,6 GB residentes; BF16 con 18,94 GB de pesos y 19,1 GB residentes, estos dos ultimos recomendados para 64 GB o mas.
- Solo Apple Silicon con macOS y Python 3.11 o superior; requiere `mlx >= 0.33` y `mlx-vlm >= 0.8`. No esta pensado para GPU NVIDIA.
- Despliegue: API de Python con `mlx-vlm` y el paquete `wemm_omni` incluido en el repo; carga en oMLX con `trust_remote_code` activado, aunque el endpoint `/v1/embeddings` todavia no sirve esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada; `EVAL.md` reporta mediciones realizadas en un Apple M5 Ultra con 256 GB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B (MLX 6-bit, esta ficha) | Indicado 9B, no verificado | No disponible | Texto, imagen, audio, video | Apache-2.0 | Hugging Face, solo Apple Silicon |
| aiohow/WeMM-Embedding-Omni-9B-MLX (BF16) | Idem | No disponible | Texto, imagen, audio, video | Apache-2.0 | Hugging Face, 18,94 GB |
| aiohow/WeMM-Embedding-Omni-9B-MLX-8bit | Idem | No disponible | Texto, imagen, audio, video | Apache-2.0 | Hugging Face, 12,46 GB |
| tencent/WeMM-Embedding-Omni-9B | Indicado 9B, no verificado | No disponible | Texto, imagen, audio, video | Apache-2.0 | Hugging Face, pesos upstream |

No se dispone de datos de rendimiento ni de comparativas con otros modelos de embeddings multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- No mezclar tiers en un mismo indice: consultas y documentos deben generarse con la misma cuantizacion; el coseno minimo de 0,9931 frente a BF16 introduce ruido de ordenacion entre tiers.
- Los videos de mas de 360 segundos se truncan silenciosamente a los primeros 360 segundos; es obligatorio trocear antes de indexar.
- El video sin pista de audio no esta implementado en esta version del procesador; debe pasarse `use_audio_in_video=True`.
- La codificacion por lotes exige entradas con padding a la derecha.
- Idiomas limitados a chino e ingles; no hay informacion sobre el comportamiento en otras lenguas.
- El endpoint `/v1/embeddings` de oMLX no sirve aun esta arquitectura, por lo que las llamadas de embedding deben hacerse por la API de Python.
- El identificador del modelo indica 9B, pero el recuento de parametros del repo figura como no verificado; no debe inferirse el tamano exacto a partir de el.
- Requiere `trust_remote_code` y ejecucion de codigo incluido en el checkpoint (`pf_wemm_shim.py`), lo que implica revisar el codigo antes de usarlo en produccion.
- Riesgo de alucinacion no aplicable en su funcion de embeddings, pero si el riesgo de que vectores generados con tier distinto degraden la recuperacion sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Tier BF16 del port: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Tier 8 bits del port: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.15097
- Repositorio oficial: https://github.com/Tencent/WeMM-Embedding
- Evaluacion del port: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit/blob/main/EVAL.md
