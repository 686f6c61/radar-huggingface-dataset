# kandinskylab/Kandinsky-6.0-Pro-distill-5s-INT8-ConvRot

## Resumen

Kandinsky 6.0 Pro Distill 5s INT8 ConvRot es una versión cuantizada a 8 bits del modelo de generación de vídeo con audio sincronizado de KandinskyLab. El modelo base es un sistema de difusión que produce clips de cinco segundos con audio a 44 kHz, en modos texto-a-vídeo-con-audio (T2AV) e imagen-a-vídeo-con-audio (TI2AV). Esta variante concreta sustituye el transformer original en BF16 por pesos INT8 mediante la técnica ConvRot, manteniendo el resto de componentes (VAE, VAE de audio, vocoder, text encoders) sin cambios.

El repositorio es un bundle completo listo para el pipeline de Python de Kandinsky 6, no un checkpoint aislado del transformer. Incluye `model_index.json` y todas las subcarpetas de componentes necesarias para ejecutar la generación de extremo a extremo. Con 30.145.970.704 parámetros y un tamaño de repositorio de 55,3 GB, la cuantización INT8 reduce la huella del transformer respecto al original en BF16, que es el objetivo declarado de esta variante.

La relevancia de esta ficha radica en que permite ejecutar un modelo de vídeo-audio de gran tamaño en hardware más modesto, con presets específicos para H100 y RTX 5090. La licencia MIT facilita su uso comercial, aunque la carga está restringida al pipeline propio del autor y no a `from_pretrained` nativo de Diffusers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) para generación conjunta de vídeo y audio; cuantización INT8 ConvRot en el transformer |
| Parámetros totales | 30.145.970.704 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ConvRot) en el transformer; resto de componentes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformer/diffusion_pytorch_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un sistema de difusión para generación conjunta de vídeo y audio. El transformer procesa la difusión del vídeo, mientras que componentes separados (`vae`, `audio_vae`, `vocoder`) gestionan la parte visual y la generación de audio a 44 kHz. Esta variante INT8 ConvRot cuantiza únicamente el transformer; los módulos de modulación conservan su precisión BF16 original, y los text encoders, tokenizers, scheduler y VAEs se copian sin modificar desde el modelo base.

El muestreo utiliza 10 pasos con la configuración original del scheduler PiFlow. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La innovación técnica destacable de esta variante es la combinación de ConvRot Linear y Kitchen INT8 attention, que requiere `comfy-kitchen>=0.2.41` para cargar los pesos. El modelo base se describe en el informe arXiv 2610.05608.

## Capacidades

- Generación de vídeo de cinco segundos a partir de texto (T2AV) con audio sincronizado.
- Generación de vídeo a partir de imagen (TI2AV) con audio sincronizado.
- Generación de audio a 44 kHz integrada en el pipeline de vídeo.
- Soporte de diálogo hablado en el prompt mediante etiquetas `<S>` y `<E>` para delimitar el habla (por ejemplo, "A woman turns toward the camera and says <S>Hello!<E>").
- Ejecución con presets de hardware específicos (`h100`, `rtx-5090`) con políticas de offload por dispositivo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo de medios, no un LLM.

## Casos de uso

- Generación de clips publicitarios cortos: crear vídeos de cinco segundos con audio sincronizado para redes sociales a partir de un prompt de texto, aprovechando el modo T2AV y el audio a 44 kHz.
- Animación de imágenes fijas: convertir una fotografía o ilustración en un clip con movimiento y audio mediante el modo TI2AV, útil para presentaciones o contenido editorial.
- Doblaje y diálogo sintético: usar las etiquetas `<S>` y `<E>` para generar un personaje que pronuncie una frase concreta con audio sincronizado, aplicable a prototipos de vídeo con voz.
- Previsualización de guiones: generar storyboards animados de cinco segundos para validar escenas antes de una producción mayor, con coste reducido gracias a la cuantización INT8.
- Creación de contenido para e-learning: producir clips breves con narración o audio ambiental a partir de texto, integrables en plataformas formativas.
- Prototipado en investigación de difusión vídeo-audio: servir como base cuantizada para experimentos que requieran menor huella de memoria en el transformer, con presets para H100 y RTX 5090.
- Generación de material para videojuegos o demos: crear cinemáticas cortas o loops de cinco segundos con audio, usando el pipeline de Kandinsky 6 con el preset `int8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 55,3 GB y la cuantización INT8 del transformer reduce la huella respecto al BF16, pero el pipeline completo incluye VAEs, vocoder y text encoders adicionales.
- GPU recomendadas: H100 (preset `h100`) y RTX 5090 (preset `rtx-5090`), según la model card.
- ¿Cabe en GPU de consumo? La RTX 5090 es el preset documentado para consumo; no se confirma compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: pipeline de Python de Kandinsky 6 (repositorio `kandinskylab/kandinsky-6`) con soporte INT8 ConvRot y `comfy-kitchen>=0.2.41`. `from_pretrained` nativo de Diffusers no es una interfaz soportada para estos checkpoints.
- Latencia y throughput: no disponibles. El muestreo usa 10 pasos con el scheduler PiFlow.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 Pro Distill 5s INT8 ConvRot (este) | 30.145.970.704 | No disponible | INT8 ConvRot | MIT | Hugging Face, pipeline propio |
| Kandinsky 6.0 Pro Distill 5s Diffusers (base) | No disponible | No disponible | BF16 | MIT | Hugging Face, Diffusers |
| Otros modelos de vídeo-audio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- La carga requiere el pipeline de Kandinsky 6 con soporte INT8 ConvRot y `comfy-kitchen>=0.2.41`; `from_pretrained` nativo de Diffusers no funciona con estos checkpoints.
- La cuantización INT8 puede introducir degradación de calidad respecto al modelo base en BF16; no se documentan métricas de dicha degradación.
- Duración fija de cinco segundos por clip; no se documenta extensión a vídeos más largos.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación visual y de audio inherente a los modelos generativos; no se cuantifica.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los componentes copiados del modelo base y de las dependencias (`comfy-kitchen`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- No se documentan requisitos mínimos de VRAM ni latencias, lo que dificulta el dimensionado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-INT8-ConvRot
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers
- Página de modelos de KandinskyLab: https://kandinskylab.ai/models/video/
- Informe arXiv: https://arxiv.org/pdf/2610.05608
- Repositorio de código: https://github.com/kandinskylab/kandinsky-6
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-Pro-distill-5s
