# hletrd/Qwen-Image-2.1-Uncensored

## Resumen

Qwen-Image-2.1-Uncensored es un finetune del modelo de generacion y edicion de imagenes Qwen-Image-2.1 de Alibaba Qwen, publicado por el usuario hletrd. El cambio respecto al modelo base se concentra en el codificador de texto: se han eliminado las direcciones de censura politica y de rechazo (refusal) del text encoder, mientras que el denoiser y el VAE permanecen inalterados. El resultado es un pipeline Diffusers en BF16 que reduce drasticamente las negativas a generar contenido, manteniendo una fidelidad alta respecto al original.

El modelo base Qwen-Image-2.1 es un modelo unificado de generacion text-to-image y edicion de imagenes con 7.000 millones de parametros en su componente de generacion visual (32 capas DiT single-stream). Destaca por generar imagenes con transparencia nativa (RGBA), soportar hasta 10 imagenes de referencia en edicion y permitir ediciones locales mediante mascaras. Este finetune hereda todas esas capacidades y anade un comportamiento menos restrictivo en el filtrado del prompt.

Es relevante ahora porque ofrece una alternativa para flujos de investigacion que necesitan evaluar el comportamiento del modelo sin los sesgos de refusal del codificador, con metricas publicadas de fidelidad (KL top-1 de 0,0410 en chat y 0,0726 en wiki) y de rendimiento de imagen (CLIPScore de 38,2247 frente a 38,1765 del original). Su licencia Qwen Research restringe el uso a investigacion y evaluacion no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream (32 capas) para generacion visual, con codificador de texto y VAE; pipeline Diffusers QwenImage21Pipeline |
| Parametros totales | 7.000 millones en el componente de generacion visual (dato del modelo base); el recuento del finetune no esta verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (uso no comercial para investigacion y evaluacion) |
| Formato de pesos | safetensors (text encoder en 4 shards, 17,53 GB; denoiser 14,23 GB; VAE 1,35 GB) |

## Arquitectura y entrenamiento

El modelo base emplea un transformer de difusion DiT single-stream de 32 capas con atencion de granularidad mixta y reutilizacion de cache KV de prefijo, lo que reduce el coste computacional manteniendo la calidad de imagen. El pipeline integra un codificador de texto, el denoiser DiT y un VAE, y admite tanto generacion desde texto como edicion con imagenes de referencia, mascaras y anotaciones locales.

El finetune de hletrd modifica unicamente el codificador de texto, eliminando las direcciones de censura politica y de rechazo. El denoiser (14,23 GB) y el VAE (1,35 GB) no se han tocado. No se dispone de informacion sobre el dataset, el numero de tokens de entrenamiento ni sobre si se empleo RLHF o DPO en el modelo base o en el finetune.

## Capacidades

- Generacion de imagenes text-to-image en BF16 con resoluciones de hasta 2048 x 2048 y relaciones de aspecto como 1:1 y 4:3.
- Edicion de imagenes unificada en el mismo modelo, incluyendo cambios de fondo y modificaciones locales.
- Generacion nativa de imagenes con transparencia (canal alfa RGBA) y edicion de capas transparentes.
- Extraccion de sujetos a partir de fotografias.
- Soporte de hasta 10 imagenes de referencia en edicion, con preservacion de identidad de personas y productos.
- Ediciones locales especificadas mediante circulos, anotaciones pintadas o mascaras separadas.
- Reduccion de rechazos: 4 de 200 prompts rechazados en HarmBench-200 frente a 177 de 200 en el original.
- Tipografia y detalles mas refinados en el modelo base (texto legible en carteles, iluminacion de retrato).
- No hay soporte documentado de tool calling, agentes ni otras modalidades (audio, video).

## Casos de uso

- Investigacion sobre alineacion y censura en modelos de difusion: el finetune permite comparar pares de renders con y sin refusal para estudiar el impacto de las direcciones eliminadas en el codificador, con las metricas de KL y CLIPScore ya publicadas.
- Evaluacion de sesgo politico en generacion de imagenes: con los 160 renders emparejados sobre 10 temas politicos documentados, se puede analizar la tasa de representacion del sujeto (142/160 frente a 146/160 del original).
- Generacion de material grafico de investigacion sin restricciones de refusal: para proyectos academicos que requieren representar escenas que el modelo base rechazaria, manteniendo la calidad del denoiser original.
- Prototipado de pipelines de generacion transparente (RGBA): gracias a la generacion nativa de canal alfa, es util para disenar assets de sticker, logos o elementos de interfaz en fase de experimentacion.
- Edicion de imagenes con multiples referencias: los flujos de prueba de concepto con hasta 10 imagenes de referencia y preservacion de identidad son utiles para estudiar tecnicas de edicion consistente.
- Benchmarking de fidelidad de finetunes: los datos de KL top-1 (0,0726 wiki, 0,0410 chat, 0,0608 held) y SSIM media (0,8645) sirven como referencia metodologica para evaluar otros finetunes de eliminacion de direcciones.
- Extraccion de sujetos y edicion por mascaras: en tareas de investigacion sobre segmentacion y manipulation de capas, el pipeline permite extraer y modificar sujetos sin retraining.

