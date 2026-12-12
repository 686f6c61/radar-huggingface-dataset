# easygoing0114/MOSS-Image-SFT_clear

## Resumen

MOSS-Image-SFT_clear es un ajuste fino (fine-tune) del modelo de generación de imágenes text-to-image MOSS-Image-SFT, desarrollado por el usuario easygoing0114 y publicado en Hugging Face. Su objetivo es corregir una de las principales deficiencias del modelo base: la presencia de ruido visual y una saturación y contraste mejorables, especialmente en ilustraciones de estilo anime. El resultado es un modelo que produce imágenes más limpias, con mayor detalle y colores más vivos, manteniendo la arquitectura y el pipeline del original.

El modelo se distribuye con licencia Apache-2.0 y está pensado para su uso dentro de ComfyUI, con flujos de trabajo listos para generar ilustraciones simples o para combinar generación imagen-a-prompt con reescalado por IA. El repositorio ocupa 87,7 GB, lo que refleja los pesos en precisión completa (BF16) del modelo base, un transformer de difusión de gran tamaño.

Es relevante para quienes ya trabajan con MOSS-Image y buscan una variante con mejor acabado estético sin cambiar de ecosistema, así como para desarrolladores que integran generación de imágenes en pipelines de ComfyUI y necesitan resultados más nítidos en estilos anime y fotorrealistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (transformer de difusión, derivado de MOSS-Image-SFT); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16, Int8_ConvRot, FP8_svd_scaled, MXFP8, NVFP4 (según la guía de comparación de precisión del autor); pesos principales en BF16 |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder Qwen3.5-9B) |
| Licencia | Apache-2.0 |
| Formato de pesos | Diffusers (QKV separados) desde la actualización del 2026.11.25; anteriormente formato Comfy-Org con QKV fusionados; safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint OpenMOSS-Team/MOSS-Image-SFT, que a su vez es un modelo de difusión para generación de imágenes a partir de texto. La model card no detalla la arquitectura interna del transformer de difusión ni el número de parámetros, pero sí especifica los componentes del pipeline en ComfyUI: un text encoder Qwen3.5-9B, un VAE flux2-vae_small y un modelo de reescalado 4x_IllustrationJaNai_V3denoise. El ajuste fino se orientó a reducir el ruido, mejorar la expresión de detalle y aumentar saturación y contraste, con especial énfasis en ilustraciones anime y resultados fotorrealistas.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables directamente a un modelo de difusión de este tipo). La actualización del 2026.11.25 cambió el formato de pesos del formato Comfy-Org (QKV fusionados) al formato Diffusers (QKV separados), lo que facilita su uso con librerías estándar de difusión además de ComfyUI.

## Capacidades

- Generación de imágenes text-to-image con estilos anime y fotorrealistas.
- Producción de resultados con menor ruido y mayor detalle que el modelo base, según las comparaciones visuales de la model card.
- Mayor saturación y contraste, con colores más vivos en ilustraciones.
- Integración nativa con ComfyUI mediante flujos de trabajo incluidos en las imágenes PNG de ejemplo.
- Flujo imagen-a-prompt combinado con reescalado por IA (upscaling 4x).
- Compatibilidad con el text encoder Qwen3.5-9B para el procesamiento de prompts.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio, al tratarse de un modelo generativo de imagen.

## Casos de uso

