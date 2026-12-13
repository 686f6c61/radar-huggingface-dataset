# kingsidharth/CaptionGemma-4-E2B-MLX-8bit

## Resumen

CaptionGemma-4-E2B-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo CaptionGemma-4-E2B, un ajuste fino de `google/gemma-4-E2B-it` orientado a la generación de subtítulos estructurados de imágenes y a la evaluación visual mediante una rúbrica de 12 ítems. Lo publica el usuario kingsidharth y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El modelo conserva el torreón de visión y el proyector `embed_vision` en bf16 sin cuantizar, verificado bit a bit contra el checkpoint fusionado de referencia, mientras que los pesos de texto se cuantizan a 8 bits con grupos de 64.

El modelo resuelve un problema concreto: producir descripciones de imagen en un formato pseudo-YAML estructurado de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint y simple), diseñado para replicar imágenes mediante generadores de imagen y para auditar contenido visual de forma consistente. Además, el ajuste fino incluye entrenamiento supervisado (SFT) y optimización por preferencias (DPO), lo que lo orienta tanto a la generación de subtítulos como a la evaluación de calidad visual.

Es relevante ahora porque demuestra un flujo completo de ajuste fino de un VLM sobre un modelo base de Google y su despliegue eficiente en hardware de consumo Apple, con un consumo de memoria unificado de entre 6,4 y 6,6 GB y una tasa de generación de 21 a 37 tokens por segundo en un Mac mini. El tamaño total de parámetros del repositorio es de 5.104.297.539, correspondiente a la arquitectura del modelo base Gemma 4 E2B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Gemma 4 E2B, transformer multimodal con torreón de visión y proyector `embed_vision` |
| Parámetros totales | 5.104.297.539 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (group-64, affine) para pesos de texto; bf16 sin cuantizar para torreón de visión y `embed_vision`; existen variantes BF16, Q8_0 y Q4_K_M en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (MLX, 8 bits); también disponible en GGUF (BF16, Q8_0, Q4_K_M) y safetensors bf16 en el repositorio fusionado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo de visión-lenguaje de la familia Gemma 4 con torreón de visión y proyector multimodal. Sobre esta base se aplicó un ajuste fino con LoRA de rango 64 que incluye también el proyector `embed_vision`, entrenado con la pila Unsloth (versión 2026.11.12), Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0. El proceso combina SFT y DPO, según indican las etiquetas del repositorio. El resultado se fusionó en un checkpoint bf16 (`kingsidharth/CaptionGemma-4-E2B`) y posteriormente se convirtió a 8 bits MLX con `mlx-vlm 0.8.4`.

La innovación técnica destacable es la preservación del proyector de visión en bf16 sin cuantizar, verificado con `array_equal` contra el checkpoint fusionado, lo que garantiza que la cuantización de los pesos de texto no degrada la alineación visión-lenguaje. El modelo está entrenado para producir una salida pseudo-YAML estructurada con reglas estrictas de fidelidad visual (no adivinar recuentos, géneros, poses ni marcas; describir solo lo claramente visible). El prompt de inferencia recomendado sigue los parámetros de muestreo del modelo base: `do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=64`, `eos_token_id=[1, 106, 50]` y `enable_thinking=False`.

## Capacidades

- Generación de subtítulos de imagen estructurados en pseudo-YAML de 11 campos, con reglas de fidelidad visual y formato verificable.
- Evaluación visual mediante rúbrica de 12 ítems (juicio de calidad visual).
- Descripción de escenas, sujetos, primer plano, fondo, texto visible, iluminación, modo de color, estilo y punto de vista.
- Reconocimiento de texto visible en la imagen (transcripción entre comillas dobles).
- Manejo de contenido sensible: nombra desnudez o contenido sexual de forma explícita y emite advertencia CSAM cuando corresponde.
- Capacidades conversacionales y de razonamiento heredadas del modelo base Gemma 4 E2B-it.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el prompt recomendado indica `enable_thinking=False`; no se detalla el comportamiento con etiquetas think.

## Casos de uso

