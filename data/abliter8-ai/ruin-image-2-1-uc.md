# abliter8-ai/ruin-image-2.1-uc

## Resumen

Ruin Image 2.1 UC es un modelo de difusión texto-a-imagen publicado por abliter8-ai, construido a partir de Qwen-Image 2.1 con cuatro LoRA fusionados directamente en los pesos a fuerza 1.0, de modo que no requiere cargar LoRA en tiempo de ejecución. El repositorio distribuye el modelo en dos formatos alternativos pensados para runtimes distintos: un GGUF Q8_0 de 7,04 GiB para ComfyUI-GGUF y runtimes compatibles con GGUF de Qwen-Image, y un motor NVFP4 para TensorFold orientado a GPU NVIDIA Blackwell (sm_120, serie RTX 50).

La variante UC es una versión "abliterada"/sin censura que, según la model card, genera contenido para adultos y está restringida a mayores de 18 años. El peso total declarado en los metadatos del Hub es de 7.115.124.736 parámetros, con un tamaño de repositorio de 11,8 GB (la suma de ambas alternativas es de 10,95 GiB).

Su relevancia práctica es de distribución: el motor NVFP4 evita la conversión desde bf16 (que en la ruta estándar ocupa unos 13 GB en GPU) y permite ejecutar el modelo en tarjetas de 16 GB junto al codificador de texto, con tiempos del orden de 8 segundos por imagen a 1024x1024 y 25 pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-imagen basada en Qwen-Image 2.1 (detalles internos no disponibles) |
| Parámetros totales | 7.115.124.736 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no aplica como modelo de texto; usa codificador de texto Qwen3-VL 8B) |
| Tipos de cuantización | NVFP4 (4 bits, TensorFold), GGUF Q8_0; en la comparativa de velocidad se menciona GGUF Q6_K para la base sin fusionar |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-licence (etiquetada como "other") |
| Formato de pesos | safetensors (NVFP4 TensorFold) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión texto-a-imagen derivado de Qwen-Image 2.1. No es un modelo desde cero: el autor ha fusionado cuatro LoRA en los pesos base a fuerza 1.0, por lo que no hace falta aplicar LoRA en inferencia. La arquitectura interna de los bloques (tipo de atención, número de capas, dimensión) no está detallada en la información disponible.

La cadena de inferencia documentada en ComfyUI es: codificador de texto Qwen3-VL 8B (en int8 convrot o bf16) cargado con CLIPLoader de tipo `qwen_image`, VAE `qwen_image_2.1_vae_bf16.safetensors`, nodo TextEncodeQwenImage21 (ComfyUI 0.37 o posterior) y KSampler con sampler `euler`, scheduler `simple`, 25 pasos y cfg 1.0. Para la ruta NVFP4, el motor se construyó con `jayleaton/qwen-image21-tensorfold-rtx` (commit `f918455`, formato tfimage engine 1) y TensorFold 0.6.1, orientado a Blackwell. No se detallan datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline text-to-image declarado).
- Fusión de LoRA en pesos: incorpora el estilo/carácter de los cuatro LoRA fusionados sin archivos externos.
- Disparador de activación `ruinroo` para el personaje de marca Roo, orientado a contenido para adultos.
- Generación de texto legible en imagen de forma aproximada: el LoRA fusionado dibuja el tatuaje del pecho, pero según la card el lettering deriva y requiere imagen de referencia para exactitud.
- Control de condiciones mediante TextEncodeQwenImage21 con el codificador Qwen3-VL 8B.
- Ejecución en ComfyUI mediante ComfyUI-GGUF (nodo Unet Loader GGUF) y nodo TensorFold Qwen-Image 2.1 Loader para la ruta NVFP4.
- Tool calling / function calling: no disponible (no aplica).
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Ilustración de contenido adulto en flujos de ComfyUI: el modelo genera imágenes con estética de personaje de marca a partir de prompts, con el disparador `ruinroo` y sin necesidad de gestionar LoRA externos.
- Prototipado visual en tarjetas de 16 GB: la ruta NVFP4 evita el staging de 13 GB en bf16 y cabe en RTX 5070 Ti 16 GB junto al codificador de texto, con alrededor de 8 segundos por imagen a 1024x1024 y 25 pasos.
- Generación por lotes en pipeline de assets: el formato GGUF Q8_0 se integra en ComfyUI-GGUF y permite encadenar KSampler con `euler`/`simple` y cfg 1.0 en scripts de producción de imágenes.
- Carácter y coherencia de personaje: al llevar los LoRA fusionados, el modelo mantiene rasgos del personaje Roo sin reaplicar adaptadores; sirve para series de imágenes con identidad visual consistente.
- Integración en flujos de trabajo con Qwen-Image 2.1: al compartir codificador de texto Qwen3-VL 8B y VAE `qwen_image_2.1_vae_bf16`, se puede sustituir el modelo base por esta variante sin rehacer el pipeline.
- Experimentación con cuantización NVFP4 en Blackwell: el archivo de motor permite medir latencia y consumo en RTX 50-series sin pasar por la conversión desde bf16.
- Evaluación de modelos sin censura para investigación: útil para estudiar comportamiento de filtros y sesgos en modelos de difusión, sujeto a las restricciones de la licencia de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, FID u otros) en la información disponible. El único dato de rendimiento son mediciones de velocidad del autor a 1024x1024, una imagen, en caliente:

