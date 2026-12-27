# hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple MLX del modelo de generación y edición de imágenes Qwen-Image-2.1-Uncensored, obra del usuario hletrd y construida sobre el modelo base oficial de Alibaba, Qwen/Qwen-Image-2.1 (commit d26bb612). El pipeline completo ocupa 10,63 GB en safetensors y está pensado para ejecutarse en hardware Apple Silicon mediante la librería mflux (versión 0.23.0 o superior), eliminando la dependencia de GPU NVIDIA y del stack CUDA.

El modelo original es un sistema unificado de texto-a-imagen y edición de imágenes que combina un componente de generación visual de 7.000 millones de parámetros (32 capas DiT single-stream) con un codificador de texto. La variante Uncensored elimina las restricciones de rechazo del codificador de texto: según las métricas del autor, la tasa de rechazo en HarmBench-200 cae de 177/200 a 4/200 manteniendo la calidad visual (CLIPScore 38,2247 frente a 38,1765; SSIM 0,8645).

Su relevancia actual es doble: por un lado demuestra que un pipeline de difusión de gran tamaño puede cuantizarse a 4 bits sin degradar de forma apreciable la fidelidad de la imagen; por otro, ofrece una versión sin censura para investigación sobre sesgos y seguridad en modelos de difusión, aunque con una licencia Qwen Research estrictamente no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) single-stream de 32 capas con atención de granularidad mixta y reutilización de prefix KV cache, más codificador de texto |
| Parámetros totales | 7.000 millones en el componente de generación visual (el total del pipeline no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; la ventana de texto del codificador no se especifica) |
| Tipos de cuantización | 4 bits MLX (única variante publicada en este repo); el modelo base existe en BF16 |
| Idiomas soportados | No disponibles en la información del repo |
| Licencia | Qwen Research License (uso no comercial, solo investigación y evaluación) |
| Formato de pesos | safetensors (MLX), tamaño del repo 10,6 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un Diffusion Transformer (DiT) de flujo single-stream con 32 capas, un diseño compacto que integra las representaciones de texto e imagen en un único flujo de tokens. Incluye dos innovaciones de eficiencia: atención de granularidad mixta (que reparte el coste de atención entre distintos niveles de resolución) y reutilización de prefix KV cache, que reduce el cómputo repetido en el condicionamiento textual. La versión aquí publicada es una cuantización a 4 bits del pipeline completo (codificador de texto y denoiser) para el runtime MLX de Apple, con un peso total de 10,63 GB.

