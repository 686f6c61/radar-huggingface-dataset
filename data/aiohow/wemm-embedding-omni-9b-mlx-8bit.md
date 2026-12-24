# aiohow/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-8bit es la conversión a MLX en cuantización de 8 bits del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-9B, desarrollado por WeChat Vision (Tencent). El modelo proyecta texto, imagen, audio y vídeo con banda sonora a un único espacio vectorial compartido de 4096 dimensiones, lo que permite búsqueda y recuperación multimodal con un solo modelo en lugar de pipelines separados por modalidad.

La versión de este repositorio está pensada para Apple Silicon: el backbone de lenguaje (Qwen3.5 dense) se cuantiza en afín a 8 bits con grupo de 64, mientras que la torre de visión, la torre de audio y la tabla de embeddings permanecen en BF16. Los pesos ocupan 12,46 GB y el proceso residente medido ronda los 12,6 GB, lo que reduce el requisito de memoria frente a los 19,1 GB de la versión BF16.

Es relevante ahora porque consolida en un solo modelo de 9B capacidades de embedding para cuatro modalidades con truncamiento Matryoshka (64 a 4096 dimensiones) y licencia Apache-2.0, y porque la portabilidad a MLX permite ejecutar recuperación multimodal en portátiles Mac sin depender de GPUs NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje Qwen3.5 dense con cabezal de pooling sobre el token `` (id 248077), más torre de visión y torre de audio (front Whisper-style + QFormer) |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado y no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits afín con group size 64 en las capas Linear del backbone (248 capas); embeddings, torre de visión y torre de audio en BF16. Existen variantes BF16 y 6 bits (g64) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX; librería `mlx`, requiere `mlx >= 0.33` y `mlx-vlm >= 0.8` |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal de embeddings construido sobre un backbone de lenguaje Qwen3.5 dense. La representación se obtiene del estado oculto del token dedicado ``, se normaliza L2 y se trunca con Matryoshka Representation Learning a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones, con renormización del prefijo en BF16. La torre de audio combina un front estilo Whisper con un QFormer; la torre de visión procesa imágenes y fotogramas de vídeo.

Esta versión MLX sustituye el backbone por las capas densas de Qwen3.5 de mlx-vlm, elimina `lm_head` y añade el cabezal de pooling de último token. Las capas Linear del backbone se cuantizan en afín a 8 bits (grupo 64, 248 capas, con tabla por capa en `quant-report.json`). Frente a las salidas BF16 en 64 muestras (46 de texto y 18 de audio/vídeo), la similitud coseno mínima es 0,999019 y la media 0,999634. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido de 4096 dimensiones para texto, imagen, audio y vídeo con sonido.
- Truncamiento Matryoshka a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones para ajustar coste de almacenamiento y latencia de búsqueda.
- Procesamiento de imagen mediante el parámetro `image=`, de audio mediante `audio=` y de vídeo mediante `video=` con `use_audio_in_video=True`.
- Procesamiento de audio WAV sin ffmpeg gracias a un kernel sinc 24 kHz a 16 kHz y constantes mel incluidas en `assets/`; MP3, M4A y vídeo requieren ffmpeg o PyAV.
- Recuperación multimodal cruzada (texto contra imagen, texto contra audio, texto contra vídeo) en un único índice.
- Soporte de batch encoding con entradas right-padded, igual que el modelo original.
- No es un modelo generativo: la tarea es feature-extraction, no hay tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica multimodal en catálogos de producto: indexar texto, fotos y vídeos de producto en el mismo espacio de 4096 dimensiones y recuperar por consulta en lenguaje natural, evitando mantener índices separados por modalidad.
- Recuperación de vídeo por contenido hablado y visual: usar `use_audio_in_video=True` para indexar clips con su banda sonora y localizar fragmentos por lo que se dice y por lo que se ve, troceando antes los vídeos de más de 360 s.
- Búsqueda en archivos de audio y podcasts: generar embeddings de segmentos de audio con la torre Whisper+QFormer y permitir consultas de texto sobre el contenido sonoro.
- Deduplicación y clustering de contenido mixto: comparar embeddings de texto, imagen y vídeo con similitud coseno para detectar duplicados o agrupar material multimedia en pipelines de moderación o curación de datos.
- Sistemas RAG con memoria visual: indexar capturas, diapositivas y grabaciones de reuniones junto con documentación textual para que un asistente recupere evidencia multimodal.
- Prototipado en Mac para equipos de investigación: ejecutar experimentos de recuperación multimodal en Apple Silicon con 64 GB o más de memoria unificada, sin depender de GPUs NVIDIA, usando el API de Python de mlx-vlm.
- Reducción de coste de índice con MRL: almacenar vectores de 256 o 512 dimensiones para la primera fase de recuperación y reordenar con 4096 dimensiones solo los candidatos, aprovechando el truncamiento Matryoshka.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `EVAL.md` para métricas de calidad de recuperación, determinismo, memoria y throughput medidos en un Apple M5 Ultra con 256 GB de memoria unificada, pero esos valores no se incluyen en la información proporcionada.

