# aiohow/WeMM-Embedding-Omni-9B-MLX

## Resumen
WeMM-Embedding-Omni-9B-MLX es el port a MLX, en precisión BF16, del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-9B, desarrollado por WeChat Vision (Tencent) y convertido por el usuario aiohow para Apple Silicon. Su propósito es distinto al de un modelo generativo convencional: mapea texto, imagen, audio y vídeo con banda sonora a un único espacio vectorial compartido de 4096 dimensiones, con truncamiento Matryoshka en 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones. El vector se obtiene del estado oculto de un token dedicado etiquetado como token embedding (id 248077), L2-normalizado.

El modelo cuenta con 9.470.492.920 parámetros en pesos completos según los metadatos del Hub, un tamaño de repositorio de 19,0 GB y un backbone de lenguaje Qwen3.5 dense reutilizado sobre las capas de mlx-vlm, acompañado de una torre de audio estilo Whisper con QFormer. Su relevancia actual radica en que permite búsqueda y recuperación cross-modal en local sobre Macs con Apple Silicon, sin depender de servicios en la nube, bajo licencia Apache-2.0 y con soporte de cuantización en variantes de 6 y 8 bits.

La ficha corresponde a la variante BF16, publicada el 24 de diciembre de 2026, con 72 descargas y 0 likes en el momento de la consulta. No es un modelo generador: la tarea declarada en el Hub es feature-extraction y la salida esperada son vectores normalizados, no texto ni respuestas conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje Qwen3.5 dense (mlx-vlm) con torre de audio Whisper-style + QFormer; token dedicado de embedding; pooling de último token |
| Parámetros totales | 9.470.492.920 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este repo, 18,94 GB); variantes 8-bit g64 (12,46 GB) y 6-bit g64 (10,73 GB); truncamiento Matryoshka a 64/128/256/512/1024/2048/4096 dimensiones |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), archivo único model.safetensors fusionado |

## Arquitectura y entrenamiento
El port mantiene la arquitectura del modelo base: el backbone de lenguaje se reasigna a las capas densas de Qwen3.5 de mlx-vlm; se elimina el lm_head y se añade una cabeza de pooling de último token que extrae el estado oculto del token etiquetado como token embedding (id 248077), aplica el corte Matryoshka, renormaliza en precisión bf16 y reproduce el comportamiento de embedding_output.py del repositorio original. La torre de audio, con frontend estilo Whisper y QFormer, está portada a MLX; el processor incluye su propio kernel sinc de 24 kHz a 16 kHz y las constantes mel en assets/, de modo que los WAV simples no requieren ffmpeg, mientras que MP3, M4A y la decodificación de vídeo delegan en ffmpeg o PyAV en tiempo de codificación. Los pesos son numéricamente los del modelo original, en BF16 y fusionados en un solo model.safetensors.

Respecto a los datos de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO), la información disponible no detalla nada al respecto: la model card se limita a remitir al informe técnico arXiv:2612.15097 y al repositorio de Tencent. La conversión se realizó con mlx 0.33.0 y mlx_vlm 0.8.0 el 24 de diciembre de 2026 a partir de la revisión upstream 933e6ef.