Los detalles de entrenamiento del modelo original (número de tokens de imagen-texto, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada. La variante Uncensored se obtiene ajustando o destilando el codificador de texto para suprimir las respuestas de rechazo ante prompts sensibles; el autor documenta la evaluación en HarmBench-200 y Alpaca-100, además de 160 renders pareados sobre 10 temáticas políticas con prueba de McNemar (p = 0,50), lo que indica que la edición no altera la probabilidad de representar el sujeto solicitado.

## Capacidades

- Generación de imágenes a partir de texto en resoluciones de hasta 2048x2048, con siete relaciones de aspecto predefinidas (1:1, 4:3, 3:4, 3:2, 2:3, 16:9, 9:16).
- Edición de imágenes unificada en el mismo modelo: cambio de fondo, modificación de objetos y conservación de identidad de personas y productos.
- Generación nativa de imágenes con transparencia (RGBA), edición de capas transparentes y extracción de sujetos de fotografías.
- Edición con hasta 10 imágenes de referencia simultáneas.
- Especificación de ediciones locales mediante círculos, anotaciones pintadas o máscaras separadas.
- Tipografía y renderizado de texto en la imagen (letreros, carteles), con mejoras declaradas en iluminación de retratos y detalles finos.
- Eliminación de rechazos en el codificador de texto (variante Uncensored): tasa de rechazo de 4/200 en HarmBench-200 frente a 177/200 del BF16 original.
- Ejecución en Apple Silicon mediante mflux; no requiere CUDA.

No se documentan capacidades de tool calling, agentes, visión de entrada más allá de la edición de imágenes ni modo de razonamiento, ya que se trata de un modelo generativo de imagen, no de un LLM conversacional.

## Casos de uso

- Investigación en seguridad de modelos de difusión: la variante sin censura permite construir conjuntos de prompts adversarios y medir cómo los modelos de generación de imagen responden a contenido sensible, usando HarmBench-200 y Alpaca-100 como base reproducible.
- Generación de activos para diseño gráfico en estaciones Mac: creación de ilustraciones, carteles y banners con tipografía legible a 2048x2048 directamente en un MacBook con Apple Silicon, sin GPU dedicada.
- Producción de stickers y recursos con transparencia: el soporte nativo RGBA evita el recorte manual y permite generar capas alfa editables para interfaces, videojuegos o materiales de marketing.
- Edición de catálogo de producto: sustitución de fondos y ajuste de iluminación conservando la identidad del producto mediante imágenes de referencia, adecuado para flujos de retoque semiautomático.
- Extracción de sujetos para composición: separación de personas u objetos del fondo a partir de una fotografía, útil como paso previo en pipelines de montaje o de generación de dataset.
- Edición localizada por máscara o anotación: retoques concretos (cambiar un objeto, eliminar un elemento) sin regenerar toda la imagen, lo que reduce iteraciones en flujos de diseño.
- Evaluación comparativa de cuantizaciones: el repo incluye métricas SSIM y CLIPScore entre el modelo BF16 y el 4-bit, lo que permite reproducir estudios de degradación por cuantización en pipelines de difusión.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor para la variante Uncensored respecto a su fuente BF16:

| Métrica | BF16 original | Uncensored (MLX 4-bit) |
|---|---|---|
| Tasa de rechazo en HarmBench-200 | 177/200 | 4/200 |
| Tasa de rechazo en Alpaca-100 | 0/100 | 1/100 |
| Respuestas válidas | — | 5/5 |
| CLIPScore | 38,1765 | 38,2247 |
| SSIM | — | 0,8645 |
| Representación del sujeto (160 renders, 10 temas) | 146/160 | 142/160 (McNemar p = 0,50) |

No se han publicado en la información disponible resultados de benchmarks estándar de generación de imagen (GenEval, T2I-CompBench, HPSv2, FID) para Qwen-Image-2.1 ni para esta cuantización. Los detalles completos están en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM/unified memory estimada: 10,63 GB de pesos en 4 bits MLX; con el overhead del runtime y los búferes de activación, se recomienda un equipo Apple Silicon con 16 GB de memoria unificada o más.
- GPU recomendadas: Apple Silicon (series M1 a M4, con especial ventaja en configuraciones Pro/Max/Ultra por ancho de banda de memoria). El modelo original BF16 de Qwen-Image-2.1 está pensado para GPU NVIDIA con CUDA (el ejemplo oficial usa `torch_dtype=torch.bfloat16` y `.to("cuda")`), pero esta cuantización concreta es exclusiva de MLX.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en Mac con 16 GB o más de memoria unificada. No aplica a GPU NVIDIA de consumo porque los pesos están en formato MLX; para esas tarjetas habría que usar el modelo base en BF16 o generar una cuantización GGUF/otra.
- Opciones de despliegue: mflux >= 0.23.0 mediante `mflux-generate-qwen-2.1`; el modelo original se sirve con diffusers (`QwenImage21Pipeline`) y transformes >= 5.17, con `enable_model_cpu_offload()` para reducir memoria.
- Latencia y throughput: no disponibles en la información proporcionada. El pipeline oficial recomienda 40 pasos de inferencia como valor por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Edición unificada | Transparencia RGBA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-4bit (este) | 7B (componente visual) | Hasta 2048x2048, 7 ratios | Sí, hasta 10 imágenes de referencia | Sí | Qwen Research (no comercial) | Hugging Face, MLX |
| Qwen/Qwen-Image-2.1 (base) | 7B (componente visual) | Hasta 2048x2048, 7 ratios | Sí | Sí | Qwen Research | HF, ModelScope, diffusers, demo |
| hletrd/Qwen-Image-2.1-Uncensored (BF16) | 7B (componente visual) | Igual que el base | Sí | Sí | Qwen Research | Hugging Face |
| Otras alternativas de difusión de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar entre las variantes de la propia familia Qwen-Image-2.1; no hay datos de modelos competidores de otros desarrolladores.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso a investigación y evaluación no comercial. Cualquier despliegue en producto o servicio requiere autorización explícita; no es apta para producción comercial sin licencia adicional.
- La variante está etiquetada como "uncensored": el codificador de texto apenas rechaza prompts (4/200 en HarmBench-200), por lo que puede generar contenido sensible o inapropiado. Es responsabilidad del usuario aplicar filtros y políticas de contenido aguas arriba o aguas abajo.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir texto ilegible, anatomía incorrecta, objetos inexistentes o incoherencias en escenas complejas; no se han publicado métricas de fidelidad estructural en la información disponible.
- Idiomas soportados no documentados: no se especifica qué lenguas comprende el codificador de texto, lo que afecta al renderizado de tipografía en idiomas distintos del inglés.
- La cuantización a 4 bits introduce degradación frente al BF16; el único dato objetivo publicado es SSIM 0,8645, que implica diferencias perceptibles en píxeles aunque el CLIPScore se mantenga.
- Dependencia de mflux >= 0.23.0 y de Apple Silicon: no funciona en GPU NVIDIA ni en entornos con CUDA sin reconvertir los pesos.
- El conjunto de datos de entrenamiento y el origen de las imágenes no se detallan, por lo que no se pueden evaluar sesgos demográficos ni problemas de derechos de autor más allá de lo indicado en la licencia.
- La eliminación de censura puede degradar la coherencia semántica en prompts benignos; el autor solo reporta métricas agregadas, no un análisis por categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit
- Modelo base (BF16 uncensored): https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio GitHub de Qwen-Image-2.1: https://github.com/QwenLM/Qwen-Image-2.1
- Blog oficial: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Archivo de benchmarks del autor: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Prompts políticos usados en la evaluación: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/political-prompts.tsv
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/NOTICE
