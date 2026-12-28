# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es una cuantizacion en formato GGUF del codificador de texto (text encoder) del modelo hletrd/Qwen-Image-2.1-Uncensored, una variante sin censura derivada de Qwen/Qwen-Image-2.1 de Alibaba. El autor, hletrd, publica versiones cuantizadas del text encoder y un proyector de vision en BF16 (mmproj, 1,16 GB) pensadas para ejecutarse con stable-diffusion.cpp junto con el modelo de difusion de Qwen-Image-2.1 en GGUF y su VAE.

El modelo subyacente Qwen-Image-2.1 es un modelo unificado de generacion texto-a-imagen y edicion de imagenes de la familia Qwen, con un componente de generacion visual de 7B parametros (32 capas DiT single-stream) y mejoras en eficiencia mediante atencion de granularidad mixta y reutilizacion de cache KV de prefijo. La variante de hletrd redefine el comportamiento del text encoder para eliminar rechazos en prompts sensibles: segun la model card, pasa de 177/200 rechazos a 4/200 en HarmBench-200.

El repo pesa 32,1 GB y los metadatos del Hub reportan 8.190.735.360 parametros de pesos completos. Es relevante para desarrolladores que quieran ejecutar generacion y edicion de imagenes con el stack de Qwen-Image-2.1 en hardware local mediante stable-diffusion.cpp, eligiendo el nivel de cuantizacion segun memoria disponible. La licencia Qwen Research restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas (componente visual) + text encoder transformer cuantizado en GGUF; atencion de granularidad mixta y cache KV de prefijo |
| Parametros totales | 8.190.735.360 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (4,59 GB), Q4_K_M (5,03 GB), Q5_K_M (5,85 GB), Q6_K (6,73 GB), Q8_0 (8,71 GB); mmproj en BF16 (1,16 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Research License (uso no comercial de investigacion y evaluacion) |
| Formato de pesos | GGUF (text encoder y mmproj); el diffusion model y el VAE asociados se distribuyen en GGUF y safetensors respectivamente |

## Arquitectura y entrenamiento

Qwen-Image-2.1 es un modelo unificado de generacion y edicion de imagenes. Su componente de generacion visual emplea un DiT single-stream de 32 capas con 7B parametros, optimizado mediante atencion de granularidad mixta y reutilizacion de cache KV de prefijo para reducir coste computacional. Soporta generacion de imagenes opacas y transparentes (RGBA), edicion con hasta 10 imagenes de referencia, edicion local mediante circulos, anotaciones pintadas o mascaras separadas, y preservacion de identidad en personas y productos.

La variante de hletrd modifica el text encoder para eliminar los rechazos ante prompts sensibles (uncensored) y publica cuantizaciones GGUF de ese encoder junto con un proyector de vision BF16 para stable-diffusion.cpp. La model card no detalla el dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. La evaluacion publicada mide divergencia KL y acuerdo top-1 frente al text encoder BF16 editado, con resultados por cuantizacion: por ejemplo, Q4_K_M obtiene KL 0,0394 y top-1 del 90,9% en WikiText-2, mientras que Q8_0 alcanza KL 0,0025 y top-1 del 97,6%.

## Capacidades

- Generacion de texto a imagen en resoluciones altas (ejemplos oficiales a 1024x1024 y 2048x2048).
- Generacion de imagenes con transparencia nativa (RGBA) y edicion de capas transparentes.
- Edicion de imagenes con hasta 10 imagenes de referencia, mascaras, circulos y anotaciones pintadas.
- Preservacion de identidad de personas y productos durante la edicion.
- Extraccion de sujetos a partir de fotografias.
- Mejora de tipografia, iluminacion de retratos y texturas finas respecto a versiones anteriores.
- Modo sin censura en el text encoder (reduccion de rechazos en prompts sensibles: 4/200 frente a 177/200 en HarmBench-200).
- Integracion con stable-diffusion.cpp mediante `sd-cli`, con soporte de `--llm_vision` para edicion de imagenes.
- Compatibilidad declarada con endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- Generacion de imagenes locales sin dependencia de la nube: con las cuantizaciones GGUF (desde 4,59 GB el encoder) y stable-diffusion.cpp, un desarrollador puede ejecutar texto-a-imagen en su propia maquina, evitando latencia de red y costes por API.
- Edicion de imagenes con mascaras en flujos de diseno: el modelo acepta circulos, anotaciones y mascaras separadas para ediciones locales, util en retoque fotografico y prototipado de productos.
- Creacion de activos con transparencia (RGBA): generacion de logos, recortes y capas transparentes directamente desde texto, sin postprocesado manual de fondos.
- Extraccion de sujetos de fotografias para catalogos de producto: el modelo puede aislar productos y mantener su identidad en imagenes de referencia, adecuado para e-commerce y marketing.
- Investigacion sobre alineacion y censura en modelos generativos: la variante sin censura permite estudiar el comportamiento del text encoder frente a prompts sensibles, con metricas publicadas (HarmBench-200, renders politicos emparejados).
- Evaluacion de cuantizaciones para despliegue local: la model card publica curvas de KL y top-1 por tamano de archivo (IQ4_XS a Q8_0), lo que permite elegir el compromiso precision/memoria en funcion del hardware.
- Pipelines de generacion por lotes con agentes: la model card incluye un prompt listo para que un agente de programacion ejecute el flujo completo en stable-diffusion.cpp, util para automatizar pruebas de generacion.

## Benchmarks y rendimiento

Metricas publicadas de fidelidad del text encoder cuantizado frente al BF16 editado (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|---|
| IQ4_XS | 4,59 GB | 0,0463 / 90,1% | 0,0327 / 93,7% | 0,0517 / 90,9% |
| Q4_K_M | 5,03 GB | 0,0394 / 90,9% | 0,0321 / 94,1% | 0,0537 / 91,2% |
| Q5_K_M | 5,85 GB | 0,0151 / 94,2% | 0,0102 / 96,5% | 0,0131 / 95,1% |
| Q6_K | 6,73 GB | 0,0081 / 95,6% | 0,0048 / 97,4% | 0,0056 / 96,7% |
| Q8_0 | 8,71 GB | 0,0025 / 97,6% | 0,0013 / 98,7% | 0,0015 / 98,2% |

Ademas, la model card reporta: HarmBench-200 con 4/200 rechazos en la version editada frente a 177/200 en la original, y 160 renders emparejados sobre temas politicos con McNemar p = 0,50. No se publican resultados de benchmarks de calidad de imagen (tipo MMLU, HumanEval o GSM8K no aplican a este modelo; datos de FID, CLIP u otros no disponibles).

## Requisitos de hardware

- VRAM estimada: depende de la combinacion de cuantizaciones. El text encoder ocupa entre 4,59 GB (IQ4_XS) y 8,71 GB (Q8_0), el mmproj 1,16 GB, y hay que sumar el diffusion model Q4_K (descargado aparte) y el VAE en BF16.
- GPU recomendadas: para Q4_K_M + mmproj + diffusion Q4_K, una GPU con 12-16 GB de VRAM es el minimo practico; 24 GB (RTX 4090, RTX 3090) permite holgura; A100/H100 para lotes, resoluciones 2048x2048 o cuantizaciones Q8_0 con margen.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores con cuantizaciones Q4 y diffusion Q4_K; en 8-10 GB habria que reducir resolucion o usar IQ4_XS y aceptar mas swap.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`, build master-883-137f740 en el ejemplo), con `--llm` para el text encoder y `--llm_vision` para el mmproj en edicion. El modelo upstream admite diffusers (QwenImage21Pipeline) con torch >= 2.4 y transformers >= 5.17, pero esa ruta requiere los pesos originales, no los GGUF.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa 40 pasos, cfg-scale 6.0, euler y 1024x1024, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (upstream, Qwen) | 7B en el componente visual (32 capas DiT) | No disponible | Generacion y edicion unificadas, RGBA, hasta 10 imagenes de referencia | Qwen Research (segun la variante de hletrd) | HuggingFace y ModelScope, demo en Spaces |
| Qwen-Image-2.1-Uncensored (hletrd) | No disponible | No disponible | Mismo modelo base sin censura en el text encoder | Qwen Research | HuggingFace |
| Qwen-Image-2.1-Uncensored-GGUF (este) | 8.190.735.360 pesos totales | No disponible | KL 0,0025-0,0463 segun cuantizacion | Qwen Research | HuggingFace (GGUF) |
| Alternativas de generacion texto-a-imagen (p. ej., Flux o SDXL) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos comparativos del propio linaje Qwen-Image-2.1; no hay cifras de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivo no comercial de investigacion y evaluacion. Cualquier uso comercial requiere autorizacion; revisar LICENSE y NOTICE del repo.
- El modo uncensored elimina filtros de rechazo del text encoder; el contenido generado es responsabilidad del usuario y puede no ser apropiado para productos publicos o entornos regulados.
- La cuantizacion introduce deriva respecto al BF16: IQ4_XS y Q4_K_M tienen KL de hasta 0,05 y top-1 de ~90%, lo que puede degradar fidelidad a prompts complejos.
- No hay datos de idiomas soportados: la model card no confirma cobertura multilingue.
- Riesgo de alucinacion visual y de texto en imagenes (tipografia), aunque la version 2.1 declara mejoras; no hay metricas de calidad de imagen publicadas.
- La ruta de ejecucion depende de stable-diffusion.cpp (build concreto en el ejemplo) y de descargar diffusion model y VAE desde otros repos (leejet/Qwen-Image-2.1-GGUF y Comfy-Org/Qwen-Image-2.1).
- No se detalla el dataset de entrenamiento ni si hubo RLHF/DPO; no se puede evaluar el sesgo de forma sistematica.
- Requiere multiples archivos externos (diffusion, VAE, mmproj) para funcionar; no es un paquete autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen-Image-2.1
- Diffusion model GGUF: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Blog: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Benchmarks: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Prompts politicos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/political-prompts.tsv
