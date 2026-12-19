# aksugator/bonsai-image-ternary-4B-comfyui

## Resumen

Bonsai Image Ternary 4B ComfyUI es un empaquetado en fichero único para ComfyUI del modelo de difusión texto-a-imagen Bonsai Image Ternary 4B de Prism ML, cuyo checkpoint original emplea pesos ternarios (INT2 / 1,58 bits) con kernels Gemlite. Este repositorio, mantenido por aksugator, dequantiza el transformer ternario a bf16 y lo reempaqueta en el formato nativo de ComfyUI (diffusion-single-file), de modo que puede ejecutarse en una instalación estándar de ComfyUI con los nodos UNETLoader, CLIPLoader y VAELoader, sin nodos personalizados ni kernels CUDA específicos.

El modelo resuelve un problema práctico de despliegue: el checkpoint original requiere kernels Gemlite/HQQ y un entorno CUDA concreto, lo que dificulta su uso en flujos de trabajo de ComfyUI o en GPUs AMD. Esta versión ofrece cuatro builds con distintos niveles de compresión (bf16 exacto de 7,75 GB, int8_convrot de 4,26 GB, w6a8_convrot de 3,36 GB y nvfp4 de 2,54 GB) y una reconstrucción verificada como bit-idéntica a los pesos bf16 desempaquetados del modelo original.

Es relevante porque demuestra que un modelo ternario de 4B parámetros puede ejecutarse en GPUs de consumo (probado en una RX 7800 XT de 16 GB) dentro de ComfyUI, con una ventana de contexto de prompt gestionada por un text encoder Qwen3-4B externo y generación en tan solo 4 pasos con el scheduler Flux2Scheduler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (diffusion transformer) con pesos ternarios en el modelo base; reconstruido a bf16 en este repo |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (exacto), int8_convrot, w6a8_convrot, nvfp4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer de 4B parámetros con pesos ternarios (INT2 / 1,58 bits) empaquetados con Gemlite. Este repositorio no entrena ni ajusta el modelo: realiza una dequantización exacta del transformer ternario a bf16 y lo reindexa al formato de fichero único de ComfyUI. Los pesos del transformer son bit-idénticos a los pesos bf16 desempaquetados del checkpoint original, según la verificación del autor.

Sobre esa base bf16 se generan tres cuantizaciones adicionales con pérdida: int8_convrot (70 capas lineales en int8 con escalas F32 por fila y ConvRot de grupo 256, el resto en bf16), w6a8_convrot (70 capas lineales en 6 bits con ConvRot de grupo 256) y nvfp4 (70 capas lineales en NVFP4 con pesos uint8 empaquetados, escalas de bloque FP8 E4M3 y weight_scale_2 en F32, grupo 16). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

El pipeline de generación usa el VAE de Flux2 (168 MB, bf16) y requiere un text encoder Qwen3-4B compatible con ComfyUI (~8 GB, no redistribuido). La generación de ejemplo se realizó a 1024×1024 con 4 pasos, sampler euler, Flux2Scheduler (empirical-mu shift) y semilla 42.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 4 pasos de muestreo.
- Compatibilidad nativa con ComfyUI mediante los nodos UNETLoader, CLIPLoader y VAELoader, sin nodos personalizados.
- Cuatro niveles de compresión seleccionables en el mismo grafo de ComfyUI (bf16, int8_convrot, w6a8_convrot, nvfp4).
- Ejecución en GPUs NVIDIA (kernels nativos NVFP4 en GPUs recientes) y en GPUs AMD ROCm (probado en RX 7800 XT con ComfyUI 0.49.0).
- Flujos de trabajo JSON listos para cargar, con semilla fija (42) para reproducibilidad.
- Capacidades de tool calling, agentes, razonamiento multi-paso o visión: no disponibles (es un modelo de difusión texto-a-imagen).

## Casos de uso

