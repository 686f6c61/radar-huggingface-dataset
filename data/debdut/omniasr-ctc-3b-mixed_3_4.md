# debdut/omniasr-ctc-3b-mixed_3_4

## Resumen

`omniasr-ctc-3b-mixed_3_4` es una conversión cuantizada en formato MLX del modelo de reconocimiento automático del habla (ASR) `facebook/omniASR-CTC-3B`. Lo publica el usuario `debdut` en Hugging Face y está pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX. El modelo original es un sistema CTC (Connectionist Temporal Classification) multilingüe que cubre más de 1.600 idiomas con un vocabulario SentencePiece de 9.812 tokens.

La conversión aplica una cuantización mixta de 3, 4 y 8 bits con `group_size=64`, lo que da una media de 4,04 bits por peso. Las proyecciones `model_dim_proj` y `final_proj` se mantienen a 8 bits, las capas primera y última del encoder y la self-attention a 4 bits, las capas FFN a 3 bits y las convoluciones y normalizaciones a 16 bits. El resultado es un checkpoint de 1.556,8 MB en disco que, según la model card, alcanza un RTFx de 9,8x y un WER global del 26,85 % en una evaluación de 64 muestras y 8 idiomas.

Su relevancia radica en que permite desplegar un modelo ASR de escala 3B en un portátil o Mac con memoria unificada moderada, manteniendo capacidades de streaming, chunking de audio largo y timestamps a nivel de frame (stride de 20 ms), algo poco habitual en modelos ASR de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CTC (transformer con capas convolucionales y proyecciones), según la model card del modelo base |
| Parametros totales | 456.369.492 (metadatos del Hub); el nombre del repo indica 3B para el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; procesa audio por chunks con `--chunk-sec` y `--overlap-sec`) |
| Tipos de cuantizacion | Mixta 3/4/8 bits con `group_size=64` (media 4,04 bits); convs y norms a 16 bits |
| Idiomas soportados | 1.600+ idiomas (vocabulario SentencePiece de 9.812 tokens) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX de `facebook/omniASR-CTC-3B`, un sistema ASR basado en CTC. La model card detalla la distribución de precisión de la cuantización: `model_dim_proj` y `final_proj` a 8 bits, primera y última capa del encoder junto con la self-attention a 4 bits, capas FFN a 3 bits, y convoluciones y normalizaciones a 16 bits. Esta combinación busca preservar la sensibilidad numérica de las capas de entrada/salida y de atención mientras reduce el coste de las FFN, que concentran la mayor parte de los parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es un sistema CTC, por lo que la decodificación es no autorregresiva y no emplea un decoder generativo. La conversión mantiene las capacidades de chunking de audio largo y streaming chunk-by-chunk del modelo original, así como la extracción de timestamps a nivel de frame con un stride de 20 ms.

## Capacidades

- Reconocimiento automático del habla multilingüe en más de 1.600 idiomas con un vocabulario SentencePiece de 9.812 tokens.
- Decodificación CTC no autorregresiva, lo que reduce la latencia frente a modelos encoder-decoder.
- Chunking de audio largo mediante `--chunk-sec` y `--overlap-sec`.
- Streaming chunk-by-chunk con `--stream`.
- Timestamps a nivel de frame con `--timestamps` y stride de 20 ms.
- Ejecución en Apple Silicon mediante MLX, con carga del checkpoint en 0,28 s y pico de memoria Metal de 2.470,2 MB según la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en Mac: el modelo procesa audio largo mediante chunking con solapamiento y devuelve timestamps por frame, lo que permite generar actas con marcas temporales sin depender de la nube.
- Subtitulado automático de vídeo: los timestamps de 20 ms de stride permiten alinear cada token CTC con el eje temporal del vídeo, facilitando la generación de subtítulos SRT.
- Atención al cliente en tiempo real en idiomas minoritarios: al cubrir más de 1.600 idiomas y soportar streaming, puede transcribir llamadas en lenguas con pocos recursos donde los modelos comerciales fallan.
- Dictado y accesibilidad en portátil: con 1,5 GB de checkpoint y 2,5 GB de pico de memoria Metal, cabe en un MacBook con memoria unificada moderada y permite dictado local sin conexión.
- Pipeline de análisis de llamadas: la decodificación CTC no autorregresiva y el RTFx de 9,8x permiten procesar lotes de grabaciones en tiempo razonable para extracción de métricas y búsqueda por palabras clave.
- Investigación en ASR multilingüe: el checkpoint cuantizado sirve como base para experimentos de fine-tuning o evaluación en idiomas de bajos recursos sin necesidad de GPU dedicada.
- Transcripción de contenido audiovisual para indexación: combinando chunking y timestamps se puede indexar un archivo de audio largo por segmentos temporales para búsqueda posterior.

