# heisir/qwen-image-2.1-ncnn-q4

## Resumen

Qwen-Image-2.1 ncnn Vulkan Dynamic-Q4 es un paquete de pesos pre-cuantizados del modelo de difusion texto-a-imagen Qwen-Image-2.1, desarrollado por el usuario heisir y publicado en Hugging Face. El modelo base pertenece a Qwen (Alibaba), y este repositorio ofrece una adaptacion del mismo al motor de inferencia ncnn con backend Vulkan, eliminando por completo la dependencia de Python, PyTorch o CUDA en tiempo de ejecucion.

El objetivo principal es permitir la inferencia local del pipeline completo de Qwen-Image-2.1 en GPUs de consumo con 16 GB de VRAM o 24 GB de memoria unificada, manteniendo residentes de forma simultanea el text encoder, el transformer, el ControlNet y el VAE. Para ello emplea una cuantizacion hibrida Dynamic-Q4 que combina bloques Q4_1 con BF16 en las capas sensibles a valores atipicos, reduciendo la huella total en aproximadamente 2,8 veces respecto a BF16.

El paquete incluye dos presets de transformer (4-step base y 8-step turbo), un ControlNet unificado con ocho modos de control, un VAE nativo de 4 canales con soporte RGBA transparente y un encoder de vision multi-referencia de hasta 10 imagenes. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer + VAE + text encoder + vision encoder + ControlNet) sobre motor ncnn con backend Vulkan |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dynamic-Q4 hibrida (Q4_1 + BF16 en capas sensibles); componentes auxiliares en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ncnn (binarios propios del motor), LoRA en safetensors |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una redistribucion cuantizada de Qwen-Image-2.1 para el motor ncnn-vulkan. La arquitectura subyacente es un pipeline de difusion compuesto por un text encoder basado en Qwen (cuantizado a Dynamic-Q4, 5,20 GB), un transformer de difusion (4,67 GB en Q4 por preset), un VAE nativo de 4 canales en BF16 (0,62 GB) que soporta salida RGBA transparente, un encoder de vision multi-referencia en BF16 (1,08 GB) que admite hasta 10 imagenes de referencia, y un ControlNet unificado en Dynamic-Q4 (2,56 GB) con ocho modos: Clay/Grayscale, Depth, Canny, Lineart, HED, MLSD, Pose y Scribble.

La innovacion tecnica principal es la estrategia de cuantizacion Dynamic-Q4: las capas con valores atipicos permanecen en BF16 mientras los bloques `Gemm` mayoritarios usan Q4_1, con una similitud coseno minima de 0,996 respecto a BF16. El ControlNet reporta `min_cosine = 0.9978` y un SQNR de 23,55 dB, con un tamano 2,74 veces menor que su version BF16 (7,03 GB). El paquete incluye ademas la LoRA oficial de aceleracion de 4 pasos `Qwen-Image-2.1-Fun-Acc-4Step.safetensors` (0,32 GB, BF16), que permite generar imagenes en 4 pasos con `guidance_scale=1.0`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) en 4 pasos (preset base) u 8 pasos (preset turbo).
- Edicion imagen-a-imagen con multiples referencias visuales (hasta 10 imagenes de referencia) mediante el encoder de vision.
- Generacion de imagenes con fondo transparente en PNG/WebP gracias al VAE nativo de 4 canales RGBA.
- Control condicionado por imagen mediante ControlNet unificado con ocho modos: Clay/Grayscale (modelo blanco 3D), Depth, Canny, Lineart, HED, MLSD, Pose y Scribble.
- Aceleracion mediante LoRA de 4 pasos con `guidance_scale=1.0`.
- Inferencia sin dependencias de Python, PyTorch ni CUDA (runtime ncnn + Vulkan).
- Compatibilidad con GPUs NVIDIA, AMD, Intel y Apple Silicon via MoltenVK.
- Soporte de tokenizacion BPE incluido en el paquete (`vocab.txt`, `merges.txt`).

## Casos de uso

