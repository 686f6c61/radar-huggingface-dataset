# kingsidharth/CaptionGemma-4-E2B

## Resumen

CaptionGemma-4-E2B es un modelo de vision-lenguaje (VLM) afinado por el usuario kingsidharth a partir de `google/gemma-4-E2B-it`, orientado a la generacion de descripciones de imagen (image captioning) y a la evaluacion visual mediante rubricas (visual-rubric judge). El ajuste se realizo en dos fases: primero un SFT multitarea y despues un DPO con formato identico y anclaje NLL mediante RPO. El repositorio publica el checkpoint fusionado en `bf16` con el proyector visual `embed_vision` ya integrado y verificado bit a bit.

El modelo pesa aproximadamente 5.120 millones de parametros (metadatos del Hub) y se distribuye en safetensors de `bf16`, con un tamano de repositorio de 10,3 GB. La familia incluye adaptadores LoRA, versiones GGUF cuantizadas (BF16, Q8_0, Q4_K_M con `mmproj`) y una conversion MLX de 8 bits para Apple Silicon. Su relevancia radica en que ofrece un pipeline de captioning estructurado y reproducible, con prompts de pseudo-YAML de 11 campos y soporte para despliegue en vLLM, llama.cpp y mlx-vlm.

La licencia es Gemma Terms of Use, heredada del modelo base, y el pipeline declarado es `image-text-to-text` con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Gemma 4 (`google/gemma-4-E2B-it`); transformer multimodal con proyector visual `embed_vision` |
| Parametros totales | 5.123.178.051 (aprox. 5,12 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; en el ejemplo de vLLM se usa `--max-model-len 2048` |
| Tipos de cuantizacion | bf16 (checkpoint principal), BF16, Q8_0, Q4_K_M (GGUF), 8-bit group-64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (bf16), GGUF (+ `mmproj`), MLX 8-bit, PEFT LoRA (`r=64` + `embed_vision`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 en su variante E2B instruct (`google/gemma-4-E2B-it`), con un proyector visual (`embed_vision`) que se ha fusionado en el checkpoint final y verificado bit a bit. La model card no detalla el numero de capas, dimensiones ocultas ni el mecanismo de atencion del backbone, por lo que esos datos quedan como no disponibles.

El entrenamiento se estructura en dos etapas: una fase de SFT multitarea seguida de una fase de DPO con formato identico y un termino de anclaje NLL mediante RPO (Reference Policy Optimization). El stack de entrenamiento declarado incluye Unsloth (2026.11.12), Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0, con la base de entrenamiento `unsloth/gemma-4-E2B-it`. Los adaptadores LoRA usan rango 64 y se publican por separado junto con los logs de entrenamiento y las evaluaciones. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de descripciones de imagen estructuradas en pseudo-YAML de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint y simple).
- Generacion de caption simple y conciso a partir del bloque estructurado.
- Evaluacion visual mediante rubricas (visual-rubric judge), orientada a comparar o puntuar imagenes.
- Procesamiento de texto visible en imagenes: transcripcion literal entre comillas dobles.
- Razonamiento visual sobre composicion, iluminacion, estilo y punto de vista.
- Soporte conversacional multimodal (`image-text-to-text`) con plantilla de chat.
- Control de modo de pensamiento: la model card indica `enable_thinking=False` en el ejemplo de generacion, lo que sugiere soporte para etiquetas think del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.

## Casos de uso

- Catalogacion automatica de imagenes en bases de datos: el modelo genera un bloque pseudo-YAML con campos separados (subject, background, lighting, style) que se puede parsear directamente a columnas de base de datos, facilitando la indexacion y busqueda por atributos.
- Generacion de prompts para modelos de difusion: el prompt de captioning pide explicitamente descripciones que sirvan como prompt para un generador de imagenes, por lo que el modelo puede usarse para crear prompts de forma automatica a partir de imagenes de referencia.
- Accesibilidad: generacion de descripciones textuales de imagenes para lectores de pantalla, con la opcion de producir el campo `simple` de una o dos frases concretas.
- Moderacion y revision de contenido visual: el prompt contempla nombrar contenido sexual de forma explicita y marcar con "CSAM WARNING" imagenes con menores en contexto sexual, lo que permite usar el modelo como primera capa de revision.
- Evaluacion de calidad de imagenes generadas: como visual-rubric judge, puede puntuar imagenes segun rubricas definidas por el usuario, util en pipelines de evaluacion de modelos de generacion.
- Extraccion de texto en imagenes: el campo `text` con transcripcion literal entre comillas dobles permite usar el modelo para OCR descriptivo en capturas, carteles o interfaces.
- Analisis de estilo y punto de vista en archivos fotograficos: los campos `style`, `viewpoint` y `colour_mode` permiten clasificar imagenes por estilo (foto, render 3D, ilustracion) y angulo de camara.

## Benchmarks y rendimiento

La model card menciona una seccion de evaluacion con splits de test reservados y enlaza a `eval/external_2judge_summary.json` y al dataset `lmms-lab/POPE`, pero no incluye en la informacion proporcionada los valores numericos de esos benchmarks. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10,3 GB de pesos, por lo que se necesitan al menos 12-16 GB de VRAM para cargar el modelo completo con margen para el contexto y el proyector visual.
- VRAM estimada en GGUF Q8_0: alrededor de 5-6 GB, apto para GPUs de consumo de gama media-alta.
- VRAM estimada en GGUF Q4_K_M: alrededor de 3-4 GB, apto para GPUs de consumo de gama media (por ejemplo, RTX 3060 de 12 GB o superiores) y para Apple Silicon con MLX 8-bit.
- GPUs recomendadas: A100, H100 o vLLM en Cloud TPU (`vllm-jax`) para despliegue en servidor; RTX 4090 para inferencia local en bf16 con holgura.
- Cabe en GPU de consumo: si, en cuantizaciones Q8_0 o Q4_K_M mediante llama.cpp o LM Studio, y en Apple Silicon mediante MLX 8-bit con `mlx-vlm`.
- Opciones de despliegue: vLLM (`vllm serve kingsidharth/CaptionGemma-4-E2B --dtype bfloat16 --max-model-len 2048`), vllm-jax en Cloud TPU, llama.cpp (build b12853) con GGUF y `mmproj`, LM Studio, mlx-vlm en Apple Silicon, y Transformers con `AutoModelForImageTextToText`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B | 5,12 mil millones | no disponible (ejemplo con 2048) | gemma | safetensors, GGUF, MLX, LoRA | Afinado para captioning estructurado y rubric judge |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | gemma | safetensors | Modelo base instruct multimodal; sin afinado especifico de captioning |
| Otros VLM de captioning | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de benchmarks ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Gemma 4, es previsible que arrastre los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: el prompt de captioning instruye explicitamente a no adivinar conteos, genero, pose, especie o marcas cuando no sean claramente visibles, lo que indica que el modelo puede inventar detalles si no se le restringe con el prompt.
- Limitaciones de contexto: la model card no declara la longitud de contexto del modelo; el ejemplo de vLLM usa 2048 tokens, lo que sugiere un contexto efectivo moderado para imagenes de alta resolucion o descripciones largas.
- Limitaciones de idioma: no se declaran idiomas soportados; el prompt de referencia esta en ingles y no hay evidencia de rendimiento en castellano.
- Restricciones de licencia: la licencia Gemma Terms of Use impone obligaciones adicionales para uso comercial, incluidas condiciones de redistribucion y politica de uso aceptable; es necesario revisar los terminos antes de desplegar en produccion.
- Caveats para produccion: el modelo tiene 30 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validacion externa; los benchmarks no estan publicados en la informacion disponible; el checkpoint fusionado incluye el proyector visual, por lo que no debe combinarse con otro proyector distinto.
- El prompt de referencia incluye instrucciones sobre contenido sexual y menores (marcado CSAM WARNING); su uso en produccion requiere revision de politicas de contenido y cumplimiento legal.

## Enlaces

- Repositorio principal (merged BF16): https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA + Evals + Logs: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- GGUF + Vision Projector: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento: https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax (Cloud TPU): https://github.com/vllm-project/vllm-jax
- llama.cpp (release b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- W&B Training Run: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Logs de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Evaluacion externa (2 jueces): https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
