# latentdivergence/ghibli-diffusion-onnx

## Resumen

Ghibli Diffusion (ONNX) es una exportación a formato ONNX del modelo de difusión texto-a-imagen Ghibli Diffusion, un fine-tune de Stable Diffusion 1.5 desarrollado originalmente por Nitrosocke. El modelo base Stable Diffusion 1.5 fue creado por CompVis, Stability AI y Runway, y esta versión ONNX ha sido convertida por TheyCallMeHex mediante OnnxStack y re-alojada de forma íntegra (byte a byte) por el usuario latentdivergence para el catálogo de Latent Studio.

El modelo resuelve la generación de imágenes con un estilo visual concreto: ilustración de tipo anime y pintura a mano inspirada en la estética del Studio Ghibli. Al estar exportado a ONNX, está pensado para inferencia en dispositivo (on-device), especialmente en CPU mediante ONNX Runtime, lo que lo hace adecuado para aplicaciones de escritorio que no quieren depender de GPUs dedicadas ni de servicios en la nube.

Es relevante ahora porque el ecosistema ONNX permite ejecutar modelos de difusión en hardware modesto y en entornos de escritorio, y porque este re-host garantiza la disponibilidad de los pesos independientemente de que la cuenta del conversor original siga activa. El repositorio ocupa 4,3 GB en precisión fp32 y no incluye pipeline declarado ni idiomas especificados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + text encoder CLIP + VAE), exportada a ONNX |
| Parametros totales | no disponible (pesos UNet ~3,44 GB en fp32; text encoder ~0,49 GB; VAE encoder+decoder ~0,33 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; el text encoder CLIP admite 77 tokens de prompt) |
| Tipos de cuantizacion | no disponible en el repo; los pesos incluidos son fp32 |
| Idiomas soportados | no disponible (prompts en inglés por herencia de CLIP; no declarado) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (unet/model.onnx + unet/model.onnx_data, text_encoder, vae_decoder, vae_encoder, tokenizer) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Stable Diffusion 1.5, es decir, una arquitectura de difusión latente compuesta por una UNet que actúa como denoiser, un text encoder CLIP que codifica los prompts y un VAE que codifica y decodifica entre el espacio de píxeles y el espacio latente. La exportación ONNX separa estos componentes en subgrafos independientes (unet, text_encoder, vae_encoder, vae_decoder) más el tokenizer (vocab.json y merges.txt), lo que permite ejecutar cada etapa con ONNX Runtime.

No se dispone de información sobre el dataset de entrenamiento del fine-tune original, el número de tokens, ni si hubo técnicas de alineación como RLHF o DPO; la model card remite a la ficha del modelo original de Nitrosocke. La conversión a ONNX fue realizada con OnnxStack y no registra la revisión upstream exacta del modelo de origen. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia exportación a ONNX para inferencia en CPU.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con estilo anime y pintura a mano.
- Generación imagen-a-imagen (image-to-image), ya que el repo incluye tanto `vae_encoder` como `vae_decoder`.
- Ejecución en dispositivo mediante ONNX Runtime, con soporte para CPU.
- Integración en el catálogo de Latent Studio como entrada "Ghibli Diffusion (Anime, Hand-painted)".
- Filtrado de contenido en la build Play de Latent Studio (filtro de prompts y resultados de la aplicación, no del modelo en sí).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Generación de ilustraciones estilo anime en aplicaciones de escritorio: el modelo puede producir imágenes con estética Ghibli ejecutándose en local mediante ONNX Runtime, sin necesidad de GPU dedicada, lo que encaja en herramientas creativas instalables.
- Prototipado de assets para videojuegos o cómics: sirve para generar bocetos y variaciones de personajes o escenarios con un estilo visual coherente antes de pasar a producción artística.
- Filtros y transformaciones imagen-a-imagen: gracias al `vae_encoder` incluido, se puede usar para estilizar fotos o ilustraciones existentes hacia la estética del modelo.
- Aplicaciones offline y de privacidad: al ejecutarse en CPU con ONNX, permite generar imágenes sin enviar prompts ni datos a servidores externos, útil en entornos con requisitos de confidencialidad.
- Educación y demostraciones de difusión latente: el desglose en subgrafos ONNX facilita explicar y experimentar con cada componente (UNet, CLIP, VAE) en entornos docentes.
- Integración en pipelines de Latent Studio: el re-host asegura descargas estables para los usuarios de la aplicación, evitando dependencias de cuentas de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos fp32 suman aproximadamente 4,3 GB; para inferencia en CPU se recomienda al menos 8 GB de RAM libre, y en GPU conviene disponer de 6-8 GB de VRAM si se ejecuta en fp32.
- GPU recomendadas: no se especifican; al ser una exportación ONNX orientada a CPU, funciona sin GPU. En GPU, cualquier tarjeta con 8 GB o más (RTX 3060/4060 en adelante) debería poder cargar los pesos fp32.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 8 GB o más de VRAM en fp32; no se incluyen pesos cuantizados en el repo.
- Opciones de despliegue: ONNX Runtime (principal, vía OnnxStack), Latent Studio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghibli Diffusion (ONNX, este repo) | no disponible (~4,3 GB fp32) | 77 tokens de prompt (CLIP) | ONNX | CreativeML Open RAIL-M | Hugging Face (re-host) |
| nitrosocke/Ghibli-Diffusion (original) | no disponible | 77 tokens de prompt (CLIP) | safetensors/diffusers | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 (base) | ~860 M (UNet) | 77 tokens de prompt (CLIP) | safetensors, ckpt | CreativeML Open RAIL-M | Hugging Face |

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Stable Diffusion 1.5 y del fine-tune original; la model card remite a la ficha original para más detalle.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión de la generación SD 1.5.
- El text encoder CLIP limita los prompts a 77 tokens, lo que restringe la complejidad de las instrucciones.
- Los pesos incluidos son fp32 (unos 4,3 GB), sin versiones cuantizadas en el repositorio, lo que incrementa los requisitos de memoria.
- La licencia CreativeML Open RAIL-M permite uso comercial y redistribución, pero impone las restricciones de uso de la Attachment A, que deben transmitirse con los pesos.
- No se registra la revisión upstream exacta del modelo original, lo que dificulta la trazabilidad completa.
- El filtrado de contenido mencionado pertenece a la aplicación Latent Studio, no al modelo; en usos fuera de esa aplicación no hay filtro incorporado.
- No hay datos de benchmarks ni de rendimiento publicados, por lo que no se puede comparar cuantitativamente con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/latentdivergence/ghibli-diffusion-onnx
- Repositorio ONNX original: https://huggingface.co/TheyCallMeHex/Ghibli-Diffusion-ONNX
- Modelo original de Nitrosocke: https://huggingface.co/nitrosocke/Ghibli-Diffusion
