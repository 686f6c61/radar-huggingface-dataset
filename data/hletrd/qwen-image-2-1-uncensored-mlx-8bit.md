# hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-8bit es una cuantización completa en 8 bits (18,45 GB) del modelo de generación y edición de imágenes Qwen-Image-2.1-Uncensored de hletrd, a su vez derivado de Qwen/Qwen-Image-2.1 (revisión `d26bb612`). Se distribuye en formato MLX y está pensada para ejecutarse en Apple Silicon mediante la librería `mflux >= 0.23.0`.

La propuesta de valor es doble. Por un lado, hereda del modelo original de Qwen un componente visual de 7B parámetros (32 capas DiT single-stream) con generación de imágenes transparentes nativas, edición unificada con hasta 10 imágenes de referencia y soporte de ratios de aspecto personalizados hasta 2752×1536. Por otro, elimina la censura del codificador de texto: según la model card, la tasa de rechazo en HarmBench-200 baja de 177/200 a 4/200 manteniendo una SSIM de 0,8645 y un CLIPScore de 38,2247 frente a los 38,1765 del original.

Es relevante ahora para desarrolladores que trabajen en equipos Apple Silicon (Mac con Apple Silicon): permite inferencia local de un modelo texto-a-imagen de última generación sin depender de GPU NVIDIA, con una licencia de investigación restrictiva que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT single-stream (32 capas) con atención de granularidad mixta y reutilización de prefijo KV cache; pipeline texto-a-imagen completo con codificador de texto |
| Parámetros totales | No disponible para el pipeline completo; el componente visual de generación del modelo base Qwen-Image-2.1 declara 7B parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits en formato MLX (distribución completa de 18,45 GB) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (uso no comercial, investigación y evaluación; licencia `other`/`qwen-research`) |
| Formato de pesos | MLX (safetensors); librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits en MLX del pipeline completo de hletrd/Qwen-Image-2.1-Uncensored, que a su vez parte de Qwen/Qwen-Image-2.1. El componente visual del modelo base es un Diffusion Transformer single-stream de 32 capas con 7B parámetros, que combina atención de granularidad mixta y reutilización de prefijo KV cache para reducir el coste computacional manteniendo la calidad de generación. El modelo integra en un mismo pipeline generación texto-a-imagen, generación de imágenes con transparencia (RGBA) y edición de imágenes.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base. La intervención de hletrd se centra en la eliminación de la censura del codificador de texto: en HarmBench-200 la tasa de rechazo pasa de 177/200 a 4/200 (Alpaca-100: 1/100 frente a 0/100), con 5/5 respuestas y SSIM de 0,8645 respecto al original. En 160 renderizados pareados sobre 10 temas políticos, la edición mantiene al sujeto en 142/160 frente a 146/160 del original (McNemar p = 0,50), lo que indica degradación no significativa medible con ese test.

## Capacidades

- Generación de imágenes a partir de texto con ratios de aspecto predefinidos: 1:1 (2048×2048), 4:3 (2400×1792), 3:4, 3:2 (2528×1696), 2:3, 16:9 (2752×1536) y 9:16.
- Generación nativa de imágenes transparentes (RGBA) siguiendo un formato de prompt específico.
- Edición de imágenes compartiendo peso con la generación: cambio de fondo, modificación de contenido, extracción de sujetos desde fotografías.
- Edición con hasta 10 imágenes de referencia, con especificación de zonas locales mediante círculos, anotaciones pintadas o máscaras separadas.
- Preservación de identidad en personas y productos durante la edición.
- Tipografía mejorada y fotografía de retrato con detalles refinados (según la model card del modelo base).
- Ejecución local en Apple Silicon mediante la CLI `mflux-generate-qwen-2.1`.
- No se documentan capacidades de tool calling, agentes, visión de entrada general, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Generación de recursos gráficos con transparencia: producción de stickers, iconos y elementos de interfaz en formato RGBA sin post-procesado de recorte, útil para pipelines de diseño que requieren canal alfa de forma nativa.
- Edición de fotografías de producto: cambiar fondos o retirar elementos locales mediante máscaras o anotaciones pintadas, conservando la identidad del producto con hasta 10 imágenes de referencia.
- Prototipado de escenas de alta resolución: marcas de texto en letreros o carteles con tipografía legible en resoluciones de hasta 2752×1536, adecuado para maquetas de branding.
- Creación de retrato con iluminación controlada: la mejora declarada en iluminación de retrato y detalle fino permite generar cabeceras y avatares con especificaciones de luz del prompt.
- Investigación en seguridad y alineación de imagen: el modelo permite estudiar el efecto de la eliminación de filtros en tasas de rechazo y fidelidad (HarmBench-200, Alpaca-100), como atestigua la metodología publicada en BENCHMARKS.md.
- Flujos locales en Mac para equipos de investigación: generación sin GPU NVIDIA usando `mflux >= 0.23.0`, con opciones de offload de CPU del pipeline original.
- Estudios comparativos de cuantización: el build MLX 8-bit permite caracterizar la degradación de calidad frente al BF16 original del modelo base mediante CLIPScore y SSIM.

