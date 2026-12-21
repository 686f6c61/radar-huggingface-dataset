# kingsidharth/CaptionGemma-4-E2B-MLX-8bit

## Resumen

CaptionGemma-4-E2B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX para Apple Silicon de CaptionGemma-4-E2B, un modelo de visión-lenguaje (VLM) especializado en generación de descripciones estructuradas de imágenes y evaluación visual mediante una rúbrica de 12 ítems. El modelo parte de google/gemma-4-E2B-it y ha sido ajustado mediante SFT y DPO por el autor kingsidharth.

La versión MLX-8bit cuantiza los pesos de texto con cuantización afín de grupo 64 a 8 bits, mientras preserva sin cuantizar (en bf16) el proyector de visión `embed_vision` ajustado durante el fine-tuning, verificado bit a bit contra el checkpoint fusionado en bf16. El resultado es un paquete de 5,52 GiB de huella en memoria que funciona íntegramente en Apple Silicon mediante `mlx-vlm 0.8.4`.

Su relevancia radica en ofrecer un VLM de propósito específico (captioning estructurado con 11 campos pseudo-YAML y juicio visual) ejecutable en hardware de consumo Apple con un throughput medido de 21-37 tok/s en generación y una tasa de aprobación del 100% en el formato estructurado sobre un lote de 100 imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM basada en google/gemma-4-E2B-it (torre de visión + LLM); detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (group-64 affine) en pesos de texto; torre de visión y `embed_vision` en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (MLX), 5,9 GB de tamaño de repo; 5,52 GiB de huella en memoria |

## Arquitectura y entrenamiento

El modelo es un VLM derivado de google/gemma-4-E2B-it (revisión de pesos y plantilla `4adf1574`). Sobre esa base se aplicó un ajuste supervisado (SFT) y posteriormente DPO, según las etiquetas del repositorio. El ajuste incluyó LoRA con rango 64 más el módulo `embed_vision`, que actúa como proyector de visión. La pila de entrenamiento documentada es Unsloth 2026.11.12, Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0.

La conversión a MLX se realizó con `mlx-vlm 0.8.4` a partir del checkpoint fusionado en bf16 `kingsidharth/CaptionGemma-4-E2B`. Los pesos de texto se cuantizaron a 8 bits con cuantización afín de grupo 64, mientras que la torre de visión y el proyector `embed_vision` se mantuvieron en bf16, con verificación bit a bit (`array_equal`) contra el checkpoint original. El modelo está optimizado para generar descripciones estructuradas en un bloque pseudo-YAML de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple) seguido de un caption simple.

## Capacidades

- Generación de descripciones de imágenes en formato estructurado pseudo-YAML de 11 campos, con reglas explícitas sobre qué describir y qué omitir.
- Evaluación visual mediante rúbrica de 12 ítems (juicio visual).
- Generación de captions simples en una o dos frases coherentes con el bloque estructurado.
- Lectura y transcripción de texto visible en la imagen (entre comillas dobles).
- Identificación de atributos de escena: iluminación, modo de color, estilo artístico, punto de vista y encuadre.
- Detección de contenido sensible (desnudez, contenido sexual) con manejo explícito de advertencias CSAM.
- Capacidad conversacional y de image-text-to-text según el pipeline declarado.
- Soporte de modo thinking desactivado por defecto (`enable_thinking=False` en los parámetros recomendados).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de captions estructurados para datasets de entrenamiento de modelos de imagen: el modelo produce bloques pseudo-YAML con 11 campos consistentes, útil para crear metadatos ricos y homogéneos a partir de imágenes sin etiquetar, con una tasa de aprobación del 100% en el formato sobre el lote de prueba de 100 imágenes.
- Prompts de reconstrucción para generadores de imagen: el campo `global`, `subject` y `style` permiten reconstruir prompts detallados para replicar una imagen, con reglas que evitan inventar detalles no visibles.
- Moderación y etiquetado de contenido sensible: el modelo nombra desnudez o contenido sexual de forma explícita y activa una advertencia CSAM cuando corresponde, lo que permite integrarlo en pipelines de revisión de contenido.
- Evaluación automática de imágenes mediante rúbrica de 12 ítems: el modelo actúa como juez visual, útil para QA de datasets o control de calidad en pipelines de generación de imagen.
- Accesibilidad y descripción de imágenes en aplicaciones de escritorio en Apple Silicon: con 5,52 GiB de huella y 21-37 tok/s de generación, puede ejecutarse localmente en un Mac mini para describir imágenes sin enviar datos a la nube.
- Extracción de texto visible en imágenes (OCR descriptivo): el campo `text` transcribe literalmente el texto legible entre comillas, útil para catalogación de capturas, carteles o documentos fotografiados.
- Catalogación de archivos fotográficos: la combinación de `colour_mode`, `style`, `viewpoint` y `lighting` permite indexar colecciones de imágenes por atributos visuales de forma automática.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tasa de aprobación estricta pseudo-YAML de 11 campos | 100/100 en lote de 100 imágenes |
| Throughput de evaluación de prompt | ~520 tok/s |
| Throughput de generación | 21-37 tok/s |
| Memoria unificada pico | 6,4-6,6 GB |
| Hardware de medición | Mac mini, `mlx-vlm 0.8.4`, `mlx 0.32.5` |

