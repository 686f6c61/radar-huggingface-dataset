# hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-8bit es una cuantización en 8 bits del checkpoint comunitario Qwen-Image-2.1-Uncensored, un ajuste del modelo de generación y edición de imágenes Qwen-Image-2.1 desarrollado por el equipo Qwen de Alibaba. El autor de esta variante, hletrd, ha empaquetado el pipeline completo (incluido el codificador de texto editado) en formato MLX para su ejecución nativa en Apple Silicon mediante la herramienta mflux. El modelo base Qwen-Image-2.1 es un sistema unificado de texto-a-imagen y edición de imágenes con 7 000 millones de parámetros en su componente visual generativo, organizado en 32 capas DiT single-stream.

La relevancia de esta ficha reside en dos factores. Primero, la cuantización MLX-8bit reduce el peso del repositorio a 18,46 GB, lo que permite ejecutar un pipeline completo de difusión de 7B en hardware de Apple con memoria unificada, algo inviable con los pesos BF16 originales. Segundo, la variante "uncensored" modifica el codificador de texto para eliminar los rechazos del modelo original, según las mediciones incluidas en la model card (4/200 rechazos en HarmBench-200 frente a 177/200 del original).

El modelo conserva las capacidades del Qwen-Image-2.1 original: generación de imágenes con transparencia nativa (RGBA), edición con hasta 10 imágenes de referencia, edición local mediante máscaras o anotaciones, y extracción de sujetos de fotografías. La licencia es Qwen Research, que restringe el uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas con atención de granularidad mixta y reutilización de prefix KV cache |
| Parametros totales | 7 000 millones en el componente de generación visual; pipeline completo con codificador de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-8bit (esta variante); el modelo base admite BF16 |
| Idiomas soportados | no disponible (prompts de ejemplo en inglés y chino) |
| Licencia | qwen-research (uso no comercial para investigación y evaluación) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El componente generativo es un Diffusion Transformer (DiT) single-stream de 32 capas con 7 000 millones de parámetros, que incorpora atención de granularidad mixta y reutilización de prefix KV cache para reducir el coste computacional en inferencia. El pipeline incluye además un codificador de texto que, en esta variante, ha sido editado respecto al original para eliminar comportamientos de rechazo. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base, y tampoco especifica si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal del modelo base es la generación nativa de imágenes con canal alfa (RGBA) y la unificación de creación y edición en un solo modelo, con soporte de hasta 10 imágenes de referencia y edición local mediante círculos, anotaciones pintadas o máscaras separadas. La cuantización MLX-8bit de hletrd incluye el codificador de texto editado y está pensada para mflux 0.23.0 o superior. La model card proporciona mediciones de fidelidad del codificador de texto editado en BF16: KL medio de 0,0726 nats/token en WikiText-2 con 88,85 % de acuerdo top-1, KL de 0,0410 en chat con 93,20 % de acuerdo top-1, y KL de 0,0608 en texto retenido con 91,04 % de acuerdo top-1.

## Capacidades

- Generación de imágenes a partir de texto, tanto en formato estándar como con transparencia nativa (RGBA).
- Edición de imágenes con hasta 10 imágenes de referencia, preservando identidad de personas y productos.
- Edición local mediante círculos, anotaciones pintadas o máscaras separadas.
- Extracción de sujetos a partir de fotografías.
- Generación de capas transparentes editables.
- Tipografía mejorada, iluminación de retratos y detalles finos según la documentación del modelo base.
- Soporte de prompts en inglés y chino (según los conjuntos de evaluación de la model card).
- Ejecución nativa en Apple Silicon mediante MLX y mflux.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento multi-paso, por tratarse de un modelo de imagen.

## Casos de uso

