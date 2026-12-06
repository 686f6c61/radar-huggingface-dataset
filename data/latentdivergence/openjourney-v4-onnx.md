# latentdivergence/openjourney-v4-onnx

## Resumen

OpenJourney V4 (ONNX, re-hosted) es una exportación a formato ONNX del modelo de generación de imágenes OpenJourney V4, un fine-tune de Stable Diffusion 1.5 desarrollado por PromptHero y orientado a la generación de arte y concept art con una estética característica inspirada en Midjourney. Esta ficha concreta corresponde a un re-host realizado por Latent Divergence, que mantiene una copia byte a byte de la conversión ONNX publicada por TheyCallMeHex, pensada para que las descargas de su aplicación Latent Studio no dependan de la disponibilidad de una cuenta de terceros.

El modelo resuelve la tarea de text-to-image y image-to-image en dispositivo, ejecutable mediante ONNX Runtime en CPU. Es relevante en el contexto de despliegues locales y aplicaciones de escritorio que necesitan inferencia sin depender de infraestructura cloud ni de frameworks como PyTorch, ya que el formato ONNX permite portabilidad entre plataformas. El repositorio ocupa 4,3 GB en precisión fp32.

No se trata de un modelo de lenguaje, sino de un modelo de difusión basado en la arquitectura UNet de Stable Diffusion 1.5, con text encoder CLIP y VAE. La información disponible no incluye detalles sobre el entrenamiento del fine-tune original más allá de su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (Stable Diffusion 1.5 fine-tune), con text encoder CLIP y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el text encoder CLIP tiene un límite de 77 tokens) |
| Tipos de cuantizacion | fp32 (única variante publicada en este repo) |
| Idiomas soportados | no disponible (prompts en inglés por herencia de CLIP; no declarado) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (unet/model.onnx + model.onnx_data, text_encoder, vae_decoder, vae_encoder) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Stable Diffusion 1.5 orientado a estética de arte y concept art, exportado a ONNX. La arquitectura es la clásica de SD 1.5: una UNet de difusión latente, un text encoder CLIP para la codificación de prompts y un VAE para codificar y decodificar entre espacio de píxeles y espacio latente. La exportación incluye los cuatro componentes por separado (unet, text_encoder, vae_decoder, vae_encoder), lo que permite ejecutar el pipeline completo con ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO en el fine-tune original. La model card indica únicamente que se trata de un fine-tune de Stable Diffusion 1.5 realizado por PromptHero, y que la conversión ONNX fue probada con OnnxStack. No se documentan innovaciones técnicas adicionales más allá de la propia exportación a ONNX.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con estética de arte y concept art.
- Generación de imágenes a partir de una imagen de entrada (image-to-image).
- Ejecución en dispositivo mediante ONNX Runtime, incluyendo CPU.
- Integración en la aplicación Latent Studio como entrada de catálogo "OpenJourney V4 (Art, Concept art)".
- Filtrado de contenido de prompts y resultados en la build "Play" de Latent Studio (capacidad de la aplicación, no del modelo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión, audio ni capacidades multimodales más allá de la generación de imágenes.

## Casos de uso

- Generación de concept art para videojuegos: el modelo produce ilustraciones con la estética característica de OpenJourney, adecuada para explorar direcciones visuales en fases tempranas de diseño.
- Creación de ilustraciones para blogs y medios: ejecutable en local con ONNX Runtime, permite generar imágenes sin depender de servicios cloud ni de conexión a internet.
- Aplicaciones de escritorio con inferencia en CPU: al estar exportado a ONNX, se puede empaquetar en herramientas de escritorio que no dispongan de GPU, como hace Latent Studio.
- Prototipado rápido de pipelines de difusión: sirve como base para probar integraciones con ONNX Runtime y OnnxStack sin necesidad de PyTorch.
- Image-to-image para variaciones de estilo: permite transformar bocetos o imágenes existentes manteniendo la estética del fine-tune.
- Despliegues con requisitos de portabilidad: el formato ONNX facilita la ejecución en plataformas diversas (Windows, Linux, macOS) con un mismo artefacto.
- Entornos educativos o de investigación: útil para estudiar el comportamiento de SD 1.5 y sus fine-tunes en formato ONNX con pesos verificables por checksum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 4,3 GB en fp32, por lo que se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; al ser fp32 y ~4,3 GB, en teoría cabría en GPUs con 6-8 GB de VRAM, pero no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CPU), OnnxStack; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenJourney V4 (ONNX, este repo) | SD 1.5 fine-tune | no disponible | 77 tokens (CLIP) | CreativeML Open RAIL-M | ONNX | Hugging Face (re-host) |
| prompthero/openjourney-v4 | SD 1.5 fine-tune | no disponible | 77 tokens (CLIP) | CreativeML Open RAIL-M | safetensors/diffusers | Hugging Face (original) |
| Stable Diffusion 1.5 | UNet de difusión | no disponible | 77 tokens (CLIP) | CreativeML Open RAIL-M | safetensors | Hugging Face |
| TheyCallMeHex/OpenJourney-V4-ONNX | SD 1.5 fine-tune | no disponible | 77 tokens (CLIP) | CreativeML Open RAIL-M | ONNX | Hugging Face (conversión original) |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Stable Diffusion 1.5 y del fine-tune original; la model card remite a la model card original para más detalle.
- Riesgo de alucinación visual y de generar contenido no solicitado o inexacto, inherente a los modelos de difusión.
- El text encoder CLIP limita los prompts a 77 tokens, lo que restringe la complejidad de las instrucciones.
- No se declaran idiomas soportados; por herencia de CLIP, el rendimiento óptimo se espera en inglés.
- Licencia CreativeML Open RAIL-M: permite uso comercial y redistribución, pero las restricciones de uso del Anexo A vinculan a todo usuario y deben transmitirse con los pesos.
- Este repositorio es un re-host; el autor no creó, entrenó ni convirtió el modelo, por lo que no hay garantías de soporte o mantenimiento por parte de Latent Divergence.
- Solo se publica la variante fp32; no hay cuantizaciones disponibles en este repo.
- La revisión upstream no fue registrada por el conversor, lo que dificulta la trazabilidad exacta del fine-tune de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/latentdivergence/openjourney-v4-onnx
- Conversión ONNX original: https://huggingface.co/TheyCallMeHex/OpenJourney-V4-ONNX
- Modelo original OpenJourney V4: https://huggingface.co/prompthero/openjourney-v4
