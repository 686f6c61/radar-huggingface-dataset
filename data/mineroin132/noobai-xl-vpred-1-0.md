# mineroin132/noobai-XL-Vpred-1.0

## Resumen

NoobAI XL V-Pred 1.0 es un modelo de difusion texto-a-imagen derivado de NoobAI XL v1.0 (Laxhar Lab), reentrenado con prediccion en espacio v (v-prediction) en lugar de la prediccion epsilon habitual. El autor del repositorio es el usuario mineroin132, que publica un ajuste fino sobre Laxhar/noobai-XL-Vpred-0.75. El modelo esta orientado a ilustracion estilo anime y arte digital, entrenado con los datasets completos de Danbooru y e621 usando tanto etiquetas nativas como descripciones en lenguaje natural.

Su relevancia practica radica en que la prediccion v cambia por completo la configuracion de inferencia: requiere un scheduler compatible con v-prediction y `rescale_betas_zero_snr`, y no funciona correctamente con los muestreadores habituales de los modelos epsilon. El modelo se distribuye como checkpoint de Stable Diffusion XL en formato safetensors, con un repositorio de 14,0 GB, y esta etiquetado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (difusion latente, UNet + dual text encoder), prediccion v |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de prompt limitada por los text encoders de SDXL) |
| Tipos de cuantizacion | no disponible (solo se documenta safetensors en fp16) |
| Idiomas soportados | ingles (etiquetas Danbooru/e621 y prompts en ingles) |
| Licencia | fair-ai-public-license-1.0-sd (FAIPL-1.0-SD) |
| Formato de pesos | safetensors (compatible con diffusers, StableDiffusionXLPipeline) |
| Modelo base | Laxhar/noobai-XL-Vpred-0.75 |
| Pipeline | text-to-image |
| Tamano del repositorio | 14,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Stable Diffusion XL: un UNet con bloques de atencion cruzada, un VAE latente y dos codificadores de texto (CLIP ViT-L y OpenCLIP ViT-bigG). La diferencia clave frente a los modelos SDXL convencionales es que esta entrenado con prediccion v, una parametrizacion en la que la red estima directamente la velocidad en lugar del ruido. Esto obliga a usar un scheduler configurado con `prediction_type: v_prediction` y `rescale_betas_zero_snr: True`, y a emplear Euler como muestreador; el autor advierte explicitamente de que otros muestreadores no funcionan correctamente.

El entrenamiento parte de NoobAI XL v1.0 y utiliza los datasets completos de Danbooru y e621, combinando etiquetas nativas con captioning en lenguaje natural. La model card describe un sistema de etiquetas de calidad calculado a partir de la popularidad de las imagenes, con normalizacion por fuentes y valoraciones y un coeficiente de decaimiento temporal segun la antiguedad, de modo que las etiquetas de calidad reflejan las preferencias recientes de los usuarios. Tambien se documentan etiquetas esteticas como `very awa` y `worst aesthetic`, basadas en los modelos waifu-scorer y aesthetic-shadow-v2. No se detalla el numero de tokens de imagen, la composicion exacta del dataset ni si hubo etapas de ajuste por preferencias.

## Capacidades

- Generacion de imagenes texto-a-imagen de estilo anime e ilustracion, con soporte de etiquetas Danbooru/e621 y prompts en lenguaje natural.
- Control fino mediante etiquetas de personaje, serie, artista y etiquetas generales, con la sintaxis `<1girl/1boy/...>, <character>, <series>, <artists>, <special tags>, <general tags>, <other tags>`.
- Etiquetas de calidad cuantificadas por percentiles (`masterpiece`, `best quality`, `good quality`, `normal quality`, `worst quality`) y etiquetas esteticas (`very awa`, `worst aesthetic`).
- Prompt negativo recomendado para filtrar artefactos y contenido no deseado.
- Resoluciones SDXL en torno a 1024x1024 de area total: 768x1344, 832x1216, 896x1152, 1024x1024, 1152x896, 1216x832 y 1344x768.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente generativo de imagen.
- Capacidad multilingue no documentada; el entrenamiento y los prompts estan en ingles.

## Casos de uso

