# kingsidharth/CaptionGemma-4-E2B-LoRA

## Resumen

CaptionGemma-4-E2B-LoRA es un conjunto de adaptadores PEFT LoRA (r=64, alpha=64, bf16) especializados en generacion de descripciones de imagen (image captioning) estructuradas, desarrollados por el usuario kingsidharth sobre el modelo multimodal google/gemma-4-E2B-it. El adaptador ha sido entrenado en dos fases: una primera etapa de SFT (supervised fine-tuning) combinada con "Judge SFT", y una segunda etapa de DPO (Direct Preference Optimization) para refinar la calidad de las descripciones.

El modelo resuelve el problema de generar captions tecnicas y estructuradas en pseudo-YAML con 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint y simple), disenadas para servir como prompts de generacion de imagenes. Es relevante porque demuestra un flujo completo de fine-tuning multimodal reproducible, con evaluaciones held-out publicadas, logs de entrenamiento y artefactos derivados en multiples formatos (merged BF16, GGUF, MLX 8-bit).

La arquitectura subyacente es la del modelo base Gemma 4 E2B instruct (vision-language model), sobre el que se aplican adaptadores LoRA que incluyen `modules_to_save: ["embed_vision"]` para adaptar tambien el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (Gemma 4 E2B) con adaptadores LoRA sobre transformer multimodal |
| Parametros totales | No disponible (adaptador LoRA r=64; modelo base google/gemma-4-E2B-it) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (merged), GGUF (BF16, Q8_0, Q4_K_M), MLX 8-bit (group-64) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | PEFT LoRA (safetensors); versiones derivadas en safetensors merged, GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo vision-language de la familia Gemma 4. Sobre el se aplican adaptadores LoRA con rango 64, alpha 64 y precision bf16, configurados con `modules_to_save: ["embed_vision"]`, lo que permite adaptar tanto las capas del transformer como el proyector de vision que conecta el encoder visual con el modelo de lenguaje.

El entrenamiento se estructura en dos etapas: Stage 1 (SFT + Judge SFT), cuyo adaptador se encuentra en la subcarpeta `sft_adapter/` y alcanza un F1 de 0.686 en la tarea de rubric-judge puro; y Stage 2 (DPO), que constituye el checkpoint final en la raiz del repositorio y se ha fusionado en kingsidharth/CaptionGemma-4-E2B. El stack de entrenamiento emplea Unsloth (2026.11.12), Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0. Los logs completos de perdidas SFT y DPO, metricas de sonda VQA y puntuaciones externas de dos jueces estan publicados en `logs/training_metrics.json` y `eval/external_2judge_summary.json`.

## Capacidades

- Generacion de descripciones de imagen estructuradas en pseudo-YAML con 11 campos configurables.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Generacion de captions simples a partir del bloque estructurado.
- Lectura y transcripcion de texto visible en imagenes (campo `text` entre comillas dobles).
- Identificacion de estilo visual, iluminacion, modo de color y punto de vista.
- Deteccion y descripcion explicita de contenido sensible (nudismo, contenido sexual) con reglas especificas para menores.
- Modo conversacional segun el pipeline declarado (conversational).
- No se documenta soporte explicito de tool calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion de prompts para modelos texto-a-imagen: el modelo produce bloques pseudo-YAML con campos (global, subject, people, foreground, background, lighting, style, viewpoint) que pueden convertirse directamente en prompts para generadores de imagenes, garantizando consistencia estructural entre captions.
- Etiquetado y catalogacion de imagenes a escala: el campo `style`, `colour_mode` y `viewpoint` permite clasificar automaticamente grandes volumenes de imagenes para busqueda o filtrado en bases de datos visuales.
- Accesibilidad y descripcion automatica: el campo `simple` ofrece una o dos frases concretas que pueden usarse como texto alternativo para personas con discapacidad visual.
- Moderacion y auditoria de contenido visual: las reglas del prompt exigen nombrar explicitamente contenido sensible y marcar con "CSAM WARNING:" los casos de menores en contextos sexuales, lo que facilita pipelines de revision.
- Extraccion de texto en imagenes (OCR ligero): el campo `text` copia literalmente el texto legible entre comillas dobles, util para indexar capturas de pantalla, carteles o interfaces.
- Generacion de datasets de captioning: al ser un adaptador con evaluaciones held-out y logs publicados, sirve como base para generar captions etiquetadas que alimenten otros entrenamientos de modelos de vision.
- Analisis de composicion fotografica: los campos `foreground`, `background` y `viewpoint` permiten estudiar patrones de encuadre en colecciones de imagenes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rubric-judge F1 (Stage 1 SFT, mejor) | 0.686 |
| Evaluacion held-out | 400 filas judge + 200 filas caption (base, sft, dpo) |
| Evaluacion externa | 2 jueces externos (`external_2judge_summary.json`) |
| POPE | Referenciado como dataset de evaluacion (lmms-lab/POPE); resultados no disponibles en la informacion proporcionada |
| MMLU, HumanEval, GSM8K | No disponible |

