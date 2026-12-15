# guru87/Molmo3-4B-GPTQ-W4A16-G32

## Resumen

Molmo3-4B-GPTQ-W4A16-G32 es una cuantización W4A16 (INT4 en pesos, activaciones en BF16) de allenai/Molmo3-4B, un modelo vision-language multimodal de 4.876 millones de parámetros totales publicado por el usuario guru87. La cuantización emplea el formato `compressed-tensors` de GPTQ con `group_size=32`, simétrica, `observer=mse`, `actorder="static"`, sin `g_idx` y `dampening=0.01`, calibrada sobre 1.024 muestras multimodales y de texto de seis datasets abiertos de Hugging Face.

El modelo base combina un decodificador de 36 capas derivado de Qwen3-4B con una torre de visión SigLIP2 (383 M de parámetros) y cabezas específicas de grounding, segmentación y profundidad 3D. La receta de cuantización mantiene en BF16 la torre de visión, el conector multimodal, las cabezas de grounding y segmentación, los embeddings y el `lm_head`, de modo que solo los lineales del decodificador se cuantizan a INT4.

Su relevancia radica en que reduce el peso de 9,16 GiB (BF16) a 4,22 GiB (53,5 % menos VRAM) con una divergencia KL de 0,00386 frente a BF16 y un aumento de velocidad de decodificación del 26 % en una RTX 3090 (79,6 tok/s frente a 63,4 tok/s), lo que permite ejecutar un VLM con capacidades de pointing y comprensión 3D en GPUs de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Qwen3-4B de 36 capas + torre de visión SigLIP2 + conector multimodal + cabezas de grounding/3D/segmentación) |
| Parametros totales | 4.876 M (3.633 M decodificador + 383 M visión + 55 M conector + 26 M cabezas + 779 M embeddings/lm_head) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (calibración con `max_seq_len=2048`) |
| Tipos de cuantizacion | W4A16 GPTQ (`group_size=32`, simétrica, `observer=mse`, `actorder="static"`, `dampening=0.01`) con `compressed-tensors`; kernel Marlin |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 4,22 GiB |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por un decodificador de 36 capas derivado de Qwen3-4B (con proyecciones `att_proj`, `attn_out`, `ff_proj` y `ff_out`), una torre de visión SigLIP2 de 383 M de parámetros, un conector multimodal de 55 M y cabezas dedicadas de grounding, segmentación y profundidad 3D (26 M). El vocabulario no está atado (`embed_tokens` y `lm_head` separados, 152 K tokens). Molmo3 usa máscaras de atención bidireccional `mm_prefix` de tipo `torch.bool` en 4D para las imágenes, lo que permite atención bidireccional sobre los tokens visuales.

La cuantización se realizó con `llm-compressor 0.15.0` mediante `SequentialPipeline` con propagación de error capa a capa a través de las 36 `Molmo3DecoderLayer`. El conjunto de calibración (1.024 muestras, 68,8 % multimodal y 31,2 % texto, `max_seq_len=2048`) proviene de seis datasets abiertos: `the_cauldron` (`tallyqa`, `vqav2`, `localized_narratives`, `chartqa`, `ai2d`), `COCO-Caption2017`, `DocVQA`, `flickr30k` y `ultrachat_200k`. La receta final se eligió tras explorar 20 variantes (GPTQ, AWQ, AWQ+GPTQ, Intel AutoRound, distintos `group_size`, `actorder`, dampening y capas mixtas BF16) y evaluar en vivo las 10 mejores con `vllm-omni 0.26.0` y `molmo3-vllm` sobre RTX 3090.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Pointing y grounding visual nativo mediante etiquetas `<points>`.
- Comprensión espacial y 3D: profundidad métrica, FOV, affordances de suelo.
- Segmentación visual y grounding denso.
- OCR de alta resolución, lectura de gráficos y diagramas.
- Razonamiento multi-imagen con atención bidireccional `mm_prefix`.
- Comprensión de vídeo (etiqueta `video`).
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Modo thinking: no disponible explícitamente en la información.
- Multilingüe: solo inglés.

## Casos de uso

- Robótica y navegación asistida: el modelo produce coordenadas de pointing con ~1,3 px de error a 720p y profundidad métrica con 2,3 cm de MAE frente a BF16, lo que permite generar JSON de navegación y affordances de suelo en un bucle de planificación.
- Análisis de documentos y OCR: con soporte de DocVQA, chartqa y ai2d, el modelo puede extraer texto y valores de gráficos y diagramas en pipelines de digitalización.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) y responde en inglés con contexto de hasta 2048 tokens en la calibración.
- Análisis de vídeo y multi-imagen: la atención bidireccional `mm_prefix` permite comparar 2-3 fotogramas o imágenes en una misma consulta, útil en inspección visual y seguimiento.
- Asistente de accesibilidad: descripción de escenas, localización de objetos mediante pointing y respuesta a preguntas espaciales sobre imágenes.
- Evaluación de calidad visual en producción: detección y localización de defectos mediante grounding y segmentación en líneas de inspección.
- Despliegue en GPU consumer: al ocupar 4,26 GiB en VRAM con vLLM, cabe en una RTX 3090 o RTX 4090 junto con el resto del stack, lo que habilita prototipos y demos locales de un VLM con grounding.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (RTX 3090, `vllm-omni 0.26.0`, `--kv-cache-dtype int8_per_token_head`, `--gpu-memory-utilization 0.30`):

