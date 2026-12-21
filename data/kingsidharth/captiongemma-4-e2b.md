# kingsidharth/CaptionGemma-4-E2B

## Resumen
CaptionGemma-4-E2B es un modelo de vision-lenguaje (VLM) especializado en generacion de descripciones de imagen (image captioning) y evaluacion visual con rubrica, desarrollado por el usuario kingsidharth. Se construye sobre `google/gemma-4-E2B-it` mediante un proceso de ajuste fino en dos etapas: un SFT multitarea seguido de DPO en el mismo formato con ancla NLL (RPO). El resultado es un checkpoint fusionado en `bf16` con el proyector de vision (`embed_vision`) integrado y verificado bit a bit.

El modelo resuelve un problema concreto: producir descripciones estructuradas y fieles de imagenes siguiendo un prompt pseudo-YAML de 11 campos, evitando alucinaciones sobre conteos, genero, pose, especies o marcas. Es relevante porque ofrece una alternativa abierta y ligera (5.123 millones de parametros) para tareas de captioning y evaluacion visual, con artefactos derivados publicados para distintos entornos de despliegue (GGUF, MLX 8-bit, LoRA).

La familia incluye el checkpoint fusionado `bf16` para vLLM y Cloud TPU, adaptadores LoRA con evaluaciones y logs, una version GGUF con proyector de vision para llama.cpp y LM Studio, y una version MLX de 8 bits para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en `google/gemma-4-E2B-it` (transformer multimodal con proyector de vision `embed_vision`) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 2048`) |
| Tipos de cuantizacion | bf16 (checkpoint fusionado); GGUF en BF16, Q8_0 y Q4_K_M; MLX 8-bit (group-64) con vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (bf16); GGUF; MLX |

## Arquitectura y entrenamiento
CaptionGemma-4-E2B parte de `google/gemma-4-E2B-it` (revision fijada `4adf1574`) y se ajusta en dos etapas: primero un SFT multitarea (Stage-1) y despues un DPO en el mismo formato con ancla NLL mediante RPO (Stage-2). El entrenamiento se realizo con Unsloth (`2026.11.12`), Transformers (`5.5.0`), PEFT (`0.21.2`) y TRL (`1.19.0`), partiendo de la version `unsloth/gemma-4-E2B-it`.

La arquitectura conserva el componente multimodal del modelo base: un codificador de vision cuyo proyector (`embed_vision`) fue ajustado y posteriormente fusionado en el checkpoint final, con verificacion bit a bit. El modelo esta orientado a una tarea de salida estructurada: un bloque pseudo-YAML de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple) seguido de un caption simple. No se proporcionan datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Generacion de descripciones de imagen estructuradas en un formato pseudo-YAML de 11 campos con caption simple asociado.
- Evaluacion visual con rubrica (visual-rubric judge) sobre imagenes.
- Capacidad de seguir reglas estrictas de fidelidad: no adivinar conteos, genero, pose, especies o marcas; descripciones mas cortas para imagenes borrosas o de bajo detalle.
- Transcripcion de texto visible legible entre comillas dobles dentro del campo `text`.
- Deteccion y declaracion explicita de contenido sexual o desnudos, con aviso `CSAM WARNING:` cuando corresponde.
- Soporte de conversacion multimodal (`pipeline_tag: image-text-to-text`, etiqueta `conversational`).
- Modo de pensamiento desactivado por defecto (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, audio ni multi-step reasoning en la informacion disponible.

## Casos de uso
- Generacion de prompts para modelos de imagen: el modelo produce un bloque pseudo-YAML con composicion, sujeto, iluminacion, estilo y punto de vista que puede alimentar directamente a un generador de imagenes para replicar una escena.
- Etiquetado y catalogacion de imagenes a escala: el formato estructurado de 11 campos permite indexar colecciones por color, estilo, iluminacion o presencia de texto, facilitando busquedas y filtros.
- Evaluacion automatica de modelos generativos de imagen: como juez visual con rubrica, puede comparar una imagen generada con su prompt original y emitir una evaluacion estructurada.
- Moderacion de contenido: la regla explicita de nombrar desnudos y contenido sexual, y de emitir `CSAM WARNING:` en casos de menores, permite integrarlo en pipelines de revision con salida estructurada y auditable.
- Accesibilidad: generacion de descripciones concisas (`simple`) para lectores de pantalla, con campo `text` que transcribe el texto visible de la imagen.
- Analisis de documentos y capturas: los campos `text`, `style` (screenshot) y claves adaptativas como `ui`, `panels` o `grid` permiten describir capturas de pantalla e interfaces.
- Despliegue en Apple Silicon: la version MLX 8-bit con vision en bf16 permite ejecutar captioning local en equipos con chip Apple sin GPU dedicada.
- Integracion en pipelines de CI/CD de datos: el checkpoint GGUF con `mmproj` permite procesar lotes de imagenes en llama.cpp o LM Studio en entornos sin GPU de datacenter.

## Benchmarks y rendimiento
La model card anuncia una seccion de evaluacion con divisiones de test retenidas y enlaza a `eval/external_2judge_summary.json`, `logs/training_metrics.json` y al dataset `lmms-lab/POPE`, pero no incluye en la informacion proporcionada los valores numericos de esos benchmarks.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 10,3 GB solo de pesos (tamano del repo), mas overhead de activaciones y KV cache; el ejemplo de vLLM usa `--max-model-len 2048`.
- Cuantizacion GGUF Q8_0: aproximadamente 5-6 GB de pesos mas el proyector de vision (`mmproj`).
- Cuantizacion GGUF Q4_K_M: aproximadamente 3-3,5 GB de pesos mas el proyector de vision.
- MLX 8-bit (group-64): aproximadamente 5-6 GB en memoria unificada de Apple Silicon.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el checkpoint bf16 cabe en GPUs de 16 GB o mas (por ejemplo, RTX 4090, A100, H100) y las versiones cuantizadas caben en GPUs consumer de 8 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 2048`), vllm-jax en Cloud TPU, llama.cpp (`b12853`) con GGUF y `mmproj`, LM Studio, mlx-vlm en Apple Silicon y Transformers con `AutoModelForImageTextToText`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B | 5.123.178.051 | no disponible | Captioning estructurado y juez visual sobre Gemma 4 E2B | gemma | Hugging Face (bf16, GGUF, MLX, LoRA) |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Modelo base multimodal generalista | gemma | Hugging Face |
| Alternativas de captioning de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre CaptionGemma-4-E2B y el modelo base ni con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion mitigado pero no eliminado: el prompt instruye explicitamente a no adivinar conteos, genero, pose, especies o marcas, lo que indica que el modelo base tiende a esos errores.
- El prompt de captioning incluye reglas de contenido sensible (desnudos, CSAM); su cumplimiento depende de la fidelidad del ajuste y debe verificarse en produccion.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones especificas para uso comercial que deben revisarse antes de desplegar.
- Idiomas soportados no documentados; el prompt de referencia esta en ingles, por lo que el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; el ejemplo de despliegue limita a 2048 tokens, lo que restringe el numero de imagenes o texto por peticion.
- El modelo esta especializado en captioning y evaluacion visual; su uso como VLM generalista no esta validado.
- El numero de descargas (34) y likes (0) indica un modelo reciente con validacion comunitaria limitada.
- El checkpoint fusionado tiene 10,3 GB, lo que exige hardware con suficiente memoria para bf16; las versiones cuantizadas reducen calidad potencialmente.
- Los benchmarks anunciados en la model card no estan incluidos en la informacion disponible, por lo que el rendimiento real no puede verificarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Adaptadores LoRA y evaluaciones: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- GGUF con proyector de vision: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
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
- Resumen de evaluacion externa: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
