# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX

## Resumen

`Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX` es una cuantización en formato Apple MLX del modelo Gemma 4 E2B-it de Google, modificada mediante una técnica de "abliteración" (eliminación de direcciones de rechazo) denominada Heretic v2 (ARA, Arbitrary-Rank Ablation). El resultado es un modelo multimodal (texto, imagen y audio) que reduce los rechazos de 99/100 a 0/100 en el conjunto `mlabonne/harmful_behaviors`, manteniendo una divergencia KL de 0,0345 frente al original en `mlabonne/harmless_alpaca`.

La relevancia técnica de esta ficha reside en cómo se ha realizado la cuantización: en lugar de recuantizar con escalado genérico min/max, el autor mapea bit a bit el 90,42 % de los pesos del modelo de lenguaje sobre la retícula afín de 4 bits de MLX, preservando la geometría QAT original de Google. Los 40 tensores desplazados por la abliteración y el módulo `embed_tokens` se promocionan automáticamente a 8 bits, mientras que las torres de visión y audio permanecen en `bfloat16`. El resultado ocupa 4,30 GB (4,01 GiB) y alcanza una perplejidad en WikiText-2 de 64,44 frente a 64,51 del modelo BF16 de referencia.

Con 54 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de nicho orientado a usuarios de Apple Silicon que necesitan un modelo multimodal sin filtros de rechazo y con huella de memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con torres de visión y audio; detalles de capas y atención no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de HF no está verificado y el autor advierte de no inferir tamaño de pesos a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín (`group_size=32`, alineado con la retícula QAT de Google), 8-bit afín (`group_size=32`, capas protegidas), `bfloat16` (torres de visión y audio, normas y escalas); media global de 6,733 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), 4,30 GB (4,01 GiB) en el repositorio |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 E2B instruction-tuned entrenado con cuantización consciente (QAT) sobre una retícula simétrica de 4 bits con bloques de tamaño 32 (`w ≈ s · (q - 8)`, con `q ∈ {0..15}`). Sobre ese checkpoint se aplicó una abliteración Heretic v2.1.0 con el método ARA directamente en `bfloat16`, sin cargar pesos en 4 bits con `bitsandbytes`. La ablación modificó únicamente 40 tensores —las proyecciones `self_attn.o_proj.weight` y `mlp.down_proj.weight` de las capas 14 a 33—, lo que representa el 9,58 % de los parámetros del modelo de lenguaje. Los 1911 tensores restantes de 1951 quedaron bit-idénticos al checkpoint de Google.

La cuantización MLX se diseñó para no introducir doble error de cuantización: los 237 módulos lineales y de Per-Layer Embeddings no tocados se mapean bit a bit sobre la retícula afín de MLX (`w = scales · q + biases`) recuperando las escalas por bloque mediante barrido de `k` y refinamiento por mínimos cuadrados, con un error relativo RMSE de 0,0016–0,0020. Los 40 tensores desplazados por la abliteración (`rel_RMSE > 0,01`) y `embed_tokens` se promocionan a 8 bits. Las torres `vision_tower` y `audio_tower`, los embeddings multimodales, las normas y las escalas de capa se mantienen en `bfloat16`. Los hiperparámetros de la ablación incluyen `start_layer_index=14`, `end_layer_index=34`, `lora_rank=64`, `neighbor_count=2`, `preserve_good_behavior_weight=0,1787`, `steer_bad_behavior_weight=0,0012`, `overcorrect_relative_weight=0,8695` y `preserve_row_magnitudes=true`.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Procesamiento de imagen: pipeline `image-text-to-text` con torre de visión en `bfloat16`.
- Procesamiento de audio: torre de audio en `bfloat16` y embeddings multimodales (`embed_vision`, `embed_audio`).
- Razonamiento multi-turno y conversación con plantilla de chat (`apply_chat_template` de `mlx-vlm`).
- Comportamiento "uncensored": 0/100 rechazos en `mlabonne/harmful_behaviors` frente a 99/100 del modelo original.
- Capacidad de razonamiento y código: no documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).

## Casos de uso

- **Asistentes conversacionales en Apple Silicon sin filtros de contenido:** el modelo puede gestionar diálogos multi-turno con `temperature=1.0`, `top_p=0.95` y `top_k=64` usando `mlx-vlm` en un Mac con chip M-series, aprovechando su huella de 4,30 GB y su velocidad de 88,27 tok/s en M4 Pro.
- **Análisis de imagen y audio en local:** la preservación en `bfloat16` de `vision_tower` y `audio_tower` permite tareas de captioning, VQA y transcripción multimodal sin depender de servicios en la nube, algo relevante para prototipado con privacidad de datos.
- **Investigación sobre alineación y seguridad:** el par de métricas (0/100 rechazos, KL=0,0345) lo convierte en una referencia útil para estudiar el efecto de la abliteración ARA sobre modelos QAT y comparar con el checkpoint original de Google.
- **Evaluación de técnicas de cuantización QAT-aligned:** el diseño de mapeo bit a bit sobre la retícula afín de MLX sirve como caso de estudio reproducible para quienes quieren evitar el doble error de cuantización en despliegues MLX.
- **Prototipado de pipelines multimodales en portátiles:** con 4,30 GB de pesos y `mlx-vlm 0.8.4` sobre `mlx 0.32.5`, cabe en Macs de 16–24 GB de memoria unificada, lo que permite iterar localmente sin GPU dedicada.
- **Generación de contenido sin restricciones temáticas:** para casos donde los filtros de rechazo del modelo base resultan un obstáculo (ficción, guiones, análisis de contenido sensible), el modelo mantiene la calidad del original según la perplejidad medida en WikiText-2.
- **Despliegue en entornos con requisitos de memoria estrictos:** la variante text-only de 3,35 GB (`Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text`) y la versión GGUF permiten elegir el formato según el runtime disponible.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (`google/gemma-4-E2B-it-qat-q4_0-unquantized`) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0345 | 0 (por definición) |

