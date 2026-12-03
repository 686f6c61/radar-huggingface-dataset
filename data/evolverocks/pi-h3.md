# Evolverocks/pi-H3

## Resumen

pi-H3 es una familia de adaptadores de destilación few-step para MiniMax H3, el modelo de generación de vídeo con audio sincronizado de MiniMax. Lo desarrolla un equipo de Stanford University (Hansheng Chen, Shengqu Cai, Jiaming Song, Gordon Wetzstein, Xinchen Yan y Leonidas Guibas), con parte del trabajo realizada durante estancias en Luma AI. El problema que resuelve es la latencia: reduce la generación de vídeo de MiniMax H3 a 2 o 4 pasos de muestreo, frente a los muchos pasos que requiere el modelo base, y además elimina el decodificador VAE del proceso de generación de fotogramas.

La innovación principal es la combinación de pi-Flow v2 (destilación few-step) con DWD (Decoding Without a Decoder), una técnica que predice directamente los píxeles del vídeo en el último paso, de modo que la salida de vídeo se salta el VAE decoder. La versión 1.5, publicada en este repositorio, mejora la consistencia imagen-a-vídeo y reduce el parpadeo (flickering) respecto a la 1.0, incorporando autodestilación experimental descrita en el paper de DWD.

Los adaptadores se distribuyen como pesos safetensors compatibles con la librería diffusers a través de LakonLab v0.3, con variantes para 2 y 4 pasos, con y sin DWD, y versiones INT8 ConvRot para ComfyUI. El repositorio ocupa 26 GB y depende del modelo base MiniMaxAI/MiniMax-H3, bajo la licencia comunitaria minimax-h3-community-license-agreement.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores de destilación few-step sobre el transformer de difusión de MiniMax H3 (flow matching); DWD sustituye el VAE decoder por un cabezal de predicción de píxeles |
| Parámetros totales | no disponible (el repo contiene adaptadores, no el modelo completo; tamaño del repo: 26 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 W8A8 (en el ejemplo de uso), INT8 ConvRot (variantes específicas para ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (compatible con diffusers vía LakonLab) |

## Arquitectura y entrenamiento

pi-H3 no es un modelo completo, sino un conjunto de adaptadores que se cargan sobre el pipeline de MiniMax H3. La base es un transformer de difusión con flow matching que genera vídeo y audio sincronizados de forma conjunta. Sobre él, pi-Flow v2 aplica destilación few-step para comprimir el muestreo a 2 o 4 pasos, y DWD (Decoding Without a Decoder) añade un cabezal lineal (`dwd_linear_head`) más un refinador de píxeles (`dwd_pixel_refiner`) que predice los fotogramas directamente en el último paso, evitando el coste del VAE decoder.

El entrenamiento de la versión 1.5 retoca pi-Flow v2 para que los resultados de imagen-a-vídeo se desvíen menos de la imagen de entrada a lo largo del vídeo, y añade autodestilación experimental (según el paper de DWD, arXiv:2611.22287) para mitigar el parpadeo que la 1.0 heredaba del VAE decoder nativo. El muestreo usa un `FlowEulerODEScheduler` con `shift=12.0` para vídeo y `shift=3.0` para audio, `max_raw_t=1.0` y `final_step_size_scale=0.5`. El ejemplo de uso incorpora además atención dispersa Sol (`MiniMaxH3SolAttnProcessor`) a partir del tercer bloque y cuantización FP8 W8A8 de las capas lineales congeladas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de imagen (image-to-video) y condicionamiento por primer y último fotograma.
- Generación conjunta de vídeo y audio (text-to-audio-video, image-to-audio-video).
- Decodificación sin VAE (DWD): predicción directa de píxeles en el último paso de muestreo.
- Muestreo en 2 o 4 pasos, con variantes con y sin DWD.
- Integración con ComfyUI mediante adaptadores INT8 ConvRot.
- Soporte de atención dispersa Sol y cuantización FP8 para acelerar la inferencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo de vídeo.

## Casos de uso

- Prototipado rápido de vídeo generativo: con solo 2 o 4 pasos de muestreo, permite iterar sobre prompts y keyframes en segundos en lugar de minutos, útil para equipos de diseño que necesitan explorar variantes visuales.
- Generación de clips con audio para redes sociales: el modelo produce vídeo y audio sincronizados en una sola pasada, lo que simplifica la creación de piezas cortas con sonido incorporado.
- Animación de imágenes fijas (image-to-video): la versión 1.5 reduce la deriva respecto a la imagen de entrada, lo que la hace adecuada para animar fotografías o ilustraciones manteniendo la identidad visual del original.
- Interpolación y control por keyframes: el condicionamiento por primer y último fotograma permite generar transiciones entre dos imágenes, útil en montaje y previsualización de storyboards.
- Producción en ComfyUI: los adaptadores INT8 ConvRot se integran en flujos de trabajo de ComfyUI, lo que facilita su uso en pipelines de artistas técnicos sin escribir código.
- Investigación en destilación de modelos de difusión: el repositorio sirve como referencia reproducible de pi-Flow v2 y DWD, con código en LakonLab, para estudiar few-step distillation y decodificación sin VAE.
- Previsualización de bajo coste en estudios: al eliminar el VAE decoder y reducir pasos, se abarata el coste por clip en fases de exploración creativa antes de renderizar con el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 26 GB, pero corresponde a adaptadores; el modelo base MiniMax H3 (multimodalart/MiniMax-H3-Pruned en el ejemplo) debe cargarse aparte y determina el grueso de los requisitos.
- El ejemplo oficial usa `torch.bfloat16` para los componentes y cuantización FP8 W8A8 del transformer y del text encoder, lo que reduce la VRAM frente a BF16 puro.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del pipeline y el uso de kernels de atención (Sol, varlen) se orienta a GPUs de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM.
- No se confirma que quepa en GPUs consumer concretas; no disponible.
- Opciones de despliegue: diffusers con LakonLab v0.3 (Python) y ComfyUI mediante los adaptadores INT8 ConvRot.
- Latencia y throughput estimados: no disponibles en cifras; cualitativamente, el muestreo en 2 o 4 pasos y la omisión del VAE decoder reducen el coste frente al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi-H3 (este) | Adaptadores few-step sobre MiniMax H3 | 2 o 4 | Vídeo + audio, con o sin VAE decoder | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| MiniMax H3 (base) | Modelo de difusión completo | Múltiples pasos (no especificado) | Vídeo + audio | minimax-h3-community-license-agreement | Hugging Face |
| Alternativas de destilación few-step para vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- La versión 1.5 es más sensible al prompt que la 1.0: prompts cortos o con formato laxo pueden dar peores resultados; se recomienda el formato oficial de prompting de MiniMax H3.
- El parpadeo se mitiga pero no se elimina por completo; la autodestilización de DWD es experimental.
- Requiere instalar LakonLab v0.3 y depende del modelo base MiniMax H3, lo que añade complejidad de despliegue.
- La licencia minimax-h3-community-license-agreement impone condiciones específicas; deben revisarse antes de cualquier uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos; no disponible.
- Riesgo de alucinación visual y de artefactos propios de la generación few-step, especialmente con prompts ambiguos.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Evolverocks/pi-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Guía de prompting de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3#prompting-guidance
- Blog: https://hanshengchen.com/blog/pi-h3/
- Código (LakonLab): https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md
- ComfyUI: https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- Demo: https://huggingface.co/spaces/Lakonik/pi-H3
- Paper DWD: https://arxiv.org/abs/2611.22287
- Página DWD: https://hanshengchen.com/dwd/
