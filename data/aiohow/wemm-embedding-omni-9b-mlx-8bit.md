# aiohow/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B es un modelo multimodal de generacion de embeddings desarrollado por WeChat Vision (Tencent) que proyecta texto, imagen, audio y video con pista de sonido en un unico espacio vectorial compartido de 4096 dimensiones. Los vectores se extraen del estado oculto del token dedicado `embedding`, se normalizan en L2 y admiten truncado Matryoshka en 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones, lo que permite ajustar el coste de almacenamiento e indexado.

La ficha corresponde a un port no oficial a MLX en cuantizacion de 8 bits (grupo 64), publicado por el usuario `aiohow` para Apple Silicon. El backbone de lenguaje (Qwen3.5 dense) se cuantiza de forma afina, mientras que la tabla de embeddings, la torre de vision y la torre de audio permanecen en BF16. El repositorio pesa 12,5 GB y requiere aproximadamente 12,6 GB residentes en memoria unificada.

Su relevancia radica en dos factores: ofrece recuperacion intermodal (texto frente a imagen, audio o video) con un unico modelo y una sola interfaz, y lo hace ejecutable en hardware de Apple sin GPU dedicada, algo poco habitual en modelos de embedding omnicanal de este tamano. La calidad se mantiene practicamente intacta frente a la version BF16 (coseno minimo 0,999019 sobre 64 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con torre de vision, torre de audio (frontend tipo Whisper + QFormer) y backbone de lenguaje Qwen3.5 dense; pooling por ultimo token del token `embedding` (id 248077) |
| Parametros totales | 9B (segun el identificador del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afin (grupo 64) en las capas Linear del backbone, 248 capas; embeddings, torre de vision y torre de audio en BF16. Existen variantes BF16 y 6 bits del mismo port |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` con `mlx-vlm >= 0.9` |
| Dimension del embedding | 4096 con truncado Matryoshka a 64/128/256/512/1024/2048/4096 |
| Modalidades de entrada | Texto, imagen, audio y video con banda sonora |
| Tamano del repo | 12,5 GB (pesos: 12,46 GB; 10,52 bits por peso efectivos) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje denso Qwen3.5 con dos torres sensoriales: una torre de vision y una torre de audio formada por un frontend al estilo Whisper y un modulo QFormer. El port a MLX rebindea el backbone a las capas densas de Qwen3.5 de mlx-vlm, elimina el `lm_head` y anade una cabeza de pooling por ultimo token sobre el token especial `embedding`, con renormalizacion del prefijo BF16 y truncado MRL, replicando la implementacion `embedding_output.py` del modelo original. Todas las entradas, sea cual sea su modalidad, se proyectan al mismo espacio vectorial de 4096 dimensiones, lo que habilita la busqueda cruzada entre modalidades.

No se ha publicado en la informacion disponible el detalle del corpus de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO). El informe tecnico asociado es arXiv:2612.15097. En el port, las 248 capas Linear del backbone se cuantizan a 8 bits con grupo 64, y el procesador incluye un kernel sinc propio para remuestrear audio de 24 kHz a 16 kHz y las constantes mel en `assets/`, de modo que los WAV no necesitan ffmpeg; MP3, M4A y la decodificacion de video delegan en ffmpeg o PyAV. Frente a la salida BF16, sobre 64 muestras (46 de texto y 18 de audio/video) el port alcanza un coseno minimo de 0,999019 y una media de 0,999634.

## Capacidades

- Generacion de embeddings de texto con vectores normalizados en L2 de hasta 4096 dimensiones.
- Embeddings de imagen, audio y video con banda sonora en el mismo espacio vectorial que el texto.
- Truncado Matryoshka a 64, 128, 256, 512, 1024, 2048 y 4096 dimensiones sin reindexar el modelo.
- Recuperacion intermodal: busqueda de texto a imagen, texto a audio, texto a video y viceversa.
- Audio en formato WAV sin dependencias externas (kernel sinc y constantes mel incluidas en el procesador).
- Decodificacion de MP3, M4A y video mediante ffmpeg o PyAV en el momento de la codificacion.
- Soporte de procesamiento por lotes con relleno a la derecha.
- Idiomas chino e ingles.
- No es un modelo generativo: ha eliminado `lm_head` y no dispone de tool calling, modo pensamiento ni agentes.

## Casos de uso

- Busqueda intermodal en catalogo multimedia: indexar imagenes, clips de audio y videos con un unico indice de vectores de 4096 dimensiones y consultar con texto en lenguaje natural, gracias a que todas las modalidades comparten espacio.
- Recomendacion de contenido audiovisual: generar embeddings de trailers o capitulos con audio, truncarlos a 256 o 512 dimensiones para reducir memoria y usar similitud coseno para alimentar un motor de recomendacion.
- Deteccion de duplicados y near-duplicates de video: el modelo tolera la reencodificacion porque la version de 8 bits mantiene un coseno minimo de 0,999019 frente a BF16, suficiente para umbrales de deduplicacion.
- Recuperacion aumentada por documento (RAG) en corpus mixtos: combinar articulos, capturas de pantalla y notas de voz en una sola base vectorial y usar Matryoshka para ajustar la precision frente al coste de almacenamiento.
- Moderacion y categorizacion automatica de contenido: clasificar clips con audio en categorias tematicas mediante clasificadores sobre los embeddings, ejecutandolo en un Mac local sin GPU dedicada.
- Indexacion de archivos de audio clinico o de reunion: transcribir no es necesario para buscar, ya que el embedding de audio permite localizar segmentos por consulta en texto, aunque el modelo solo maneja zh y en.
- Prototipado en Apple Silicon: desarrollar y validar pipelines de embedding multimodal en un Mac de 64 GB o mas con MLX antes de migrar a un despliegue en servidor con la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion aportados son las metricas de fidelidad del port cuantizado frente a BF16 y las referencias a un archivo `EVAL.md` del repositorio que no se ha incluido en la informacion.

| Metrica | 8 bits frente a BF16 | 6 bits frente a BF16 |
|---|---|---|
| Coseno minimo (64 muestras: 46 texto, 18 audio/video) | 0,999019 | 0,9931 |
| Coseno medio | 0,999634 | No disponible |
| Muestras evaluadas | 64 | No disponible |

## Requisitos de hardware

- Memoria: aproximadamente 12,6 GB residentes (RSS medido) para la version de 8 bits; el autor recomienda equipos con 64 GB de memoria unificada o mas.
- Para Macs de 32 GB se recomienda la variante de 6 bits (10,9 GB residentes, pico de codificacion por debajo de 14 GB).
- Hardware objetivo: Apple Silicon (mediciones realizadas en un Apple M5 Ultra con 256 GB de memoria unificada). No es compatible con GPU NVIDIA ni AMD por ser un port MLX.
- GPU dedicadas: no aplica; no hay soporte CUDA en esta variante.
- Despliegue: libreria MLX con `mlx-vlm >= 0.9` y `mlx >= 0.33`, carga con `trust_remote_code=True`. En mlx-vlm 0.8.x se debe usar la revision del shim (`git checkout 5a5963ee`).
- oMLX: permite cargar el modelo en `~/.omlx/models/` con `trust_remote_code` activado, pero el endpoint `/v1/embeddings` todavia no sirve esta arquitectura; las llamadas deben ir por la API de Python.
- Latencia y throughput: no disponibles en la informacion proporcionada (el autor remite a `EVAL.md`).

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Licencia | Plataforma de ejecucion |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX-8bit (este) | 9B, cuantizado a 8 bits | Texto, imagen, audio, video | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| WeMM-Embedding-Omni-9B-MLX (BF16) | 9B | Texto, imagen, audio, video | No disponible | Apache-2.0 | Apple Silicon (MLX), 19,1 GB residentes |
| WeMM-Embedding-Omni-9B-MLX-6bit | 9B, cuantizado a 6 bits | Texto, imagen, audio, video | No disponible | Apache-2.0 | Apple Silicon (MLX), 10,9 GB residentes |
| tencent/WeMM-Embedding-Omni-9B (base) | 9B | Texto, imagen, audio, video | No disponible | Apache-2.0 | Original de Tencent, no especificado |

No se dispone en la informacion proporcionada de modelos comparables de otras familias con las mismas capacidades omnicanales para cuantificar diferencias de rendimiento.

## Limitaciones y advertencias

- No mezclar tiers en un mismo indice: los vectores de consulta y de documento deben provenir del mismo tier. La comparacion 8 bits contra BF16 baja hasta 0,9990 y 6 bits contra BF16 hasta 0,9931, lo que introduce ruido de ranking en el umbral de recuperacion.
- Los videos de mas de 360 segundos se truncan silenciosamente a los primeros 360 segundos en el procesador; hay que trocear antes de indexar.
- El video sin banda sonora no esta implementado en esta version del procesador; es obligatorio pasar `use_audio_in_video=True`.
- La codificacion por lotes exige relleno a la derecha, igual que la version original.
- Solo chino e ingles: no hay soporte declarado para castellano ni otros idiomas, por lo que la calidad en consultas en espanol no esta garantizada.
- La cuantizacion afecta solo al backbone; las torres de vision y audio en BF16 mantienen el consumo de memoria elevado.
- El modelo no genera texto ni responde instrucciones: cualquier uso generativo requiere emparejarlo con otro modelo.
- El endpoint `/v1/embeddings` de oMLX no soporta todavia esta arquitectura; en produccion habria que usar la API de Python o esperar a la integracion del PR #3049.
- Sin resultados publicados de benchmarks de recuperacion comparables: la eleccion frente a alternativas solo puede apoyarse en la evaluacion descrita en `EVAL.md`.
- La licencia Apache-2.0 permite uso comercial, pero el port no es oficial de Tencent y su mantenimiento depende del autor del repositorio.
- Riesgo de alucinacion: no aplica en sentido generativo, pero los embeddings pueden producir falsos positivos de similitud en contenidos atipicos o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante BF16 del port: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX
- Variante de 6 bits del port: https://huggingface.co/aiohow/WeMM-Embedding-Omni-9B-MLX-6bit
- Repositorio del proyecto original: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.15097
- Pull request de registro nativo en mlx-vlm: Neywa-Labs/mlx-vlm#3049
- Archivo de evaluacion citado en la model card: `EVAL.md` del repositorio (no incluido en la informacion disponible)