## Benchmarks y rendimiento

Datos de la model card (evaluación de 64 muestras en 8 idiomas):

| Metrica | Valor |
|---|---|
| Tamano en disco (`model.safetensors`) | 1.556,8 MB |
| Pico de memoria Metal | 2.470,2 MB |
| Tiempo de carga | 0,28 s |
| RTFx | 9,8x |
| WER global | 26,85 % |
| CER global | 8,20 % |

WER % / CER % por idioma:

| `bn` | `en` | `hi` | `kn` | `ml` | `mr` | `ta` | `te` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 24,3/6,8 | 11,5/4,9 | 15,4/4,9 | 23,0/5,6 | 29,2/4,5 | 45,7/10,2 | 53,7/23,8 | 21,7/3,8 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1.556,8 MB en disco; pico de memoria Metal de 2.470,2 MB según la model card.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con al menos 4 GB de memoria unificada disponibles; el pico medido es de 2,47 GB.
- Opciones de despliegue: MLX con el script `infer_mlx.py` incluido en el repo; descarga mediante `hf download` (con soporte de `HF_ENDPOINT` para LocalHub). No se documentan vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: RTFx de 9,8x y tiempo de carga de 0,28 s en el hardware de evaluación (no especificado en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `debdut/omniasr-ctc-3b-mixed_3_4` | 456M (metadatos Hub); 3B nominal | Chunking y streaming | 1.600+ | No disponible | safetensors (MLX) |
| `facebook/omniASR-CTC-3B` | 3B | Chunking y streaming | 1.600+ | No disponible | safetensors |
| Whisper large-v3 | 1.550M | 30 s por ventana | ~99 | MIT (según publicación original) | safetensors, GGUF |
| Whisper large-v3-turbo | 809M | 30 s por ventana | ~99 | MIT (según publicación original) | safetensors, GGUF |

La comparativa se limita a datos conocidos de los modelos citados; no se dispone de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- El WER es muy desigual entre idiomas: 11,5 % en inglés frente a 53,7 % en tamil o 45,7 % en maratí, lo que desaconseja su uso en producción para esos idiomas sin evaluación previa.
- La licencia no está disponible en los metadatos del Hub; antes de uso comercial hay que verificar la licencia del modelo base `facebook/omniASR-CTC-3B`.
- Es una conversión cuantizada de terceros: la cuantización mixta 3/4/8 bits introduce degradación respecto al modelo original, no cuantificada en la model card.
- Solo se documenta ejecución en MLX (Apple Silicon); no hay soporte declarado para CUDA, vLLM ni llama.cpp.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026 según los metadatos; no hay evidencia de uso en producción ni de mantenimiento.
- El pipeline no está declarado en el Hub, por lo que las herramientas estándar de `transformers` pueden no cargarlo directamente.
- Al ser un modelo CTC, no genera texto libre ni mantiene contexto conversacional; su única salida es la transcripción y los timestamps.
- La evaluación reportada es de solo 64 muestras en 8 idiomas, insuficiente para caracterizar el rendimiento en los más de 1.600 idiomas declarados.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/omniasr-ctc-3b-mixed_3_4
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-3B