No se han publicado resultados numericos detallados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas publicadas se limitan al F1 de rubric-judge y las evaluaciones held-out mencionadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio del adaptador ocupa 1.7 GB; el modelo base google/gemma-4-E2B-it en bf16 requiere VRAM adicional no especificada en la informacion.
- GPU recomendadas: no disponible. El modelo base esta pensado para Cloud TPU (vllm-jax), vLLM, llama.cpp y mlx-vlm.
- Compatibilidad con GPU de consumo: existe una version GGUF (Q4_K_M, Q8_0, BF16) con proyector multimodal (`mmproj`) para llama.cpp y LM Studio, y una version MLX 8-bit (group-64) para Apple Silicon, lo que sugiere viabilidad en hardware de consumo, aunque no se concretan modelos de GPU.
- Opciones de despliegue: vLLM, vllm-jax (Cloud TPU), llama.cpp (build b12853), mlx-vlm, LM Studio, Transformers + PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-LoRA | No disponible (LoRA r=64 sobre Gemma 4 E2B) | No disponible | Gemma Terms of Use | PEFT LoRA, GGUF, MLX, safetensors | Especializado en captioning estructurado en pseudo-YAML |
| google/gemma-4-E2B-it | No disponible | No disponible | Gemma Terms of Use | safetensors | Modelo base generalista vision-language |
| CaptionGemma-4-E2B (merged) | No disponible | No disponible | Gemma Terms of Use | safetensors bf16 | Version fusionada del adaptador DPO |
| CaptionGemma-4-E2B-GGUF | No disponible | No disponible | Gemma Terms of Use | GGUF (BF16, Q8_0, Q4_K_M) + mmproj | Version cuantizada para llama.cpp / LM Studio |

No se dispone de datos de benchmarks comparativos con otros modelos de captioning en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4 E2B hereda los sesgos del modelo base.
- Riesgo de alucinacion: el prompt de entrenamiento exige explicitamente "Only what is clearly visible" y penaliza adivinar conteos, genero, pose, especie o marcas, lo que indica que el modelo base tiende a inventar detalles si no se le restringe.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el prompt de captioning esta en ingles.
- Restricciones de licencia: sujeto a Gemma Terms of Use (https://ai.google.dev/gemma/terms), con condiciones especificas para uso comercial que deben revisarse antes de desplegar.
- Caveat de produccion: el adaptador incluye `modules_to_save: ["embed_vision"]`, por lo que la fusion debe hacerse sobre el modelo base oficial google/gemma-4-E2B-it (rev `4adf1574`) y no sobre otras variantes; usar `model.merge_and_unload()`.
- El modelo incluye reglas para contenido sensible (nudismo, contenido sexual, CSAM) que deben respetarse en el pipeline de inferencia.
- Se recomienda `enable_thinking=False` y los parametros de muestreo del modelo base (`temperature=1.0`, `top_p=0.95`, `top_k=64`, `eos_token_id=[1, 106, 50]`).
- El numero de descargas (25) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Modelo fusionado BF16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Version GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Version MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- llama.cpp (b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- W&B Training Run: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Logs de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Evaluacion externa 2 jueces: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
