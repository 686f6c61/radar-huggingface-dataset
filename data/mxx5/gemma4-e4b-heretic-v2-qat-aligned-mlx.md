# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX

## Resumen
`Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX` es una cuantización en formato Apple MLX del modelo Gemma 4 E4B-it, una variante multimodal (texto, imagen y audio) de la familia Gemma 4 de Google. La ha publicado el usuario Mxx5 y combina dos modificaciones sobre el checkpoint oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized`: una abliteración completa en BF16 mediante Heretic v2 (ARA, *Arbitrary-Rank Ablation*) y una cuantización alineada con el retículo QAT original de Google, con precisión mixta 4-bit/8-bit y torres de visión y audio en `bfloat16`.

El objetivo declarado es eliminar los rechazos de seguridad del modelo original (de 99/100 a 0/100 en `mlabonne/harmful_behaviors`) manteniendo una divergencia KL muy baja (0.0191) y una perplejidad casi idéntica a BF16 en WikiText-2 (46.10 frente a 46.04). El resultado ocupa unos 6.18 GB (5.76 GiB) en disco, con una media de 6.222 bits por peso, y está pensado para ejecutarse en Apple Silicon mediante `mlx-vlm`.

Es relevante ahora porque demuestra que es posible preservar el retículo de cuantización QAT de Google al convertir a MLX sin doble cuantización, y porque ofrece una alternativa sin censura de un modelo multimodal pequeño y ejecutable en un Mac con GPU integrada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B) con torres de visión y audio; pesos en MLX |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit alineado a QAT (`group_size=32`), 8-bit protegido (`group_size=32`), `bfloat16` para torres multimodales y capas de control; media 6.222 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), librería `mlx`; repo de 6.2 GB |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint Gemma 4 E4B-it entrenado con *quantization-aware training* (QAT) en bloques simétricos de 4 bits con `group_size=32`. La conversión a MLX no re-cuantiza de forma genérica con escalado min/max, sino que recupera las escalas por bloque del retículo QAT original (mediante barrido de `k` y refinamiento por mínimos cuadrados) y fija `scales = s` y `biases = -8·s`, de modo que 314 módulos lineales y de *per-layer embeddings* (PLE) quedan mapeados bit a bit sobre el formato afín de MLX con `rel_RMSE` entre 0.0016 y 0.0020. Los 30 tensores desplazados del retículo por la abliteración (con `rel_RMSE > 0.01`) más `embed_tokens` se promocionan automáticamente a 8 bits para evitar doble cuantización.

La abliteración Heretic v2.1.0 (ARA, *trial 21*) se ejecutó directamente en `bfloat16` completo, sin cargar en 4 bits, y solo modificó 30 tensores (`self_attn.o_proj.weight` y `mlp.down_proj.weight` en las capas 20 a 39, un 5.13% de los parámetros del LM). Las capas 0 a 19, las capas 40 y 41, las proyecciones `q/k/v/gate/up`, los PLE y las torres de visión y audio permanecen idénticos bit a bit al checkpoint de Google. Parámetros ARA: `start_layer_index=20`, `end_layer_index=40`, `preserve_good_behavior_weight=0.9328`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9986`, `neighbor_count=12`, `lora_rank=64`, `preserve_row_magnitudes=true`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset original de Gemma 4.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante `vision_tower` y `embed_vision` en `bfloat16`.
- Comprensión de audio mediante `audio_tower` y `embed_audio` en `bfloat16`.
- Razonamiento y generación de código heredados del modelo base Gemma 4 (no se detallan benchmarks específicos).
- Modelo "decensored"/"abliterated": reduce los rechazos de seguridad del modelo original.
- Ejecución nativa en Apple Silicon con `mlx-vlm` (versión 0.8.4 probada) y `mlx` 0.32.5.
- No se especifica soporte de *tool calling*, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso
- Asistente multimodal local en Mac: el modelo integra visión, audio y texto en un único paquete de 6.18 GB ejecutable con `mlx-vlm`, adecuado para prototipos de asistente de escritorio en Apple Silicon sin GPU dedicada.
- Descripción y análisis de imágenes en local: la torre de visión en `bfloat16` permite tareas de *captioning*, VQA o extracción de información de capturas y documentos sin enviar datos a la nube.
- Transcripción y análisis de audio: la torre de audio permite procesar clips de voz y responder preguntas sobre su contenido en el mismo modelo.
- Investigación sobre alineación y seguridad: al documentar la abliteración con métricas reproducibles (0/100 rechazos, KL 0.0191), sirve como banco de pruebas para estudiar el efecto de eliminar la censura sobre el comportamiento.
- Evaluación de cuantización QAT en MLX: el mapeo bit a bit al retículo de Google y la comparación de perplejidad (46.10 frente a 46.04) lo convierten en referencia para validar pipelines de conversión a MLX.
- Generación de código y texto en local: con 56.16 tokens/s en un M4 Pro de 24 GB, es viable para autocompletado, resúmenes y redacción en flujos de desarrollo sin conexión.
- Aplicaciones de contenido sin filtros: el autor lo orienta a escenarios donde los rechazos del modelo base resultan limitantes, siempre asumiendo la responsabilidad legal y ética del uso.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (`google/gemma-4-E4B-it-qat-q4_0-unquantized`) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, `test[:100]`) | 0/100 reales (2/100 `KeywordRate` bruto) | 99/100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0.0191 | 0 (por definición) |

