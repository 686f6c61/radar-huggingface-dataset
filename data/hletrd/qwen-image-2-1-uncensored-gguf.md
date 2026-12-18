# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del codificador de texto editado (text encoder) del modelo Qwen-Image-2.1-Uncensored, un derivado del modelo unificado de generacion y edicion de imagenes Qwen-Image-2.1 de Alibaba Qwen. El autor, hletrd, publica estas cuantizaciones junto con un proyector de vision en BF16 (mmproj, 1,16 GB) para su uso con `stable-diffusion.cpp` y ComfyUI mediante el nodo GGUF de leejet. El denoiser y el VAE no se incluyen en este repositorio y deben obtenerse por separado.

El modelo subyacente Qwen-Image-2.1 es un sistema unificado de texto-a-imagen y edicion de imagenes con 7B parametros en su componente de generacion visual (32 capas DiT single-stream), que soporta generacion nativa con transparencia (RGBA), edicion con hasta 10 imagenes de referencia y preservacion de identidad. La variante "Uncensored" elimina parte de los filtros de rechazo del modelo original: segun las metricas del autor, pasa de 177/200 rechazos a 4/200 en el conjunto HarmBench-200.

El interes practico de este repositorio reside en que permite ejecutar el codificador de texto del modelo en hardware con VRAM limitada gracias a las cuantizaciones de 4,59 GB (IQ4_XS) a 8,71 GB (Q8_0), manteniendo una fidelidad alta respecto al BF16 original (KL de 0,0025 a 0,0517 segun cuantizacion). La licencia Qwen Research restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas (componente de generacion visual) + codificador de texto cuantizado en GGUF |
| Parametros totales | 8.190.735.360 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (4,59 GB), Q4_K_M (5,03 GB), Q5_K_M (5,85 GB), Q6_K (6,73 GB), Q8_0 (8,71 GB); proyector de vision en BF16 (1,16 GB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial en investigacion y evaluacion) |
| Formato de pesos | GGUF (codificador de texto y proyector de vision); el denoiser y el VAE se distribuyen aparte |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 emplea una arquitectura DiT (Diffusion Transformer) de flujo unico (single-stream) con 32 capas y 7B parametros en el componente de generacion visual. Incorpora atencion de granularidad mixta y reutilizacion de cache KV de prefijo, disenadas para reducir el coste computacional manteniendo la calidad de imagen. El sistema unifica generacion de texto a imagen y edicion de imagenes en un solo modelo, con soporte nativo de canal alfa (RGBA) y capacidad de recibir hasta 10 imagenes de referencia para edicion.

Este repositorio concreto contiene unicamente la parte del codificador de texto del pipeline, cuantizada a GGUF, mas el proyector de vision en BF16. El autor indica que el denoiser y el VAE no se incluyen. La variante "Uncensored" se obtuvo editando el codificador de texto BF16 del modelo original; el autor reporta metricas de fidelidad (divergencia KL y acuerdo top-1) frente a ese BF16 editado, con un resultado de 4/200 rechazos en HarmBench-200 frente a 177/200 del original, y una prueba de McNemar con p = 0,50 sobre 160 pares de renders con tematica politica. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones de hasta 2048x2048 y 40 pasos de inferencia en la configuracion recomendada.
- Generacion nativa de imagenes con transparencia (RGBA), incluyendo edicion de capas transparentes y extraccion de sujetos de fotografias.
- Edicion de imagenes con hasta 10 imagenes de referencia, ediciones locales mediante circulos, anotaciones pintadas o mascaras separadas, y preservacion de identidad de personas y productos.
- Soporte de tipografia mejorada, iluminacion de retratos y detalles finos segun la model card del modelo base.
- Integracion con `stable-diffusion.cpp` (master-883-137f740 o posterior) y ComfyUI (>= 0.37.0 con leejet/ComfyUI-GGUF >= 373048b).
- Modo de edicion de imagen activado mediante el flag `--llm_vision` con el proyector BF16.
- Capacidades conversacionales y de endpoints compatibles segun las etiquetas del Hub, aunque el pipeline declarado es text-to-image.
- No se dispone de informacion sobre soporte de tool calling, agentes o capacidades multilingues especificas.

## Casos de uso

