# BennyDaBall/PiD-1.5-flux1-nvfp4-comfy

## Resumen

PiD 1.5 FLUX.1 / Z-Image NVFP4 es una cuantizacion de un solo archivo del decodificador PiD v1.5 de NVIDIA, publicada por BennyDaBall para su uso directo en ComfyUI. No es un modelo generativo de texto ni un LLM: es un decodificador de difusion en espacio de pixeles (pixel-diffusion decoder) que sustituye a la VAE tradicional de la familia FLUX.1 y devuelve una imagen de resolucion 4x superior a partir del latente de 16 canales generado por el modelo de etapa 1. El modelo base es `nvidia/PiD`, redistribuido en bf16 por Comfy-Org como PixelDiT y convertido aqui a NVFP4 con grupo de 16.

La relevancia practica esta en el empaquetado: reduce el archivo de 2,61 GB a 1,84 GB, se carga con un `UNETLoader` estandar de ComfyUI (sin loader personalizado ni parches del nucleo) y no exige hardware Blackwell, por lo que funciona en cualquier GPU que ya ejecute el bf16 original. Las capas criticas para la calidad se mantienen en bf16, lo que explica que este archivo sea mayor que sus hermanos qwen-image y flux2.

El flujo tipico es: etapa 1 (FLUX.1 dev/schnell o Z-Image-Turbo) a ~1 MP, decodificacion PiD de 4 pasos y salida a 4096x4096 en una sola pasada, o hasta 7680x4352 mediante el flujo con teselas. La licencia NSCLv1 restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PixelDiT (difusion en espacio de pixeles, decodificador latente a imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | NVFP4 grupo 16 con capas criticas en bf16; original bf16 disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | NSCLv1 (other), solo uso no comercial de investigacion y evaluacion, derivados incluidos |
| Formato de pesos | diffusion-single-file (safetensors), 1,84 GB |
| Base | `nvidia/PiD` v1.5 flux1, destilado de 4 pasos, via repackage Comfy-Org/PixelDiT |
| Pasos de muestreo | 4 (sigmas de destilacion exactas) |
| Factor de escala | 4x sobre el latente de entrada |
| Latentes soportados | FLUX.1 de 16 canales (FLUX.1 dev/schnell y Z-Image-Turbo) |
| Text encoder | `gemma_2_2b_it_elm_bf16.safetensors` (CLIPLoader tipo `pixeldit`) |
| Requisitos | ComfyUI >= 0.32 (probado en 0.33.0), cualquier GPU que ejecute PiD bf16 |

## Arquitectura y entrenamiento

El modelo es un decodificador de difusion que opera directamente en espacio de pixeles, en lugar de la decodificacion convolucional de una VAE. Toma el latente de 16 canales de la familia FLUX.1 y genera la imagen final mediante un muestreo de 4 pasos con los sigmas exactos del destilado, produciendo una salida de 4x la resolucion del latente de partida. La arquitectura subyacente es PixelDiT, segun el paper referenciado por el autor (arXiv:2605.23902), y el checkpoint deriva del destilado de 4 pasos de PiD v1.5 para la rama flux1.

El proceso de cuantizacion es la innovacion principal de esta ficha: conversion a NVFP4 con granularidad de grupo 16, manteniendo en bf16 un subconjunto de capas que concentran la calidad. Segun el autor, esta familia retiene mas calidad en pocas capas que sus equivalentes qwen-image y flux2, de ahi que el archivo resultante sea mayor. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o el proceso de alineacion del modelo base en la informacion proporcionada.

## Capacidades

- Decodificacion latente a imagen con factor de escala 4x sobre latentes FLUX.1 de 16 canales.
- Sustitucion directa de la VAE en flujos FLUX.1 dev, FLUX.1 schnell y Z-Image-Turbo.
- Decodificacion en una sola pasada hasta 4096x4096 con entrada de ~1 MP (cuadrado como caso optimo).
- Decodificacion por teselas sin costuras hasta 7680x4352 mediante ComfyUI-Latent-Tiled-PiD.
- Preservacion de detalle fino: rostros, rotulacion y bokeh a 100% de zoom, segun las comparativas A/B incluidas.
- Compatibilidad con image-to-image como pipeline declarado.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje; es exclusivamente un componente de vision por difusion.
- No dispone de modo thinking, audio ni capacidades multilingues.

## Casos de uso

- Restauracion y ampliacion de material grafico: partiendo de una imagen generada a 1024x1024 con Z-Image-Turbo, el decodificador produce 4096x4096 en una sola pasada, adecuado para impresion de pequeno formato o catalogos.
- Produccion de keyvisuals para campanas: el flujo con teselas permite llegar a 7680x4352 en 16:9, util para vallas, cabeceras web de alta densidad y material de prensa.
- Postproduccion de assets 3D o renders de baja resolucion: al aceptar latentes de la familia FLUX.1, se puede integrar en un pipeline existente que ya use esos modelos sin reentrenar nada.
- Archivado y reescalado de fondos de catalogo de e-commerce: el detalle en rotulacion a 100% de zoom hace viable ampliar imagenes con texto legible, un punto debil habitual de los upscalers genericos.
- Prototipado rapido en equipos con GPU de consumo: al no requerir Blackwell ni loaders personalizados, un investigador puede validar el decodificador en su estacion de trabajo antes de escalar a produccion.
- Investigacion en decodificacion latente: la comparativa A/B incluida permite estudiar la perdida de calidad introducida por NVFP4 frente a bf16 en un decodificador de difusion pixel-space.
- Generacion de material para revision editorial o academica: la licencia NSCLv1 cubre evaluacion e investigacion no comercial, encajando en entornos de publicacion cientifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta comparativas visuales cualitativas (mismo seed y mismo latente en ambos builds, con recortes al 100% de rostro, rotulacion y bokeh) y afirma identidad de pixeles con bf16 a 100% de zoom, pero no se proporcionan metricas numericas como FID, LPIPS o PSNR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse en ComfyUI junto al modelo de etapa 1, el consumo depende de la resolucion de salida y del uso de teselas.
- GPU recomendadas: cualquier GPU capaz de ejecutar PiD bf16; no se exige arquitectura Blackwell.
- Cabe en GPU de consumo: si, siempre que el flujo bf16 equivalente ya funcione en esa GPU; el archivo cuantizado ocupa 1,84 GB frente a 2,61 GB del original.
- Despliegue: ComfyUI >= 0.32 (probado en 0.33.0) con `UNETLoader`, nodo `PiDConditioning` y sampler de 4 pasos; extension ComfyUI-Latent-Tiled-PiD para el flujo con teselas, instalable desde ComfyUI Manager o el Comfy Registry.
- Dependencias adicionales: `pixel_space_vae.safetensors` en `ComfyUI/models/vae/` para el paso final de decodificacion y el text encoder `gemma_2_2b_it_elm_bf16.safetensors` con CLIPLoader tipo `pixeldit`.
- Latencia y throughput: el autor indica que decodifica mas rapido que el original bf16, sin cifras concretas.
- Envolvente practica: en pasada unica conviene mantener la salida en 4096 en el lado largo con entrada de ~1 MP; para 16:9 o resoluciones mayores, usar el flujo con teselas.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| PiD-1.5-flux1-nvfp4-comfy (esta ficha) | nvidia/PiD v1.5 flux1 | 1,84 GB | NVFP4 grupo 16 + bf16 selectivo | NSCLv1, no comercial | Latentes FLUX.1 de 16 canales, pasada unica hasta 4096 |
| PiD-1.5-qwenimage-nvfp4-comfy | nvidia/PiD v1.5 qwen-image | menor que esta build | NVFP4 grupo 16 | NSCLv1, no comercial | Latentes Qwen-Image |
| PiD-1.5-flux2-nvfp4-comfy | nvidia/PiD v1.5 flux2 | menor que esta build | NVFP4 grupo 16 | NSCLv1, no comercial | Latentes FLUX.2 |
| nvidia/PiD (bf16 original) | nvidia/PiD | 2,61 GB (repackage Comfy-Org) | bf16 | NSCLv1, no comercial | Referencia de calidad, sin cuantizar |

Los tres builds de la trilogia comparten licencia y metodologia de conversion; la diferencia esta en la familia de latentes soportada y en el tamano, mayor en esta variante porque conserva mas capas en bf16. No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas de upscaling de otros fabricantes.

## Limitaciones y advertencias

- Licencia NSCLv1: uso exclusivamente no comercial, de investigacion y evaluacion, incluyendo derivados. Cualquier explotacion comercial requiere autorizacion expresa del titular.
- La cuantizacion NVFP4, aunque preserva capas criticas en bf16, introduce una aproximacion numerica; el autor afirma identidad de pixeles con bf16 a 100% de zoom, pero no se aportan metricas objetivas que lo respalden.
- Envolvente de pasada unica mas estrecha que en los builds hermanos: mantener 4096 en el lado largo y entrada de ~1 MP; superarla sin el flujo con teselas degrada el resultado.
- Dependencia estricta del ecosistema ComfyUI >= 0.32 y de los nodos `PiDConditioning`; no es un checkpoint portable a otros frameworks de inferencia.
- Requiere artefactos adicionales (text encoder Gemma 2 2B, `pixel_space_vae.safetensors`) que deben coincidir en version con el repackage de Comfy-Org.
- El flujo con teselas depende de una extension de terceros (ComfyUI-Latent-Tiled-PiD), lo que anade un punto de fallo en produccion.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; la calidad final depende del modelo de etapa 1 y del latente de entrada.
- Conversion y validacion realizadas por un tercero no afiliado a NVIDIA ni a Comfy-Org; no hay garantia de soporte oficial.
- No se dispone de informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento, lo que limita la evaluacion de riesgos de representacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyDaBall/PiD-1.5-flux1-nvfp4-comfy
- Modelo base: https://huggingface.co/nvidia/PiD
- Paper de PiD: https://arxiv.org/abs/2605.23902
- Build hermano para Qwen-Image: https://huggingface.co/BennyDaBall/PiD-1.5-qwenimage-nvfp4-comfy
- Build hermano para FLUX.2: https://huggingface.co/BennyDaBall/PiD-1.5-flux2-nvfp4-comfy
- Extension de decodificacion por teselas: https://github.com/BennyDaBall930/ComfyUI-Latent-Tiled-PiD
- Perfil del autor en Comfy Registry: https://registry.comfy.org/publishers/bennydaball
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Apoyo al autor: https://ko-fi.com/bennydaball
