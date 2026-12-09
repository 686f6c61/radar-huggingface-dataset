# loom-fun/Tongyi-MAI-Z-Image-Turbo-loom

## Resumen

Tongyi-MAI-Z-Image-Turbo-loom es un paquete de despliegue para el modelo de generacion de imagenes Z-Image-Turbo de Tongyi-MAI (Alibaba), empaquetado en formato Loom (programas `.loom` y una tarjeta `model.json`) por el usuario loom-fun. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada del checkpoint original que permite servirlo como endpoint compatible con la API de OpenAI `/v1/images/generations` mediante `loom-serve`, sobre GPUs AMD. El modelo subyacente combina un codificador de texto Qwen3, un transformer de difusion de flujo unico destilado a ocho pasos y un decodificador VAE.

La relevancia de este paquete radica en que ofrece una via de inferencia de alto rendimiento sobre hardware AMD, en concreto probada en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Segun la model card, alcanza 19,70 segundos por imagen a 1024x1024 con 8 pasos, lo que supone entre 1,05x y 1,06x de mejora frente a la configuracion mas rapida de thenoise con `torch.compile`, y hasta 5,4x frente a diffusers en bf16. Ademas, su fidelidad numerica frente a la referencia en fp32 es superior a la del propio diffusers en bf16.

