# linoyts/Qwen-Image-2.1-WebGPU

## Resumen

Qwen-Image-2.1-WebGPU es una exportación optimizada del modelo de generación de imágenes Qwen-Image 2.1 de Alibaba Qwen, preparada por el desarrollador linoyts para ejecutarse directamente en el navegador mediante ONNX Runtime Web y WebGPU. El paquete fusiona el modelo base con una LoRA DMD2 de dos pasos, lo convierte a formato ONNX, lo cuantiza a int4 y lo divide en grafos independientes de menos de 2 GB cada uno, de modo que pueda cargarse y ejecutarse en un navegador de escritorio con una GPU de aproximadamente 8 GB de memoria.

Se trata de un modelo de texto-a-imagen y edición de imágenes que funciona en solo dos pasos de denoising sin classifier-free guidance (CFG), lo que reduce drásticamente el coste computacional frente a los pipelines de difusión convencionales de 20-50 pasos. El text encoder es un Qwen3-VL-8B (ruta de texto cuantizada a int4, con torre de visión fp16 que solo se descarga al editar), el transformer es un DiT de 32 bloques y el VAE es el TAEQI2.1, un encoder/decoder minúsculo de 30 MB.

La relevancia de esta ficha es doble: por un lado muestra el estado del arte en compresión y despliegue de modelos de difusión en el cliente (sin servidor, sin API), y por otro documenta con precisión las concesiones de fidelidad que implica la cuantización int4 sobre el modelo original. La licencia es la Qwen Research License, de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 32 bloques con text encoder Qwen3-VL-8B y VAE TAEQI2.1; pipeline text-to-image con FlowMatch Euler scheduler |
| Parametros totales | no disponible (repo de 9.1 GB en int4/fp16; el text encoder deriva de un Qwen3-VL-8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el text encoder procesa el prompt envuelto en plantilla de chat y descarta los primeros 14 tokens; embeddings resultantes `[1, L, 4096]`) |
| Tipos de cuantizacion | int4 `MatMulNBits` (bloque 128, asimétrico) en capas lineales del text encoder y del DiT; fp16 en norms, embedders, modulación, output head y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (no comercial); VAE TAEQI2.1 bajo MIT |
| Formato de pesos | ONNX (grafos separados por componente: `text_encoder/onnx/`, `transformer/onnx/`, `vae/onnx/`) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image 2.1 es un diffusion transformer (DiT) con 32 bloques que opera sobre latents de 64 canales y resolución espacial H/16 x W/16. El text encoder es un Qwen3-VL-8B: la ruta de texto consta de una tabla de embeddings int4, 36 capas y una norm final, mientras que la torre de visión (con DeepStack mergers) se mantiene en fp16 y solo se carga cuando se realiza edición de imagen. El VAE es TAEQI2.1, un encoder/decoder diminuto de 30 MB que produce RGBA en [0, 1].

La innovación clave es la fusión de una LoRA DMD2 de dos pasos (linoyts/Qwen-Image-2.1-DMD2-2steps) que permite generar en solo 2 pasos de denoising (σ = 1.0 y luego 0.5) sin CFG. El export a ONNX divide cada componente en grafos de menos de 2 GB que se cargan como sesiones independientes, con un `config.json` por componente que declara entradas, salidas, ajustes RoPE y plantilla de prompt. Las capas lineales usan `MatMulNBits` int4 con bloque 128 asimétrico; la torre de visión se deja en fp16 porque la cuantización int4 desplaza su salida un 58% (int8 un 9%, fp16 un 1%). El scheduler es FlowMatch Euler con shift estático de 1.0. No se documentan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen en 2 pasos de denoising sin CFG.
- Edición de imágenes: el prompt usa la plantilla con `Picture 1: <|vision_start|><|image_pad|><|vision_end|>` y la torre de visión sustituye los embeddings de `<|image_pad|>`; las 3 características DeepStack se suman tras las capas 0, 1 y 2.
- Ejecución en navegador mediante ONNX Runtime Web y WebGPU (Chrome o Edge de escritorio).
- Soporte de GPU con `shader-f16` y aproximadamente 8 GB de memoria.
- KV-cache de texto: los tokens de texto se modulan desde t=0 (`causal_condition`), por lo que sus K/V son idénticos en cada paso y solo se ejecutan los tokens de imagen objetivo.
- Prefijo block-causal en edición: el bloque de imagen se ve a sí mismo y se cachea como el texto.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en el navegador sin servidor: aplicaciones web que producen ilustraciones o mockups directamente en el cliente, sin enviar prompts a una API, aprovechando los 2 pasos y la descarga inicial de 7.4 GB.
- Edición de imágenes interactiva en el navegador: retoque y transformación de imágenes subidas por el usuario, con la torre de visión cargada bajo demanda (1.2 GB adicionales) para no penalizar el caso texto-a-imagen.
- Prototipado rápido de pipelines de difusión: investigadores que quieran validar la fidelidad de una exportación ONNX int4 frente a PyTorch bf16 usando los chequeos de verificación documentados (error latente relativo 0.155).
- Demos educativas de WebGPU: mostrar en un Space de Hugging Face cómo se ejecuta un DiT completo en el navegador con cuantización int4 y sesiones ONNX separadas.
- Herramientas de diseño offline-first: editores gráficos web que generan variaciones de una imagen localmente, sin depender de conectividad ni de costes de inferencia en la nube.
- Investigación sobre cuantización de modelos de difusión: el repo documenta el impacto de int4 frente a int8 y fp16 en la torre de visión, útil para estudiar concesiones de fidelidad.
- Generación de assets para juegos o prototipos: creación de sprites o conceptos en 2 pasos con latencia baja una vez cargado el modelo en la GPU del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. La model card sí incluye verificaciones de fidelidad de la exportación ONNX frente a PyTorch:

