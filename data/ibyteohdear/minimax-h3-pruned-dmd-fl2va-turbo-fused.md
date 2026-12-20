# ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused

## Resumen

MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused es un modelo de generación de vídeo a partir de texto e imagen (text-to-video e image-to-video) con soporte de audio, publicado por el usuario ibyteohdear en Hugging Face como un ajuste fino del modelo base `multimodalart/MiniMax-H3-Pruned`. Se distribuye en formato diffusers con pesos safetensors y un total de aproximadamente 20.111 millones de parámetros según los metadatos del Hub.

El modelo emplea una arquitectura de difusión multimodal con autoencoders específicos (`AutoencoderKLMiniMaxH3` y `AutoencoderKLMiniMaxH3Audio`) y una tubería modular (`diffusers.modular_pipelines.minimax_h3`) que integra un codificador de texto basado en Qwen3-VL (hasta 32B en la configuración de referencia) junto con etapas de preparación de latentes, denoising y decodificación. El sufijo "DMD" apunta a una destilación por matching de distribución, y "Turbo" sugiere una reducción del número de pasos de muestreo; el sufijo "FL2VA" indica soporte conjunto de frame/latent a vídeo con audio.

Su relevancia radica en que combina generación de vídeo y audio con un pipeline modular y técnicas de cuantización (int8 y float8 weight-only vía torchao), lo que permite reducir requisitos de memoria frente a un modelo de difusión de vídeo de tamaño completo. La licencia es la MiniMax-H3 Community License Agreement, con etiqueta `not-for-all-audiences` y una marca `10eros` que restringe su uso a audiencias adultas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión multimodal (texto/imagen a vídeo con audio) con autoencoders KL dedicados de vídeo y audio y codificador de texto Qwen3-VL |
| Parámetros totales | 20.111.462.920 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 weight-only y float8 weight-only (torchao); el repositorio incluye una versión NF4 del codificador de texto Qwen3-VL-32B en un repo auxiliar |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura de difusión modular para generación de vídeo con audio. El pipeline importado en la model card incluye componentes específicos: `AutoencoderKLMiniMaxH3` para vídeo, `AutoencoderKLMiniMaxH3Audio` para audio, y bloques modulares como `MiniMaxH3PrepareLatentsStep`, `MiniMaxH3PrepareLayoutStep`, `MiniMaxH3SetTimestepsStep`, `MiniMaxH3DenoiseStep`, `MiniMaxH3TextEncoderStep`, `MiniMaxH3AutoKeyframeVaeEncoderStep` y `MiniMaxH3DecodeStep`. El codificador de texto es un Qwen3-VL (32B en la configuración por defecto, con variantes de 4B y 8B si se activa la bandera `CLIP`), lo que aporta comprensión multimodal de la entrada.

El sufijo "DMD" indica destilación por matching de distribución y "Turbo" una reducción del número de pasos de denoising. El modelo es un ajuste fino del checkpoint `multimodalart/MiniMax-H3-Pruned`, es decir, una versión podada del modelo MiniMax-H3 original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card no documenta detalles de entrenamiento ni innovaciones técnicas más allá de la propia arquitectura modular y la cuantización.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), con codificación de keyframes mediante VAE.
- Generación conjunta de vídeo y audio (audio-video), con autoencoder de audio dedicado.
- Comprensión multimodal de la entrada mediante el codificador de texto Qwen3-VL.
- Cuantización int8 y float8 weight-only para reducir huella de memoria en inferencia.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe ni thinking mode.

## Casos de uso

- Generación de clips de vídeo con audio a partir de una descripción textual: el modelo produce vídeo y pista de audio de forma conjunta mediante sus autoencoders dedicados, útil para prototipado rápido de contenido audiovisual.
- Animación de imágenes fijas (image-to-video): a partir de un keyframe se genera una secuencia de vídeo, adecuado para dar movimiento a ilustraciones o fotografías en flujos creativos.
- Creación de contenido para redes sociales de temática adulta: la etiqueta `not-for-all-audiences` y la licencia comunitaria acotan el uso a este tipo de escenarios, con las restricciones legales correspondientes.
- Investigación en difusión de vídeo: el pipeline modular de diffusers permite intercambiar etapas (codificador de texto, denoiser, decoder) para experimentar con configuraciones alternativas.
- Evaluación de técnicas de destilación (DMD) y muestreo acelerado en modelos de difusión de vídeo, comparando calidad frente al modelo base sin podar.
- Despliegue en entornos con VRAM limitada mediante cuantización int8/float8 weight-only con torchao, integrable en pipelines de difusión personalizados.
- Generación de vídeo con audio sincronizado para doblaje o previsualización de escenas, aprovechando el autoencoder de audio del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20.111 millones de parámetros en safetensors, la inferencia en precisión completa requiere del orden de 40 GB de VRAM, y el tamaño del repositorio es de 40,2 GB.
- El pipeline de la model card usa `AutoencoderKLMiniMaxH3`, `AutoencoderKLMiniMaxH3Audio` y un codificador de texto Qwen3-VL de 32B (o 4B/8B con la bandera `CLIP`), lo que añade requisitos de memoria adicionales.
- GPU recomendadas: no disponibles en la información proporcionada; el código asume CUDA (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Soporte de cuantización int8 y float8 weight-only mediante torchao, que reduce la huella de memoria respecto a la precisión completa.
- Opciones de despliegue: librería diffusers con pipelines modulares; el código de la model card está pensado para Hugging Face Spaces (detecta `SPACES_ZERO_GPU` y usa `/dev/shm`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused | 20.111 M | no disponible | minimax-h3-community-license-agreement | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (modelo original) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.
- La etiqueta `not-for-all-audiences` y la marca `10eros` indican contenido para audiencias adultas; su uso debe cumplir la normativa aplicable.
- El modelo es un ajuste fino de un checkpoint podado, por lo que puede heredar degradaciones de calidad respecto al modelo original.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo generativo de vídeo, existe riesgo de artefactos visuales y temporales.
- No se dispone de información sobre idiomas soportados ni sobre el comportamiento del pipeline en entradas fuera de dominio.
- El código de la model card depende de un repositorio auxiliar de diffusers (`ibyteohdear/diffusers`) y de un codificador de texto externo, lo que añade dependencias y complejidad de despliegue.
- No se documentan requisitos de hardware ni latencias, por lo que la planificación de producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio auxiliar de diffusers: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto Qwen3-VL-32B (NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
