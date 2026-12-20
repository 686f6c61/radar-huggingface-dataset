# kingsidharth/CaptionGemma-4-E2B-GGUF

## Resumen

CaptionGemma-4-E2B-GGUF es la distribucion cuantizada en formato GGUF del modelo CaptionGemma-4-E2B, un ajuste fino de vision-lenguaje derivado de google/gemma-4-E2B-it y especializado en la generacion de descripciones de imagen estructuradas (image captioning). Lo publica el usuario kingsidharth en Hugging Face y se distribuye junto al proyector visual (mmproj) necesario para procesar imagenes.

El modelo resuelve el problema de producir descripciones detalladas y consistentes de imagenes siguiendo una plantilla pseudo-YAML de 11 campos, pensada para alimentar generadores de imagen o indexar contenido visual. Al estar en GGUF, puede ejecutarse en llama.cpp, LM Studio y otros runtimes locales, lo que lo hace accesible en hardware de consumo.

Es relevante porque combina un modelo base multimodal de Google con un ajuste fino orientado a captioning y ofrece pesos ya cuantizados (BF16, Q8_0 y Q4_K_M) junto con el proyector visual, facilitando el despliegue en entornos locales sin necesidad de infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Gemma 4 E2B; transformer multimodal con proyector visual (embed_vision) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 8192) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (pesos de texto); proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (texto) + GGUF mmproj (proyector visual) |

## Arquitectura y entrenamiento

CaptionGemma-4-E2B se construye sobre google/gemma-4-E2B-it, un modelo de vision-lenguaje de la familia Gemma 4. El ajuste fino se realizo con LoRA (r=64) mas el modulo embed_vision del proyector visual, usando Unsloth, Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0. Los adaptadores LoRA, las evaluaciones y los logs se publican en el repositorio kingsidharth/CaptionGemma-4-E2B-LoRA.

La distribucion GGUF se convirtio desde el checkpoint fusionado en bf16 kingsidharth/CaptionGemma-4-E2B con llama.cpp b12853. El proyector visual (mmproj-CaptionGemma-4-E2B-BF16.gguf, 0.99 GB) contiene el embed_vision ajustado y es obligatorio para el procesamiento de imagenes. El entrenamiento incluye un prompt de captioning pseudo-YAML de 11 campos con reglas explicitas sobre que describir y como estructurar la salida. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de descripciones de imagen (image captioning) estructuradas en pseudo-YAML de 11 campos: global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint y simple.
- Procesamiento de imagenes mediante el proyector visual (mmproj), con soporte de entrada image-text-to-text.
- Reconocimiento de texto visible en imagenes (copia texto legible entre comillas dobles).
- Deteccion y descripcion de personas, poses y acciones, con reglas para contenido sensible.
- Generacion de texto conversacional (pipeline conversational).
- Compatible con endpoints OpenAI a traves de llama-server.
- Soporte de modo thinking desactivable mediante chat_template_kwargs (enable_thinking: false).
- No se documentan capacidades de tool calling, agentes, audio ni matematicas avanzadas.

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo produce una descripcion pseudo-YAML de 11 campos que puede usarse directamente como prompt estructurado para recrear una imagen en un generador de difusion, gracias a su formato de salida consistente y a las reglas de fidelidad visual.
- Indexacion y catalogacion de activos visuales: en un pipeline de gestion de imagenes, el modelo genera metadatos estructurados (sujeto, fondo, iluminacion, estilo, texto visible) que alimentan un indice de busqueda o un sistema de etiquetado automatico.
- Accesibilidad: generacion automatica de texto alternativo (alt text) para imagenes en sitios web o aplicaciones, usando el campo "simple" de la salida para producir descripciones concisas y el bloque estructurado para descripciones detalladas.
- Moderacion y revision de contenido: el modelo identifica y nombra contenido sensible (nudidad, contenido sexual) y aplica reglas especificas para menores, lo que permite usarlo como primera capa de revision en plataformas de contenido generado por usuarios.
- Extraccion de texto en imagenes (OCR descriptivo): el campo "text" captura texto legible entre comillas, util en digitalizacion de documentos, carteles o capturas de pantalla.
- Despliegue local en estaciones de trabajo: al estar en GGUF con cuantizacion Q4_K_M (3.43 GB) y proyector visual BF16 (0.99 GB), puede ejecutarse en llama.cpp o LM Studio en equipos con GPU de consumo, sin depender de servicios en la nube.
- Analisis de imagenes en investigacion: el modelo permite comparar descripciones generadas frente a anotaciones humanas en conjuntos como POPE, con evaluaciones publicadas en el repositorio LoRA.

## Benchmarks y rendimiento

La model card menciona una evaluacion de grounding VQA (vqa-probe-v1 + POPE) comparando el modelo base con el ajuste fino, pero la tabla de resultados aparece truncada en la informacion disponible. No se han publicado resultados completos de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5-4 GB con Q4_K_M (3.43 GB de pesos + 0.99 GB de proyector visual); aproximadamente 6 GB con Q8_0 (4.95 GB + 0.99 GB); aproximadamente 10.5 GB con BF16 (9.31 GB + 0.99 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q8_0; RTX 3060, RTX 4060, RTX 4090 o superiores; A100/H100 solo si se requiere BF16 o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando Q4_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, version b12853), LM Studio, vLLM (para el checkpoint bf16 fusionado), vllm-jax en Cloud TPU, mlx-vlm en Apple Silicon (distribucion MLX 8-bit separada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-GGUF | 4.647.450.147 | no disponible | gemma | GGUF + mmproj | Ajuste fino para captioning estructurado |
| google/gemma-4-E2B-it | no disponible | no disponible | gemma | safetensors | Modelo base multimodal sin ajuste de captioning |
| CaptionGemma-4-E2B (bf16) | 4.647.450.147 | no disponible | gemma | safetensors bf16 | Checkpoint fusionado de referencia |
| CaptionGemma-4-E2B-MLX-8bit | no disponible | no disponible | gemma | MLX 8-bit | Version para Apple Silicon |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: el prompt de captioning incluye reglas explicitas para evitar adivinar conteos, genero, pose, especie o marcas, lo que indica que el modelo puede alucinar estos detalles si no se respetan las instrucciones.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto oficial; el ejemplo de arranque usa 8192 tokens.
- Restricciones de licencia: licencia gemma (Gemma Terms of Use), con condiciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El proyector visual (mmproj) es obligatorio para el procesamiento de imagenes; sin el, el modelo no puede procesar vision.
- La salida sigue un formato pseudo-YAML especifico; cambios en el prompt pueden degradar la consistencia estructural.
- El contenido sensible (nudidad, contenido sexual, menores) requiere manejo cuidadoso y validacion adicional en produccion.
- Los benchmarks publicados estan incompletos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Checkpoint fusionado bf16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA y evaluaciones: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Version MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp (release b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Run de entrenamiento en W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion externa: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
