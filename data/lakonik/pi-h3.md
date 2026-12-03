# Lakonik/pi-H3

## Resumen

pi-H3 es un conjunto de adaptadores de destilación few-step para MiniMax H3, el modelo de generación de vídeo con audio sincronizado de MiniMaxAI. Lo desarrolla un equipo de Stanford University (Hansheng Chen, Shengquan Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan y Leonidas Guibas), con parte del trabajo realizado durante una estancia en Luma AI. Su objetivo es reducir el coste de inferencia de MiniMax H3 de decenas de pasos a tan solo 2 o 4 pasos, manteniendo la generación conjunta de vídeo y audio.

La innovación central es la combinación de pi-Flow v2 (destilación few-step) con DWD (Decoding Without a Decoder), una técnica que predice los fotogramas directamente en el último paso y elimina por completo el decodificador VAE de vídeo. El resultado es un pipeline más rápido y con menos memoria, donde el VAE solo se usa para codificar los keyframes de condicionamiento.

Los adaptadores se distribuyen como pesos adicionales que se cargan sobre el modelo base MiniMax H3 (en la práctica, sobre la variante podada `multimodalart/MiniMax-H3-Pruned`). Existen versiones de 2 y 4 pasos, con salida DWD o con decodificador VAE, además de variantes INT8 ConvRot para ComfyUI. La versión 1.5 mejora la consistencia image-to-video y reduce el parpadeo respecto a la 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de destilación few-step sobre MiniMax H3 (flow matching, transformer de difusión con atención sparse Sol y cabeza DWD) |
| Parametros totales | no disponible (los adaptadores son pesos adicionales; el modelo base MiniMax H3 no publica cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (via `quantize_frozen_linears`), INT8 ConvRot (variantes para ComfyUI); bfloat16 como precision de referencia |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (libreria diffusers); adaptadores en subcarpetas por variante |
| Pasos de inferencia | 2 o 4 |
| Modalidades de salida | video con audio sincronizado |
| Condicionamiento | texto, primer fotograma y ultimo fotograma |
| Tamano del repo | 26,0 GB |
| Descargas | 149.520 |
| Likes | 289 |

## Arquitectura y entrenamiento

pi-H3 no es un modelo completo, sino una familia de adaptadores que se aplican sobre el transformer de difusión de MiniMax H3. La generación sigue un esquema de flow matching: el scheduler `FlowEulerODEScheduler` se configura con `shift=12.0` para vídeo y `shift=3.0` para audio, con `max_raw_t=1.0` y `final_step_size_scale=0.5` en la versión 1.5. El entrenamiento combina pi-Flow v2, una destilación few-step que comprime la trayectoria de muestreo, con DWD (Decoding Without a Decoder), que entrena una cabeza lineal (`dwd_linear_head`) y un refinador de píxeles (`dwd_pixel_refiner`) para predecir los fotogramas directamente en el último paso, evitando el decodificador VAE de vídeo.

La versión 1.5 incorpora self-distillation experimental descrita en el paper de DWD (arXiv:2611.22287) para mitigar el parpadeo que la 1.0 heredaba del decodificador VAE nativo, y reajusta pi-Flow v2 para reducir la deriva respecto a la imagen de entrada en image-to-video. El pipeline aprovecha atención sparse Sol (`MiniMaxH3SolAttnProcessor`) a partir del tercer bloque, atención varlen en el refinador DWD y kernels de atención densos para el resto. El VAE se emplea únicamente para codificar los keyframes de condicionamiento.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de texto (text-to-audio-video).
- Generación condicionada por imagen, con soporte de primer fotograma y último fotograma (image-to-audio-video).
- Inferencia few-step: 2 o 4 pasos frente al muestreo completo del modelo base.
- Decodificación sin VAE de vídeo mediante la cabeza DWD, con versiones alternativas que sí usan el decodificador VAE.
- Cuantización FP8 W8A8 del transformer y del text encoder, e variantes INT8 ConvRot para ComfyUI.
- Atención sparse Sol para reducir el coste computacional en secuencias largas.
- Integración con diffusers y con ComfyUI (nodo `ComfyUI-piFlow`).
- Sensibilidad al prompt: rinde mejor con prompts detallados en el formato oficial de MiniMax H3.

## Casos de uso

- Prototipado rápido de vídeo publicitario: con 2 o 4 pasos y sin decodificador VAE, permite iterar sobre variaciones de prompt en minutos y comparar resultados antes de comprometerse con una generación de mayor calidad.
- Generación de clips con audio para redes sociales: el modelo produce vídeo y audio sincronizado en una sola pasada, adecuado para piezas cortas donde la coherencia audio-imagen es requisito.
- Animación de imágenes fijas (image-to-video): la versión 1.5 reduce la deriva respecto a la imagen de entrada, lo que sirve para dar movimiento a fotografías de producto o ilustraciones manteniendo su identidad visual.
- Interpolación entre primer y último fotograma: útil en postproducción para generar transiciones controladas entre dos keyframes concretos.
- Integración en ComfyUI para estudios pequeños: las variantes INT8 ConvRot y el nodo de ComfyUI permiten montar un flujo de generación de vídeo en una estación de trabajo sin infraestructura dedicada.
- Evaluación comparativa de técnicas de destilación: investigadores pueden usar los adaptadores DWD y VAE como referencia reproducible para medir el impacto de eliminar el decodificador en calidad y latencia.
- Generación de material de previsualización en pipelines de VFX: los 2 pasos permiten generar previos rápidos de planos con audio antes de un render final con el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 26,0 GB, aunque la carga real depende del modelo base MiniMax H3 y de la variante de adaptador elegida.
- El ejemplo oficial usa `dtype=torch.bfloat16` y cuantización FP8 W8A8 del transformer y del text encoder, lo que reduce la VRAM frente a bf16 puro; no se publica una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: no disponible de forma explícita; el código asume CUDA y kernels de atención instalados (`lakonlab[sol]` para atención sparse).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; las variantes INT8 ConvRot para ComfyUI apuntan a despliegues con memoria limitada, pero sin cifras publicadas.
- Opciones de despliegue: diffusers con LakonLab v0.3, ComfyUI mediante `ComfyUI-piFlow`, y demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles; la propuesta de valor son 2 o 4 pasos de muestreo frente al muestreo completo del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi-H3 (2/4 pasos, DWD) | Adaptador de destilación sobre MiniMax H3 | 2 o 4 | Vídeo + audio | minimax-h3-community-license-agreement | Hugging Face, ComfyUI, demo |
| MiniMax H3 (base) | Modelo de difusión completo | Muestreo completo (no especificado) | Vídeo + audio | minimax-h3-community-license-agreement | Hugging Face |
| pi-H3 1.0 | Adaptador de destilación (version anterior) | 2 o 4 | Vídeo + audio | minimax-h3-community-license-agreement | Hugging Face (misma repo) |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de terceros (por ejemplo, otros modelos de vídeo con audio) que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La licencia es la MiniMax H3 Community License Agreement, no una licencia open source estándar; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- pi-H3 1.5 es más sensible al prompt que la 1.0: prompts cortos o con formato laxo pueden dar resultados peores que la versión anterior; se recomienda el formato oficial de MiniMax H3.
- El parpadeo se mitiga pero no se elimina por completo; la propia model card lo describe como una mejora, no como una solución total.
- La calidad depende del modelo base MiniMax H3 y del checkpoint podado (`multimodalart/MiniMax-H3-Pruned`), cuyas limitaciones se heredan.
- Las variantes INT8 ConvRot están pensadas exclusivamente para ComfyUI; no se garantiza su funcionamiento en otros entornos.
- No hay información publicada sobre sesgos, cobertura de idiomas ni tasas de alucinación específicas de estos adaptadores.
- El uso de atención sparse Sol requiere dependencias adicionales (`lakonlab[sol]`); sin ellas hay que recurrir a atención densa, con mayor coste.
- No se publican cifras de VRAM ni de latencia, lo que dificulta el dimensionamiento previo de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lakonik/pi-H3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Guía de prompting de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3#prompting-guidance
- Checkpoint podado: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Blog del proyecto: https://hanshengchen.com/blog/pi-h3/
- Paper DWD: https://arxiv.org/abs/2611.22287
- Página de DWD: https://hanshengchen.com/dwd/
- Código (LakonLab): https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md
- ComfyUI piFlow: https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Lakonik/pi-H3
- Página del autor: https://lakonik.github.io/
