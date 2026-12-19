# MikeM10/MOSS-Image-SFT-FP8

## Resumen

MOSS-Image-SFT-FP8 es una versión cuantizada del modelo de generación de imágenes a partir de texto MOSS-Image-SFT, desarrollado por OpenMOSS y distribuido en este repositorio por el usuario MikeM10. El modelo original es un transformer de difusión de 5.1B parámetros que emplea un codificador de texto Qwen3.5-9B y un VAE de decodificador pequeño (estilo FLUX.2). Esta variante reduce el transformer de 10.16 GB en bf16 a aproximadamente 5.41-5.42 GB mediante cuantización FP8 e INT8, manteniendo los archivos de diffusers del repositorio upstream.

El repositorio incluye tres esquemas de cuantización del transformer (INT8-ConvRot, INT8 y FP8 e4m3) y un codificador de texto cuantizado en INT8-ConvRot, además de los componentes originales de diffusers. Está pensado para cargarse directamente en Unsloth Studio sin necesidad de descargar los pesos en bf16 ni realizar cuantización al vuelo. La licencia es Apache 2.0 y los idiomas soportados son inglés y chino.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de 5.1B parámetros en GPUs con menos VRAM que la versión bf16, con métricas objetivas de fidelidad (LPIPS y SSIM) frente al original. No obstante, el propio autor advierte de que el modelo es sensible a cambios numéricos mínimos, por lo que las diferencias de calidad deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image) con codificador de texto Qwen3.5-9B y VAE de decodificador pequeño estilo FLUX.2 |
| Parametros totales | 5.1B (transformer); el codificador de texto Qwen3.5-9B se distribuye por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 e4m3, INT8, INT8-ConvRot (rotación ConvRot, grupo 256) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file de diffusers) |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un modelo de difusión text-to-image de la familia MOSS-Image de OpenMOSS, derivado de MOSS-Image-Base mediante ajuste supervisado (SFT). La arquitectura consta de un transformer de 5.1B parámetros, un codificador de texto Qwen3.5-9B y un VAE de decodificador pequeño similar al de FLUX.2. El pipeline de inferencia soporta prompts en lenguaje natural, secuencias de etiquetas y layouts en JSON para controlar la colocación de texto y la disposición de objetos.

Esta versión cuantizada aplica esquemas de cuantización sobre las 252 capas Linears de los bloques del transformer, dejando en bf16 el text embedder, el timestep MLP y AdaLN. El esquema INT8-ConvRot usa pesos INT8 por fila con rotación ConvRot (grupo 256) y activaciones dinámicas por token. El codificador de texto se cuantiza en INT8 weight-only con rotación ConvRot en las capas MLP y de atención completa, manteniendo en bf16 las capas gated-delta, embeddings y vision tower. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con prompts en lenguaje natural.
- Soporte de secuencias de etiquetas (tag sequences) como alternativa a prompts descriptivos.
- Soporte de layouts en JSON para controlar la colocación de texto y la disposición de objetos en la imagen.
- Generación de texto dentro de la imagen (signage, rótulos) con agrupación de texto mejorada respecto a la versión Base.
- Idiomas inglés y chino.
- Resolución de trabajo por defecto de 1024x1024, 50 pasos, CFG 3, shift 5, sampler Euler.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades de visión/audio en la documentación proporcionada.

## Casos de uso

- Generación de imágenes publicitarias con texto integrado: el modelo puede renderizar rótulos y carteles con texto legible (como demuestra el ejemplo del cartel "UNSLOTH") gracias al ajuste SFT que mejora la agrupación de texto, útil para prototipado de creatividades.
- Diseño de layouts controlados mediante JSON: permite especificar la posición de objetos y texto en la composición, adecuado para maquetación automatizada de banners o infografías.
- Prototipado rápido en GPUs de gama media: al ocupar el transformer cuantizado unos 5.4 GB, puede ejecutarse en tarjetas consumer con 12-16 GB de VRAM, facilitando iteración local sin infraestructura de datacenter.
- Generación de ilustraciones para contenidos en inglés y chino: el soporte bilingüe permite crear material visual para audiencias de ambos idiomas sin cambiar de modelo.
- Integración en pipelines de diffusers: al conservar los archivos upstream de diffusers (model_index.json, pipeline_moss_image.py, scheduler, text_encoder, tokenizer, transformer, vae), puede integrarse en flujos existentes basados en la librería diffusers.
- Evaluación de cuantización en producción: el repositorio ofrece métricas LPIPS y SSIM frente a bf16 para tres esquemas, lo que permite elegir el compromiso calidad/memoria adecuado (INT8-ConvRot con LPIPS 0.058 frente a FP8 con 0.163).
- Generación de escenas complejas con descripciones largas: el modelo maneja prompts descriptivos extensos (como la escena de la tienda de ramen en un callejón lluvioso de Tokio), útil para ilustración editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de generación de imágenes. Sí se proporcionan métricas de fidelidad de la cuantización frente al transformer en bf16:

