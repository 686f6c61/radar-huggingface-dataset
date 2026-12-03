# andraskelborn/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es una compilación pre-fusionada y cuantizada del modelo de generación de vídeo LTX Video-2.5 de Lightricks, publicada por el usuario andraskelborn en Hugging Face. Se trata de un modelo de difusión para vídeo que integra directamente en los pesos cinco fine-tunes distintos (un LoRA NSFW de Eros10, un LoRA destilado DMD, dos LoRA de contexto IC de LTXV y un adaptador Img2Vid), eliminando la necesidad de cargar adaptadores por separado. El resultado es un modelo "todo en uno" orientado a generación de vídeo sin censura y con inferencia rápida (4-8 pasos).

El modelo resuelve el problema de orquestar múltiples LoRA sobre el modelo base LTX-2.5, ofreciendo una única compilación en FP8 con el codificador de texto Gemma4 12B "uncensored" ya integrado con las proyecciones de LTX. Está pensado para flujos de trabajo en ComfyUI y para usuarios que necesitan generación de vídeo con audio, control de referencia de imagen y modos de vídeo-a-vídeo sin depender de ficheros auxiliares.

Con 21.004.025.600 parámetros (dato de safetensors) y un repositorio de 166,9 GB, es un modelo de gran tamaño que requiere hardware de gama alta. Su relevancia actual radica en la combinación de destilación DMD (pocos pasos de inferencia), soporte multimodal de vídeo y audio, y la flexibilidad de los modos T2V, I2V, V2V y audio-a-vídeo en una sola descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (LTX Video-2.5) con codificador de texto Gemma4 12B; no se especifica el tipo exacto de backbone (transformer de difusión) |
| Parametros totales | 21.004.025.600 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (fp8_scaled), GGUF, int8 (codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | unknown (desconocida) |
| Formato de pesos | safetensors, GGUF, FP8 |
| Modos de generación | text-to-video, image-to-video, video-to-video, audio-to-video, FL2VA, T2VA, I2VA, REF2VA |
| Pasos de inferencia | 4 (mínimo), 8 (óptimo) |
| Modelos base | TenStrip/LTX2.3-10Eros, Lightricks/LTX-2.5, TenStrip/LTX2.3_DMD_Lora |
| Tamaño del repositorio | 166,9 GB |
| Descargas | 2.560 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo se construye sobre LTX Video-2.5 de Lightricks, un modelo de difusión para generación de vídeo. La compilación de andraskelborn fusiona en los pesos cinco adaptadores: el LoRA Eros10 NSFW (fuerza 0,7), el LoRA destilado DMD (fuerza 1,0) que reduce el número de pasos de inferencia y mejora la preservación facial en I2V y el seguimiento de instrucciones, el IC-LoRA oficial de LTXV para adherencia a imagen de referencia (fuerza 0,7), el IC-LoRA Detailer para control vídeo-a-vídeo (fuerza 0,45) y un adaptador Img2Vid (fuerza 0,45). El codificador de texto es un Gemma4 12B "uncensored" con las proyecciones de LTX integradas, cuantizado en int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica principal es la fusión previa de todos los adaptadores en un único checkpoint, junto con la destilación DMD que permite generar vídeo en tan solo 4 pasos. El modelo soporta además un formato de prompt estructurado con etiquetas `[VISUAL]`, `[SPEECH]` y `[SOUNDS]` para aprovechar el IC-LoRA integrado, incluyendo soporte de multi-shot y cues de audio entre corchetes.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con tan solo 4 pasos y calidad óptima a 8 pasos.
- Generación de vídeo a partir de imagen (image-to-video) con mejor coherencia y preservación facial gracias al LoRA DMD e Img2Vid.
- Generación de vídeo a partir de vídeo (video-to-video) mediante el IC-LoRA Detailer.
- Generación de vídeo a partir de audio (audio-to-video) y modos combinados FL2VA, T2VA, I2VA, REF2VA.
- Generación de audio sincronizado: el modelo produce voz, efectos de sonido y puede controlarse con etiquetas de audio como `[screams]`, `[laughs]`, `[sighs]`, `[grunts]`.
- Soporte de multi-shot: permite describir cortes de cámara dentro de un mismo prompt (por ejemplo, "start off front view close-up, then cut to a rear wide-view").
- Control de referencia de imagen mediante el IC-LoRA integrado, con formato de prompt estructurado.
- Capacidad NSFW sin censura (etiqueta `not-for-all-audiences`).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, sino de difusión de vídeo).

## Casos de uso