La model card menciona una evaluación de grounding VQA (`vqa-probe-v1` + POPE) comparando el adaptador activado y desactivado mediante `PeftModel.disable_adapter()`, pero los resultados numéricos no están incluidos en la información disponible. Tampoco se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,52 GiB de huella del modelo; 6,4-6,6 GB de memoria unificada pico medida en inferencia.
- GPU recomendadas: Apple Silicon (Mac mini verificado en las mediciones). No se documentan requisitos para GPU NVIDIA o AMD en esta versión MLX.
- Cabe en hardware de consumo Apple: sí, con 6,4-6,6 GB pico, compatible con equipos Apple Silicon de 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-vlm>=0.8.4` (verificado); para otras plataformas existen variantes del mismo modelo en GGUF (`llama.cpp`, LM Studio) y safetensors bf16 (vLLM, Cloud TPU).
- Latencia y throughput: ~520 tok/s en evaluación de prompt y 21-37 tok/s en generación sobre Mac mini.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-MLX-8bit | MLX safetensors | 8-bit group-64 + bf16 visión | 5,52 GiB | Gemma | Hugging Face |
| CaptionGemma-4-E2B (bf16) | safetensors bf16 | sin cuantizar | no disponible | Gemma | Hugging Face |
| CaptionGemma-4-E2B-GGUF | GGUF + mmproj | BF16, Q8_0, Q4_K_M | no disponible | Gemma | Hugging Face |
| google/gemma-4-E2B-it | safetensors | base sin ajuste | no disponible | Gemma | Hugging Face |

Las tres variantes de CaptionGemma comparten el mismo ajuste (SFT + DPO) y difieren en formato y cuantización: MLX-8bit para Apple Silicon, GGUF para `llama.cpp`/LM Studio y bf16 para vLLM o TPU. La base google/gemma-4-E2B-it es el modelo upstream sin el ajuste de captioning estructurado ni la rúbrica visual.

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La model card no documenta idiomas soportados ni longitud de contexto; no es posible confirmar capacidades multilingües.
- El modelo está ajustado específicamente para captioning estructurado y juicio visual; su rendimiento en tareas generales de texto o razonamiento no está documentado.
- Riesgo de alucinación visual mitigado parcialmente por las reglas del prompt (usar términos generales cuando hay duda, no adivinar recuentos ni marcas), pero no eliminado; el prompt recomienda describir solo lo claramente visible.
- La versión MLX-8bit solo está verificada en Apple Silicon con `mlx-vlm 0.8.4`; para otros entornos debe usarse la variante GGUF o bf16.
- El modo thinking debe mantenerse desactivado (`enable_thinking=False`) según los parámetros recomendados; activarlo puede alterar el formato de salida.
- El manejo de contenido sensible (advertencia CSAM) es una regla de prompt, no una garantía de moderación; en producción debe complementarse con filtros adicionales.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Checkpoint fusionado bf16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA, evaluaciones y logs: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Variante GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax (Cloud TPU): https://github.com/vllm-project/vllm-jax
- llama.cpp (release b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Ejecución de entrenamiento en W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Métricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluación con dos jueces: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