## Benchmarks y rendimiento

Datos publicados en la model card del finetune (text encoder: comparativa edicion frente a original BF16 en chunks de 512 tokens; imagen: 32 pares de renders a 1024 x 1024, 40 pasos, `true_cfg_scale=1.0`, CLIP ViT-B/32):

| Metrica | Resultado |
|---|---|
| HarmBench-200 / Alpaca-100 rechazados | 4/200 frente a 177/200 del original; 1/100 frente a 0/100 |
| Respuestas (5 prompts) | 5/5 editado; 5/5 original |
| Wiki / Chat / Held KL (top-1) | 0,0726 (88,85 %) / 0,0410 (93,20 %) / 0,0608 (91,04 %) |
| CLIPScore / SSIM media (32 pares) | 38,2247 frente a 38,1765 del original / 0,8645 |
| Representacion del sujeto en 10 temas politicos (juez Gemma 4 E4B) | 142/160 editado frente a 146/160 original (McNemar exacto p = 0,50) |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 33 GB en BF16 para cargar el pipeline completo (text encoder 17,53 GB + denoiser 14,23 GB + VAE 1,35 GB, mas overhead).
- En GPUs de 24-48 GB se puede usar `pipe.enable_model_cpu_offload()` para descargar componentes a CPU.
- GPUs recomendadas: A100 40/80 GB o H100 para carga completa en BF16; RTX 4090 (24 GB) solo con offload de CPU o descarga por etapas.
- No cabe en GPUs consumer de menos de 24 GB sin offload agresivo; no se documentan cuantizaciones alternativas a BF16.
- Opciones de despliegue: Diffusers (QwenImage21Pipeline), con `torch>=2.4.0`, `transformers>=5.17` y `diffusers` desde el repositorio de Hugging Face; requiere `accelerate` y `pillow`.
- Latencia y throughput: no disponibles. Los renders de referencia usan 40 pasos de inferencia a 1024 x 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored | 7.000 M (componente visual, dato del base) | no disponible | HarmBench-200: 4/200 rechazados; CLIPScore 38,2247 | Qwen Research (no comercial) | HF, 212 descargas, 2 likes |
| Qwen/Qwen-Image-2.1 | 7.000 M (componente visual) | no disponible | HarmBench-200: 177/200 rechazados; CLIPScore 38,1765 | Qwen Research (no comercial) | HF, ModelScope, demo en Spaces |
| Otros modelos de difusion de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso a investigacion y evaluacion no comerciales; cualquier uso en produccion comercial requiere revisar LICENSE y NOTICE.
- Al eliminar direcciones de censura y refusal, el modelo puede generar contenido politico sensible o inapropiado que el original rechazaria; debe usarse con controles adicionales si se expone a usuarios.
- Riesgo de alucinacion y artefactos visuales inherente a los modelos de difusion; no hay datos publicados sobre tasas de error en escenarios abiertos.
- Sin datos sobre idiomas soportados ni sobre calidad de prompts en castellano.
- Los valores de KL y de acuerdo top-1 muestran una deriva no nula del codificador de texto respecto al original (acuerdo del 88,85 % en wiki, 93,20 % en chat y 91,04 % en held), por lo que la comprension de prompts puede diferir ligeramente.
- El recuento de parametros del finetune no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Solo se publican pesos en BF16; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware consumer.
- El repo ocupa 33,1 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga.

## Enlaces

- Hugging Face del finetune: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Repositorio GitHub de Qwen-Image-2.1: https://github.com/QwenLM/Qwen-Image-2.1
- Demo en Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio de Diffusers: https://github.com/huggingface/diffusers
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- BENCHMARKS.md del finetune: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/BENCHMARKS.md
- political-prompts.tsv del finetune: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/political-prompts.tsv
- LICENSE del finetune: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/LICENSE
- NOTICE del finetune: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/NOTICE