- Generación de ilustraciones en flujos de ComfyUI: el modelo se carga directamente con UNETLoader y el workflow JSON incluido, permitiendo generar imágenes a 1024×1024 en 4 pasos sin instalar nodos personalizados ni kernels Gemlite.
- Despliegue en GPUs de consumo: el build nvfp4 (2,54 GB) o w6a8_convrot (3,36 GB) permite ejecutar el transformer en GPUs con 8-9 GB de VRAM, como la RX 7800 XT de 16 GB donde fue probado, reduciendo el coste de hardware frente al checkpoint ternario original.
- Prototipado rápido de pipelines texto-a-imagen: los workflows JSON incluidos con semilla 42 permiten reproducir renders de referencia y comparar visualmente los cuatro builds (bf16, int8, w6a8, nvfp4) con el mismo prompt.
- Integración en herramientas de terceros basadas en ComfyUI: al usar el formato diffusion-single-file y los nodos estándar, el modelo puede incorporarse a interfaces como ComfyUI Manager o servicios que consumen grafos de ComfyUI sin adaptaciones.
- Evaluación de cuantizaciones en producción: los PSNR reportados (34,04 dB para int8, 31,90 dB para w6a8, 28,63 dB para nvfp4 frente al bf16) permiten decidir el equilibrio entre calidad y tamaño de fichero según el caso de uso.
- Generación de imágenes en entornos con requisitos de licencia permisiva: al estar bajo Apache-2.0, el modelo puede usarse en productos comerciales sin restricciones adicionales, siempre que se respete la atribución del NOTICE.md.
- Reproducción de resultados de investigación: la reconstrucción bit-idéntica a los pesos bf16 del modelo original permite validar experimentos sobre el modelo ternario sin depender de kernels Gemlite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente métricas de fidelidad de las cuantizaciones frente al build bf16 en renders con la misma semilla:

| Build | Tamano | PSNR frente a bf16 |
|---|---|---|
| bf16 (exacto) | 7,75 GB | referencia |
| int8_convrot | 4,26 GB | 34,04 dB |
| w6a8_convrot | 3,36 GB | 31,90 dB |
| nvfp4 | 2,54 GB | 28,63 dB |

## Requisitos de hardware

- VRAM estimada: ~8-9 GB para el transformer bf16 a 1024², más el text encoder Qwen3-4B (~8 GB) durante la codificación del prompt.
- GPU recomendadas: no se especifican modelos concretos; el autor confirma funcionamiento en NVIDIA (build bf16) y en AMD ROCm RX 7800 XT de 16 GB (ComfyUI 0.49.0).
- Cabe en GPU de consumo: sí, con los builds cuantizados (int8, w6a8, nvfp4) en GPUs de 8-16 GB; el build bf16 requiere ~8-9 GB solo para el transformer.
- Opciones de despliegue: ComfyUI 0.49.0 o superior con soporte FLUX.2; los builds int8_convrot, w6a8_convrot y nvfp4 requieren soporte de pesos cuantizados (comfy_kitchen). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles; el ejemplo se generó en 4 pasos con sampler euler y Flux2Scheduler, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai Image Ternary 4B ComfyUI (este repo) | 4B | No disponible | PSNR 28,63-34,04 dB frente a bf16 según build | Apache-2.0 | Hugging Face, 727 descargas |
| prism-ml/bonsai-image-ternary-4B-gemlite-2bit (original) | 4B | No disponible | Referencia ternaria; requiere kernels Gemlite CUDA | Apache-2.0 (según repo base) | Hugging Face |
| Otros modelos texto-a-imagen de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés como idioma de prompt; no hay soporte multilingüe documentado.
- Los builds int8_convrot, w6a8_convrot y nvfp4 son cuantizaciones con pérdida: nvfp4 produce renders "un poco más suaves" (28,63 dB de PSNR), lo que puede ser insuficiente para aplicaciones que exijan máxima fidelidad.
- Requiere ComfyUI 0.49.0 o superior con soporte FLUX.2; los builds cuantizados necesitan además soporte de comfy_kitchen, lo que limita la compatibilidad con versiones antiguas.
- El text encoder Qwen3-4B (~8 GB) no está incluido en el repositorio y debe obtenerse por separado, lo que añade requisitos de VRAM y almacenamiento.
- Los kernels NVFP4 nativos solo están disponibles en GPUs NVIDIA recientes; en ROCm el build nvfp4 funciona vía comfy_kitchen, con posibles diferencias de rendimiento no documentadas.
- No se han publicado benchmarks estándar (FID, CLIP score, etc.) ni datos de entrenamiento, por lo que la calidad objetiva frente a otros modelos de difusión no puede verificarse con la información disponible.
- Riesgo de sesgos y alucinaciones visuales: no documentado por el autor; al ser un modelo de difusión entrenado presumiblemente con datos web, cabe esperar los sesgos habituales de este tipo de modelos.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución incluida en NOTICE.md.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aksugator/bonsai-image-ternary-4B-comfyui
- Modelo base (Prism ML): https://huggingface.co/prism-ml/bonsai-image-ternary-4B-gemlite-2bit
- ComfyUI: no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
