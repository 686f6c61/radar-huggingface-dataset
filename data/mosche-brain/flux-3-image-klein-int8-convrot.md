# mosche-brain/FLUX.3-image-klein-int8-convrot

## Resumen

FLUX.3 Image Klein INT8-ConvRot es una cuantización de los pesos del modelo de difusión (DiT, Diffusion Transformer) de FLUX 3 Image Klein, desarrollado originalmente por Black Forest Labs. La versión publicada por el usuario mosche-brain convierte los pesos a INT8 con escalas F32 por canal y los pre-rota mediante una transformada de Walsh-Hadamard radix-4 block-diagonal (H_256), una técnica de rotación ortogonal que reduce el error de cuantización al redistribuir la energía de los valores antes de truncarlos a 8 bits.

El objetivo es permitir inferencia eficiente con kernels INT8 x INT8 -> INT32 en hardware con aceleración XMX o Tensor Core INT8, en particular GPUs Intel Arc Battlemage / Xe2 mediante el runtime ArcFlux (basado en SYCL). El repositorio ocupa 5.8 GB y contiene 650 tensores en formato safetensors, lo que corresponde a 5.43 GiB de pesos.

Es relevante porque demuestra una ruta de despliegue de modelos generativos de imagen de gran tamaño en GPUs de consumo con 12 GB de VRAM, manteniendo una paridad numérica alta (coseno de 0.99930 frente a PyTorch XPU en un schedule Euler de 16 pasos). No es un modelo nuevo, sino un artefacto de cuantización orientado a un stack de hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUX.3 Image Klein DiT (5 bloques iniciales especificos de modalidad + 28 bloques single conjuntos) |
| Parametros totales | no disponible (repo de 5.43 GiB en INT8, 650 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; sin ventana de texto) |
| Tipos de cuantizacion | INT8 simetrico por fila (I8) con escalas F32 por canal, pre-rotado con Walsh-Hadamard radix-4 H_256 |
| Idiomas soportados | no disponible (el prompt de texto se procesa con un text encoder externo, Qwen3-VL-4B) |
| Licencia | flux-kommunity-license (etiquetada como "other") |
| Formato de pesos | safetensors |

Dimensiones internas declaradas: hidden=3072, heads=24, head_dim=128, mlp_hidden=9216, latent_channels=128.

## Arquitectura y entrenamiento

El modelo subyacente es un Diffusion Transformer (DiT) de FLUX 3 Image Klein. La arquitectura descrita en la model card consta de 5 bloques tempranos específicos de modalidad seguidos de 28 bloques single conjuntos, con dimensión oculta de 3072, 24 cabezas de atención de dimensión 128, capa MLP de 9216 y 128 canales latentes. El pipeline es image-to-image (y text-to-image), con un text encoder separado (Qwen3-VL-4B-Instruct) y un VAE externo (ae.safetensors).

Esta publicación no entrena el modelo: cuantiza los pesos del checkpoint original de Black Forest Labs. La innovación técnica es la combinación de cuantización INT8 simétrica por fila con una rotación ortogonal previa (ConvRot, transformada de Walsh-Hadamard radix-4 H_256 = H_4^⊗4) aplicada de forma block-diagonal. Esta rotación reduce los valores atípicos y mejora la fidelidad de la cuantización, permitiendo usar kernels INT8 nativos. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline FLUX 3 Image Klein.
- Edición y transformación de imágenes (image-to-image), que es el pipeline_tag declarado.
- Inferencia con pesos INT8 pre-rotados, pensada para kernels INT8 x INT8 -> INT32 en hardware XMX / Tensor Core.
- Ejecución en GPUs Intel Arc Battlemage / Xe2 mediante el runtime ArcFlux (SYCL).
- Integración con text encoder Qwen3-VL-4B-Instruct (GGUF Q6_K o Q8_0) y VAE externo.
- Muestreo con schedule Euler flow-map de 16 pasos y modo preview.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode; no aplica al ser un modelo de difusión de imagen.

## Casos de uso

