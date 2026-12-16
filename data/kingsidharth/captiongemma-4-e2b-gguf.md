# kingsidharth/CaptionGemma-4-E2B-GGUF

## Resumen

CaptionGemma-4-E2B-GGUF es la distribucion en formato GGUF del modelo CaptionGemma-4-E2B, un ajuste fino del modelo multimodal google/gemma-4-E2B-it orientado a la generacion de descripciones de imagen (image captioning) estructuradas. Lo publica el usuario kingsidharth y esta pensado para su uso con llama.cpp y LM Studio, incluyendo el proyector de vision (mmproj) que contiene el modulo embed_vision ajustado.

El modelo resuelve el problema de generar captions detallados y consistentes a partir de imagenes, con un prompt pseudo-YAML de 11 campos que cubre sujeto, personas, primer plano, fondo, texto visible, iluminacion, modo de color, estilo y punto de vista. Es relevante porque permite ejecutar un VLM de aproximadamente 4.650 millones de parametros en hardware de consumo gracias a las cuantizaciones Q8_0 y Q4_K_M, manteniendo el proyector de vision en BF16.

La ficha corresponde a la variante cuantizada en GGUF; el checkpoint completo en safetensors, los adaptadores LoRA y una version MLX de 8 bits se publican en repositorios separados del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en transformer multimodal (Gemma 4), con proyector de vision embed_vision |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (texto); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF; safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E2B-it, un VLM de la familia Gemma 4 con unos 4.650 millones de parametros. El ajuste se aplico mediante LoRA (r=64) sobre el modelo base y sobre el modulo embed_vision del proyector de vision, entrenado con Unsloth 2026.11.12, Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0. El objetivo del ajuste es especializar el modelo en generacion de captions estructurados en pseudo-YAML con reglas estrictas de fidelidad visual.

La distribucion GGUF se convirtio desde el checkpoint fusionado en bf16 kingsidharth/CaptionGemma-4-E2B con llama.cpp b12853. El repositorio incluye cuatro ficheros: BF16 (9,31 GB), Q8_0 (4,95 GB), Q4_K_M (3,43 GB) y el proyector de vision mmproj en BF16 (0,99 GB), que es obligatorio para tareas de vision porque contiene el embed_vision ajustado. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de descripciones de imagen estructuradas en pseudo-YAML con 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple).
- Lectura de texto visible en imagenes, transcrito entre comillas dobles.
- Clasificacion de estilo visual (foto, render 3D, pintura al oleo, ilustracion plana, captura de pantalla).
- Deteccion de contenido sensible con instrucciones explicitas para casos de nudidad y aviso CSAM.
- Modo conversacional (tag conversational, pipeline image-text-to-text).
- Compatible con endpoints OpenAI a traves de llama-server con --jinja.
- Soporte de parametro enable_thinking en chat_template_kwargs (desactivado por defecto en el prompt recomendado).
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de datasets de captioning para entrenar modelos de difusion: el modelo produce captions detallados y estructurados en pseudo-YAML que pueden convertirse a prompts de generacion de imagen, gracias a las reglas de fidelidad visual y a la separacion por campos (sujeto, estilo, iluminacion, punto de vista).
- Indexado y busqueda semantica de imagenes: los captions estructurados permiten construir metadatos consultables (personas, fondo, texto visible, color) para catalogos fotograficos o archivos documentales.
- Accesibilidad: generacion automatica de descripciones de imagenes para lectores de pantalla, con la variante simple de una o dos frases concretas mapeada del bloque estructurado.
- Moderacion de contenido visual: el modelo nombra explicitamente nudidad o contenido sexual y dispone de una regla para marcar casos de menores, lo que permite usarlo como primera capa de filtrado en pipelines de moderacion.
- Extraccion de texto en imagenes (OCR ligero): el campo text transcribe literalmente el texto legible entre comillas dobles, util para digitalizar carteles, capturas de pantalla o etiquetas.
- Clasificacion de estilo y punto de vista para catalogacion de arte digital: los campos style y viewpoint permiten etiquetar ilustraciones, renders y fotografias de forma automatica.
- Analisis de escenas para vigilancia o seguridad: el campo people con conteo (0-5 o grupo/multitud) y pose permite generar registros estructurados de imagenes de camaras.
- Despliegue en local con LM Studio o llama-server: la cuantizacion Q4_K_M (3,43 GB) permite ejecutar el modelo en portatiles con GPU de consumo, con el proyector mmproj obligatorio para vision.

## Benchmarks y rendimiento

La model card menciona una evaluacion en el split de test reservado con el probe vqa-probe-v1 y el dataset lmms-lab/POPE, comparando el modelo base (adaptador desactivado) frente al modelo ajustado (adaptador activado). Sin embargo, los valores numericos de la tabla aparecen truncados en la informacion proporcionada ("Base Acc / F1 | CaptionGemma-4-E2B Acc / F1 | Base → Tu..."), por lo que no se pueden reproducir cifras concretas.

No se han publicado resultados numericos completos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,3 GB con BF16 (9,31 GB + 0,99 GB de mmproj), unos 5,9 GB con Q8_0 (4,95 GB + 0,99 GB) y unos 4,4 GB con Q4_K_M (3,43 GB + 0,99 GB).
- El proyector de vision mmproj en BF16 (0,99 GB) es obligatorio para tareas de vision y suma a la huella de memoria.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para Q8_0 y BF16 con comodidad; RTX 4070, RTX 3080 o superiores para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6-8 GB de VRAM y con Q8_0 en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp (b12853), llama-server, LM Studio, vLLM (usando el checkpoint safetensors del repo base), vllm-jax en Cloud TPU y mlx-vlm en Apple Silicon (version MLX-8bit).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-GGUF | 4.647.450.147 | no disponible | GGUF + mmproj | gemma | Ajuste fino para captioning estructurado en pseudo-YAML |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors | gemma | Modelo base multimodal sin ajuste de captioning |
| CaptionGemma-4-E2B (safetensors) | 4.647.450.147 | no disponible | safetensors BF16 | gemma | Mismo modelo en precision completa para vLLM/TPU/MLX |
| CaptionGemma-4-E2B-MLX-8bit | no disponible | no disponible | MLX 8-bit | gemma | Misma especializacion para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros VLMs de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El prompt de captioning incluye reglas estrictas (no adivinar conteos, genero, pose, especie ni marcas; descripciones mas cortas para imagenes borrosas), lo que indica que el modelo puede alucinar detalles si no se respeta el prompt.
- El campo people solo cuenta hasta 5 personas de forma individual; para 6 o mas debe usar "group" o "crowd", lo que limita la precision en escenas concurridas.
- El proyector de vision mmproj en BF16 es obligatorio: sin el, el modelo no procesa imagenes correctamente.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de desplegar en produccion.
- El parametro enable_thinking debe desactivarse segun la configuracion recomendada; no se documenta el comportamiento con thinking activado.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La longitud de contexto no esta documentada; el ejemplo de llama-server usa 8192 tokens, pero no se confirma como maximo.
- El modelo no tiene likes ni evaluaciones externas verificadas en el Hub en el momento de la consulta.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos sin validacion previa.
- El repositorio ocupa 18,7 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Checkpoint fusionado BF16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Adaptadores LoRA y evaluaciones: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Version MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
- llama.cpp b12853: https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- W&B Training Run: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion externa: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
