# dissembill/mirror-z-image-turbo-mflux-4bit

## Resumen

Z-Image-Turbo-mflux-4bit es una versión cuantizada a 4 bits de los pesos del modelo de generación de imágenes Z-Image-Turbo, desarrollado originalmente por Tongyi Lab (Alibaba). Esta variante ha sido empaquetada por el usuario dissembill para ser compatible con MFLUX, el framework de inferencia en MLX optimizado para Apple Silicon. El modelo base es un transformer de difusión (DiT) de 6.000 millones de parámetros con arquitectura de flujo único (single-stream) que genera imágenes de alta calidad en tan solo 9 pasos de muestreo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de 6B en hardware de consumo Apple (Mac con chip M-series) gracias a la cuantización a 4 bits, que reduce el peso del repositorio a 5,9 GB. El modelo base Z-Image-Turbo se posiciona como uno de los generadores de imágenes open source más rápidos disponibles, compitiendo en eficiencia con alternativas como FLUX.1-schnell o SDXL-Lightning.

Esta variante concreta no es un modelo nuevo, sino una redistribución de pesos cuantizados: hereda las capacidades y limitaciones del modelo original de Tongyi-MAI y añade la capa de compatibilidad con MFLUX. Requiere MFLUX v0.13.0 o superior para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo único, 6B parámetros |
| Parámetros totales | 6.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin contexto de texto extenso documentado) |
| Tipos de cuantización | 4 bits (esta variante); el modelo base admite otras cuantizaciones vía MFLUX |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos; el modelo base no documenta lista de idiomas) |
| Licencia | Apache-2.0 en el repo, aunque la model card indica que hereda la Tongyi Qianwen License del modelo original |
| Formato de pesos | safetensors (cuantizados, compatibles con MFLUX/MLX) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea una arquitectura DiT (Diffusion Transformer) de flujo único con 6.000 millones de parámetros. Esta variante concreta no aporta información sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación), ya que se limita a redistribuir los pesos cuantizados del modelo original. La innovación técnica principal del modelo base es su capacidad de generar imágenes en solo 9 pasos de muestreo, lo que reduce drásticamente el coste computacional frente a modelos de difusión tradicionales que requieren 20-50 pasos.

La cuantización a 4 bits aplicada en esta variante reduce el tamaño del repositorio a 5,9 GB, lo que facilita su ejecución en equipos con memoria unificada limitada. El formato de pesos es safetensors y está diseñado específicamente para el runtime MFLUX sobre MLX, el framework de Apple para cómputo en chips M-series. No se documentan detalles sobre la técnica exacta de cuantización (GPTQ, AWQ, bitsandbytes u otra) ni sobre posibles pérdidas de calidad respecto al modelo original.

## Capacidades

- Generación de imágenes text-to-image de alta calidad en 9 pasos de muestreo.
- Soporte de resolución variable: el ejemplo de la model card usa 1280x720, pero el modelo base admite otras resoluciones.
- Compatibilidad con LoRA: el ejemplo de uso incluye `--lora-paths` y `--lora-scales`, lo que permite aplicar adaptadores de estilo o concepto.
- Control de semilla (`--seed`) para reproducibilidad.
- Ejecución local en Apple Silicon mediante MFLUX y MLX.
- No se documentan capacidades de edición de imagen, inpainting, controlnet ni otras tareas más allá de text-to-image.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).

## Casos de uso

