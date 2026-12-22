# data-archetype/dflow_2b

## Resumen

dflow_2b es un modelo indie de generación de imágenes a partir de texto (text-to-image) desarrollado por data-archetype, entrenado desde cero en una única GPU y especializado principalmente en fotografías y arte clásico. Emplea una arquitectura de flow matching con un denoiser de aproximadamente 2.133 millones de parámetros, y utiliza como codificador de texto una porción de T5Gemma 2 270M de Google.

El modelo acepta tanto leyendas convencionales como leyendas de disposición en formato JSON, con un formato cercano al de MOSS-Image (los layouts de MOSS-Image se convierten internamente). El paquete incluye los pesos, el código de inferencia `dflow`, nodos de ComfyUI, workflows de ejemplo y código de referencia para fine-tuning y LoRA.

Su relevancia radica en ser un modelo de difusión/flow matching de tamaño contenido (2B) con licencia Apache 2.0, ejecutable en GPUs de consumo (unos 9 GB de VRAM en bfloat16) y con soporte nativo para ComfyUI, lo que facilita su integración en flujos de trabajo de generación de imágenes en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con denoiser de 2B (detalles en el informe técnico) |
| Parámetros totales | 2.133.866.592 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (pesos de los bloques de imagen en `model_int8.safetensors`); bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el codificador de texto T5Gemma 2 270M se distribuye bajo Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en flow matching, con un denoiser de 2B parámetros entrenado desde cero en una única GPU. El codificador de texto es una parte de T5Gemma 2 270M de Google, incluida en el repositorio bajo los Gemma Terms of Use. El autoencoder, denominado dinac3_96, es propio del autor y se descarga automáticamente en el primer uso.

El entrenamiento se realizó principalmente sobre fotografías y arte clásico. No se dispone de datos concretos sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico del repositorio cubre la arquitectura y el entrenamiento en detalle. La generación se compila con `torch.compile`, lo que añade entre 30 y 45 segundos a la primera imagen.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con leyendas convencionales.
- Generación condicionada por leyendas de disposición en formato JSON, con un formato cercano al de MOSS-Image (conversión interna de layouts de MOSS-Image).
- Especialización en fotografías y arte clásico.
- Soporte de inferencia en int8 opcional para los bloques de imagen.
- Integración con ComfyUI mediante nodos personalizados y workflows de ejemplo incluidos en el navegador de plantillas de ComfyUI.
- Paquete Python de inferencia (`dflow`) con API `DFlowPipeline`.
- Código de referencia para fine-tuning y LoRA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Generación de fotografías sintéticas en local: el modelo está especializado en fotografía y puede ejecutarse en una GPU de consumo con unos 9 GB de VRAM, lo que permite generar retratos, paisajes o escenas de calle sin depender de servicios en la nube.
- Diseño de carteles y composiciones con layout: gracias al soporte de leyendas JSON, se pueden especificar disposiciones de elementos (por ejemplo, un cartel de festival de jazz) y generar la imagen respetando esa estructura.
- Creación de arte clásico y pintura: el entrenamiento sobre arte clásico permite generar paisajes al óleo u obras de estilo pictórico a partir de descripciones textuales.
- Flujos de trabajo en ComfyUI: los nodos y workflows incluidos permiten integrar el modelo en pipelines visuales existentes, arrastrando imágenes de la galería para recuperar el workflow que las generó.
- Fine-tuning y personalización con LoRA: el código de entrenamiento de referencia incluido facilita adaptar el modelo a estilos o dominios concretos con recursos limitados.
- Prototipado rápido de conceptos visuales: con unos 13 segundos por imagen de 832×1216 en una RTX 4090 tras la compilación inicial, es adecuado para iterar sobre ideas visuales en sesiones de diseño.
- Inferencia en Apple Silicon: en un Mac con Apple Silicon y 16 GB o más de memoria, el modelo puede ejecutarse (una imagen de 832×1216 tarda unos minutos en un M5), lo que permite usarlo sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 9 GB libres en bfloat16 para inferencia en GPU NVIDIA.
- GPU recomendadas: NVIDIA con soporte de bfloat16; se cita una RTX 4090 con unos 13 segundos por imagen de 832×1216 tras la compilación inicial (30-45 segundos adicionales la primera vez por `torch.compile`).
- Cabe en GPU de consumo: sí, con aproximadamente 9 GB de VRAM; existe además una variante int8 opcional de los bloques de imagen.
- Apple Silicon: Mac con PyTorch 2.14 o posterior y 16 GB de memoria o más; una imagen de 832×1216 tarda unos minutos en un M5.
- Opciones de despliegue: paquete Python `dflow` (PyTorch 2.13 con CUDA, Python 3.12 o posterior), nodos de ComfyUI; en Windows la compilación en GPU NVIDIA requiere el paquete `triton-windows`.
- Latencia y throughput: aproximadamente 13 segundos por imagen de 832×1216 en RTX 4090 tras la compilación inicial; el primer uso añade 30-45 segundos de compilación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo utiliza T5Gemma 2 270M (Google) como codificador de texto y toma el formato de layouts de MOSS-Image como referencia, pero no se ofrecen cifras comparativas de rendimiento, tamaño o licencia frente a alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dflow_2b | 2.133.866.592 | no disponible | Apache 2.0 | Hugging Face (data-archetype/dflow_2b) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se centró en fotografías y arte clásico, lo que puede limitar la cobertura de otros dominios visuales.
- Riesgo de alucinación: no se documenta; como modelo generativo de imágenes, puede producir detalles inconsistentes con la leyenda, especialmente en layouts JSON complejos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto del codificador de texto.
- Restricciones de licencia: el modelo principal es Apache 2.0, pero el codificador de texto T5Gemma 2 270M incluido se rige por los Gemma Terms of Use, que deben revisarse para uso comercial.
- Caveats para producción: requiere Python 3.12 o posterior, PyTorch 2.13 con CUDA y una GPU NVIDIA con bfloat16; la compilación inicial con `torch.compile` añade latencia en el primer uso; en Windows se necesita `triton-windows`; el autoencoder dinac3_96 se descarga automáticamente en el primer uso; el tamaño del repositorio es de 56.1 GB (puede reducirse excluyendo `assets/*`).
- El modelo fue entrenado desde cero en una única GPU, lo que puede implicar menor calidad o cobertura frente a modelos entrenados a mayor escala; no hay benchmarks publicados que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Codificador de texto T5Gemma 2 270M: https://huggingface.co/google/t5gemma-2-270m-270m
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- MOSS-Image (referencia del formato de layouts): https://github.com/OpenMOSS/MOSS-Image
- Galería de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe técnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de versión: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Guía de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
