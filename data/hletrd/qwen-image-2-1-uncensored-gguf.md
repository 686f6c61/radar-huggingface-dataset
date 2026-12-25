# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es una cuantizacion en formato GGUF del codificador de texto (text encoder) editado y del proyector de vision del modelo Qwen-Image-2.1-Uncensored, publicado por el usuario hletrd. Qwen-Image-2.1 es un modelo unificado de generacion de imagenes a partir de texto (text-to-image) y edicion de imagenes perteneciente a la familia Qwen, con 7B parametros en su componente de generacion visual (32 capas Single-Stream DiT) y un codificador de texto de 8.190.735.360 parametros segun los metadatos del Hub. Esta variante "uncensored" modifica el codificador de texto del modelo original para reducir los rechazos ante prompts sensibles, y el repositorio GGUF distribuye el codificador cuantizado junto con un proyector de vision en BF16 de 1,16 GB para su uso con stable-diffusion.cpp y ComfyUI.

El problema que resuelve este repositorio concreto es permitir inferencia local eficiente del componente de texto de Qwen-Image-2.1 en hardware de consumo, mediante cuantizacion K-quant e I-quant (IQ4_XS a Q8_0), manteniendo una fidelidad verificada frente al codificador original en BF16 mediante metricas de divergencia KL y coincidencia top-1. Su relevancia actual radica en que combina un modelo generativo de nueva generacion con un flujo de despliegue sin dependencias de Python pesadas, ademas de eliminar los filtros de rechazo del codificador de texto original.