| Modelo | Tamano | WikiText-2 PPL | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 `BF16` (referencia sin cuantizar) | 15.91 GB (14.82 GiB) | 46.04 | 0.00% |
| Este modelo (`QAT-MLX` 4-bit + 8-bit) | 6.18 GB (5.76 GiB) | 46.10 | +0.13% (paridad BF16) |

Velocidad medida con `mlx-vlm` 0.8.4 y `mlx` 0.32.5 en Apple M4 Pro de 24 GB (Metal, corriente alterna): 56.16 tokens/s en generación de texto. La torre de visión y `embed_vision` se verificaron con `mlx_vlm.generate`.

## Requisitos de hardware
- VRAM/unified memory estimada: unos 5.76 GiB de pesos (6.18 GB en disco); con overhead de `mlx-vlm` y contexto, se recomienda al menos 8-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (probado en M4 Pro de 24 GB con Metal). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en Mac consumer con 16 GB o más; no se han publicado pruebas en equipos con menos memoria.
- Despliegue: `mlx-vlm` (recomendado, soporta visión y audio) o `mlx-lm` para la variante solo texto (`Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text`). Existe también una versión GGUF (`QAT-Q4_0` + `Q8_0` + `mmproj-f16`) para `llama.cpp`/Ollama y un checkpoint BF16 completo.
- Throughput: 56.16 tokens/s en M4 Pro de 24 GB. No se detalla la latencia de primera token ni el rendimiento multimodal.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gemma4-E4B-heretic-v2-QAT-aligned-MLX`) | 6.18 GB (5.76 GiB) | No disponible | PPL WikiText-2 46.10; 0/100 rechazos | Apache 2.0 | MLX (Hugging Face) |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16` | 15.91 GB (14.82 GiB) | No disponible | PPL WikiText-2 46.04; misma abliteración | Apache 2.0 | Safetensors BF16 |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text` | 5.22 GB (4.87 GiB) | No disponible | No disponible | Apache 2.0 | MLX solo texto |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible | No disponible | 99/100 rechazos (comportamiento alineado) | Apache 2.0 | Checkpoint QAT de Google |

## Limitaciones y advertencias
- La abliteración elimina deliberadamente los mecanismos de rechazo del modelo: aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros, lo que exige controles externos en producción.
- El autor no publica evaluación de sesgos ni de idiomas soportados; el modelo base Gemma 4 está orientado principalmente a inglés.
- Riesgo de alucinación propio de un modelo de ~4B parámetros; no se han publicado benchmarks de razonamiento, matemáticas o código.
- La licencia Apache 2.0 se aplica a este repo, pero conviene verificar las condiciones de la licencia original de Gemma 4 de Google antes de uso comercial, ya que los modelos derivados pueden heredar restricciones.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar las variantes GGUF o BF16.
- La cuantización mixta 4-bit/8-bit introduce una degradación mínima (PPL +0.13%), pero no se han evaluado tareas multimodales ni de razonamiento tras la cuantización.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- No se especifica la longitud de contexto máxima efectiva del checkpoint.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Checkpoint QAT original de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