- **Generación de vídeo publicitario rápido:** con 4-8 pasos de inferencia y el LoRA DMD integrado, se pueden producir clips cortos para prototipado creativo en cuestión de segundos o pocos minutos, reduciendo el coste computacional frente a modelos de difusión de 20-50 pasos.
- **Creación de contenido con imagen de referencia:** el IC-LoRA integrado permite mantener la coherencia de un personaje o producto a partir de una imagen de referencia, útil para series de vídeo con identidad visual consistente.
- **Doblaje y generación de voz sintética:** el modo audio-to-video y las etiquetas `[SPEECH]` permiten generar vídeos con diálogo y efectos de sonido sincronizados, aplicable a cortometrajes o contenido para redes.
- **Edición y control vídeo-a-vídeo:** el IC-LoRA Detailer permite aplicar transformaciones controladas sobre un vídeo existente manteniendo la estructura, útil para postproducción y restilización.
- **Prototipado de storyboards animados:** el soporte multi-shot permite describir secuencias con cambios de cámara en un solo prompt, agilizando la previsualización de guiones.
- **Investigación en generación de vídeo sin censura:** para estudios sobre sesgos, seguridad y contenido NSFW en modelos generativos, aunque con las cautelas legales correspondientes.
- **Contenido para redes sociales y b-roll:** el ejemplo de la model card (superdeportivo con luces de neón, plano de dron) ilustra la generación de metraje de recurso sin música de fondo mediante la etiqueta "unscored".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita. Con 21.004 millones de parámetros y pesos FP8, el modelo requiere del orden de 21 GB solo para los pesos, más el codificador de texto Gemma4 12B en int8 (unos 12 GB adicionales) y los buffers de activación para vídeo, lo que en la práctica exige GPUs de 40-80 GB para resolución y duración razonables.
- **GPU recomendadas:** no especificadas por el autor. Por tamaño, se orienta a A100 (40/80 GB), H100, o GPUs de consumo de gama alta con suficiente VRAM (RTX 4090 24 GB podría ser insuficiente para el conjunto completo; se recomienda verificar).
- **Cabe en consumer GPU:** no confirmado; el tamaño del repo (166,9 GB) y los 21B parámetros sugieren que no cabe cómodamente en GPUs de consumo sin cuantización GGUF agresiva y offloading.
- **Opciones de despliegue:** ComfyUI (los ejemplos de la model card son flujos de ComfyUI), GGUF (soporte de llama.cpp-style para el codificador, aunque el pipeline es de difusión), FP8 para inferencia acelerada.
- **Latencia y throughput:** no disponibles. La destilación DMD permite 4-8 pasos, lo que reduce la latencia frente a modelos de difusión estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FP8 (este) | 21,0 B | no disponible | unknown | Hugging Face | Compilación NSFW con 5 LoRA fusionados, FP8/GGUF |
| Lightricks/LTX-2.5 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base oficial, sin fine-tunes NSFW |
| TenStrip/LTX2.3-10Eros | no disponible | no disponible | no disponible | Hugging Face | Fine-tune NSFW de origen para el LoRA Eros10 |
| TenStrip/LTX2.3_DMD_Lora | no disponible | no disponible | no disponible | Hugging Face | LoRA destilado DMD usado en la fusión |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Licencia desconocida:** la licencia figura como "unknown", lo que impide determinar si el uso comercial está permitido. Es un riesgo legal importante para producción.
- **Contenido NSFW:** el modelo está etiquetado como `not-for-all-audiences` e incluye un LoRA explícito de contenido para adultos; su uso conlleva obligaciones legales y éticas según la jurisdicción.
- **Riesgo de alucinación visual:** como modelo generativo de difusión, puede producir artefactos, incoherencias temporales y contenido no solicitado.
- **Idiomas no documentados:** no se especifica qué idiomas soporta el codificador de texto ni la generación de voz.
- **Tamaño y requisitos:** 166,9 GB de repositorio y 21B parámetros limitan su despliegue a hardware de gama alta.
- **Dependencia de ComfyUI:** los ejemplos y flujos están orientados a ComfyUI; la integración en otros pipelines no está documentada.
- **Sin benchmarks:** no hay métricas publicadas que permitan evaluar objetivamente la calidad frente a alternativas.
- **Modelo derivado no oficial:** es una compilación de terceros sobre LTX-2.5; la calidad y estabilidad dependen de la fusión de LoRA y no del desarrollador original.
- **Caveat de producción:** la fusión de múltiples LoRA a fuerzas fijas reduce la flexibilidad para ajustar el equilibrio entre estilos o modos.

## Enlaces

- Hugging Face: https://huggingface.co/andraskelborn/LTX-2.5-uncensored-v1.1-FP8
- Modelo base oficial: https://huggingface.co/Lightricks/LTX-2.5
- Modelo base Eros10: https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA DMD: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Ejemplos de vídeo (T2V con habla): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00380_.mp4
- Ejemplo de vídeo (T2V sin habla): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00317_.mp4
- Ejemplo de vídeo (IC-LoRA): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00430_.mp4