- Ilustracion de personajes anime: el modelo esta entrenado con Danbooru y e621 y acepta etiquetas de personaje, serie y artista, lo que permite generar ilustraciones coherentes con un estilo y una franquicia concretos usando la sintaxis de caption documentada.
- Generacion de arte conceptual para videojuegos o narrativa visual: con resoluciones verticales como 832x1216 o 1216x832 se obtienen laminas de personaje y escenarios con la relacion de aspecto adecuada para fichas y storyboards.
- Creacion de material para redes sociales y portadas: la combinacion de etiquetas de calidad y estetica permite filtrar rapidamente variantes y seleccionar las de mayor puntuacion estetica sin reentrenar.
- Exploracion de estilo artistico: las etiquetas `artist:` permiten mezclar autores y comparar resultados, util para direccion de arte y pruebas de estilo antes de encargar trabajo a un ilustrador.
- Integracion en pipelines de diffusers: el modelo se carga con `StableDiffusionXLPipeline.from_single_file` y un scheduler Euler con v-prediction, lo que facilita su inclusion en scripts de generacion por lotes o servicios internos.
- Flujos de trabajo en ComfyUI y reForge: la model card proporciona un workflow de ejemplo para ComfyUI y soporte directo en reForge, adecuado para equipos que ya trabajan con interfaces nodulares o WebUI.
- Generacion de variaciones con semilla fija: el ejemplo de la model card fija `manual_seed(42)`, lo que permite reproducir resultados y hacer comparativas controladas de prompts y parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 14,0 GB en safetensors, lo que da una referencia del tamano en disco del checkpoint en fp16.
- GPU recomendadas: no disponible. El ejemplo oficial usa `torch.float16` y `enable_xformers_memory_efficient_attention()` sobre CUDA, lo que reduce el consumo de memoria frente a la atencion estandar.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el uso de fp16 y xformers es el mecanismo documentado para reducir memoria.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline con `from_single_file`), ComfyUI (con workflow de ejemplo), reForge y AUTOMATIC1111 WebUI en la rama `dev`.
- Latencia y throughput: no disponible.
- Parametros de inferencia recomendados: CFG 4-5, 28-35 pasos, muestreador Euler, area total alrededor de 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Prediccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| noobai-XL-Vpred-1.0 (este) | no disponible | SDXL, area ~1024x1024 | v-prediction | FAIPL-1.0-SD | Hugging Face, diffusers |
| Laxhar/noobai-XL-Vpred-0.75 | no disponible | SDXL, area ~1024x1024 | v-prediction | no disponible | Hugging Face |
| Laxhar/noobai-XL_v1.0 | no disponible | SDXL, area ~1024x1024 | epsilon | no disponible | Hugging Face |
| Stable Diffusion XL base | no disponible | SDXL, 1024x1024 | epsilon | CreativeML OpenRAIL++-M | Hugging Face |

La comparativa se limita a los datos disponibles: no hay cifras de rendimiento publicadas para ninguno de estos modelos en la informacion proporcionada, y el recuento de parametros del repositorio no esta verificado.

## Limitaciones y advertencias

- La prediccion v exige configuracion especifica: scheduler con `prediction_type: v_prediction` y `rescale_betas_zero_snr: True`, y muestreador Euler. Con otros muestreadores el resultado no es correcto, segun advierte el autor.
- El modelo esta etiquetado como `not-for-all-audiences`: puede generar contenido sensible o no apto para todo publico, y su entrenamiento con e621 implica presencia de contenido para adultos.
- Sesgos conocidos: al entrenarse con Danbooru y e621, hereda los sesgos de esos datasets en cuanto a representacion de personajes, estilos y contenido.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir manos deformes, artefactos y detalles incoherentes; la model card incluye un prompt negativo con `bad hands, mutated hands` para mitigarlo.
- Idioma: solo se documenta ingles; los prompts y etiquetas en otros idiomas no estan soportados de forma explicita.
- Licencia: FAIPL-1.0-SD impone restricciones que deben revisarse antes de uso comercial; la model card enlaza a los terminos en freedevproject.org.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el autor no es Laxhar Lab sino un tercero que publica un ajuste sobre el modelo base; conviene verificar la procedencia antes de usarlo en produccion.
- No hay benchmarks ni evaluaciones comparativas publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mineroin132/noobai-XL-Vpred-1.0
- Modelo base: https://huggingface.co/Laxhar/noobai-XL-Vpred-0.75
- Organizacion Laxhar Lab: https://huggingface.co/Laxhar
- Licencia FAIPL-1.0-SD: https://freedevproject.org/faipl-1.0-sd/
- reForge: https://github.com/Panchovix/stable-diffusion-webui-reForge/tree/dev_upstream
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Workflow de ejemplo en ComfyUI: https://huggingface.co/Laxhar/noobai-XL-Vpred-0.5/blob/main/comfy_ui_workflow_sample.png
- AUTOMATIC1111 WebUI: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- Diffusers: https://huggingface.co/docs/diffusers/en/index
- waifu-scorer: https://huggingface.co/Eugeoter/waifu-scorer-v4-beta
- aesthetic-shadow-v2: https://huggingface.co/shadowlilac/aesthetic-shadow-v2