| Metrica | BF16 | GPTQ W4A16 G32 (este repo) |
|---|---|---|
| Peso de pesos | 9,16 GiB | 4,22 GiB |
| VRAM en vLLM | 9,16 GiB | 4,26 GiB |
| Divergencia KL (held-out) | 0,00000 | 0,00386 |
| Top-1 | 100 % | 95,8 % |
| Similitud coseno hidden-state | 1,00000 | 0,99961 |
| Decode 360p / 720p (tok/s) | 66,7 / 68,5 | 79,6 / 78,9 |
| Error de pointing 720p | 0,0014 | 0,0010 (~1,3 px) |
| MAE profundidad 3D vs BF16 | 0,000 m | 0,023 m (2,3 cm) |
| Abstención núcleo | 8/8 | 8/8 (0 FP) |
| Grounding extendido (12) | — | 11/12 |
| JSON de navegación (seen/safe) | 5/7 · 6/7 | 6/7 · 6/7 |
| QA held-out (16) | — | 13/16 |
| Texto lógica/código/JSON (10) | — | 7/10 |

## Requisitos de hardware

- VRAM estimada: 4,26 GiB en vLLM para los pesos cuantizados (frente a 9,16 GiB en BF16); hay que añadir la caché KV (el autor usa `int8_per_token_head`) y los buffers de activación.
- GPU recomendadas: RTX 3090 (`sm_86`, plataforma de los benchmarks), RTX 4090; en datacenter, A100/H100 con soporte Marlin.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~6-8 GiB de VRAM libre según longitud de contexto y batch.
- Opciones de despliegue: `vllm` con `vllm-omni` y `molmo3-vllm` (kernel Marlin nativo); `transformers` con `compressed-tensors`. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento: 79,6 tok/s de decodificación a 360p y 78,9 tok/s a 720p en RTX 3090, un 26 % más rápido que BF16 (63,4 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Molmo3-4B-GPTQ-W4A16-G32 (este repo) | 4.876 M | no disponible | Apache 2.0 | Hugging Face, safetensors | W4A16, 4,22 GiB, grounding/3D |
| allenai/Molmo3-4B (BF16) | 4.876 M | no disponible | Apache 2.0 | Hugging Face | Base sin cuantizar, 9,16 GiB |
| GPTQ W4A16 G32 (damp=0.05) | 4.876 M | no disponible | Apache 2.0 | variante del estudio | Top-1 100 %, KL 0,00480 |
| AutoRound G32 (i256, bs=8) + BF16 edge | 4.876 M | no disponible | Apache 2.0 | variante del estudio | 4,60 GiB, datos parciales en la card |

No se han publicado comparativas frente a otros VLM de tamaño similar (por ejemplo, Qwen2.5-VL-3B o PaliGemma) en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cuantización introduce una divergencia KL de 0,00386 y reduce el Top-1 al 95,8 % frente a BF16; el rendimiento en texto puro (lógica/código/JSON) es de 7/10.
- Riesgo de alucinación en descripciones visuales y respuestas de QA: 13/16 en QA held-out.
- La longitud de contexto máxima no está documentada en la información disponible; la calibración se hizo con 2048 tokens.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base `allenai/Molmo3-4B`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una cuantización de terceros no oficial de allenai, sin garantía de mantenimiento.
- Los benchmarks provienen del propio autor y se ejecutaron en una única configuración (RTX 3090, `vllm-omni 0.26.0`); no hay validación independiente.
- Requiere `compressed-tensors` y, para el kernel Marlin, GPU con soporte (`sm_80+`); en GPUs más antiguas el rendimiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/guru87/Molmo3-4B-GPTQ-W4A16-G32
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Dataset de calibración `the_cauldron`: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Dataset `COCO-Caption2017`: https://huggingface.co/datasets/lmms-lab-encoder/COCO-Caption2017
- Dataset `DocVQA`: https://huggingface.co/datasets/lmms-lab-encoder/DocVQA
- Dataset `flickr30k`: https://huggingface.co/datasets/lmms-lab-encoder/flickr30k
- Dataset `ultrachat_200k`: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Librería `llm-compressor`: https://github.com/vllm-project/llm-compressor
