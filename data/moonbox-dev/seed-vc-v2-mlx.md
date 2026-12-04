# moonbox-dev/Seed-VC-v2-MLX

## Resumen

Seed-VC v2 MLX es una conversión a MLX del modelo Seed-VC v2, un sistema de conversión de voz zero-shot desarrollado originalmente por Plachta. Esta versión, publicada por moonbox-dev, reempaqueta los pesos del modelo base en formato MLX para su ejecución nativa en Apple Silicon (chips M-series). El modelo realiza conversión de voz (voice conversion) audio-a-audio: transforma la identidad tímbrica de una grabación de voz hacia la de una voz de referencia, preservando el contenido lingüístico y la prosodia.

La relevancia de esta build radica en que permite ejecutar un pipeline de conversión de voz zero-shot en hardware de consumo de Apple sin necesidad de GPU dedicada ni de PyTorch. Se ofrecen cuatro precisiones (bf16, fp16, 8bit y 6bit) con métricas de degradación respecto al modelo original en PyTorch, lo que facilita elegir el compromiso entre calidad y huella de memoria.

El repositorio ocupa 3,4 GB e incluye únicamente los componentes convertidos (content encoder, DiT, regulator, style y vocoder); el resto del pipeline debe obtenerse del repositorio original de Seed-VC. La licencia es GPL-3.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de conversión de voz (content encoder + DiT + regulator + style + vocoder) sobre MLX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | bf16, fp16, 8bit, 6bit |
| Idiomas soportados | no disponible (etiquetado como multilingüe en la model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (MLX) + config.json + mlx_model.py |

## Arquitectura y entrenamiento

Seed-VC es un sistema de conversión de voz zero-shot que combina un codificador de contenido, un modelo de difusión basado en transformer (DiT), un módulo regulador, un codificador de estilo y un vocoder. La build MLX reproduce esta arquitectura en el framework de Apple, con los pesos convertidos desde el modelo original en PyTorch (Plachta/Seed-VC). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no detalla el proceso de entrenamiento del modelo base.

La innovación principal de esta build es la conversión a MLX con cuantización a 8 y 6 bits de los componentes de contenido y DiT, manteniendo el resto en precisión original. La model card reporta métricas de fidelidad respecto al modelo PyTorch original (WER, CER, similitud de hablante, DNSMOS y RTF), lo que permite evaluar la degradación introducida por cada precisión.

## Capacidades

- Conversión de voz zero-shot: transforma una grabación de voz hacia la identidad de una voz de referencia sin entrenamiento previo.
- Preservación de contenido lingüístico: mantiene el texto pronunciado (medido con WER y CER en la model card).
- Preservación de prosodia y estilo: el módulo de estilo permite conservar características expresivas.
- Soporte multilingüe: etiquetado como multilingual en la model card, aunque sin lista explícita de idiomas.
- Ejecución nativa en Apple Silicon mediante MLX.
- Pipeline audio-to-audio.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso (no aplicables a este tipo de modelo).

## Casos de uso

- Doblaje y localización de contenido: convertir la voz de un actor hacia otra identidad manteniendo el contenido y la prosodia, útil para doblar vídeos o pódcasts sin regrabar.
- Anonimización de voz: transformar grabaciones hacia una voz de referencia para proteger la identidad del hablante en datasets o publicaciones.
- Producción musical y creativa: aplicar una identidad vocal concreta a una pista grabada, aprovechando el codificador de estilo para conservar la expresividad.
- Prototipado de asistentes de voz: generar muestras con una voz de marca concreta en Macs de desarrollo antes de desplegar en producción.
- Investigación en conversión de voz: ejecutar experimentos en Apple Silicon sin GPU dedicada, con cuatro precisiones para estudiar el compromiso calidad/memoria.
- Accesibilidad: generar voces personalizadas para usuarios que han perdido la capacidad de hablar, a partir de muestras de referencia.
- Evaluación de pipelines de audio en local: integrar el modelo en herramientas de edición de audio para Mac que requieran conversión de voz en el dispositivo.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad respecto al modelo PyTorch original sobre las mismas entradas:

| Precisión | WER | CER | Similitud | DNSMOS | RTF |
|---|---|---|---|---|---|
| bf16 | 2,63 % | 27,1 % | 0,899 / 0,925 | 3,13 / 3,10 | 2,10 |
| fp16 | 2,11 % | 25,0 % | 0,900 / 0,927 | 3,18 / 3,09 | 0,97 |
| 8bit | 2,11 % | 20,8 % | 0,899 / 0,926 | 3,19 / 3,13 | 1,56 |
| 6bit | 2,63 % | 25,0 % | 0,899 / 0,929 | 3,15 / 3,18 | 1,10 |

No se han publicado resultados de benchmarks comparativos con otros modelos de conversión de voz en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para memoria unificada de Apple Silicon. El tamaño de los pesos varía entre 6bit (aproximadamente 0,3 GB en content + DiT) y bf16 (aproximadamente 0,65 GB en content + DiT), más vocoder, style y regulator.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? Sí, en Macs con Apple Silicon; no está diseñado para GPUs NVIDIA.
- Opciones de despliegue: MLX (librería mlx), con el resto del pipeline procedente del repositorio original de Seed-VC.
- Latencia y throughput: RTF reportado entre 0,97 (fp16) y 2,10 (bf16) en condiciones de contención; cuanto menor, mejor.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Seed-VC v2 MLX (este) | Conversión de voz zero-shot en MLX | no disponible | GPL-3.0 | Hugging Face |
| Seed-VC (original, Plachta) | Conversión de voz zero-shot en PyTorch | no disponible | GPL-3.0 | GitHub / Hugging Face |
| RVC (Retrieval-based Voice Conversion) | Conversión de voz | no disponible | MIT (según versión) | GitHub |
| OpenVoice | Clonación y conversión de voz | no disponible | MIT | GitHub / Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial exige cumplir las condiciones de copyleft de la GPL, lo que puede ser restrictivo para productos propietarios.
- Solo se convierten parte de los componentes; el resto del pipeline debe obtenerse del repositorio original, lo que añade dependencias externas.
- No se especifican los idiomas soportados ni el alcance real del etiquetado multilingüe.
- Riesgo de artefactos y pérdida de naturalidad en las precisiones más bajas (6bit y 8bit), con CER entre el 20,8 % y el 25,0 %.
- Las métricas de fidelidad se midieron en condiciones de contención; el rendimiento real puede variar.
- Posible uso indebido para suplantación de identidad; requiere consentimiento explícito de las voces implicadas.
- No se documentan sesgos específicos del modelo base en esta conversión.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria todavía.

## Enlaces

- [Hugging Face: moonbox-dev/Seed-VC-v2-MLX](https://huggingface.co/moonbox-dev/Seed-VC-v2-MLX)
- [Repositorio original de Seed-VC (GitHub)](https://github.com/Plachtaa/seed-vc)
- [Modelo base en Hugging Face: Plachta/Seed-VC](https://huggingface.co/Plachta/Seed-VC)
- [Paper Seed-VC (arXiv:2411.09943)](https://arxiv.org/abs/2411.09943)
- [Paper relacionado (arXiv:2406.02430)](https://arxiv.org/abs/2406.02430)