| Modelo | Tamano | WikiText-2 PPL | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 10,21 GB (9,51 GiB) | 64,51 | 0,00 % |
| Este modelo (QAT-MLX 4-bit + 8-bit) | 4,30 GB (4,01 GiB) | 64,44 | -0,11 % (paridad BF16) |

Rendimiento medido en Apple M4 Pro de 24 GB con Metal y alimentación de red (`mlx-vlm 0.8.4`, `mlx 0.32.5`): 88,27 tokens/s en generación de texto. La torre de visión se verificó mediante `mlx_vlm.generate`.

## Requisitos de hardware

- **VRAM/memoria unificada estimada:** 4,30 GB (4,01 GiB) de pesos; con overhead de runtime y contexto, se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- **GPU recomendadas:** Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max) con soporte Metal. El autor reporta mediciones en un M4 Pro de 24 GB.
- **Compatibilidad con GPU consumer no Apple:** no aplica; el formato es MLX y requiere el runtime de Apple. Para GPUs NVIDIA/AMD se ofrece la variante GGUF del mismo autor.
- **Opciones de despliegue:** `mlx-vlm` (multimodal, recomendado), `mlx-lm` para la variante text-only, `llama.cpp` para la variante GGUF. No se menciona soporte de vLLM ni TGI.
- **Latencia y throughput:** 88,27 tokens/s en generación de texto sobre M4 Pro de 24 GB. Latencia de primer token no disponible.
- **Variantes alternativas de menor huella:** MLX text-only de 3,35 GB (3,12 GiB) y GGUF `QAT-Q4_0` + `Q8_0` + `mmproj-f16`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Cuantizacion | Multimodal | Licencia | Rechazos |
|---|---|---|---|---|---|---|
| Este modelo (`Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX`) | MLX safetensors | 4,30 GB | 4-bit QAT-aligned + 8-bit protegido + BF16 torres | Sí (imagen y audio) | Apache 2.0 | 0/100 |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16` | Safetensors BF16 | 10,21 GB | BF16 sin cuantizar | Sí | Apache 2.0 | 0/100 |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text` | MLX safetensors | 3,35 GB | 4-bit + 8-bit, solo texto | No | Apache 2.0 | No disponible |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF` | GGUF | No disponible | QAT-Q4_0 + Q8_0 + mmproj-f16 | Sí | Apache 2.0 | No disponible |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | Safetensors | No disponible | QAT 4-bit | Sí | Términos de Gemma (no Apache 2.0) | 99/100 |

## Limitaciones y advertencias

- **Eliminación deliberada de salvaguardas:** la abliteración reduce los rechazos a 0/100, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros. No es apto para despliegues orientados al público sin una capa de moderación externa.
- **Riesgo de alucinación:** no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación en la información disponible; la perplejidad en WikiText-2 no mide este aspecto.
- **Licencia y modelo base:** aunque la tarjeta declara Apache 2.0, el modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, sujeto a los términos de licencia de Gemma. Conviene verificar la compatibilidad de la relicencia con el uso comercial previsto.
- **Idiomas no documentados:** el campo `language` del repositorio está vacío; no hay garantía de cobertura multilingüe más allá del comportamiento del modelo base.
- **Longitud de contexto no disponible:** no se especifica la ventana de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- **Dependencia de Apple Silicon:** el formato MLX solo se ejecuta en hardware Apple con Metal; para otros entornos hay que recurrir a la variante GGUF.
- **Madurez del artefacto:** 54 descargas y 0 likes; sin revisión comunitaria ni validación independiente de las métricas reportadas por el autor.
- **Recuento de parámetros no verificado:** la propia plataforma advierte de que el número de parámetros no está verificado y no debe usarse para inferir VRAM.
- **Sesgos heredados:** al derivar de Gemma 4 E2B, el modelo conserva los sesgos del checkpoint original; la abliteración no los corrige y puede alterar el comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Variante MLX text-only: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Paper o blog de Heretic v2 (ARA): no disponible en la información proporcionada
- Repositorio de `mlx-vlm`: no disponible en la información proporcionada
