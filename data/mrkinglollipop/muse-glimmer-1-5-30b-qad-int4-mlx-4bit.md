# MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario MrKingLollipop. Se trata de un transformer causal denso de 29,6B de parámetros con un codificador de visión ViT-G/14 de aproximadamente 1,8B adicionales, orientado a tareas de image-text-to-text, con soporte de tool calling y decodificación especulativa mediante un drafter DFlash-2 emparejado.

La particularidad técnica de este repositorio es que no re-cuantiza los pesos: preserva de forma bit-exacta los códigos `uint4` entrenados por Meta mediante Quantization-Aware Distillation (QAD), y solo reempaqueta la rejilla de cuantización de `group_size=256` a `group_size=64` en formato afín nativo de MLX. Esto evita la degradación de perplejidad de entre +3,1% y +3,7% que introduce la re-cuantización PTQ ingenua, y desbloquea los kernels Q4 de prefill `gs=64` del Neural Accelerator de Apple M5 y el pruning `DraftVocabulary` de DFlash-2 en oMLX 0.8.7+.

Es relevante ahora porque permite ejecutar un modelo multimodal de ~30B en Apple Silicon con un footprint combinado de unos 19,28 GB (17,40 GB de pesos objetivo más 1,87 GB del drafter) y una caché KV de aproximadamente 1,74 GB a 128K de contexto en BF16 completo, con throughput verificado de 164-170 tok/s en decodificación de código de un solo stream sobre M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (52 capas, hidden_size=6656, intermediate_size=19968, SwiGLU, gated attention, 32 cabezas Q / 2 cabezas KV, head_dim=128) + ViT-G/14 Perception Encoder de ~1,8B (50 capas) |
| Parametros totales | 29,6B (lenguaje) + ~1,8B (vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (mencionado en el calculo de cache KV); patron de atencion hibrido 3:1 con 39 capas de ventana deslizante local |
| Tipos de cuantizacion | 4-bit afín MLX (`group_size=64`) en el language model; 4-bit afín `gs=32` y 8-bit afín `gs=32` en capas del vision tower; capas no cuantizadas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 4 shards, 2.872 tensores, 17,38 GB de pesos |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con `hidden_size=6656`, `intermediate_size=19968`, activaciones SwiGLU, gated attention y una configuración de 32 cabezas de query frente a 2 cabezas KV (`head_dim=128`). El patrón de atención es híbrido 3:1, con 39 capas de ventana deslizante local, lo que reduce el coste de atención en contextos largos. El componente de visión es un Perception Encoder ViT-G/14 de 50 capas y ~1,8B de parámetros, referenciado en el paper arXiv:2504.13181.

El checkpoint original de Meta fue entrenado con Quantization-Aware Distillation (QAD) usando su formato empaquetado `fractional_q4` con `group_size=256`, donde `w = (q + offset) * scale` con `q` en `{0..15}`. La conversión de este repositorio realiza un repack algebraico que preserva la rejilla: los códigos `uint4` se reinterpretan sin modificación (de `uint8` empaquetado `[N, K/2]` a palabras `uint32` `[N, K/8]`), y cada `scale` y `bias` de `gs=256` se replica en 4 sub-bloques consecutivos de `gs=64`. Las escalas y sesgos se calculan en FP32 y se convierten de `float16` a `bfloat16` (redondeo medio relativo de ~0,5%, 1 ULP de BF16, con error RMS relativo verificado inferior al 1%). En el vision tower, las capas 4-bit provienen de pesos PTQ `int4_affine (gs=32)` de Meta y las capas 8-bit de códigos `int8` simétricos desplazados lossivamente en +128. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo causal denso de 29,6B parámetros.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante el Perception Encoder ViT-G/14 de 50 capas.
- Tool calling / function calling, según las etiquetas del repositorio.
- Decodificación especulativa con un drafter DFlash-2 emparejado (1,87 GB / 1,74 GiB), con pruning `DraftVocabulary` en oMLX 0.8.7+.
- Contexto largo de hasta 128K tokens con caché KV de ~1,74 GB en BF16 completo.
- Patrón de atención híbrido 3:1 que combina 39 capas de ventana deslizante local con capas de atención completa.
- Ejecución optimizada en Apple Silicon: kernels Q4 de prefill `gs=64` del Neural Accelerator de Apple M5 y `quantized_matmul` nativo en `bfloat16`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de código en local sobre Apple Silicon: el modelo puede ejecutar tareas de generación y edición de código con tool calling integrado, aprovechando el throughput verificado de 164-170 tok/s en decodificación de un solo stream y 188,4 tok/s agregados con 4 agentes concurrentes sobre M5 Max.
- Asistente multimodal de escritorio: al soportar image-text-to-text, puede analizar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones textuales, todo dentro de la memoria unificada de un Mac con M5.
- Procesamiento de documentos largos: con 128K de contexto y una caché KV de solo ~1,74 GB, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas sin truncar.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 128K, con tool calling para consultar sistemas externos (pedidos, tickets, CRM).
- Pipelines de CI/CD con revisión de código: el modelo puede integrarse como revisor automático de pull requests, generando comentarios y parches con latencia de decodificación de 83,2 tok/s a 16K de contexto.
- Investigación y prototipado de modelos multimodales: el script `convert_glimmer15_mlx.py` incluido permite auditar y reproducir la conversión desde los checkpoints de Meta, útil para estudiar QAD y reempaquetado de rejillas de cuantización.
- Generación aumentada por recuperación (RAG) en local: la combinación de contexto largo y cuantización 4-bit permite indexar y consultar corpus extensos sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de throughput en hardware Apple M5 Max con oMLX 0.8.9:

| Metrica | Valor |
|---|---|
| Decodificacion single-stream (codigo) | 164-170 tok/s |
| Decodificacion e2e en caliente | 154 tok/s |
| Agregado e2e con 4 agentes concurrentes | 188,4 tok/s |
| Suma de decodificacion con 4 agentes | 245,0 tok/s |
| Decodificacion a 16K de contexto | 83,2 tok/s |
| Degradacion de perplejidad evitada frente a PTQ naive | +3,1% a +3,7% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,40 GB (16,21 GiB) de pesos objetivo más 1,87 GB (1,74 GiB) del drafter DFlash-2, para un total combinado de 19,28 GB (~17,95 GiB); añadir ~1,74 GB de caché KV a 128K de contexto en BF16.
- GPU recomendadas: Apple Silicon con M5 (Neural Accelerator para kernels Q4 `gs=64`); el autor verificó el rendimiento en M5 Max con oMLX 0.8.9.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el footprint combinado de ~19,3 GB más caché KV requiere configuraciones de 24 GB o superiores).
- Opciones de despliegue: oMLX 0.8.7+ (con DFlash-2 y `PackedLinear` NAX de M5), `mlx-vlm`, `mlx 0.32.5+`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 164-170 tok/s single-stream, 154 tok/s e2e en caliente, 188,4 tok/s agregados con 4 agentes, 83,2 tok/s a 16K de contexto (M5 Max, oMLX 0.8.9).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia directa es el checkpoint original de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4`, del que este repositorio es una conversión:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este) | 29,6B + ~1,8B vision | 128K | MLX 4-bit afín `gs=64` | Apache 2.0 | Hugging Face (10 descargas) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,6B + ~1,8B vision | 128K | `fractional_q4` `gs=256` | Apache 2.0 | Hugging Face (checkpoint base) |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B + ~1,8B vision | 128K | BF16 | Apache 2.0 | Hugging Face (checkpoint base) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de Meta entrenado con datos web, es esperable que herede sesgos habituales, pero no hay documentación al respecto en esta ficha.
- Riesgo de alucinación: no cuantificado; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el contexto máximo documentado es 128K; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Meta y del Perception Encoder, que pueden tener términos adicionales no reflejados en esta model card.
- El repositorio tiene solo 10 descargas y 0 likes, y fue creado en diciembre de 2026; es una conversión de la comunidad sin validación extensa más allá de las pruebas del autor en M5 Max.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 29,6B proviene de la model card del autor.
- La cuantización de escalas y sesgos de `float16` a `bfloat16` introduce un redondeo medio relativo de ~0,5% (1 ULP de BF16), con error RMS relativo verificado inferior al 1%; es una pérdida menor pero no nula.
- El rendimiento reportado depende de oMLX 0.8.7+ y de hardware Apple M5; en otras configuraciones de Apple Silicon o versiones de runtime los kernels NAX `gs=64` pueden no estar disponibles y el throughput será inferior.
- El drafter DFlash-2 es un repositorio separado; sin él, la decodificación especulativa no está activa y el throughput cae.
- No se mencionan resultados de benchmarks estándar, por lo que la calidad frente a alternativas no está verificada de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Checkpoint base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Checkpoint base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 emparejado: https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Script de conversión: `convert_glimmer15_mlx.py` (incluido en el repositorio)
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