## Capacidades
- Generación de embeddings multimodales: texto, imagen, audio y vídeo con banda sonora en un único espacio vectorial de 4096 dimensiones.
- Truncamiento Matryoshka configurable a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones, útil para indexar a distintas escalas sin reentrenar.
- Normalización L2 de los vectores emitidos, apta para similitud coseno y búsqueda aproximada.
- Codificación por lotes, con la restricción de usar relleno por la derecha (right padding), la misma limitación que el modelo upstream.
- Procesamiento de audio en formato WAV sin dependencias externas gracias al kernel sinc y las constantes mel embebidas; MP3, M4A y vídeo requieren ffmpeg o PyAV.
- Soporte de vídeo con audio integrado mediante use_audio_in_video=True; el vídeo sin pista de sonido no está implementado en esta versión del processor.
- Capacidad multilingüe limitada a chino e inglés (zh, en).
- Integración con mlx-vlm (registro nativo wemm_omni a partir de 0.9) y con oMLX (carga del modelo operativa, endpoint /v1/embeddings pendiente de la PR upstream #3049 de mlx-vlm).
- No dispone de generación de texto, tool calling, razonamiento agéntico ni modo thinking: es un modelo de extracción de características.

## Casos de uso
- Búsqueda multimodal en un corpus propio: indexar documentos textuales, imágenes, audios y vídeos con los mismos vectores y recuperar resultados cruzando modalidades, aprovechando el espacio compartido de 4096 dimensiones y el truncamiento Matryoshka para reducir el tamaño del índice.
- Búsqueda semántica de archivos de audio o videollamadas: transcribir conceptualmente audio y vídeo con banda sonora a embeddings y localizar fragmentos por consulta de texto, sin pasar por un ASR intermedio.
- Recomendación y deduplicación de contenido multimedia: generar vectores de imágenes y clips para detectar duplicados casi idénticos o agrupar contenido similar en un catálogo.
- Recuperación aumentada para asistentes de producto: usar los embeddings como primera etapa de un pipeline RAG sobre catálogos con fichas de texto y vídeo de demostración, siempre que el corpus esté en chino o inglés.
- Enrutado de consultas en aplicaciones locales de Mac: construir un clasificador de intenciones o un buscador de ejemplos few-shot sobre Apple Silicon sin salida a la red, con la variante 6-bit en máquinas de 32 GB.
- Indexación offline de archivos personales en macOS: procesar carpetas de fotos, clips y audios en local para un buscador personal, aprovechando que la decodificación WAV no requiere ffmpeg y que la licencia Apache-2.0 permite uso comercial.
- Evaluación comparativa de modelos de embedding: usar las distintas dimensiones Matryoshka para medir la degradación de recall a 64, 256 o 512 dimensiones frente a 4096 en un benchmark interno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a un archivo EVAL.md del propio repositorio con datos de calidad de recuperación, determinismo, memoria y throughput medidos en un Apple M5 Ultra con 256 GB de memoria unificada, pero las cifras concretas no se inclu yen en la información proporcionada. Tampoco hay datos comparativos de MMLU, HumanEval, GSM8K ni de benchmarks de recuperación (MTEB, MMEB) en las fuentes consultadas.

## Requisitos de hardware
- VRAM/unified memory estimada para inferencia: BF16 ocupa 18,94 GB de pesos y unos 19,1 GB residentes (RSS medido); 8-bit g64 ocupa 12,46 GB de pesos y 12,6 GB residentes; 6-bit g64 ocupa 10,73 GB de pesos y 10,9 GB residentes.
- GPU recomendadas: exclusivamente Apple Silicon; el equipo de referencia para las mediciones es un Apple M5 Ultra con 256 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon; la variante 6-bit cabe en 32 GB (pico de codificación de 13,9 GB) y es la recomendada para máquinas de 32 GB. Las variantes 8-bit y BF16 requieren 64 GB o más. No funciona en GPUs NVIDIA, AMD ni en CPU x86, al ser un port nativo de MLX.
- Opciones de despliegue: mlx-vlm >= 0.9 con trust_remote_code=True (registro nativo wemm_omni); en mlx-vlm 0.8.x se carga mediante un shim disponible en la revisión a9a2df7e del repositorio; también se puede cargar en oMLX, aunque el endpoint /v1/embeddings no sirve todavía esta arquitectura y las llamadas deben ir por la API de Python.
- Requisitos de entorno: macOS, Python 3.11+, mlx >= 0.33 y mlx-vlm >= 0.9; ffmpeg o PyAV para MP3, M4A y vídeo.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que figuran en EVAL.md.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiohow/WeMM-Embedding-Omni-9B-MLX (BF16) | 9.470.492.920 | no disponible | texto, imagen, audio, vídeo con audio | Apache-2.0 | MLX en Hugging Face |
| aiohow/WeMM-Embedding-Omni-9B-MLX-8bit | no disponible | no disponible | texto, imagen, audio, vídeo con audio | Apache-2.0 | MLX en Hugging Face |
| aiohow/WeMM-Embedding-Omni-9B-MLX-6bit | no disponible | no disponible | texto, imagen, audio, vídeo con audio | Apache-2.0 | MLX en Hugging Face |
| tencent/WeMM-Embedding-Omni-9B | no disponible | no disponible | texto, imagen, audio, vídeo con audio | Apache-2.0 | Hugging Face (upstream, revisión 933e6ef) |

No se dispone en la información proporcionada de modelos comparables de otros fabricantes (por ejemplo, alternativas de embedding multimodal de 7B a 10B) con los que contrastar parámetros, contexto o rendimiento; por tanto, esa comparación queda como no disponible.

## Limitaciones y advertencias
- No mezclar niveles de cuantización en un mismo índice: los vectores de consulta y de documento deben proceder del mismo nivel; según el autor, la similitud coseno entre 6-bit y BF16 baja hasta 0,9931, lo que introduce ruido en el ranking entre niveles.
- Los vídeos de más de 360 s se truncan silenciosamente a los primeros 360 s en el processor; hay que trocear antes de indexar.
- El vídeo sin pista de audio no está implementado en esta compilación del processor; es obligatorio pasar use_audio_in_video=True.
- La codificación por lotes exige relleno por la derecha (right padding), igual que el modelo upstream.
- Solo chino e inglés: cualquier corpus en castellano u otros idiomas no está soportado de forma declarada.
- Al ser un modelo de embedding, no genera respuestas ni texto; cualquier caso de uso generativo requiere emparejarlo con otro modelo.
- El soporte en oMLX está incompleto: la carga funciona, pero el endpoint /v1/embeddings no está operativo hasta que aterrice la PR #3049 de mlx-vlm.
- En mlx-vlm 0.8.x hace falta recurrir al shim (revisión a9a2df7e); con versiones más antiguas o sin trust_remote_code=True la carga falla.
- Dependencia de Apple Silicon y macOS: no hay ejecución en GPU x86 ni en servidores NVIDIA.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de errores de recuperación por degradación de recall al truncar Matryoshka a dimensiones bajas; conviene validar la dimensión mínima aceptable en el dominio propio.
- Licencia Apache-2.0: uso comercial permitido con atribución; los pesos base, la arquitectura y la receta del token embedding proceden de Tencent WeChat Vision.
- Los datos de entrenamiento, sesgos y composición del dataset no están documentados en la información disponible, lo que dificulta una auditoría completa antes de producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Repositorio upstream: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante 8-bit: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Informe técnico: https://arxiv.org/abs/2612.15097
- Repositorio de Tencent WeMM-Embedding: https://github.com/Tencent/WeMM-Embedding
- PR upstream de registro en mlx-vlm: Neywa-Labs/mlx-vlm#3049
- Evaluación del port: archivo EVAL.md dentro del repositorio de Hugging Face