| Modelo y formato | GPU | Tiempo |
|---|---|---|
| NVFP4, 25 pasos | RTX 5070 Ti 16 GB | ~8 s |
| GGUF Q6_K, 25 pasos | RTX 5070 Ti 16 GB | ~32 s (base sin fusionar, como comparación) |

La model card advierte que estas cifras proceden de una revisión anterior de la ficha y no se han vuelto a medir para la revisión actual; el registro del autor no tiene ejecuciones grabadas para este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El tamaño de descarga es de 3,91 GiB (NVFP4) y 7,04 GiB (GGUF Q8_0), pero la card aclara que es tamaño de descarga, no requisito de memoria: hay que sumar caché de contexto y buffers del motor.
- La ruta estándar en bf16 ocupa unos 13 GB en GPU, lo que no cabe en una tarjeta de 16 GB junto al codificador de texto; el motor NVFP4 existe precisamente para evitar ese staging.
- GPU recomendadas: NVIDIA Blackwell (sm_120, serie RTX 50) para el motor NVFP4; RTX 5070 Ti 16 GB es la única GPU con medición registrada.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti 16 GB con la ruta NVFP4 según la medición del autor. Para otras tarjetas no hay datos.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (Unet Loader GGUF), ComfyUI con el nodo TensorFold Qwen-Image 2.1 Loader, o carga directa con `tfimage.store.load(path)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: ~8 s por imagen a 1024x1024 y 25 pasos con NVFP4 en RTX 5070 Ti; ~32 s con GGUF Q6_K sobre la base sin fusionar. No hay throughput por lote ni latencias para otras resoluciones.
- Restricción del motor NVFP4: no acepta más LoRA en tiempo de ejecución; para añadir LoRA hay que usar el GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruin Image 2.1 UC (este) | 7,115 M | no disponible | ~8 s/imagen NVFP4 en RTX 5070 Ti 16 GB (25 pasos, 1024x1024) | qwen-research-licence | Hugging Face, GGUF Q8_0 y NVFP4 TensorFold |
| Qwen-Image 2.1 (base) | no disponible | no disponible | ~32 s/imagen GGUF Q6_K en RTX 5070 Ti 16 GB (25 pasos, base sin fusionar) | licencia Qwen (según información disponible) | repositorios fuente citados en la card |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: la variante UC es sin censura y genera contenido explícito; la card la restringe a 18+ y la etiqueta `not-for-all-audiences` está presente.
- Licencia `qwen-research-licence`: restringe el uso, en particular el comercial; hay que leer el archivo LICENSE antes de cualquier despliegue en producción.
- Repositorio sin ejecuciones verificadas: el registro del autor no tiene runs grabados para esta revisión y las cifras de rendimiento proceden de una revisión anterior de la ficha.
- Fidelidad de texto en imagen: el LoRA fusionado dibuja el tatuaje del personaje, pero el lettering deriva y requiere imagen de referencia para exactitud.
- El motor NVFP4 no admite LoRA adicionales en tiempo de ejecución; para ampliar adaptadores hay que usar el GGUF.
- Los dos archivos son alternativas del mismo modelo: descargar uno, no ambos, según el runtime.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los del modelo base y los de los LoRA fusionados.
- Riesgo de alucinación visual y deriva de detalle en prompts complejos: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe de prompts.
- El codificador de texto Qwen3-VL 8B y el VAE `qwen_image_2.1_vae_bf16.safetensors` no están en este repositorio y deben obtenerse de los repositorios fuente citados en la sección de atribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc
- Árbol de archivos de la revisión `0e8018d9e11c`: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/tree/0e8018d9e11c1ec840f6d653a2fb5fa2ebaa4518
- Archivo NVFP4 TensorFold: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/blob/0e8018d9e11c1ec840f6d653a2fb5fa2ebaa4518/ruin-image-2.1-uc-NVFP4-tensorfold.safetensors
- Archivo GGUF Q8_0: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/blob/0e8018d9e11c1ec840f6d653a2fb5fa2ebaa4518/ruin-image-2.1-uc-Q8_0.gguf
- Repositorio del motor TensorFold para Qwen-Image 2.1: https://github.com/jayleaton/qwen-image21-tensorfold-rtx
- Revisión anterior de la model card: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/blob/60e9767f22eb7be30d4574d8d739e25d49eff8e9/README.md
