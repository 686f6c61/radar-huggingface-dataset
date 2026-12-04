# KingBlankSpace/coreml-pony-diffusion-v6-xl-iphone

## Resumen

Core ML conversion of Pony Diffusion V6 XL, an image generation model based on Stable Diffusion XL, optimised for the Apple Neural Engine on iPhone and iPad (iOS 18 or later). The conversion is published by the user KingBlankSpace and is designed for the offline application Stable DPhone, although it follows the layout of Apple's ml-stable-diffusion so it can be used with any Core ML pipeline. The original weights come from AstraliteHeart/pony-diffusion-v6, a fine-tune of SDXL specialised in anime and stylised illustration.

The repository contains uncompiled `.mlpackage` files that must be compiled on the device or with `xcrun coremlcompiler`. The UNet runs with batch size 1 (positive and negative passes are executed sequentially), uses 6-bit k-means palettisation and a chunked SPLIT_EINSUM_V2 attention scheme capped at 512×4096 values per head and chunk. A single multifunction model stores the weights once and exposes four resolutions: 768×768, 640×960 (portrait), 960×640 (landscape) and 1024×1024.

The relevance of this release lies in bringing a full SDXL-class text-to-image model to on-device inference on Apple hardware, with a repository size of 2.9 GB and no dependency on cloud services. It is a niche artefact: zero downloads and zero likes at the time of the data snapshot, and its intended audience is developers building offline image generation apps for iOS. The model inherits the content orientation of the Pony family and is tagged as not safe for all audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + VAE + doble text encoder CLIP), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; prompts de 77 tokens por encoder) |
| Tipos de cuantizacion | 6 bits con palettizacion k-means en UNet y text encoders; VAE en float16 |
| Idiomas soportados | no disponible (los prompts se procesan via CLIP ViT-L y OpenCLIP ViT-bigG, predominantemente ingles) |
| Licencia | Fair AI Public License 1.0-SD (VAE fp16-fix bajo MIT) |
| Formato de pesos | `.mlpackage` sin compilar (Core ML), funciones multifuncion con pesos compartidos |

## Arquitectura y entrenamiento

El modelo es una conversion, no un entrenamiento nuevo. La base es Pony Diffusion V6 XL, un fine-tune de SDXL orientado a ilustracion anime y estilizada, del que se conservan los pesos. La conversion se realizo en Linux con coremltools 9.0, ml-stable-diffusion (commit ea2805d) y diffusers 0.30.2. El UNet se exporta con batch size 1 y atencion tipo SPLIT_EINSUM_V2 troceada a un maximo de 512×4096 valores por cabeza y chunk, lo que permite resolver cualquier resolucion de entrada sin recompilar el grafo.

El VAE utilizado es madebyollin/sdxl-vae-fp16-fix en float16, con decodificador y codificador (para img2img) bajo las mismas funciones multifuncion. Los text encoders son CLIP ViT-L y OpenCLIP ViT-bigG, ambos a 6 bits, y exponen la penultima capa mas la salida pooled. Las entradas del modelo son `sample`, `timestep`, `encoder_hidden_states` (1×2048×1×77), `time_ids` (1×6) y `text_embeds` (1×1280), todas en float16. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni dataset de entrenamiento adicional.

## Capacidades

- Generacion de imagenes text-to-image en cuatro resoluciones: 768×768, 640×960, 960×640 y 1024×1024.
- Generacion img2img mediante el codificador del VAE incluido.
- Inferencia totalmente offline en el Neural Engine de iPhone e iPad con iOS 18 o superior.
- Ejecucion con prompts negativos y classifier-free guidance (CFG), con passes positivos y negativos secuenciales.
- Soporte de etiquetas de calidad propias de Pony (`score_9`, `score_8_up`, etc.) y de origen (`source_anime`, entre otras).
- Estilo especializado en ilustracion anime y personajes estilizados.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente generativo de imagen.

## Casos de uso