| Archivo | Tamano | Esquema | LPIPS (alex) medio / max vs bf16 | SSIM vs bf16 |
|---|---|---|---|---|
| MOSS-Image-SFT-INT8-ConvRot.safetensors | 5.42 GB | INT8 por fila + ConvRot (grupo 256), activación dinámica por token | 0.058 / 0.128 | 0.929 |
| MOSS-Image-SFT-INT8.safetensors | 5.42 GB | INT8 por fila, activación dinámica por token | 0.111 / 0.314 | 0.877 |
| MOSS-Image-SFT-FP8.safetensors | 5.41 GB | FP8 e4m3, escala por fila, activación dinámica por token | 0.163 / 0.413 | 0.826 |
| MOSS-Image-SFT-text_encoder-INT8-ConvRot.safetensors | 11.49 GB | INT8 weight-only + ConvRot en MLP y atención completa | 0.059 / 0.321 | 0.931 |

Las métricas se midieron con el mismo prompt, semilla, ruido inicial y embeddings de texto bf16, a 1024x1024, 50 pasos, CFG 3, sobre 12 prompts (8 generales y 4 reservados). El autor advierte de que un cambio de un solo paso de redondeo bf16 en una capa ya desplaza los renders 0.041 LPIPS de media, por lo que diferencias cercanas a ese nivel corresponden a cambios de composición más que a pérdida de calidad. La fila del codificador de texto se puntúa contra el codificador bf16 con el transformer bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa 5.41-5.42 GB en disco; el codificador de texto INT8-ConvRot ocupa 11.49 GB. La VRAM total de inferencia depende de la resolución, el número de pasos y los componentes cargados simultáneamente; no se proporciona una cifra exacta de VRAM en la documentación.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El modelo base en bf16 (transformer de 10.16 GB y codificador de 16.8 GB) requiere más memoria; la versión cuantizada reduce el transformer a la mitad.
- Cabe en GPU consumer: sí, al menos el transformer cuantizado (5.4 GB) puede cargarse en tarjetas consumer; el codificador de texto INT8 (11.49 GB) es el componente más pesado. No se detallan qué modelos concretos de GPU consumer son suficientes.
- Opciones de despliegue: Unsloth Studio (carga pre-cuantizada, por defecto INT8-ConvRot), diffusers (con transformers 5.3 o superior), y builds GGUF para CPU, Mac y GPUs pequeñas en unsloth/MOSS-Image-SFT-GGUF.
- Latencia y throughput estimados: no disponibles.
- Restricción importante: float16 no está soportado; solo bf16 o fp32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparativa más directa disponible es frente al propio modelo base sin cuantizar:

| Modelo | Parametros transformer | Tamano transformer | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Image-SFT (bf16, upstream) | 5.1B | 10.16 GB | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-SFT-FP8 (este repo) | 5.1B | 5.41 GB | Apache 2.0 | Hugging Face (MikeM10) |
| MOSS-Image-SFT-INT8-ConvRot (este repo) | 5.1B | 5.42 GB | Apache 2.0 | Hugging Face (MikeM10) |

No se han identificado en la información disponible otros modelos de difusión text-to-image comparables con datos verificables.

## Limitaciones y advertencias

- Sensibilidad numérica: el modelo es sensible a cambios numéricos mínimos; un solo paso de redondeo bf16 en una capa desplaza los renders 0.041 LPIPS de media, por lo que las diferencias de composición deben interpretarse con cautela.
- La cuantización FP8 altera la imagen de forma más notable que INT8-ConvRot (LPIPS 0.163 frente a 0.058); Unsloth Studio solo la usa si se selecciona explícitamente.
- Restricción de precisión: float16 no está soportado; solo bf16 o fp32.
- Requiere transformers 5.3 o superior.
- Idiomas limitados a inglés y chino; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y sesgos: no se proporciona información específica sobre sesgos conocidos ni tasas de alucinación en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia (atribución, aviso de cambios).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los archivos upstream de diffusers se incluyen sin cambios (commit f972bd4b), por lo que el repositorio contiene tanto los pesos cuantizados como los componentes originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/MOSS-Image-SFT-FP8
- Modelo base (upstream): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Builds GGUF: https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF
- Unsloth (GitHub): https://github.com/unslothai/unsloth/
- Unsloth (documentación): https://docs.unsloth.ai/
- Unsloth (Discord): https://discord.gg/unsloth
- Paper (arXiv): arxiv:2610.23374