| Comprobacion | Resultado |
|---|---|
| Un bloque DiT, export fp32 | error relativo 5e-7 |
| DiT completo, 2 pasos, mismos pesos int4 y ruido, vs PyTorch fp32 | error latente relativo 0.155 (diffusers bf16 vs fp32: 0.187) |
| Embeddings del text encoder vs pipeline bf16 | similitud coseno 0.955 a 0.967 (prompts de edición con imagen: 0.90 a 0.91) |
| Edición, DiT sobre embeddings del pipeline, vs diffusers bf16 con TAEQI2.1 | error latente relativo 0.12 a 0.14 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB de memoria de GPU para el modo texto-a-imagen (descarga de 7.4 GB); la edición añade 1.2 GB de torre de visión.
- GPU recomendadas: cualquier GPU de escritorio con soporte de `shader-f16` y WebGPU; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, siempre que el navegador soporte WebGPU y la GPU tenga `shader-f16` y unos 8 GB de memoria.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en Chrome o Edge de escritorio; cada grafo se carga como sesión independiente (todos por debajo de 2 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-WebGPU (este) | no disponible (repo 9.1 GB int4/fp16) | no disponible | 2 pasos sin CFG; verificación ONNX vs PyTorch documentada | Qwen Research License (no comercial) | ONNX + WebGPU en navegador |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | Pipeline completo en PyTorch/diffusers | Qwen Research License | Hugging Face |
| linoyts/Qwen-Image-2.1-DMD2-2steps | no disponible | no disponible | LoRA DMD2 de 2 pasos | no disponible | Hugging Face |
| madebyollin/taeqi2_1 | VAE diminuto (30 MB) | no aplica | Encoder/decoder TAE | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de texto-a-imagen en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso no comercial; los pesos del transformer y del text encoder son formas modificadas de los pesos originales (LoRA fusionada, convertidos a ONNX, cuantizados y divididos).
- La cuantización int4 introduce pérdida de fidelidad: error latente relativo de 0.155 frente a PyTorch fp32 en el DiT completo, y similitud coseno de 0.955 a 0.967 en los embeddings del text encoder (0.90 a 0.91 en edición).
- La torre de visión no puede cuantizarse a int4 sin degradar gravemente la salida (58% de desplazamiento); se mantiene en fp16 y añade 1.2 GB.
- Requiere navegador con WebGPU (Chrome o Edge de escritorio) y GPU con `shader-f16`; no funciona en navegadores sin WebGPU ni en GPUs sin soporte de half precision.
- Descarga inicial de 7.4 GB para texto-a-imagen, lo que limita su uso en conexiones lentas o dispositivos con poco almacenamiento.
- No se documentan idiomas soportados ni sesgos conocidos; el modelo base podría heredar sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinación visual y de artefactos inherente a los modelos de difusión, no cuantificado en la información disponible.
- Solo 2 pasos de denoising sin CFG: menor control fino sobre el resultado que pipelines de más pasos, aunque con mayor velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linoyts/Qwen-Image-2.1-WebGPU
- Space de demostración: https://huggingface.co/spaces/linoyts/Qwen-Image-2.1-WebGPU
- Modelo base Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA DMD2 de 2 pasos: https://huggingface.co/linoyts/Qwen-Image-2.1-DMD2-2steps
- VAE TAEQI2.1: https://huggingface.co/madebyollin/taeqi2_1