El paquete se publica bajo licencia Apache 2.0 y esta pensado para el ecosistema Loom (hrx-loom 0.2.0). El codificador de texto, el VAE y el tokenizer se leen sin modificaciones del checkpoint original, mientras que el transformer se toma de la copia en BF16 de Comfy-Org, ya que el publicador solo lo distribuye en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de flujo unico destilado (single-stream diffusion transformer) de 8 pasos, con codificador de texto Qwen3 y decodificador VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos principales); el modelo base dispone de INT8-ConvRot y Q8_0 GGUF en otros backends; F32 en el checkpoint del publicador |
| Idiomas soportados | no disponible (prompts en lenguaje natural, presumiblemente multilingue via Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | programas `.loom` y `model.json`; pesos subyacentes en safetensors (bf16) desde Comfy-Org/z_image_turbo |

## Arquitectura y entrenamiento

El modelo subyacente Z-Image-Turbo es un transformer de difusion de flujo unico (single-stream) destilado para generar imagenes en solo ocho pasos, sin classifier-free guidance. La canalizacion completa consta de tres componentes: un codificador de texto Qwen3 que procesa el prompt, el transformer de difusion que realiza el muestreo destilado y un decodificador VAE que convierte las latentes en pixeles. El paquete Loom no modifica estos componentes: el codificador de texto, el VAE y el tokenizer se leen sin cambios del checkpoint del publicador, y el transformer se toma de la copia BF16 de Comfy-Org porque el publicador solo lo distribuye en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del paquete es la implementacion de los programas Loom para `loom-serve`, que expone el modelo como endpoint compatible con OpenAI y consigue aceleraciones de 1,05x a 5,4x frente a alternativas (thenoise, stable-diffusion.cpp, diffusers) en el hardware probado, manteniendo una fidelidad numerica superior a diffusers bf16 respecto a la referencia fp32 (PSNR 30,49 frente a 29,57; LPIPS 0,032 frente a 0,037).

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural.
- Resoluciones soportadas: presets de 1024x1024 y geometrias alternativas como 768x1344.
- Generacion determinista: la misma semilla produce la misma imagen.
- Muestreo destilado en 8 pasos sin classifier-free guidance, lo que reduce el coste computacional por imagen.
- Servicio como endpoint compatible con OpenAI (`/v1/images/generations`), con respuesta en `b64_json` o formato de imagen.
- Endpoints de estado y catalogo (`/v1/status`, `/v1/models`) para monitorizar la carga del modelo.
- Soporte de multiples backends de GPU AMD a traves de hrx-loom 0.2.0 (probado en gfx1151).
- No dispone de tool calling, capacidades de agente ni modos de razonamiento; es un modelo puramente generativo de imagenes.

## Casos de uso

- Generacion de ilustraciones para prototipos de producto: con 19,70 s por imagen a 1024x1024 en Strix Halo, un equipo de diseno puede iterar visuales de forma interactiva sin depender de servicios en la nube.
- Creacion de assets para videojuegos o aplicaciones: el soporte de geometrias como 768x1344 permite generar fondos y elementos con la relacion de aspecto adecuada mediante peticiones HTTP estandar.
- Automatizacion de pipelines de contenido grafico: al exponer una API compatible con OpenAI, se integra en flujos existentes que ya consumen `/v1/images/generations` sin reescribir el cliente.
- Despliegue local en hardware AMD de sobremesa o portatil: el paquete esta pensado para GPUs AMD integradas en el Ryzen AI Max+ 395, lo que permite generar imagenes en local sin GPU dedicada NVIDIA.
- Reproducibilidad en investigacion: la generacion determinista por semilla facilita experimentos comparativos y auditorias de resultados.
- Evaluacion comparativa de backends de inferencia: el paquete incluye mediciones frente a thenoise, stable-diffusion.cpp y diffusers, util para decidir el stack de despliegue en entornos ROCm.
- Generacion de imagenes por lotes con control de coste: el muestreo en 8 pasos sin guidance reduce el tiempo por imagen frente a pipelines tradicionales de 20-50 pasos.

## Benchmarks y rendimiento

Resultados en Strix Halo (gfx1151), 1024x1024, 8 pasos, sin classifier-free guidance, segun la model card:

| Backend | Pesos | s/imagen | Aceleracion Loom | CLIPScore | PickScore |
|---|---|---|---|---|---|
| Loom (este paquete) | bf16 | 19,70 | — | 28,98 | 23,276 |
| thenoise (PyTorch), ROCm, torch.compile | bf16 | 20,77 | 1,05x | 28,88 | 23,292 |
| thenoise (PyTorch), ROCm, torch.compile | INT8-ConvRot | 20,79 | 1,06x | 28,91 | 23,279 |
| thenoise (PyTorch), ROCm, eager | INT8-ConvRot | 23,22 | 1,18x | 29,00 | 23,319 |
| thenoise (PyTorch), ROCm, via Lemonade | bf16 | 23,25 | 1,18x | 28,87 | 23,301 |
| stable-diffusion.cpp, ROCm, diffusion-fa | Q8_0 GGUF | 43,87 | 2,2x | 29,18 | 23,137 |
| stable-diffusion.cpp, Vulkan, diffusion-fa y vae-tiling | Q8_0 GGUF | 57,57 | 2,9x | 29,04 | 23,049 |
| diffusers bf16, PyTorch ROCm | bf16 | 106,01 | 5,4x | 29,07 | 23,292 |
| stable-diffusion.cpp, Vulkan, via Lemonade | bf16 | 112,97 | 5,7x | 29,18 | 23,070 |
| stable-diffusion.cpp, ROCm, diffusion-fa | bf16 | 169,63 | 8,6x | 29,11 | 23,136 |
| stable-diffusion.cpp, ROCm, via Lemonade | bf16 | 232,94 | 11,8x | 29,03 | 23,138 |

Fidelidad frente a la referencia PyTorch con los mismos prompts y ruido inicial:

| Backend | PSNR vs diffusers fp32 | LPIPS vs diffusers fp32 | LPIPS vs diffusers bf16 |
|---|---|---|---|
| Loom (este paquete) | 30,49 | 0,032 | 0,035 |
| diffusers bf16 | 29,57 | 0,037 | referencia |

El paquete Loom es la fila mas rapida en todas las rondas cronometradas y su PickScore esta a la par de diffusers bf16 (−0,016 con intervalo de confianza del 95 % de −0,071 a +0,035).

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada; el entorno de prueba usa 128 GB de memoria con una asignacion de 32 GB para la GPU (carve-out).
- GPU probada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con grafica Radeon 8060S.
- Otras GPUs AMD soportadas por hrx-loom 0.2.0 pueden ejecutar el paquete, aunque no han sido probadas segun la model card.
- No se documenta soporte para GPUs NVIDIA ni consumer de otras marcas en la informacion disponible.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` para materializar el paquete y `loom-serve --device=amdgpu --listen=127.0.0.1:8080 --model=z-image-turbo/model.json`.
- Latencia: 19,70 s por imagen a 1024x1024 con 8 pasos en el hardware de referencia; no se reporta throughput agregado ni latencia para otras resoluciones.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Despliegue | Rendimiento en Strix Halo |
|---|---|---|---|---|---|
| Z-Image-Turbo (via Loom) | Difusion destilada texto-a-imagen | 8 | Apache 2.0 | hrx-loom / loom-serve | 19,70 s/imagen (bf16) |
| Z-Image-Turbo (via thenoise) | Difusion destilada texto-a-imagen | 8 | Apache 2.0 | PyTorch ROCm con torch.compile | 20,77 s/imagen (bf16) |
| Z-Image-Turbo (via stable-diffusion.cpp) | Difusion destilada texto-a-imagen | 8 | Apache 2.0 | stable-diffusion.cpp (ROCm/Vulkan) | 43,87-232,94 s/imagen segun configuracion |
| Z-Image-Turbo (via diffusers) | Difusion destilada texto-a-imagen | 8 | Apache 2.0 | PyTorch ROCm | 106,01 s/imagen (bf16) |

La comparativa se limita a distintas implementaciones del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos competidores de otros desarrolladores. No disponible comparacion con alternativas como SDXL, FLUX u otros modelos de difusion.

## Limitaciones y advertencias

- El paquete solo ha sido probado en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); otras GPUs AMD soportadas por hrx-loom 0.2.0 no han sido validadas.
- No se documenta soporte para GPUs NVIDIA, por lo que no es una opcion para infraestructura CUDA convencional.
- El transformer se toma de la copia BF16 de Comfy-Org, no del checkpoint oficial del publicador (que solo distribuye F32); esto introduce una dependencia de un tercero para los pesos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual ni limitaciones idiomaticas del codificador de texto en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de hrx-loom 0.2.0 y de los repositorios de origen, cuyas condiciones deben verificarse por separado.
- El listener HTTP arranca antes de que finalice la preparacion del modelo; es necesario consultar `/v1/status` y `/v1/models` para saber cuando esta listo.
- No se reportan metricas de calidad para resoluciones distintas de 1024x1024 ni para otros presets como 768x1344.
- El modelo subyacente genera imagenes; no ofrece razonamiento, codigo ni capacidades de agente.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/Tongyi-MAI-Z-Image-Turbo-loom
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Pesos BF16 del transformer: https://huggingface.co/Comfy-Org/z_image_turbo
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Pull request de la tarjeta en hrx-loom-library: https://github.com/ROCm/hrx-loom-library/pull/126
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- thenoise (Lemonade SDK): https://github.com/lemonade-sdk/thenoise
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- diffusers: https://github.com/huggingface/diffusers