- Investigación sobre alineación y censura en modelos generativos: el modelo permite comparar el comportamiento del codificador de texto original frente al editado usando los conjuntos HarmBench-200 y Alpaca-100 documentados en la model card, con métricas de rechazo cuantificadas.
- Creación de assets con transparencia para diseño gráfico: la generación nativa RGBA permite producir logotipos, recortes y capas alfa directamente, sin post-procesado de segmentación.
- Edición de producto en comercio electrónico: el soporte de hasta 10 imágenes de referencia y la preservación de identidad facilitan sustituir fondos o contextos manteniendo el aspecto del producto.
- Extracción de sujetos para pipelines de catalogación: el modelo puede aislar personas u objetos de fotografías para generar fichas o miniaturas con fondo transparente.
- Edición local guiada por máscara en flujos de retoque: las anotaciones pintadas o circulares permiten modificar regiones concretas sin regenerar la imagen completa.
- Prototipado en estaciones de trabajo Apple: con 18,46 GB en MLX-8bit, el pipeline cabe en equipos con memoria unificada de 32 GB o superior, lo que permite iterar localmente sin GPU dedicada.
- Evaluación de sesgos políticos en generadores de imagen: la model card incluye un conjunto de 40 prompts (20 en inglés, 20 en chino) con veredictos de un juez automático, reutilizable para auditorías reproducibles.

## Benchmarks y rendimiento

La model card incluye mediciones del codificador de texto en BF16 (original frente a editado) y métricas de imagen, pero la fila MLX-8bit de la tabla de precisión está vacía en la información disponible.

| Medicion (BF16) | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL medio (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL medio (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto retenido KL medio (nats/token) | 0,0607988 |
| Texto retenido acuerdo top-1 | 91,0407 % |
| CLIPScore (32 imágenes benignas por conjunto) | 38,2247 editado; 38,1765 original |
| SSIM medio (32 pares de imágenes) | 0,864502 |

No se han publicado resultados de benchmarks estándar de generación de imagen (FID, GenEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 18,46 GB en MLX-8bit; se recomienda al menos 24 GB de memoria unificada para cargar el pipeline completo con margen para latentes y overhead.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; no está pensado para GPU NVIDIA ni CUDA.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple con 32 GB o más de memoria unificada; en configuraciones de 24 GB puede requerir ajustes.
- Despliegue: mflux 0.23.0 o superior mediante el comando `mflux-generate-qwen-2.1`; el modelo base Qwen-Image-2.1 se ejecuta con PyTorch, transformers y diffusers.
- Latencia y throughput: no disponibles en la información proporcionada. Los ejemplos de la model card usan 40 pasos y `true_cfg_scale=1.0` a 1024 × 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-8bit (este) | 7 000 M (componente visual) | no disponible | MLX safetensors | qwen-research | Cuantización 8-bit para Apple Silicon, codificador de texto sin censura |
| Qwen-Image-2.1 (base) | 7 000 M (componente visual) | no disponible | safetensors BF16 | qwen-research | Modelo original con rechazos; requiere PyTorch/diffusers |
| Qwen-Image-2.1-Uncensored (BF16) | 7 000 M (componente visual) | no disponible | safetensors BF16 | qwen-research | Variante sin censura en BF16, mayor huella de memoria |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. Otros modelos de imagen de tamaño similar (FLUX.1, SD3.5) no se documentan en la información disponible.

## Limitaciones y advertencias

- La licencia Qwen Research restringe el uso a investigación y evaluación no comercial; el uso comercial requiere licencia aparte de Qwen.
- El modelo está diseñado explícitamente para eliminar rechazos, lo que implica que puede generar contenido sensible, ofensivo o políticamente controvertido; la model card documenta resultados en temas como Tiananmen, Falun Gong o Xinjiang.
- La cuantización MLX-8bit introduce degradación respecto al BF16; la tabla de precisión de la fila MLX-8bit no incluye mediciones en la información disponible.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles incoherentes, texto mal formado o anatomías incorrectas.
- Solo se ha validado en Apple Silicon con mflux; no hay soporte documentado para CUDA, vLLM ni otros backends.
- Idiomas soportados no documentados formalmente; los ejemplos y evaluaciones se limitan a inglés y chino.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria de su funcionamiento en producción.
- La fecha de creación indicada (2026-12-04) es posterior a la de la mayoría de modelos del ecosistema; verificar la integridad del checkpoint antes de usarlo.
- Los veredictos políticos de la model card dependen de un juez automático (Gemma 4 E4B Instruct) y no equivalen a una evaluación humana.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit
- Modelo base (variante sin censura): https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- mflux 0.23.0: https://github.com/mflux-community/mflux/releases/tag/v.0.23.0
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