- Aplicaciones iOS de generacion de imagenes offline: integracion de los `.mlpackage` en una app Swift para producir ilustraciones sin conexion, aprovechando el Neural Engine y evitando costes de API.
- Prototipado de personajes anime: uso de las etiquetas de calidad de Pony y de prompts descriptivos para generar bocetos de personajes con coherencia de estilo.
- Generacion img2img para retoque estilizado: el codificador del VAE permite partir de una imagen del carrete y aplicar transformaciones de estilo sin salir del dispositivo.
- Creacion de fondos y assets para juegos indie: resoluciones 640×960 y 960×640 adecuadas para pantallas moviles, con reescalado posterior mediante Real-ESRGAN AnimeVideo v3 (3× hasta 2304×2304).
- Demos y pruebas de concepto de IA generativa en ferias o entornos sin red: el caracter offline del modelo elimina la dependencia de infraestructura cloud.
- Investigacion sobre inferencia on-device: banco de pruebas para medir latencia y consumo energetico de un SDXL cuantizado a 6 bits en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que 768×768 es aproximadamente el doble de rapido que 1024×1024 en el Neural Engine, sin cifras absolutas de latencia ni de calidad (FID, CLIP score u otras metricas).

## Requisitos de hardware

- Hardware objetivo: iPhone o iPad con Neural Engine y iOS 18 o superior; el modelo esta pensado para ejecucion on-device, no para GPU de escritorio.
- VRAM: no aplica en el sentido convencional; el modelo reside en memoria unificada del dispositivo. El repositorio ocupa 2.9 GB, y la cuantizacion a 6 bits reduce la huella frente a los pesos originales en float16.
- GPU de escritorio: no se documenta soporte para A100, H100 ni RTX 4090; el formato Core ML esta orientado a Apple Silicon y al Neural Engine.
- Despliegue: Core ML con `.mlpackage` sin compilar, compilables en el dispositivo o con `xcrun coremlcompiler`; compatible con el layout de Apple ml-stable-diffusion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Configuracion recomendada: sampler Euler a, 25 pasos, CFG 7, etiquetas de calidad al inicio del prompt.
- Latencia y throughput: no disponibles mas alla de la relacion cualitativa 768×768 frente a 1024×1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KingBlankSpace/coreml-pony-diffusion-v6-xl-iphone | no disponible | hasta 1024×1024 | Core ML (.mlpackage) | Fair AI Public License 1.0-SD | Hugging Face, 0 descargas |
| AstraliteHeart/pony-diffusion-v6 (base) | no disponible | hasta 1024×1024 | safetensors / diffusers | Fair AI Public License 1.0-SD | Hugging Face, ampliamente usado |
| Apple ml-stable-diffusion (conversiones de referencia) | no disponible | variable | Core ML | MIT (codigo) | GitHub de Apple |

La comparativa se limita a estos tres referentes porque la informacion disponible no incluye otros modelos comparables de la misma categoria con datos verificables. El modelo base y esta conversion comparten licencia y arquitectura; la diferencia principal es el formato y el objetivo de despliegue (Apple Neural Engine frente a GPU convencional).

## Limitaciones y advertencias

- Modelo etiquetado como not-for-all-audiences: puede generar contenido para adultos o sensible; el autor declara que la responsabilidad del contenido generado recae en el usuario.
- Licencia Fair AI Public License 1.0-SD: impone restricciones de uso que deben revisarse antes de cualquier explotacion comercial; no es una licencia permisiva tipo MIT o Apache.
- Alucinacion visual: como todo modelo de difusion, puede producir anatomia incorrecta, texto ilegible en la imagen y artefactos en las manos o en composiciones complejas.
- Idiomas: los text encoders CLIP estan predominantemente entrenados en ingles; los prompts en castellano pueden degradar la calidad del resultado.
- Ambito estilistico limitado: el fine-tune esta especializado en anime e ilustracion estilizada, por lo que el fotorrealismo no es su punto fuerte.
- Dependencia de hardware Apple: no es ejecutable en GPU NVIDIA o AMD sin reconversion; el formato `.mlpackage` requiere compilacion previa.
- Rendimiento no verificado: sin benchmarks publicados ni descargas registradas, no hay evidencia externa de calidad ni de estabilidad en produccion.
- Fecha de creacion del repositorio poco habitual (2026-12-03 en los metadatos), lo que conviene contrastar antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingBlankSpace/coreml-pony-diffusion-v6-xl-iphone
- Modelo base Pony Diffusion V6: https://huggingface.co/AstraliteHeart/pony-diffusion-v6
- Licencia Fair AI Public License 1.0-SD: https://freedevproject.org/faipl-1.0-sd/
- Apple ml-stable-diffusion: https://github.com/apple/ml-stable-diffusion
- VAE fp16-fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