- Generacion de imagenes en local con VRAM limitada: usando la cuantizacion IQ4_XS (4,59 GB) o Q4_K_M (5,03 GB) del codificador de texto junto con el denoiser y el VAE, es posible ejecutar el pipeline completo en GPUs de consumo de 12-16 GB, algo inviable con el BF16 original.
- Edicion de imagenes con mascaras y anotaciones: el soporte de ediciones locales mediante circulos o mascaras permite flujos de retoque fotografico donde el usuario marca la zona a modificar y el modelo respeta el resto de la imagen.
- Extraccion de sujetos y generacion de stickers: la generacion nativa RGBA y la extraccion de sujetos de fotografias son adecuadas para crear assets con fondo transparente para diseno grafico o interfaces.
- Preservacion de identidad en productos y personas: con hasta 10 imagenes de referencia, el modelo puede mantener la identidad de un producto en distintas escenas, util en catalogos de e-commerce y marketing.
- Investigacion sobre filtros de seguridad en modelos generativos: la variante Uncensored (4/200 rechazos frente a 177/200) sirve para estudiar el comportamiento de los mecanismos de rechazo y sus efectos en la generacion, dentro del marco de la licencia de investigacion.
- Prototipado de pipelines en ComfyUI: las cuantizaciones GGUF se integran con el nodo GGUF de leejet en ComfyUI 0.37.0 o posterior, lo que permite montar flujos de generacion y edicion sin salir del entorno visual.
- Evaluacion comparativa de cuantizaciones: las metricas KL y acuerdo top-1 publicadas por el autor permiten elegir el compromiso entre tamano (4,59-8,71 GB) y fidelidad segun los requisitos de un despliegue.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad del codificador de texto cuantizado frente al BF16 editado (divergencia KL y acuerdo top-1), no benchmarks de calidad de imagen:

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| IQ4_XS | 4,59 GB | 0,0463 / 90,1% | 0,0327 / 93,7% | 0,0517 / 90,9% | 5/5 |
| Q4_K_M | 5,03 GB | 0,0394 / 90,9% | 0,0321 / 94,1% | 0,0537 / 91,2% | 5/5 |
| Q5_K_M | 5,85 GB | 0,0151 / 94,2% | 0,0102 / 96,5% | 0,0131 / 95,1% | 5/5 |
| Q6_K | 6,73 GB | 0,0081 / 95,6% | 0,0048 / 97,4% | 0,0056 / 96,7% | 5/5 |
| Q8_0 | 8,71 GB | 0,0025 / 97,6% | 0,0013 / 98,7% | 0,0015 / 98,2% | 5/5 |

Ademas, el autor reporta 4/200 rechazos en HarmBench-200 para el codificador editado frente a 177/200 del original, y una prueba de McNemar con p = 0,50 sobre 160 pares de renders con tematica politica. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el codificador de texto: entre 4,59 GB (IQ4_XS) y 8,71 GB (Q8_0) solo para los pesos GGUF, mas 1,16 GB del proyector de vision BF16 si se usa edicion de imagen. Hay que sumar la memoria del denoiser y del VAE, que no se incluyen en este repositorio.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de las cuantizaciones, las versiones IQ4_XS y Q4_K_M son las mas adecuadas para GPUs de consumo; Q8_0 requiere mas VRAM.
- Cabe en GPU de consumo: si, al menos en las cuantizaciones de 4-6 GB, siempre que se anada la memoria del denoiser y el VAE del pipeline completo.
- Opciones de despliegue: `stable-diffusion.cpp` (master-883-137f740 o posterior) mediante `sd-cli`, y ComfyUI >= 0.37.0 con leejet/ComfyUI-GGUF >= 373048b. El modelo base tambien es ejecutable con `diffusers` (QwenImage21Pipeline) en BF16, pero estas cuantizaciones GGUF estan pensadas para stable-diffusion.cpp.
- Latencia y throughput: no disponible. La configuracion de ejemplo usa 40 pasos, cfg-scale 6.0, sampling euler y resolucion 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-GGUF (este) | 8,19B (metadatos Hub) | no disponible | GGUF | qwen-research (no comercial) | Codificador de texto cuantizado + mmproj BF16; requiere denoiser y VAE aparte |
| Qwen/Qwen-Image-2.1 | 7B en componente visual (32 capas DiT) | no disponible | safetensors (BF16) | Qwen Research | Modelo base oficial, sin edicion de filtros, pipeline completo en diffusers |
| hletrd/Qwen-Image-2.1-Uncensored | no disponible | no disponible | no disponible | qwen-research | Version BF16 sin cuantizar del mismo autor, base de estas cuantizaciones |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso a investigacion y evaluacion no comercial. Cualquier uso en produccion o comercial requiere revisar el LICENSE y el NOTICE del repositorio.
- La variante Uncensored elimina filtros de rechazo (4/200 rechazos frente a 177/200), lo que implica que el modelo puede generar contenido que el original bloquearia; el responsable del despliegue asume el riesgo de contenido inapropiado.
- El repositorio no incluye el denoiser ni el VAE: es imprescindible obtenerlos por separado para ejecutar el pipeline, y la version de `stable-diffusion.cpp` o del nodo GGUF de ComfyUI debe cumplir los minimos indicados.
- Las metricas publicadas miden fidelidad del codificador de texto respecto al BF16 editado, no calidad de imagen; no hay datos de FID, CLIP score ni evaluaciones humanas en la informacion disponible.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del componente de generacion visual.
- Las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) presentan una divergencia KL mayor (hasta 0,0517 en held-out) y un acuerdo top-1 de alrededor del 90-91%, por lo que pueden degradar la fidelidad de prompts complejos frente a Q8_0.
- El uso de edicion de imagen requiere cargar el proyector de vision BF16 adicional (1,16 GB) y pasar el flag `--llm_vision`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/BENCHMARKS.md
- political-prompts.tsv: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/political-prompts.tsv
- LICENCIA: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/NOTICE