| Métrica | Valor |
|---|---|
| Similitud coseno mínima frente a BF16 (64 muestras) | 0,999019 |
| Similitud coseno media frente a BF16 (64 muestras) | 0,999634 |
| Similitud coseno mínima 6 bits frente a BF16 | 0,9931 |

## Requisitos de hardware

- Memoria: 12,46 GB de pesos y aproximadamente 12,6 GB residentes (RSS medido); la model card recomienda 64 GB o más de memoria unificada para este tier.
- Para Mac de 32 GB, la variante de 6 bits (10,73 GB de pesos, 10,9 GB residentes, pico de codificación por debajo de 14 GB).
- Plataforma: Apple Silicon con macOS y Python 3.11 o superior; no hay soporte CUDA en este repositorio.
- Dependencias: `mlx >= 0.33` y `mlx-vlm >= 0.8`; no requiere fork de mlx-vlm porque `config.json` declara `model_file: pf_wemm_shim.py`.
- Despliegue: API de Python de mlx-vlm (`load_model` y `model.embed`) y carga en oMLX con `trust_remote_code` activado; el endpoint `/v1/embeddings` de oMLX todavía no sirve esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada; se remite a `EVAL.md`.
- No cabe en GPUs de consumo NVIDIA porque el formato es MLX; en Apple Silicon el tier de 8 bits exige equipos de 64 GB o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX-8bit (este) | No disponible (9B nominal) | No disponible | Texto, imagen, audio, vídeo | Apache-2.0 | Hugging Face, MLX |
| WeMM-Embedding-Omni-9B-MLX (BF16) | No disponible (9B nominal) | No disponible | Texto, imagen, audio, vídeo | Apache-2.0 | Hugging Face, MLX; 18,94 GB de pesos |
| WeMM-Embedding-Omni-9B-MLX-6bit | No disponible (9B nominal) | No disponible | Texto, imagen, audio, vídeo | Apache-2.0 | Hugging Face, MLX; 10,73 GB de pesos |
| tencent/WeMM-Embedding-Omni-9B (base) | No disponible (9B nominal) | No disponible | Texto, imagen, audio, vídeo | Apache-2.0 | Hugging Face; pesos originales |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings multimodales en la información proporcionada.

## Limitaciones y advertencias

- No mezclar tiers en un mismo índice: los vectores de consulta y de documento deben generarse con el mismo tier, porque 8 bits frente a BF16 baja a 0,9990 de coseno y 6 bits frente a BF16 a 0,9931, lo que introduce ruido de ranking en el umbral de decisión.
- Los vídeos de más de 360 s se truncan silenciosamente a los primeros 360 s; hay que trocearlos antes de indexar.
- El vídeo sin banda sonora no está implementado en esta build del procesador; es obligatorio pasar `use_audio_in_video=True`.
- El batch encoding espera entradas right-padded, la misma restricción que el modelo original.
- Solo se declaran chino e inglés como idiomas soportados; el rendimiento en castellano no está documentado.
- Es un modelo de embeddings, no generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- El endpoint `/v1/embeddings` de oMLX no sirve esta arquitectura todavía; las llamadas deben hacerse por la API de Python.
- La licencia Apache-2.0 permite uso comercial, pero la atribución a Tencent WeChat Vision y a la portación de aiohow debe mantenerse.
- Los pesos se distribuyen solo en formato MLX; para GPUs NVIDIA o CUDA habría que partir del modelo base en Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante BF16 MLX: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Variante 6 bits MLX: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Repositorio de código: https://github.com/Tencent/WeMM-Embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2612.15097
- Evaluación detallada: `EVAL.md` dentro del repositorio
