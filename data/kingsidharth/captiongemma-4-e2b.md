# kingsidharth/CaptionGemma-4-E2B

## Resumen

CaptionGemma-4-E2B es un modelo vision-lenguaje (VLM) especializado en generacion de descripciones de imagenes (image captioning) y en evaluacion visual estructurada, desarrollado por el usuario kingsidharth. Se construye mediante un ajuste fino en dos etapas sobre el modelo base google/gemma-4-E2B-it: primero un SFT multitarea y despues un DPO con formato identico y ancla NLL (RPO). El repositorio contiene el checkpoint fusionado en bf16 con el proyector de vision `embed_vision` ya integrado y verificado bit a bit.

El modelo resuelve un problema concreto: producir descripciones visuales estructuradas y fiables en formato pseudo-YAML de 11 campos, evitando la especulacion sobre detalles no visibles (conteos, genero, marcas, especies). Ademas de captioning, actua como juez visual con rubrica, lo que lo hace util en pipelines de generacion de datasets, auditoria de contenido y evaluacion de modelos generativos de imagen.

Con 5.123.178.051 parametros totales y un repositorio de 10,3 GB en bf16, es un modelo de escala media que cabe en GPUs de gama alta para consumidor y en aceleradores de nube. Su licencia es la Gemma Terms of Use, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de google/gemma-4-E2B-it; proyector de vision `embed_vision` fusionado |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue en vLLM usa `--max-model-len 2048`) |
| Tipos de cuantizacion | bf16 (checkpoint fusionado), BF16, Q8_0 y Q4_K_M (GGUF), MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (bf16); GGUF + `mmproj`; PEFT LoRA (`r=64` + `embed_vision`) en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un VLM de la familia Gemma 4 que combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios. Sobre esa base, el autor aplica un ajuste fino en dos etapas: una primera etapa de SFT multitarea y una segunda de DPO con el mismo formato de salida y una ancla NLL (RPO) para evitar el colapso de la verosimilitud. El proyector `embed_vision` tambien se entrena y se fusiona en el checkpoint final, verificado bit a bit.

El entrenamiento se realizo con Unsloth (version 2026.11.12), Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0, sobre la variante unsloth/gemma-4-E2B-it. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RLHF/DPO mas alla de la mencion a SFT + DPO con RPO. La model card recomienda los parametros de muestreo estandar del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `eos_token_id=[1, 106, 50]` y `enable_thinking=False`.

## Capacidades

- Generacion de descripciones de imagenes en formato pseudo-YAML estructurado de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple).
- Captioning conservador: omite o generaliza cuando no esta seguro, en lugar de inventar conteos, genero, pose, especie o marcas.
- Transcripcion de texto visible en la imagen entre comillas dobles.
- Evaluacion visual con rubrica (visual-rubric judge) para juzgar calidad de imagenes o descripciones.
- Respuesta a preguntas visuales (VQA) y grounding, segun el probe `vqa-probe-v1` y el conjunto POPE.
- Manejo explicito de contenido sensible: nombra desnudez o contenido sexual de forma directa y activa una advertencia CSAM si se muestra a menores en contexto sexual.
- Soporte de modo conversacional mediante plantilla de chat (`apply_chat_template`).
- Capacidad de thinking desactivable (`enable_thinking=False`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de datasets de captioning para entrenar modelos texto-a-imagen: el modelo produce descripciones estructuradas y consistentes en pseudo-YAML, lo que facilita el filtrado y la normalizacion automatica de millones de pares imagen-texto.
- Auditoria de contenido visual: su comportamiento conservador y su manejo explicito de contenido sensible permiten usarlo como primera capa de revision en plataformas que suben imagenes.
- Evaluacion de modelos generativos de imagen: actua como juez visual con rubrica para comparar la fidelidad de imagenes generadas frente a la descripcion de partida.
- Accesibilidad: generacion automatica de texto alternativo para imagenes en sitios web y aplicaciones, con la ventaja de que el prompt desalienta la especulacion y reduce descripciones erroneas.
- Catalogacion y busqueda en archivos fotograficos: la salida estructurada (color, iluminacion, estilo, punto de vista, texto visible) se indexa directamente en bases de datos o motores de busqueda.
- Verificacion de VQA y grounding en pipelines de investigacion: util para comprobar si un VLM alucina objetos presentes o ausentes en la imagen, apoyandose en el probe POPE.
- Extraccion de texto en pantallazos o documentos visuales: el campo `text` transcribe literalmente el texto legible, lo que sirve para tareas ligeras de OCR estructurado.
- Despliegue en local para prototipos: al caber en GPUs de consumo con cuantizacion Q4_K_M o MLX 8-bit, permite iterar sin coste de API.

## Benchmarks y rendimiento

La model card menciona una evaluacion en el probe de grounding VQA (`vqa-probe-v1` + `POPE`) comparando el adaptador desactivado frente al activado, pero no se incluyen en la informacion proporcionada los valores numericos de dicha evaluacion. Tampoco se aportan resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB.
- VRAM estimada con cuantizacion Q8_0 (GGUF): en torno a 6-7 GB.
- VRAM estimada con cuantizacion Q4_K_M (GGUF): en torno a 3,5-4,5 GB, mas el proyector `mmproj`.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en vLLM; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bf16 en local.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M o Q8_0 en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.); en bf16 requiere 16 GB o mas.
- Apple Silicon: soportado mediante mlx-vlm con conversion a 8-bit.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`), vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 2048`), vllm-jax en Cloud TPU, llama.cpp (build b12853) con GGUF + `mmproj`, LM Studio y mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B | 5,12 B | no disponible | Captioning estructurado y juez visual | Gemma Terms of Use | HF (safetensors, GGUF, LoRA) |
| google/gemma-4-E2B-it | no disponible | no disponible | VLM generalista conversacional | Gemma Terms of Use | HF |
| Alternativas de captioning de proposito general | no disponible | no disponible | Captioning / VQA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para el prompt pseudo-YAML de 11 campos; fuera de ese formato su comportamiento puede degradarse.
- Riesgo de alucinacion reducido por diseno, pero no eliminado: puede omitir detalles relevantes por su sesgo conservador o equivocarse en textos poco legibles.
- No se especifican los idiomas soportados; el prompt y los ejemplos estan en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Gemma Terms of Use impone restricciones al uso comercial y obliga a cumplir la politica de uso aceptable de Google; revisar antes de desplegar en produccion.
- El manejo de contenido sensible (desnudez, CSAM) es una funcionalidad declarada, pero no se aportan garantias de robustez ni tasas de error; no debe usarse como unico filtro de moderacion.
- El checkpoint es una fusion de pesos con `embed_vision`; modificar o recuantizar el proyector puede romper la alineacion vision-lenguaje.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay validacion independiente de la comunidad.
- No se documentan sesgos demograficos, culturales ni de representacion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA y evaluaciones: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- GGUF y proyector de vision: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante de entrenamiento: https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- llama.cpp (b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Registro de entrenamiento en W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion externa: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