- Generación rápida de ilustraciones conceptuales: con solo 9 pasos y 5,9 GB de pesos, permite iterar sobre ideas visuales en un Mac local sin depender de APIs cloud, ideal para diseñadores que necesitan prototipar.
- Creación de assets para videojuegos indie: la combinación de resolución 1280x720 y la posibilidad de aplicar LoRA permite generar sprites, fondos o concept art con un estilo consistente definido por un adaptador entrenado.
- Automatización de contenido para marketing: integrado en un pipeline local, el modelo puede generar variaciones de imágenes de producto o banners a partir de prompts parametrizados, con control de semilla para reproducibilidad.
- Experimentación con estilos artísticos mediante LoRA: la model card demuestra el uso de un LoRA de color (Technically-Color) con escala 0.5, lo que facilita probar estilos fotográficos o pictóricos sin reentrenar el modelo completo.
- Prototipado de interfaces y mockups: generación rápida de imágenes de referencia para wireframes o presentaciones, ejecutándose en un portátil Apple sin GPU dedicada.
- Investigación en difusión eficiente: al ser una variante cuantizada a 4 bits de un DiT de 6B, sirve para estudiar el impacto de la cuantización en la calidad de generación y en el throughput sobre MLX.
- Educación y demos: su tamaño reducido y su instalación vía `uv tool install mflux` lo hacen adecuado para talleres o demostraciones en vivo sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 6-8 GB de memoria unificada para cargar los pesos de 5,9 GB y ejecutar la inferencia; se recomienda 16 GB o más para resoluciones altas y uso de LoRA.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No está diseñado para GPU NVIDIA/AMD.
- GPU recomendadas: no aplica en el sentido tradicional; el equivalente sería un Mac con chip M-series. Un M1 con 16 GB podría ejecutarlo, aunque con mayor latencia que un M3 Max o M4 Pro.
- ¿Cabe en GPU de consumo? Sí, en el ecosistema Apple; no se documenta soporte para GPUs de consumo NVIDIA (RTX 4090, etc.) en esta variante concreta.
- Opciones de despliegue: MFLUX v0.13.0 o superior (comando `mflux-generate-z-image-turbo`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del chip Apple y de la resolución.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de muestreo | Contexto/Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo (base) | 6B | 9 | Resolución variable (ej. 1280x720) | Tongyi Qianwen License | Hugging Face (Tongyi-MAI) |
| Z-Image-Turbo-mflux-4bit (este) | 6B (cuantizado 4 bits) | 9 | Resolución variable | Apache-2.0 en repo / hereda Tongyi Qianwen | Hugging Face (dissembill) |
| FLUX.1-schnell | 12B | 4 | Resolución variable | Apache-2.0 | Hugging Face (black-forest-labs) |
| SDXL-Lightning | 3.5B (UNet) | 2-8 | 1024x1024 | OpenRAIL++ | Hugging Face (ByteDance) |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa de calidad (FID, CLIP score, etc.). La comparación se limita a parámetros, pasos y licencia.

## Limitaciones y advertencias

- La licencia es ambigua: el repo declara Apache-2.0 en los metadatos, pero la model card afirma que hereda la Tongyi Qianwen License del modelo original. Para uso comercial conviene verificar la licencia del modelo base en el repositorio de Tongyi-MAI.
- Al ser una cuantización a 4 bits, es probable una pérdida de calidad respecto al modelo original de precisión completa; no se documenta el grado de degradación.
- Solo funciona con MFLUX sobre Apple Silicon; no es portable a otros runtimes sin conversión adicional.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, con artefactos anatómicos o texto ilegible, especialmente en prompts complejos.
- Idiomas soportados no documentados; los ejemplos usan inglés, y no hay garantía de buen rendimiento con prompts en castellano u otros idiomas.
- El repositorio tiene pocas descargas (220) y cero likes, lo que sugiere poca validación comunitaria; conviene tratar los pesos con cautela y verificar su integridad.
- No se documenta soporte para ControlNet, inpainting ni edición, lo que limita su uso a generación pura text-to-image.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/dissembill/mirror-z-image-turbo-mflux-4bit
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Licencia del modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/blob/main/LICENSE
- Repositorio MFLUX: https://github.com/filipstrand/mflux
- LoRA de ejemplo (Technically-Color): https://huggingface.co/renderartist/Technically-Color-Z-Image-Turbo
