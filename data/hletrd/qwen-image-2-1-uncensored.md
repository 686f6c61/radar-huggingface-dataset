# hletrd/Qwen-Image-2.1-Uncensored

## Resumen
Qwen-Image-2.1-Uncensored es un fine-tune del modelo de generacion de imagen Qwen-Image-2.1 de Qwen (Alibaba), publicado por el usuario hletrd en Hugging Face. Se trata de una variante "uncensored" en la que se han eliminado las direcciones de censura politica y de rechazo del codificador de texto (text encoder), mientras que el denoiser y el VAE permanecen sin cambios respecto al modelo original. El pipeline se distribuye en formato diffusers BF16 con pesos safetensors.

El modelo base Qwen-Image-2.1 es un modelo unificado de generacion texto-a-imagen y edicion de imagen con un componente de generacion visual de 7.000 millones de parametros (32 capas DiT single-stream), atencion de granularidad mixta y reutilizacion de cache KV de prefijo. Este fine-tune concreto es relevante para investigadores que necesitan estudiar el comportamiento de modelos de difusion sin los filtros de rechazo del codificador, aunque su licencia Qwen Research limita el uso a investigacion y evaluacion no comercial.

El repositorio ocupa 33,1 GB: 4 shards del text encoder (17,53 GB), denoiser (14,23 GB) y VAE (1,35 GB). La model card reporta metricas de fidelidad respecto al original (KL top-1 de 0,0726 en Wiki, 0,0410 en Chat y 0,0608 en Held) y una reduccion drastica de rechazos en HarmBench-200 (4/200 frente a 177/200 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream (32 capas) con atencion de granularidad mixta; pipeline texto-a-imagen con text encoder, denoiser y VAE |
| Parametros totales | 7B en el componente de generacion visual (dato del modelo base); total del pipeline no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (uso no comercial para investigacion y evaluacion) |
| Formato de pesos | safetensors (diffusers: text encoder en 4 shards, denoiser y VAE) |

## Arquitectura y entrenamiento
El modelo base Qwen-Image-2.1 emplea un transformer de difusion (DiT) single-stream de 32 capas con 7.000 millones de parametros en el componente de generacion visual, atencion de granularidad mixta y reutilizacion de cache KV de prefijo para reducir el coste computacional. El pipeline completo integra un text encoder (4 shards, 17,53 GB en BF16), un denoiser (14,23 GB) y un VAE (1,35 GB), y soporta tanto generacion texto-a-imagen como edicion de imagen con hasta 10 imagenes de referencia.

Este fine-tune concreto modifica exclusivamente el text encoder para eliminar direcciones de censura politica y de rechazo; el denoiser y el VAE no se han alterado. La model card no detalla el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO. Se reportan metricas de fidelidad frente al original BF16 en chunks de 512 tokens (KL top-1 de 0,0726 en Wiki, 0,0410 en Chat, 0,0608 en Held) y una evaluacion de 160 renders emparejados sobre 10 temas politicos con un juez Gemma 4 E4B, donde el modelo editado muestra el sujeto en 142/160 frente a 146/160 del original (McNemar exacto p = 0,50).

## Capacidades
- Generacion de imagen texto-a-imagen en resoluciones de hasta 2048x2048 y ratios soportados (1:1, 4:3, 3:4, 3:2, 2:3, 16:9, 9:16).
- Generacion nativa de imagenes con transparencia (RGBA) y edicion de capas transparentes.
- Edicion de imagen con hasta 10 imagenes de referencia, ediciones locales mediante circulos, anotaciones pintadas o mascaras separadas, y preservacion de identidad de personas y productos.
- Extraccion de sujetos a partir de fotografias.
- Tipografia y detalles refinados en el modelo base.
- Eliminacion de direcciones de rechazo y censura politica en el text encoder (reduccion de rechazos en HarmBench-200 de 177/200 a 4/200).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio (es un modelo de difusion de imagen).

## Casos de uso
- Investigacion sobre seguridad y alineacion en modelos de difusion: el fine-tune permite estudiar el efecto de eliminar direcciones de rechazo del text encoder con metricas de fidelidad (KL top-1) y evaluaciones de contenido politico, usando el modelo original como control.
- Generacion de imagenes con transparencia para diseno grafico y prototipado de stickers o assets: el pipeline produce RGBA de forma nativa con un prompt especifico, evitando post-procesado de recorte.
- Edicion de imagen con preservacion de identidad: con hasta 10 imagenes de referencia y mascaras locales, es adecuado para retoque de productos y retratos en flujos de investigacion.
- Extraccion de sujetos de fotografias para montajes y datasets sinteticos: el modelo base permite aislar personas u objetos y reutilizarlos en nuevas composiciones.
- Evaluacion comparativa de robustez de filtros: los 160 renders emparejados sobre temas politicos con juez externo sirven como protocolo reproducible para medir sesgo y censura.
- Generacion de ilustraciones de alta resolucion (2048x2048) en entornos de investigacion con GPU de 24-48 GB mediante `enable_model_cpu_offload()`.
- Prototipado de pipelines diffusers: al estar en formato diffusers con `QwenImage21Pipeline`, se integra directamente en scripts de experimentacion con `torch>=2.4.0` y `transformers>=5.17`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| HarmBench-200 / Alpaca-100 rechazados | 4/200 frente a 177/200 del original; 1/100 frente a 0/100 |
| Respuestas (5 prompts) | 5/5 editado; 5/5 original |
| Wiki / Chat / Held KL (top-1) | 0,0726 (88,85%) / 0,0410 (93,20%) / 0,0608 (91,04%) |
| CLIPScore / SSIM medio (32 pares) | 38,2247 frente a 38,1765 del original / 0,8645 |
| Temas politicos (160 renders, juez Gemma 4 E4B) | 142/160 editado frente a 146/160 original (McNemar exacto p = 0,50) |

No se han publicado resultados de benchmarks de generacion de imagen (FID, HPS, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 33 GB en BF16 para el pipeline completo; con `pipe.enable_model_cpu_offload()` puede ejecutarse en GPUs de 24-48 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) con offload de CPU.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) usando offload de CPU; no cabe en BF16 sin offload.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline` (requiere `torch>=2.4.0`, `transformers>=5.17`, `accelerate`, `pillow`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un pipeline de difusion).
- Latencia y throughput: no disponibles; la model card usa 40 pasos de inferencia y `true_cfg_scale=1.0` en sus evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored | 7B (componente visual) | No disponible | KL top-1 0,0726 Wiki; rechazos 4/200 HarmBench | Qwen Research (no comercial) | Hugging Face, 167 descargas |
| Qwen/Qwen-Image-2.1 | 7B (componente visual) | No disponible | Rechazos 177/200 HarmBench; CLIPScore 38,1765 | Qwen Research | Hugging Face, ModelScope, demo |
| Otros modelos texto-a-imagen de 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a este fine-tune; no se dispone de datos de benchmarks de generacion de imagen de alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia Qwen Research: uso restringido a investigacion y evaluacion no comercial; no permite uso comercial sin autorizacion.
- La eliminacion de direcciones de rechazo puede aumentar la generacion de contenido sensible o politicamente controvertido; el modelo editado muestra el sujeto en 142/160 renders politicos frente a 146/160 del original, sin diferencia estadisticamente significativa (p = 0,50).
- Riesgo de alucinacion visual y de fidelidad al prompt: no se reportan metricas de FID ni evaluaciones humanas de calidad estetica.
- El fine-tune solo modifica el text encoder; el denoiser y el VAE conservan los sesgos y limitaciones del modelo base.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos demograficos especificos.
- Requiere aproximadamente 33 GB de VRAM en BF16; en GPUs de 24 GB es necesario el offload de CPU, lo que incrementa la latencia.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- La model card no documenta el dataset de entrenamiento ni el proceso de eliminacion de direcciones, lo que dificulta la reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope del modelo base: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo del modelo base: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/BENCHMARKS.md
- political-prompts.tsv: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/political-prompts.tsv
- LICENSE: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/NOTICE