- Generacion de imagenes en estaciones de trabajo sin GPU dedicada de gama alta: el paquete cabe en 16 GB de VRAM o 24 GB de memoria unificada, lo que permite ejecutar el pipeline completo en equipos Apple Silicon o GPUs de consumo, manteniendo todos los componentes residentes sin descargar el text encoder entre peticiones.
- Prototipado rapido de producto y arquitectura con ControlNet Clay/Grayscale: con `control_scale` entre 0,65 y 0,85 se preserva la geometria de modelos 3D o bocetos mientras se generan materiales e iluminacion realistas, adecuado para estudios de diseno.
- Creacion de assets con fondo transparente: el preset turbo a 8 pasos con `size=1024x1024` y la indicacion "on a transparent background" produce PNG/WebP RGBA directamente utilizables en composicion grafica y pipelines de videojuegos.
- Edicion de imagenes multi-referencia: el encoder de vision admite hasta 10 imagenes de referencia, lo que permite tareas de estilo consistente, sustitucion de objetos o composicion guiada por varias fuentes visuales.
- Control estructural en pipelines de ilustracion: los modos Canny, Lineart, HED, MLSD, Pose y Scribble permiten integrar el modelo en flujos de entintado, transferencia de pose o reconstruccion de lineas arquitectonicas.
- Despliegue en aplicaciones de escritorio o moviles sin stack de ML pesado: al no requerir Python, PyTorch ni CUDA, el runtime ncnn-vulkan simplifica la distribucion binaria y reduce el peso de las dependencias en productos finales.
- Generacion acelerada en produccion: el preset de 4 pasos con la LoRA oficial reduce el numero de evaluaciones del transformer, lo que resulta adecuado para generacion interactiva o por lotes donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion: similitud coseno minima de 0,996 en los bloques cuantizados, `min_cosine = 0.9978` y SQNR de 23,55 dB para el ControlNet, y una reduccion de huella de aproximadamente 2,8 veces respecto a BF16.

## Requisitos de hardware

- VRAM estimada: 16 GB de VRAM o 24 GB de memoria unificada para mantener residentes text encoder, transformer, ControlNet y VAE de forma simultanea.
- Huella total del paquete: aproximadamente 19,1 GB; si se excluye el preset turbo, aproximadamente 14,4 GB.
- GPUs compatibles: NVIDIA, AMD, Intel y Apple Silicon (via MoltenVK).
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas de VRAM o en equipos Apple Silicon con 24 GB de memoria unificada.
- Opciones de despliegue: motor ncnn-vulkan (nihui/qwenimage-ncnn-vulkan) sobre Tencent/ncnn; no requiere Python, PyTorch ni CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1 ncnn Q4 (este) | No disponible | No disponible | ncnn (Q4_1/BF16) | Apache-2.0 | Pipeline completo en ~19,1 GB, runtime sin Python/CUDA |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | safetensors (BF16) | Apache-2.0 | Modelo original en BF16, mayor huella, requiere PyTorch/CUDA |
| Otros modelos texto-a-imagen comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una redistribucion cuantizada, hereda los sesgos de Qwen-Image-2.1, que no se detallan en la informacion disponible.
- Riesgo de alucinacion visual y de fidelidad al prompt inherente a los modelos de difusion; no se aportan metricas de evaluacion en la documentacion.
- La cuantizacion Q4_1 introduce una perdida de fidelidad respecto a BF16 (similitud coseno minima de 0,996), aceptable pero no identica al modelo original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- No se especifican los idiomas soportados por el text encoder en esta distribucion.
- El uso comercial esta permitido por la licencia Apache-2.0, pero conviene verificar las condiciones del modelo base Qwen-Image-2.1 y de la LoRA de aceleracion.
- El despliegue requiere el motor ncnn-vulkan; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos.
- El proceso de enlace de componentes compartidos (symlinks o junctions) es un paso manual documentado en la model card y puede ser una fuente de error en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heisir/qwen-image-2.1-ncnn-q4
- Modelo base: https://github.com/QwenLM/Qwen-Image-2.1
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
- Motor de inferencia ncnn-vulkan: https://github.com/nihui/qwenimage-ncnn-vulkan
- Tencent ncnn: https://github.com/Tencent/ncnn
- LoRA de 4 pasos: https://huggingface.co/alibaba-pai/Qwen-Image-2.1-Fun-Acc-LoRAs