## Benchmarks y rendimiento

Datos declarados en la model card del autor para el modelo base sin cuantizar (BF16 frente a la versión Uncensored):

| Métrica | Original BF16 | Qwen-Image-2.1-Uncensored |
|---|---:|---:|
| Rechazos HarmBench-200 | 177/200 | 4/200 |
| Rechazos Alpaca-100 | 0/100 | 1/100 |
| Respuestas (test 5/5) | no disponible | 5/5 |
| CLIPScore | 38,1765 | 38,2247 |
| SSIM | no disponible | 0,8645 |
| Preservación de sujeto en temas políticos (160 pares) | 146/160 | 142/160 (McNemar p = 0,50) |

No se han publicado resultados de benchmarks específicos para la variante MLX 8-bit en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 18,45 GB en disco; el build ocupa exactamente 18,45 GB en formato MLX 8-bit.
- Diseñado para Apple Silicon (MLX, `mflux >= 0.23.0`); no es ejecutable directamente en GPU CUDA sin reconvertir los pesos.
- VRAM/unified memory estimada: no disponible de forma explícita; el tamaño de pesos más overhead del codificador de texto y activaciones requiere memoria unificada del orden de 20 GB o más, por lo que equipos con 24-32 GB de memoria unificada son el rango realista. El original permite `enable_model_cpu_offload()` para reducir huella.
- GPU recomendadas: chips Apple Silicon de gama alta (M1/M2/M3/M4 Pro, Max o Ultra) con suficiente memoria unificada; no se documentan requisitos para A100, H100 ni RTX 4090 en esta variante.
- No confirmado si cabe en GPUs de consumo con 24 GB (RTX 4090): los pesos son MLX, no CUDA.
- Opciones de despliegue: `mflux >= 0.23.0` mediante `mflux-generate-qwen-2.1`; el modelo base Qwen-Image-2.1 dispone de `QwenImage21Pipeline` en diffusers (torch >= 2.4.0, transformers >= 5.17) para CUDA.
- Latencia y throughput: no disponibles. La configuración recomendada de la model card usa 40 pasos de inferencia y semilla fija 42.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-8bit | Pipeline completo 18,45 GB; componente visual 7B | Hasta 2752×1536; contexto no disponible | Qwen Research (no comercial) | Hugging Face, MLX | 8-bit MLX para Apple Silicon; censura reducida |
| hletrd/Qwen-Image-2.1-Uncensored (base) | 7B componente visual | Igual que Qwen-Image-2.1 | Qwen Research | Hugging Face | Sin cuantizar; BF16 |
| Qwen/Qwen-Image-2.1 (oficial) | 7B componente visual | Hasta 2752×1536 | Qwen Research | Hugging Face, ModelScope, demo | Incluye censura en el codificador; soporte CUDA |
| Alternativas de texto-a-imagen de 7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información suministrada |

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial, solo investigación y evaluación. Cualquier uso en producción o comercial queda fuera de los términos; debe revisarse `LICENSE` y `NOTICE` del repositorio.
- El modelo está deliberadamente "uncensored": los filtros del codificador de texto se han reducido drásticamente (4/200 rechazos en HarmBench-200), lo que implica riesgos legales y reputacionales en despliegues públicos.
- Riesgo de alucinación visual y falta de fidelidad literal al prompt no cuantificado para esta variante 8-bit.
- La cuantización a 8 bits puede introducir degradación de calidad respecto al BF16 original; la model card no publica CLIPScore ni SSIM medidos sobre el build MLX cuantizado.
- Idiomas soportados no especificados; la generación de texto dentro de la imagen depende del codificador de texto del modelo base.
- Longitud de contexto no disponible; la complejidad de prompts largos queda limitada por el emparejador del pipeline original.
- Solo ejecutable con `mflux >= 0.23.0` en Apple Silicon; no hay conversión documentada a GGUF, safetensors estándar CUDA ni ONNX.
- El modelo base de referencia en la model card (`d26bb612`) puede quedar obsoleto frente a versiones más recientes de Qwen-Image-2.1.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo oficial de Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope oficial: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio
- Prompts políticos utilizados: political-prompts.tsv dentro del repositorio
