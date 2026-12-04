# helldweller/Qwen3-VL-8B-NSFW-Caption-V4.5-FP8-Dynamic

## Resumen

Qwen3-VL-8B-NSFW-Caption-V4.5-FP8-Dynamic es una cuantizacion FP8 (W8A8, esquema `FP8_DYNAMIC`) del fine-tune `thesby/Qwen3-VL-8B-NSFW-Caption-V4.5`, un LoRA sobre `Qwen/Qwen3-VL-8B-Instruct` especializado en generar descripciones de imagen largas y detalladas, tanto SFW como NSFW. Lo publica el usuario `helldweller` con licencia Apache-2.0 y el objetivo declarado es doble: ofrecer una build lista para vLLM y reducir el peso de los pesos de 17,5 GB en bf16 a unos 10,6 GB, de modo que el modelo quepa en una GPU de 20 GB con margen para el resto de cargas del sistema.

La cuantizacion afecta a todas las capas `Linear` del modelo de lenguaje (pesos por canal con escalas estaticas, activaciones por token con escalas dinamicas), mientras que la torre de vision (`visual.*`, 116 modulos) y `lm_head` se mantienen en bf16. No se uso calibracion. El checkpoint esta en formato `compressed-tensors` y se ha validado en vLLM v0.28.0 sobre una NVIDIA RTX 4000 SFF Ada de 20 GB, con un consumo total de VRAM de aproximadamente 16,6 GiB.

