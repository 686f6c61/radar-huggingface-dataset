# axteam/Z-Image-FP8

## Resumen

Z-Image-FP8 es una cuantización en FP8 (`float8_e4m3fn`) del transformer DiT de Z-Image, el modelo de generación de imágenes texto-a-imagen desarrollado por Tongyi-MAI (Alibaba). La cuantización la publica el usuario axteam en Hugging Face y reduce el transformer de 6.2B parámetros a aproximadamente la mitad de su tamaño en BF16, dejándolo en un único archivo safetensors de 6.2 GB pensado para cargarse con el nodo Load Diffusion Model de ComfyUI.

El modelo resuelve el problema del coste de memoria en inferencia de difusión: al mantener solo el transformer en FP8 y delegar el VAE y el codificador de texto al repositorio original, permite ejecutar un pipeline de generación de imágenes de alta resolución en GPUs con menos VRAM de la que exigiría la versión BF16. No incluye VAE ni codificador de texto; es necesario descargar el Qwen3 text encoder (8.0 GB) y el VAE (0.17 GB) desde el repositorio base.

Es relevante ahora porque el ecosistema ComfyUI ha adoptado FP8 como formato estándar de cuantización para modelos de difusión, y esta publicación ofrece una conversión verificada (con comparación PSNR frente al original en BF16) de un modelo reciente de generación de imágenes con licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en entornos de producción con hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), ZImageTransformer2DModel |
| Parametros totales | 6.2B (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 `float8_e4m3fn` (solo transformer; normas y biases en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo `Z-Image-transformer-fp8_e4m3fn.safetensors`, 6.2 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del transformer DiT de Z-Image (`ZImageTransformer2DModel`, 6.2B parámetros). La cuantización consiste en un cast directo de los tensores de peso 2D a `float8_e4m3fn` sin escalado (convención habitual de ComfyUI para FP8), manteniendo las capas de normalización y los biases en BF16. No se incluyen VAE ni codificadores de texto en este repositorio; deben tomarse del repositorio original `Tongyi-MAI/Z-Image`.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada. La model card del derivado solo documenta el procedimiento de cuantización y la verificación de calidad, no el entrenamiento original.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural.
- Generación a resolución 1024×1024 con los ajustes de sampler por defecto del pipeline original.
- Compatible con flujos de trabajo de ComfyUI mediante el nodo `UNETLoader` (Load Diffusion Model).
- Compatible con diffusers 0.42.1 (verificado en GPU NVIDIA B200).
- Requiere un codificador de texto Qwen3 (8.0 GB) y un VAE (0.17 GB) del repositorio base para funcionar.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: el modelo produce imágenes 1024×1024 a partir de prompts descriptivos, útil para equipos de diseño que necesitan variaciones visuales sin infraestructura de GPU de gama alta.
- Despliegue en ComfyUI para artistas y creadores: al ser un archivo único FP8, se integra directamente en flujos de trabajo existentes de ComfyUI con el nodo Load Diffusion Model, reduciendo la VRAM necesaria frente a la versión BF16.
- Generación de imágenes fotorrealistas: la model card verifica resultados con prompts como "A red apple on a wooden table, studio lighting, photorealistic", adecuado para maquetas de producto y composiciones de estudio.
- Creación de escenas ilustradas: el segundo prompt verificado ("A cozy cafe street in Seoul at night with warm lights, illustration") demuestra capacidad para escenas urbanas detalladas, útil en narrativa visual y storyboarding.
- Investigación en cuantización de modelos de difusión: el repositorio incluye métricas PSNR y diferencias de píxel frente al original en BF16, lo que lo convierte en un caso de estudio para evaluar el impacto de FP8 en la calidad de generación.
- Integración en pipelines de generación por lotes: al reducir el peso del transformer a 6.2 GB, permite ejecutar múltiples instancias o lotes en una sola GPU con suficiente VRAM, adecuado para generación de assets a escala.
- Uso comercial con licencia permisiva: la licencia Apache-2.0 del modelo base permite integrar el modelo en productos comerciales sin restricciones de atribución adicionales más allá de las de la licencia.

## Benchmarks y rendimiento

La model card proporciona una comparación de calidad frente al modelo original en BF16, medida con PSNR de píxel y diferencia absoluta media, a 1024×1024 y con los ajustes de sampler por defecto:

| Prompt | PSNR vs original (BF16) | Diferencia absoluta media |
|---|---|---|
| A red apple on a wooden table, studio lighting, photorealistic | 25.5 dB | 9.4 / 255 |
| A cozy cafe street in Seoul at night with warm lights, illustration | 14.7 dB | 30.9 / 255 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de generación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer FP8 ocupa 6.2 GB; hay que sumar el codificador de texto Qwen3 (8.0 GB) y el VAE (0.17 GB), lo que sitúa el total en torno a 14-15 GB en BF16 para el codificador. La carga real depende de si el codificador se mantiene en BF16 o se cuantiza por separado.
- GPU recomendadas: NVIDIA B200 (verificado en la model card con diffusers 0.42.1). Para uso en producción, GPUs con 24 GB o más de VRAM (RTX 4090, A100, H100) permiten cargar el pipeline completo sin offloading.
- Cabe en GPU consumer: sí, en GPUs con 24 GB de VRAM como la RTX 4090, siempre que se gestione la carga del codificador de texto; en GPUs de 16 GB puede requerir offloading o cuantización adicional del codificador.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model / `UNETLoader`, con `weight_dtype` en `default`), diffusers 0.42.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Z-Image-FP8 (este) | 6.2B (transformer) | no disponible | Apache-2.0 | safetensors FP8 | Cuantización FP8 del DiT; requiere VAE y text encoder del repo base |
| Tongyi-MAI/Z-Image (original) | 6.2B (transformer) | no disponible | Apache-2.0 | safetensors BF16 | Modelo base sin cuantizar; mayor tamaño y VRAM |
| Otros modelos de difusión texto-a-imagen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización FP8 introduce degradación de calidad: la comparación con el original en BF16 muestra PSNR de 25.5 dB en una escena simple y de solo 14.7 dB en una escena detallada, con cambios de composición y artefactos visibles (manchas en el fondo, rayas en superficies iluminadas).
- El archivo no incluye VAE ni codificador de texto; sin ellos el modelo no es funcional. Es imprescindible descargar el Qwen3 text encoder (8.0 GB) y el VAE (0.17 GB) del repositorio original.
- La verificación de calidad se realizó con diffusers, no con ComfyUI; la model card indica explícitamente que no se ejecutó en ComfyUI en el servidor de verificación, por lo que el comportamiento en ese entorno no está confirmado por el autor.
- La cuantización es un cast directo sin escalado, lo que puede producir pérdida de precisión en tensores con rangos amplios; no se documenta calibración.
- No se documentan sesgos conocidos, limitaciones de idioma ni riesgos de alucinación específicos (no aplicables en el mismo sentido que en modelos de lenguaje, pero sí posibles sesgos en la generación de imágenes).
- Licencia Apache-2.0: permite uso comercial, pero los derechos de los pesos originales pertenecen a Tongyi-MAI (Alibaba); la licencia del modelo base se aplica a este derivado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axteam/Z-Image-FP8
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Documentación de diffusers: https://huggingface.co/docs/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
