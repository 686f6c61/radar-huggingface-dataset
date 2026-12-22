# LokkenJP/M10SS_image_optimized_learned

## Resumen

M10SS Image rs1 · Learned INT8 ConvRot es una versión cuantizada a INT8 de M10SS Image, un merge orientado a fotografía del modelo de difusión MOSS-Image creado por TenStrip. Lo publica LokkenJP como archivo único de 5,41 GB para ComfyUI, con una licencia Apache 2.0 y una reducción de 4,75 GB respecto al BF16 original de 10,16 GB.

La innovación principal es que la cuantización no se limita a redondear pesos a INT8: los pesos cuantizados se ajustan ("learned") para reproducir el comportamiento del modelo BF16 con entradas reales de sus pasos de denoising. Según el autor, esta calibración reduce el error medio de reconstrucción mixta un 42,5% frente al redondeo INT8 basado únicamente en error de pesos, manteniendo el mismo formato de almacenamiento.

Es relevante porque permite ejecutar un pipeline text-to-image de calidad fotográfica en hardware con menos VRAM y disco que el modelo original, integrándose en ComfyUI con los componentes estándar de MOSS-Image (encoder Qwen3.5 9B INT8 y VAE FLUX.2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (MOSS-Image), pesos cuantizados INT8 ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (text-to-image, sin contexto de texto) |
| Tipos de cuantizacion | INT8 ConvRot (per-row, con búsqueda refinada de clipping y ajuste aprendido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint BF16 rs1 de TenStrip/M10SS_image, que a su vez es un merge de MOSS-Image SFT (OpenMOSS). La arquitectura subyacente es un modelo de difusión text-to-image de MOSS-Image, con proyecciones de query, key y value separadas. El autor cuantizó 252 matrices de proyección principales y mantuvo en precisión original los otros 211 tensores.

El proceso de cuantización es el elemento diferenciador: se partió de una referencia INT8 nativa (ConvRot per-row con búsqueda refinada de clipping) y se ajustaron los pesos INT8 para minimizar el error de reconstrucción frente al BF16 usando entradas reales registradas durante los pasos de denoising. Se usaron 80 prompts independientes como conjunto de validación. No se fusionó ningún Turbo LoRA en el archivo, de modo que los pesos aprendidos son independientes de adaptadores posteriores. No hay información en la model card sobre datos de entrenamiento del modelo base, número de tokens de imagen, ni si hubo RLHF/DPO (en un modelo de difusión estos conceptos no aplican del mismo modo).

## Capacidades

- Generación de imágenes text-to-image con enfoque fotográfico (herencia del merge M10SS Image).
- Producción de contenido explícito para adultos (etiqueta `not-for-all-audiences`).
- Compatible con ComfyUI mediante el flujo de trabajo oficial de MOSS-Image.
- Compatible con el Turbo LoRA opcional de TenStrip para generación rápida en 8 pasos.
- Ajuste de precisión selectivo: 252 matrices en INT8 y 211 tensores en precisión original.
- No dispone de capacidades de texto, código, visión de entrada, tool calling ni razonamiento multi-paso: es un modelo de difusión puro.

## Casos de uso

- Generación de imágenes fotográficas en local: con 5,41 GB de pesos y el encoder Qwen3.5 9B INT8 (9,75 GB) más el VAE FLUX.2 (0,34 GB), el pipeline completo cabe en GPUs de consumo de gama alta con offloading, permitiendo generar fotografías sin depender de servicios en la nube.
- Flujos de trabajo en ComfyUI: el modelo se carga directamente en el nodo Load Diffusion Model con dtype `default`, integrándose en el template oficial `image_moss_image_t2i.json` para prototipado rápido de pipelines de imagen.
- Producción de contenido para adultos: la etiqueta `not-for-all-audiences` y la capacidad explícita del modelo lo hacen adecuado para plataformas que requieran generación de contenido adulto con control local y sin censura de API.
- Generación rápida con Turbo LoRA: combinado con el LoRA de 8 pasos de TenStrip, permite iterar sobre prompts en pocos segundos, útil para exploración creativa y ajuste de estilos fotográficos.
- Despliegue con restricciones de disco y VRAM: la reducción de 4,75 GB respecto al BF16 facilita ejecutar el modelo en máquinas con almacenamiento limitado o en entornos donde el checkpoint BF16 no cabe junto al resto de componentes.
- Investigación sobre cuantización de modelos de difusión: el archivo incluye un mapa de precisión (`quantization.json`) y verificación SHA-256, lo que permite reproducir y auditar el método de cuantización aprendida como referencia para experimentos propios.

## Benchmarks y rendimiento

El autor publica métricas de reconstrucción de capas (no benchmarks de calidad de imagen como FID o CLIP score):

| Metrica | INT8 nativo | INT8 aprendido | Mejora |
|---|---|---|---|
| Error medio en entradas muestreadas directamente | 0,7230% | 0,3449% | -52,3% |
| Error medio en resumen compacto de muestra mayor | 0,7336% | 0,4815% | -34,4% |
| Reduccion media de error mixto (80 prompts) | — | — | 42,5% |

Detalles adicionales: las 252 matrices mejoraron en ambas mediciones; la menor reducción de error mixto para una sola matriz fue del 24,9%. En las 20.160 comparaciones individuales de matriz y prompt, solo 4 empeoraron, todas en la misma proyección feed-forward. En un diagnóstico diagonal separado, 24 matrices empeoraron.

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el autor indica que el uso de VRAM depende de la resolución, la carga y el offloading. El pipeline completo suma aproximadamente 5,41 GB (difusión) + 9,75 GB (encoder Qwen3.5 9B INT8) + 0,34 GB (VAE) = 15,5 GB en disco, aunque el encoder puede descargarse de VRAM tras codificar el prompt.
- GPU recomendadas: no especificadas en la model card. Por tamaño, GPUs de 24 GB (RTX 4090, RTX 3090) o superiores (A100, H100) permiten ejecutar sin offloading agresivo; GPUs de 12-16 GB requieren offloading del encoder o del modelo de difusión.
- Cabe en GPU de consumo: sí, con gestión de memoria; el autor probó la carga y ejecución en ComfyUI sin especificar GPU.
- Opciones de despliegue: ComfyUI (con soporte MOSS-Image y Comfy Kitchen con INT8 ConvRot). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles. El autor sugiere 1024 × 1024, sampler Euler, scheduler simple, 25 steps y CFG 3 como configuración de referencia sin adaptadores; con el Turbo LoRA de TenStrip se reduce a 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M10SS Image rs1 Learned INT8 ConvRot (este) | 5,41 GB en disco (INT8) | no aplica | Error de reconstrucción 0,3449% vs BF16 | Apache 2.0 | Hugging Face, ComfyUI |
| TenStrip/M10SS_image (BF16 rs1) | 10,16 GB en disco | no aplica | Referencia BF16 | no disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| Comfy-Org/MOSS-Image | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos de la misma familia MOSS-Image citados en la model card; no se dispone de datos de benchmarks de calidad de imagen para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Contenido para adultos: el modelo puede generar contenido explícito (`not-for-all-audiences`); debe restringirse su uso en entornos productivos según la política de cada plataforma.
- Alucinación visual: como todo modelo de difusión, puede generar artefactos, anatomías incorrectas o detalles incoherentes con el prompt; las métricas de reconstrucción de capas no garantizan calidad de imagen ni consistencia con una semilla concreta.
- Regresiones de cuantización: aunque el error medio mejora, 4 de 20.160 comparaciones individuales empeoraron y 24 matrices empeoraron en el diagnóstico diagonal; en casos concretos la salida puede diferir del BF16.
- Dependencia de componentes externos: requiere descargar por separado el encoder Qwen3.5 9B INT8 y el VAE FLUX.2 de Comfy-Org, además de una versión de ComfyUI con soporte MOSS-Image y Comfy Kitchen con INT8 ConvRot.
- Compatibilidad de adaptadores: no se fusionó ningún Turbo LoRA; el uso de adaptadores debe aplicarse por separado y puede alterar el comportamiento calibrado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes de Comfy-Org pueden tener términos propios que deben verificarse.
- Idiomas: no se especifican idiomas soportados para el encoder de texto; el rendimiento multilingüe de los prompts no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LokkenJP/M10SS_image_optimized_learned
- Archivo de pesos: https://huggingface.co/LokkenJP/M10SS_image_optimized_learned/resolve/main/M10SS_sft_pretune_rs1_learned_INT8_ConvRot256.safetensors
- Verificación SHA-256: https://huggingface.co/LokkenJP/M10SS_image_optimized_learned/resolve/main/M10SS_sft_pretune_rs1_learned_INT8_ConvRot256.safetensors.sha256
- Mapa de precisión: https://huggingface.co/LokkenJP/M10SS_image_optimized_learned/blob/main/M10SS_sft_pretune_rs1_learned_INT8_ConvRot256.safetensors.quantization.json
- Workflow de ComfyUI: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_t2i.json
- Modelo base (TenStrip): https://huggingface.co/TenStrip/M10SS_image
- Checkpoint BF16 rs1: https://huggingface.co/TenStrip/M10SS_image/blob/a214e108ea13ab822d80e4c59cd0aabd06aa01c8/M10SS_sft_pretune_bf16_rs1.safetensors
- Turbo LoRA opcional: https://huggingface.co/TenStrip/M10SS_image/blob/main/moss_8stepturbo_fast08diverse.safetensors
- MOSS-Image SFT (OpenMOSS): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Release de Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Encoder Qwen3.5 9B INT8 ConvRot: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_int8_convrot.safetensors
- VAE FLUX.2: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/vae/flux2-vae.safetensors
- Comfy Kitchen: https://github.com/Comfy-Org/comfy-kit