El modelo es relevante para quienes necesitan captioning de imagenes de alta fidelidad en produccion sobre hardware consumer o de gama media profesional, sin renunciar al ecosistema Qwen3-VL. Conviene subrayar que el fine-tune hereda la capacidad de generar texto sexualmente explicito y que la model card advierte explicitamente de que no debe emplearse con contenido que implique a menores ni como herramienta de moderacion o deteccion de CSAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (torre de vision + modelo de lenguaje), cuantizado FP8 W8A8 |
| Parametros totales | 8.767.123.696 (8,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16384 tokens en la configuracion de vLLM documentada; el processor admite hasta 16384 tokens visuales (16,7 MP) sin limite explicito de contexto textual en la informacion disponible |
| Tipos de cuantizacion | FP8 dinamico (W8A8, `FP8_DYNAMIC`) en capas `Linear` del LM; vision tower y `lm_head` en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (un unico `model.safetensors` de 10.591.408.432 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal que combina una torre de vision con un modelo de lenguaje de 8B parametros. Sobre el se aplico un LoRA (fine-tune de bajo rango) para captioning detallado de imagenes, segun la model card original con aproximadamente 2 millones de pares imagen-texto e imagenes de hasta 800x800 pixeles. El dataset de entrenamiento no es publico. La cuantizacion posterior se realizo con `llmcompressor` 0.15.0, `compressed-tensors` 0.20.1, torch 2.14.1+cpu y transformers 5.21.0, en CPU, en unos 30 minutos y con 32+ GB de RAM. La receta se guarda en `recipe.yaml` y el proceso no requirio datos de calibracion.

La innovacion tecnica principal es la cuantizacion FP8 dinamica por token en activaciones y por canal en pesos, que reduce el peso a 10,32 GiB en VRAM manteniendo la torre de vision en bf16 para preservar la calidad de representacion visual. La model card indica que una comprobacion rapida con decodificacion greedy y 48 tokens sobre una imagen sintetica produjo practicamente la misma descripcion en FP8 y en bf16, aunque no se ejecuto ningun benchmark formal. El checkpoint conserva sin cambios el tokenizer, la plantilla de chat, `preprocessor_config.json` y `video_preprocessor_config.json` de la revision origen.

## Capacidades

- Generacion de descripciones de imagen largas y detalladas (captioning), con foco en fidelidad descriptiva.
- Descripcion tanto de contenido SFW como NSFW, incluyendo texto sexualmente explicito.
- Comprension de imagen a texto en formato conversacional (pipeline `image-text-to-text`).
- Soporte de conversaciones multi-turno mediante plantilla de chat compatible con la API OpenAI de vLLM.
- Capacidades multilingues limitadas a ingles y chino.
- Procesamiento de imagenes de hasta 1 MP en la configuracion recomendada (1024 tokens visuales), ampliable hasta 16,7 MP segun el processor.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni video (el video no fue probado).

## Casos de uso

- Catalogacion de imagenes en plataformas de contenido: el modelo genera descripciones ricas y consistentes que pueden alimentar indices de busqueda o metadatos, aprovechando su entrenamiento especifico en captioning detallado.
- Moderacion asistida por humanos en plataformas NSFW: las descripciones generadas pueden servir como entrada a un revisor humano o a un clasificador posterior, aunque la model card advierte de que el modelo no es una herramienta de moderacion ni de deteccion de CSAM.
- Generacion de alt-text para accesibilidad en sitios con contenido adulto legitimo, donde los captioners genericos suelen rechazar o censurar la descripcion.
- Etiquetado de datasets para entrenamiento de modelos de vision: el modelo puede producir descripciones largas que sirvan como pseudoetiquetas en pipelines de data labeling, con revision humana posterior.
- Analisis de contenido en investigacion sobre sesgos y representacion: permite estudiar como un modelo de captioning describe cuerpos, generos y sexualidad en distintos contextos.
- Despliegue en produccion sobre GPU de 20 GB: con vLLM y los ajustes documentados (FP8 KV cache, `max_pixels` a 1 MP, `max-num-seqs=16`) se obtienen tiempos de primera token de 0,5-0,6 s y unos 34 tokens/s de decodificacion, adecuados para servicios de captioning interactivo.
- Procesamiento por lotes de imagenes de hasta 800x800: al haber sido entrenado con ese rango de resolucion, el modelo no pierde calidad al limitar el tamano de entrada, lo que abarata el coste por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de rendimiento de inferencia y una comprobacion cualitativa de equivalencia FP8 frente a bf16.

| Metrica (RTX 4000 SFF Ada 20 GB, vLLM v0.28.0) | Valor |
|---|---|
| Pesos en VRAM | 10,32 GiB |
| KV cache | 4,93 GiB (71.840 tokens, 4,38x solicitudes completas de 16k) |
| VRAM total utilizada | ~16,6 GiB |
| Imagen 1600x1200 | ~1.000 tokens de prompt tras redimensionado |
| Tiempo hasta el primer token | 0,5-0,6 s |
| Velocidad de decodificacion | ~34 tokens/s |
| Caption de 170-180 tokens | ~5,6 s de extremo a extremo |

## Requisitos de hardware

- VRAM estimada: ~16,6 GiB en total con la configuracion documentada (10,32 GiB de pesos + 4,93 GiB de KV cache + overhead). El checkpoint en disco ocupa 10,6 GB.
- GPU recomendadas: NVIDIA RTX 4000 SFF Ada (20 GB), validada oficialmente; cualquier GPU con soporte FP8 en vLLM (compute capability 8.9 o superior, es decir, Ada Lovelace o Hopper). A100 y H100 son compatibles por soporte FP8, aunque no se han probado en la model card.
- Cabe en GPU consumer de gama alta con 24 GB o mas (RTX 4090, RTX 5090) siempre que se ajuste `--gpu-memory-utilization` y `--max-model-len`. En GPUs de 16 GB no cabe con los ajustes documentados.
- Opciones de despliegue: vLLM v0.28.0 (probado); el formato `compressed-tensors` es compatible con el ecosistema vLLM y llm-compressor. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,5-0,6 s hasta el primer token, ~34 tokens/s de decodificacion, ~5,6 s para un caption de 170-180 tokens en la RTX 4000 SFF Ada.
- Ajustes recomendados: `--kv-cache-dtype=fp8`, `--max-num-seqs=16`, `--limit-mm-per-prompt.image=1`, `--limit-mm-per-prompt.video=0`, `--mm-processor-kwargs='{"max_pixels": 1048576}'`, `--override-generation-config='{"temperature": 0.7, "top_p": 0.8, "top_k": 20}'`. El `presence_penalty` de 1,5 debe pasarse en cada solicitud porque vLLM no lo admite como valor por defecto del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| helldweller/Qwen3-VL-8B-NSFW-Caption-V4.5-FP8-Dynamic | 8,77B | 16k en vLLM | safetensors FP8 W8A8 (`compressed-tensors`) | Apache-2.0 | Build lista para vLLM, ~10,3 GiB en VRAM, captioning SFW/NSFW |
| Disty0/Qwen3-VL-8B-NSFW-Caption-V4.5 | 8,77B | no disponible | safetensors bf16 | Apache-2.0 | Mismo fine-tune en bf16, ~17,5 GB, no cabe en 20 GB con margen |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | safetensors bf16 | Apache-2.0 | Modelo base generalista, sin especializacion en captioning NSFW |
| thesby/Qwen3-VL-8B-NSFW-Caption-V4.5 | 8,77B | no disponible | safetensors | Apache-2.0 | Repositorio original ya no disponible |

## Limitaciones y advertencias

- El modelo puede generar texto sexualmente explicito. No debe mostrarse a usuarios finales sin filtrado previo.
- Prohibido su uso con contenido que implique a menores o con contenido creado o compartido sin consentimiento. No es una herramienta de moderacion ni de deteccion de CSAM.
- El dataset de entrenamiento del fine-tune es desconocido, por lo que las descripciones pueden ser incorrectas, especialmente en la frontera entre SFW y NSFW.
- Solo admite una imagen por solicitud en la configuracion documentada; el video no fue probado y se desaconseja su uso.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente.
- Los pesos FP8 requieren una GPU con soporte FP8 en vLLM (probado en Ada, compute capability 8.9). En GPUs sin soporte FP8 la inferencia puede fallar o degradarse.
- La cuantizacion no se valido con benchmarks formales: solo una comprobacion cualitativa con 48 tokens sobre una imagen sintetica.
- El repositorio original del fine-tune ya no esta disponible; la procedencia de los pesos se apoya en una reupload de `Disty0` con revision fijada.
- Riesgo de alucinacion en detalles finos de la imagen, especialmente con contenido ambiguo o de baja calidad.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/helldweller/Qwen3-VL-8B-NSFW-Caption-V4.5-FP8-Dynamic
- Modelo base del fine-tune (reupload): https://huggingface.co/Disty0/Qwen3-VL-8B-NSFW-Caption-V4.5
- Modelo original del fine-tune (ya no disponible): https://huggingface.co/thesby/Qwen3-VL-8B-NSFW-Caption-V4.5
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