- Generación de prompts para modelos de imagen: el modelo produce un bloque pseudo-YAML de 11 campos que describe la imagen de forma que un generador pueda replicarla, gracias a su formato estructurado y a las reglas de fidelidad visual.
- Catalogación y etiquetado de imágenes a escala: la salida estructurada (sujeto, fondo, iluminación, estilo, punto de vista) se puede parsear directamente para construir metadatos de bibliotecas de imágenes.
- Auditoría de contenido visual: la rúbrica de 12 ítems y las reglas sobre contenido sensible permiten evaluar imágenes de forma consistente en flujos de moderación.
- Accesibilidad: generación de descripciones alternativas concisas (campo `simple`) para imágenes en sitios web y aplicaciones, con control de longitud según el detalle de la imagen.
- Extracción de texto en imágenes: el campo `text` transcribe el texto legible entre comillas dobles, útil para digitalizar carteles, capturas o documentos fotografiados.
- Desarrollo local en Apple Silicon: con 6,4-6,6 GB de memoria unificada y 21-37 tok/s de generación, es viable para prototipado e inferencia en un Mac mini sin GPU dedicada.
- Evaluación comparativa de generadores de imagen: el juicio por rúbrica de 12 ítems permite puntuar imágenes generadas de forma automatizada y reproducible.

## Benchmarks y rendimiento

La model card reporta una evaluación de grounding VQA (`vqa-probe-v1` junto con `lmms-lab/POPE`) mediante la activación y desactivación del adaptador sobre los mismos pesos, midiendo si el ajuste fino de subtitulado mejora el anclaje visual factual. No se ofrecen los valores numéricos de esa comparación en la información disponible.

| Métrica | Valor |
|---|---|
| Tasa de aprobación estricta del pseudo-YAML de 11 campos | 100/100 en un lote de prueba de 100 imágenes |
| Evaluación de prompt (Mac mini, mlx-vlm 0.8.4, mlx 0.32.5) | ~520 tok/s |
| Generación (Mac mini) | 21-37 tok/s |
| Memoria unificada máxima | 6,4-6,6 GB |
| Huella del modelo | 5,52 GiB |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,52 GiB de huella del modelo; 6,4-6,6 GB de memoria unificada máxima medida en inferencia.
- GPU recomendadas: Apple Silicon (Mac mini verificado con `mlx-vlm 0.8.4` y `mlx 0.32.5`); para la variante bf16 fusionada se mencionan vLLM, Cloud TPU (vllm-jax) y MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no se proporcionan datos para GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm` (formato MLX 8 bits), `llama.cpp` y LM Studio (variantes GGUF con `mmproj`), vLLM y vllm-jax (checkpoint bf16 fusionado).
- Latencia y throughput: ~520 tok/s en evaluación de prompt y 21-37 tok/s en generación en un Mac mini; no se proporcionan datos de latencia para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-MLX-8bit | 5.104.297.539 | no disponible | MLX 8 bits, GGUF, safetensors | Gemma Terms of Use | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible en la información | no disponible | safetensors | Gemma Terms of Use | Hugging Face |
| CaptionGemma-4-E2B (fusión bf16) | no disponible en la información | no disponible | safetensors bf16 | Gemma Terms of Use | Hugging Face |
| CaptionGemma-4-E2B-GGUF | no disponible en la información | no disponible | GGUF (BF16, Q8_0, Q4_K_M) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de subtitulado o VLM de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en subtitulado estructurado y evaluación por rúbrica; su uso como VLM general puede estar degradado respecto al modelo base.
- Riesgo de alucinación visual: las reglas del prompt insisten en no adivinar recuentos, géneros, poses, especies ni marcas, lo que indica que el modelo puede tender a inventar detalles si no se respeta el prompt.
- Idiomas soportados no documentados; el prompt de referencia está en inglés y no se garantiza calidad en castellano.
- Longitud de contexto no documentada.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El formato de salida es un pseudo-YAML estricto; desviaciones del prompt pueden romper el parseo automático.
- El contenido sensible (desnudez, contenido sexual, advertencia CSAM) requiere revisión humana en flujos de producción.
- Solo se ha verificado el rendimiento en Apple Silicon con `mlx-vlm`; no hay datos de latencia ni throughput en otras plataformas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Checkpoint fusionado bf16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA, evaluaciones y logs: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Variantes GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- llama.cpp (b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Ejecución de entrenamiento en W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Métricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluación con dos jueces: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