La licencia del proyecto es la Qwen Research License, restringida a investigacion y evaluacion no comercial, lo que condiciona su uso en produccion. El modelo esta orientado a desarrolladores que quieren ejecutar texto-a-imagen localmente con control fino sobre el codificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componente de generacion visual basado en 32 capas Single-Stream DiT (7B parametros) con codificador de texto cuantizado en GGUF y proyector de vision BF16; atencion de granularidad mixta y reutilizacion de prefix KV cache |
| Parametros totales | 8.190.735.360 (metadatos Hub del repositorio); 7B en el componente de generacion visual segun la model card original |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (4,59 GB), Q4_K_M (5,03 GB), Q5_K_M (5,85 GB), Q6_K (6,73 GB), Q8_0 (8,71 GB); proyector de vision en BF16 (1,16 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Research License (uso no comercial para investigacion y evaluacion); etiquetada como "other" en el Hub |
| Formato de pesos | GGUF (codificador de texto y proyector de vision); VAE en safetensors (qwen_image_2.1_vae_bf16.safetensors); modelo de difusion separado en GGUF (qwen_image_2.1-Q4_K.gguf en el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen-Image-2.1, un modelo unificado de generacion y edicion de imagenes. El componente visual emplea 32 capas Single-Stream DiT con 7B parametros y tecnicas de atencion de granularidad mixta y reutilizacion de prefix KV cache para reducir coste computacional. El pipeline completo combina un modelo de difusion (DiT), un codificador de texto (que es el componente cuantizado en este repositorio), un proyector de vision (mmproj) para edicion de imagenes con imagenes de referencia, y un VAE para decodificacion a pixeles.

El repositorio GGUF no describe el proceso de entrenamiento del modelo base ni los datos utilizados. La model card original indica cuatro mejoras clave en la version 2.1: arquitectura compacta y eficiente, generacion nativa de transparencia (RGBA) y creacion/edicion unificadas, edicion versatil con hasta 10 imagenes de referencia y preservacion de identidad, y mejoras en texturas realistas, tipografia e iluminacion de retratos. La variante "uncensored" fue creada editando el codificador de texto original; segun la model card, el codificador editado reduce los rechazos en HarmBench-200 de 177/200 (original) a 4/200, sin diferencias estadisticamente significativas en 160 renders emparejados sobre temas politicos (McNemar p = 0,50). No se dispone de informacion sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones de hasta 2048x2048 segun los ejemplos de la model card original.
- Edicion de imagenes: cambio de fondo, modificaciones locales mediante circulos, anotaciones pintadas o mascaras separadas, con hasta 10 imagenes de referencia y preservacion de identidad de personas y productos.
- Generacion nativa de imagenes transparentes (RGBA) y edicion de capas transparentes, incluyendo extraccion de sujetos de fotografias.
- Proyector de vision (mmproj) para tareas de edicion que requieren entrada de imagen de referencia (requiere `--llm_vision` en stable-diffusion.cpp).
- Reduccion de rechazos ante prompts sensibles respecto al codificador original (4/200 frente a 177/200 en HarmBench-200).
- Mejoras en tipografia, iluminacion de retratos y detalles finos declaradas por la model card original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio para este componente.

## Casos de uso

- Generacion local de imagenes sin censura: el codificador editado reduce los rechazos ante prompts sensibles (4/200 en HarmBench-200), lo que permite explorar prompts artisticos o controvertidos en entornos de investigacion sin las restricciones del codificador original.
- Edicion de imagenes con mascaras y referencias: el modelo soporta hasta 10 imagenes de referencia y edicion local mediante mascaras o anotaciones, util para flujos de retoque fotografico, sustitucion de fondos o composicion de productos.
- Generacion de stickers y recursos con transparencia: la generacion nativa RGBA permite crear elementos con canal alfa (stickers, logos, recortes) sin post-procesado manual de mascaras.
- Extraccion de sujetos de fotografias: el modelo puede aislar personas u objetos de una imagen para reutilizarlos en nuevas composiciones, gracias a la edicion unificada con preservacion de identidad.
- Despliegue en hardware de consumo con stable-diffusion.cpp: las cuantizaciones IQ4_XS (4,59 GB) y Q4_K_M (5,03 GB) permiten ejecutar el codificador de texto en GPU de consumo sin el peso completo en BF16, integrándose en flujos locales con ComfyUI o el CLI sd-cli.
- Investigacion academica sobre generacion de imagenes: la licencia Qwen Research License permite uso no comercial para investigacion y evaluacion, adecuado para estudios de alineacion, sesgo o filtraje de contenido en modelos generativos.
- Prototipado de pipelines de edicion con agentes: el repositorio incluye instrucciones para que un agente de codigo ejecute la descarga y la llamada a stable-diffusion.cpp, lo que facilita la automatizacion de pruebas de generacion y edicion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente al codificador de texto editado en BF16 (divergencia KL y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| IQ4_XS | 4,59 GB | 0,0463 / 90,1% | 0,0327 / 93,7% | 0,0517 / 90,9% | 5/5 |
| Q4_K_M | 5,03 GB | 0,0394 / 90,9% | 0,0321 / 94,1% | 0,0537 / 91,2% | 5/5 |
| Q5_K_M | 5,85 GB | 0,0151 / 94,2% | 0,0102 / 96,5% | 0,0131 / 95,1% | 5/5 |
| Q6_K | 6,73 GB | 0,0081 / 95,6% | 0,0048 / 97,4% | 0,0056 / 96,7% | 5/5 |
| Q8_0 | 8,71 GB | 0,0025 / 97,6% | 0,0013 / 98,7% | 0,0015 / 98,2% | 5/5 |

No se han publicado resultados de benchmarks estandar de generacion de imagenes (FID, CLIP score, etc.) en la informacion disponible. La model card menciona tambien resultados en HarmBench-200 (4/200 de rechazos con el codificador editado frente a 177/200 del original) y en 160 renders emparejados sobre temas politicos (McNemar p = 0,50), con metricas completas en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: depende del modelo de difusion y el VAE, no solo del codificador de texto. El codificador cuantizado ocupa entre 4,59 GB (IQ4_XS) y 8,71 GB (Q8_0); el proyector de vision BF16 ocupa 1,16 GB. El repositorio completo pesa 32,1 GB.
- GPU recomendadas: no disponibles de forma explicita. El ejemplo de uso emplea stable-diffusion.cpp con `-W 1024 -H 1024 --steps 40 --cfg-scale 6.0 --sampling-method euler`, orientado a GPU con soporte CUDA.
- Cabe en GPU de consumo: si, con las cuantizaciones IQ4_XS y Q4_K_M (4,59-5,03 GB) sumadas al modelo de difusion y al VAE, en GPU con 8-12 GB de VRAM o superiores, aunque el requisito exacto depende del modelo de difusion elegido.
- Opciones de despliegue: stable-diffusion.cpp (master-883-137f740 o posterior) y ComfyUI >= 0.37.0 con leejet/ComfyUI-GGUF >= 373048b. El modelo original Qwen-Image-2.1 admite diffusers (QwenImage21Pipeline) con torch >= 2.4.0 y transformers >= 5.17.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos similares en la informacion proporcionada. Las alternativas directas serian otras cuantizaciones GGUF del mismo Qwen-Image-2.1 (incluida la version original sin editar en BF16), cuyo rendimiento puede compararse a traves de las metricas KL/top-1 recogidas en la tabla anterior.

| Modelo | Parametros | Cuantizacion | KL held-out / top-1 | Licencia |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-GGUF IQ4_XS | 8,19B | IQ4_XS (4,59 GB) | 0,0517 / 90,9% | Qwen Research |
| Qwen-Image-2.1-Uncensored-GGUF Q4_K_M | 8,19B | Q4_K_M (5,03 GB) | 0,0537 / 91,2% | Qwen Research |
| Qwen-Image-2.1-Uncensored-GGUF Q8_0 | 8,19B | Q8_0 (8,71 GB) | 0,0015 / 98,2% | Qwen Research |
| Qwen-Image-2.1 original (BF16) | 8,19B (codificador) | No cuantificado | Referencia | Qwen Research |

## Limitaciones y advertencias

- Sesgos conocidos: la edicion "uncensored" reduce los rechazos en HarmBench-200 a 4/200, lo que implica que el modelo puede generar contenido que el codificador original bloqueaba; se recomienda auditar los resultados antes de su uso en entornos abiertos.
- Riesgo de alucinacion: inherente a los modelos generativos de imagenes y al codificador de texto; las cuantizaciones de menor precision (IQ4_XS, Q4_K_M) degradan la fidelidad (top-1 de ~90-91% frente a 98,2% en Q8_0).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; la model card original no especifica idiomas.
- Restricciones de licencia: Qwen Research License, restringida a investigacion y evaluacion no comercial. El uso comercial no esta permitido sin licencia adicional.
- Dependencias de version estricta: requiere stable-diffusion.cpp master-883-137f740 o posterior, ComfyUI >= 0.37.0 y leejet/ComfyUI-GGUF >= 373048b; para edicion con imagen de referencia hay que pasar `--llm_vision` con `-r`.
- El repositorio GGUF contiene solo el codificador de texto y el proyector de vision; el usuario debe obtener por separado el modelo de difusion (DiT) y el VAE, que no forman parte de este repositorio.
- Las metricas publicadas son de fidelidad del codificador de texto frente al BF16, no de calidad de imagen generada; no miden FID ni calidad visual subjetiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base editado: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Licencia (en el repo): LICENSE
- Benchmarks completos (en el repo): BENCHMARKS.md
- Prompts politicos (en el repo): political-prompts.tsv
