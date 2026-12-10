# allanho8098/Kandinsky-ImageSR-2.0-Diffusers

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imagen desarrollado por KandinskyLab (Sber). Se trata de un transformer de difusión de flujo (flow matching) que recibe una imagen de entrada y la mejora a su resolución original (×1) o la reescala ×2 o ×4 en un único paso de flujo. El modelo no genera imágenes desde cero: su tarea es la restauración y el reescalado de imágenes existentes, sintetizando detalle plausible donde la información original se ha perdido.

El repositorio `allanho8098/Kandinsky-ImageSR-2.0-Diffusers` es una conversión no oficial al formato nativo de Diffusers. Según el autor, los pesos son idénticos a los del modelo original `kandinskylab/Kandinsky-ImageSR-2.0`; solo cambian los ficheros de configuración, lo que permite cargarlo mediante `ModularPipeline`. El modelo cuenta con aproximadamente 3.958 millones de parámetros (3,96 B) y un repositorio de 8,1 GB en safetensors.

Su relevancia práctica reside en la combinación de tres factores: un único paso de inferencia (frente a los pipelines de difusión iterativos), un control explícito del equilibrio entre fidelidad y creatividad mediante un parámetro continuo (niveles 0–8), y una licencia MIT que facilita el uso comercial. Está pensado para flujos de restauración fotográfica, reescalado de material de archivo y mejora de imágenes de baja resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con flow matching (un solo paso de flujo) |
| Parametros totales | 3.958.950.976 (~3,96 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF Q8_0 (variante oficial separada); bfloat16 en el ejemplo de uso |
| Idiomas soportados | No disponible (no aplica; el texto en imagen se trata como píxeles) |
| Licencia | MIT (VAE incluido bajo Apache-2.0, procedente de FLUX.1-schnell) |
| Formato de pesos | safetensors (Diffusers); GGUF Q8_0 en repo aparte |
| Factores de escala | ×1, ×2, ×4 |
| Niveles de creatividad | 0–8 (nivel 4 por defecto) |
| Espacio de color de entrada | sRGB |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión basado en flow matching que opera en un único paso de flujo: en lugar de iterar un proceso de denoising como los pipelines de difusión clásicos, transforma directamente la imagen de entrada de baja resolución en la salida de alta resolución. El pipeline se compone de un transformer (`KandinskyImageSRTransformer3DModel`), un VAE heredado de la release Apache-2.0 de `black-forest-labs/FLUX.1-schnell` y los componentes de preprocesado y postprocesado propios del formato `ModularPipeline` de Diffusers.

El control de fidelidad se ejerce mediante un parámetro continuo `t` (etiquetado como "creatividad") con rangos distintos según el factor de escala: 0,005–0,118 para ×1 (0,05 por defecto), 0,07–0,30 para ×2 (0,15 por defecto) y 0,17–0,38 para ×4 (0,244 por defecto). Los valores bajos priorizan la preservación de detalles finos y texto; los altos permiten sintetizar más detalle donde la imagen original carece de información. No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Superresolución de imagen con factores ×1, ×2 y ×4 en un único paso de flujo.
- Mejora a resolución original (×1) sin reescalado, útil para restauración y limpieza de artefactos.
- Control continuo del equilibrio fidelidad/creatividad mediante el parámetro `t` (niveles 0–8).
- Preservación de texto fino y detalles con niveles de creatividad bajos.
- Síntesis de detalle plausible en zonas con información perdida con niveles altos.
- Tratamiento de la entrada como sRGB, con preprocesado y postprocesado integrados en el pipeline.
- Carga cuantizada en GGUF Q8_0 mediante `from_single_file` y sustitución con `update_components`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de imagen.

## Casos de uso

- Restauración de fotografía de archivo: aplicar el modo ×1 con creatividad baja (t ≈ 0,05) para eliminar artefactos de compresión y ruido sin alterar la estructura de la imagen original.
- Reescalado ×2 de material de prensa o catálogo: con t ≈ 0,15 se obtiene una imagen al doble de resolución manteniendo la fidelidad de bordes y texturas, adecuada para impresión a tamaño moderado.
- Ampliación ×4 de miniaturas o capturas de baja resolución: con t ≈ 0,244 el modelo sintetiza detalle plausible en zonas sin información, útil para portfolios y presentaciones.
- Mejora de fotogramas de vídeo de baja calidad: al requerir un único paso de flujo, el coste por fotograma es menor que en pipelines iterativos, lo que facilita el procesado por lotes.
- Recuperación de texto en documentos escaneados: los niveles de creatividad bajos están diseñados para preservar caracteres finos, lo que permite mejorar legibilidad antes de un OCR.
- Preparación de datasets de visión por computador: reescalar imágenes de entrenamiento a resoluciones mayores con control de fidelidad para evitar introducir artefactos que sesguen el entrenamiento.
- Integración en pipelines de Diffusers: al usar `ModularPipeline` y safetensors, se puede encadenar con otros componentes del ecosistema y desplegar en servicios de inferencia basados en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 3,96 B parámetros en bfloat16, los pesos ocupan aproximadamente 7,9 GB; hay que sumar el VAE y las activaciones, por lo que se recomienda un mínimo de 12–16 GB de VRAM para inferencia cómoda.
- La variante GGUF Q8_0 reduce el peso del transformer a aproximadamente 4 GB, lo que permite ajustar más el consumo de memoria.
- GPU recomendadas: A100 (40/80 GB) o H100 para lotes grandes y alta resolución; RTX 4090 (24 GB) para uso individual con margen; RTX 3090 (24 GB) como alternativa.
- En GPUs de consumo de 16 GB (RTX 4080, 4070 Ti Super) es viable con bfloat16 y lotes pequeños; en 12 GB (RTX 4070) puede requerir la variante Q8_0 o procesar por teselas.
- Opciones de despliegue: Diffusers (`ModularPipeline`) es la vía documentada; la variante GGUF sugiere soporte de herramientas compatibles con GGUF, aunque la información disponible no detalla un runtime concreto más allá de la carga vía Diffusers.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un único paso de flujo, se espera un coste por imagen inferior al de pipelines de difusión iterativos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Escalas | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | ~3,96 B | ×1, ×2, ×4 | 1 (flow matching) | MIT | Hugging Face (Diffusers, GGUF) |
| Real-ESRGAN | No disponible | ×2, ×4 | 1 (GAN) | BSD-3-Clause | GitHub, pesos públicos |
| SwinIR | No disponible | ×2, ×3, ×4 | 1 (regresión) | Apache-2.0 | GitHub, pesos públicos |
| Stable Diffusion upscale (pipeline) | ~1 B (UNet) | ×2, ×4 | Múltiples (iterativo) | CreativeML OpenRAIL-M | Hugging Face |

La comparación con Real-ESRGAN y SwinIR es cualitativa: la información disponible no incluye métricas (PSNR, SSIM, LPIPS) que permitan una comparación cuantitativa. La ventaja diferencial de Kandinsky ImageSR 2.0 es el control continuo de creatividad y la licencia MIT; su desventaja es el mayor tamaño de parámetros frente a los modelos GAN y de regresión clásicos.

## Limitaciones y advertencias

- Es un repositorio no oficial: los pesos son los del modelo original, pero la conversión a Diffusers la mantiene un tercero (`allanho8098`) con 0 descargas y 0 likes, por lo que no hay validación comunitaria de la conversión.
- Riesgo de alucinación visual: con niveles de creatividad altos el modelo puede inventar detalle que no existe en la imagen original, inaceptable en contextos forenses o documentales.
- El texto fino puede degradarse si se usan niveles de creatividad altos; hay que bajar `t` para preservarlo.
- No se han publicado datos sobre sesgos del dataset de entrenamiento; es esperable un sesgo hacia las distribuciones de imágenes usadas en el entrenamiento (rostros, paisajes, fotografía de consumo).
- La licencia MIT del modelo no cubre el VAE incluido, que procede de FLUX.1-schnell y está bajo Apache-2.0; hay que respetar ambas licencias en uso comercial.
- La entrada se trata como sRGB; imágenes en otros espacios de color o con perfiles ICC no estándar pueden requerir conversión previa.
- No hay información sobre idiomas ni sobre el comportamiento con texto en alfabetos no latinos.
- El modelo no genera imágenes desde cero ni acepta prompts de texto: no debe confundirse con un modelo texto-a-imagen.

## Enlaces

- Repositorio Hugging Face (conversión Diffusers): https://huggingface.co/allanho8098/Kandinsky-ImageSR-2.0-Diffusers
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