- Generación de imágenes en GPUs Intel Arc de consumo: el artefacto está optimizado para Arc B580 de 12 GB, permitiendo generar imágenes de 1024x1024 en unos 11 s end-to-end, lo que lo hace adecuado para estaciones de trabajo con hardware Intel.
- Edición de imágenes por lotes: al ser un modelo image-to-image con 16 pasos de denoising, se puede integrar en pipelines de procesado por lotes donde el throughput importa más que la latencia interactiva.
- Prototipado de aplicaciones creativas en local: con 8.78 GiB de VRAM totales (incluyendo text encoder Qwen3-VL-4B Q8_0), cabe en una GPU de 12 GB, lo que permite desarrollo sin depender de la nube.
- Servidor residente de inferencia: la model card reporta un tiempo end-to-end de 11.08 s con TE + DiT + VAE + PNG, útil para un servicio interno de generación de imágenes con carga moderada.
- Evaluación de técnicas de cuantización: sirve como referencia para estudiar el impacto de la rotación Hadamard (cosine 0.99930 frente a FP en XPU) en modelos de difusión.
- Despliegue en entornos con restricciones de memoria: la reducción a INT8 (5.43 GiB de pesos) frente a los pesos en mayor precisión permite ejecutar el modelo en GPUs donde la versión completa no cabría.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre Intel Arc B580 12 GB, 1024x1024, 16 pasos Euler:

| Metrica | Valor |
|---|---|
| Tiempo de carga del DiT | 1.34 s |
| Denoising de 16 pasos | 9.08 s (567.7 ms/paso) |
| End-to-end servidor residente (TE + DiT + VAE + PNG) | 11.08 s |
| VRAM total (con Qwen3-VL-4B Q8_0) | 8.78 GiB |
| Paridad numerica (coseno vs PyTorch XPU) | 0.99930 |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8.78 GiB en total con text encoder Qwen3-VL-4B en Q8_0 y VAE, según la model card; los pesos del DiT ocupan 5.43 GiB.
- GPU recomendadas: Intel Arc B580 (12 GB, Battlemage / Xe2) es la plataforma de referencia; se requiere hardware con aceleración INT8 XMX o Tensor Core INT8 para aprovechar los kernels.
- Cabe en GPU de consumo: sí, en Intel Arc B580 de 12 GB; no se documenta compatibilidad con GPUs NVIDIA o AMD en esta publicación.
- Opciones de despliegue: runtime ArcFlux (SYCL) con soporte de carga desde Hugging Face (`--hf-dit`), text encoder GGUF (`--hf-te`) y VAE externo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de imagen en este formato).
- Latencia y throughput: 567.7 ms por paso de denoising, 9.08 s para 16 pasos, 11.08 s end-to-end en Arc B580 a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| FLUX.3-image-klein-int8-convrot (este) | no disponible (5.43 GiB INT8) | INT8 + rotacion Hadamard, safetensors | Intel Arc Xe2 (SYCL) | flux-kommunity-license | Paridad coseno 0.99930 |
| black-forest-labs/flux-3-image-klein (base) | no disponible | Pesos originales (precisión no especificada) | GPU genérica | flux-kommunity-license | Modelo de referencia sin cuantizar |
| Otras cuantizaciones INT8 de FLUX 3 | no disponible | INT8 sin rotacion | GPU genérica | flux-kommunity-license | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia flux-kommunity-license impone restricciones de uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en producción.
- El artefacto está orientado específicamente a hardware Intel Arc con kernels INT8 XMX; no se garantiza funcionamiento en GPUs NVIDIA o AMD con este formato pre-rotado.
- La cuantización INT8 introduce una pérdida de fidelidad respecto al modelo original (coseno 0.99930, no 1.0); puede haber degradación sutil en detalles finos de imagen.
- El modelo de difusión puede generar contenido sesgado o inapropiado según el prompt; no se documentan mitigaciones específicas en esta publicación.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de validación independiente.
- No se documentan idiomas soportados ni comportamiento multilingüe del text encoder asociado.
- Requiere componentes externos no incluidos en el repo (text encoder Qwen3-VL-4B y VAE ae.safetensors), lo que añade pasos de configuración y posibles incompatibilidades de versión.

## Enlaces

- Hugging Face: https://huggingface.co/mosche-brain/FLUX.3-image-klein-int8-convrot
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Runtime ArcFlux: https://github.com/Czuowuek-SOS/Arcflux
- Text encoder Qwen3-VL-4B-Instruct (GGUF): https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Tokenizer Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
