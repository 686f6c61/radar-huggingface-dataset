# data-archetype/dflow_2b

## Resumen

dflow_2b es un modelo de generación de texto a imagen de tipo flow-matching desarrollado por data-archetype, entrenado desde cero por un autor independiente en una única GPU y orientado principalmente a fotografía y arte clásico. Con 2.133.866.592 parámetros (aproximadamente 2,1 mil millones) y un denoiser de 2B, se distribuye con su propio código de inferencia en Python (`dflow`), nodos para ComfyUI y un autoencoder propio (`dinac3_96`) que se descarga automáticamente en el primer uso.

El modelo acepta indicaciones de texto convencionales y también indicaciones con disposición JSON (layout captions), con un formato cercano al de MOSS-Image, cuyas disposiciones se convierten internamente. Utiliza como codificador de texto una parte de T5Gemma 2 270M de Google, sujeto a los Gemma Terms of Use, mientras que el resto del paquete se publica bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra que es posible entrenar un modelo de difusión de texto a imagen de calidad razonable en hardware de consumo, con un ecosistema de despliegue completo (ComfyUI, Python, cuantización int8) y una huella de VRAM de unos 8 GB, lo que lo sitúa al alcance de GPUs de gama alta para consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching (denoiser de 2B) con codificador de texto T5Gemma 2 270M y autoencoder propio dinac3_96 |
| Parametros totales | 2.133.866.592 (denoiser de 2B; el codificador de texto se distribuye aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (pesos principales) e int8 (bloques de imagen, `model_int8.safetensors`) |
| Idiomas soportados | No disponible (el modelo card no especifica idiomas; las indicaciones de ejemplo están en inglés) |
| Licencia | Apache 2.0 para el modelo; el codificador de texto T5Gemma 2 270M se rige por los Gemma Terms of Use |
| Formato de pesos | safetensors (`model.safetensors`, `model_int8.safetensors`) |

## Arquitectura y entrenamiento

dflow_2b es un modelo de generación de imagen basado en flow-matching, una formulación de difusión continua que aprende un campo de velocidades para transportar ruido hacia datos. El denoiser tiene 2B parámetros y se acompaña de un autoencoder propio, `dinac3_96`, que codifica y decodifica imágenes. El condicionamiento textual se obtiene de una parte del modelo T5Gemma 2 270M de Google, que se incluye en el repositorio bajo los Gemma Terms of Use.

El entrenamiento se realizó desde cero en una única GPU, principalmente con fotografías y arte clásico, según indica el autor. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo soporta además indicaciones de disposición en JSON, con un formato cercano al de MOSS-Image, lo que permite control espacial de los elementos de la imagen. El paquete incluye código de entrenamiento de referencia para fine-tuning y LoRAs.

## Capacidades

- Generación de imágenes a partir de indicaciones de texto en lenguaje natural (fotografía, arte clásico, retratos, paisajes, escenas urbanas, bodegones).
- Generación condicionada por disposiciones JSON (layout captions), con formato cercano a MOSS-Image y conversión interna de disposiciones de MOSS-Image.
- Inferencia en bfloat16 y opción de inferencia en int8 para los bloques de imagen.
- Integración con ComfyUI mediante nodos propios y flujos de trabajo de ejemplo incluidos en el navegador de plantillas de ComfyUI.
- Paquete de inferencia en Python (`dflow`) con API `DFlowPipeline` y `GenerationSettings`.
- Compilación con `torch.compile` para acelerar la generación (la primera imagen tarda entre 30 y 45 segundos adicionales por la compilación).
- Soporte de fine-tuning y LoRAs mediante el código de entrenamiento de referencia incluido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión de entrada.

## Casos de uso

- Generación de fotografías sintéticas para bancos de imágenes o prototipado visual: el modelo está entrenado principalmente en fotografías y arte clásico, por lo que es adecuado para generar escenas fotorrealistas con indicaciones descriptivas detalladas, como retratos de estudio, paisajes o escenas callejeras.
- Diseño de carteles y composiciones con control espacial: gracias a las indicaciones de disposición JSON, se pueden especificar posiciones y jerarquías de elementos (por ejemplo, un cartel de festival de jazz con título, subtítulo y figura), lo que resulta útil para maquetas publicitarias.
- Integración en flujos de trabajo de ComfyUI para artistas y diseñadores: el repositorio funciona como carpeta de nodos personalizados y los flujos de ejemplo permiten arrastrar una imagen de la galería al lienzo para recuperar el flujo que la generó, facilitando la iteración creativa.
- Prototipado rápido en equipos con GPU de consumo: con unos 8 GB de VRAM y alrededor de 10 segundos por imagen de 832×1216 en una RTX 4090, es viable para iteraciones de diseño en estaciones de trabajo locales.
- Generación de arte clásico y pintura para proyectos editoriales o de ocio: el entrenamiento en arte clásico permite generar paisajes al óleo y escenas pictóricas con indicaciones específicas de estilo.
- Fine-tuning y adaptación con LoRAs para dominios concretos: el código de entrenamiento de referencia incluido permite adaptar el modelo a estilos o temáticas propias, por ejemplo, una marca o un estilo artístico concreto.
- Despliegue en macOS con Apple Silicon para creadores sin GPU NVIDIA: con 16 GB de memoria o más, una imagen de 832×1216 tarda unos 2,5 minutos en un M5, lo que permite usar el modelo en portátiles y equipos de sobremesa Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB de VRAM libres para inferencia en bfloat16 en GPU NVIDIA con soporte de bfloat16.
- GPU recomendadas: RTX 4090 (unos 10 segundos por imagen de 832×1216 tras la compilación inicial); cualquier GPU NVIDIA con soporte de bfloat16 y al menos 8 GB de VRAM.
- Cabe en GPU de consumidor: sí, en GPUs NVIDIA de gama alta para consumidor con 8 GB o más de VRAM; también en Mac con Apple Silicon y 16 GB de memoria o más (unos 2,5 minutos por imagen de 832×1216 en un M5).
- Opciones de despliegue: paquete Python `dflow` (PyTorch 2.13 con CUDA, Python 3.12 o superior), nodos de ComfyUI (instalación como carpeta de nodos personalizados), inferencia int8 opcional con `model_int8.safetensors`. En Windows, la compilación con `torch.compile` en GPU NVIDIA requiere el paquete `triton-windows`.
- Latencia y throughput estimados: la primera imagen tarda entre 30 y 45 segundos adicionales por la compilación con `torch.compile`; después, unos 10 segundos por imagen de 832×1216 en una RTX 4090 y unos 2,5 minutos en un M5.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. A continuación se compara únicamente con base en los datos disponibles de parámetros, licencia y despliegue:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dflow_2b | 2,13 mil millones (denoiser de 2B) | No disponible | No disponible | Apache 2.0 (codificador de texto bajo Gemma Terms of Use) | Hugging Face, ComfyUI, Python |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó principalmente con fotografías y arte clásico, lo que puede sesgar el estilo y el contenido hacia esos dominios y reducir la diversidad en otras temáticas.
- Riesgo de alucinación: como todo modelo generativo de imagen, puede producir detalles inconsistentes, anatomías incorrectas o texto ilegible en las imágenes generadas.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; las indicaciones de ejemplo están en inglés y no hay información sobre el rendimiento en otros idiomas.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero el codificador de texto T5Gemma 2 270M incluido se rige por los Gemma Terms of Use, que deben cumplirse para uso comercial.
- Caveats para producción: el modelo se entrenó en una única GPU por un autor independiente, sin benchmarks publicados; la compilación con `torch.compile` añade entre 30 y 45 segundos a la primera imagen y requiere `triton-windows` en Windows; el autoencoder `dinac3_96` se descarga automáticamente en el primer uso; el repositorio ocupa 55,9 GB, aunque se puede excluir la carpeta `assets/` al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Galería de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe técnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de versión: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Guía de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Codificador de texto T5Gemma 2 270M: https://huggingface.co/google/t5gemma-2-270m-270m
- MOSS-Image (formato de disposiciones): https://github.com/OpenMOSS/MOSS-Image