- Ilustración anime para producción editorial: el modelo genera ilustraciones con colores vivos y detalle mejorado, adecuado para portadas, ilustraciones de revistas o material promocional donde el estilo anime es el objetivo principal.
- Generación fotorrealista de producto: gracias a la reducción de ruido, se pueden crear imágenes de aspecto limpio para catálogos o mockups, usando CFG 3-4 y 30 pasos como configuración recomendada.
- Integración en pipelines de ComfyUI: los flujos de trabajo incluidos permiten encadenar generación, imagen-a-prompt y upscaling 4x, útil para estudios que automatizan la producción de variantes de una imagen.
- Prototipado rápido de conceptos visuales: con 20-40 pasos y sampler euler, el modelo permite iterar sobre ideas de diseño antes de pasar a un pipeline de mayor fidelidad.
- Mejora de assets existentes: el flujo imagen-a-prompt más upscaling permite tomar una imagen de referencia, extraer un prompt y regenerar una versión ampliada y más nítida.
- Creación de contenido para comunidades de anime y fan art: la mejora en saturación y detalle encaja con la publicación en plataformas como Civitai, donde el autor distribuye el modelo.
- Generación de fondos y elementos decorativos: la limpieza del resultado reduce la necesidad de retoque posterior en imágenes de fondo para webs o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye comparaciones visuales cualitativas frente al modelo base (MOSS-Image-SFT), sin métricas cuantitativas como FID, CLIP score o evaluaciones humanas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 87,7 GB, lo que sugiere que los pesos en BF16 requieren del orden de decenas de GB de VRAM si se cargan completos.
- GPU recomendadas: no especificadas en la model card; por el tamaño del checkpoint, se requiere hardware de gama alta (A100, H100 o GPUs con 24 GB o más en cuantizaciones reducidas).
- Cabe en GPU de consumo: no confirmado; las cuantizaciones Int8, FP8, MXFP8 y NVFP4 mencionadas por el autor podrían permitir su ejecución en GPUs de consumo con suficiente VRAM, pero no se aportan cifras concretas.
- Opciones de despliegue: ComfyUI (soporte principal, con flujos incluidos), Diffusers (formato de pesos actual), y potencialmente otras herramientas compatibles con safetensors y el VAE flux2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT_clear | no disponible | no aplica | Text-to-image con reducción de ruido y colores vivos | Apache-2.0 | Hugging Face, Civitai |
| MOSS-Image-SFT (base) | no disponible | no aplica | Text-to-image original | Apache-2.0 (según modelo base) | Hugging Face |
| Otros modelos text-to-image de la familia Flux/SD | no disponible en esta ficha | no aplica | Generación de imágenes generalista | Varía | Hugging Face, ComfyUI |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal documentada frente al modelo base es cualitativa: menor ruido, mayor detalle, saturación y contraste superiores.

## Limitaciones y advertencias

- El modelo hereda los sesgos del dataset de entrenamiento del modelo base, no documentados en la model card.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir detalles anatómicos o de texto incorrectos, especialmente en manos, rostros y letras.
- No se especifican los idiomas soportados por el text encoder; el rendimiento con prompts en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo de upscaling recomendado (4x_IllustrationJaNai_V3denoise) es de uso no comercial, lo que puede afectar a pipelines que lo integren.
- El modelo está optimizado para ComfyUI y el formato Diffusers; su uso en otros entornos puede requerir conversión de pesos.
- El tamaño del repositorio (87,7 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No hay métricas objetivas de calidad publicadas, por lo que la evaluación se basa en comparaciones visuales del autor.

## Enlaces

- Hugging Face: https://huggingface.co/easygoing0114/MOSS-Image-SFT_clear
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Guía en inglés: https://www.ai-image-journey.com/2026/10/moss-image-sft-clear.html
- Guía en japonés: https://note.com/ai_image_journey/n/nb242aba2db4b
- Civitai: https://civitai.com/models/3028656/moss-image-sftclear
- Text encoder Qwen3.5-9B: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/text_encoders
- VAE flux2-vae_small: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/vae
- Modelo de upscaling: https://huggingface.co/easygoing0114/AI_upscalers/tree/main
- Comparación de precisión (BF16/Int8/FP8/MXFP8/NVFP4), inglés: https://www.ai-image-journey.com/2026/06/floating-point-precision-speed.html
- Comparación de precisión, japonés: https://note.com/ai_image_journey/n/n99d0ed2f1c1d
- Licencia: https://huggingface.co/easygoing0114/MOSS-Image-SFT_clear/blob/main/LICENSE
