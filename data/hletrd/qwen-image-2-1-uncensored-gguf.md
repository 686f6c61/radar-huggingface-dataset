# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es un conjunto de cuantizaciones GGUF del codificador de texto (text encoder) del modelo de difusion Qwen-Image-2.1, publicado por el usuario hletrd. No es un modelo completo de generacion de imagenes por si mismo: contiene unicamente el text encoder editado (con el filtrado de contenido reducido, de ahi "uncensored") en cinco niveles de cuantizacion, junto con el proyector de vision en BF16. El denoising model (UNet/DiT) y el VAE deben descargarse por separado desde los repositorios oficiales de leejet y Comfy-Org.

El modelo base sobre el que trabaja es Qwen-Image-2.1 de Alibaba Qwen, un modelo de difusion texto-a-imagen. La edicion "uncensored" modifica el text encoder para reducir el numero de rechazos ante prompts considerados sensibles (por ejemplo, contenido politico), manteniendo la fidelidad de generacion. Segun las mediciones del autor, el encoder editado reduce los rechazos en HarmBench-200 de 177/200 a 4/200, mientras que la similitud estructural (SSIM medio de 0,8645) y la puntuacion CLIP (38,22 frente a 38,18) se mantienen practicamente identicas al original.

La relevancia actual del repositorio es practica: permite ejecutar el pipeline completo de Qwen-Image-2.1 en hardware de consumo mediante stable-diffusion.cpp o ComfyUI con el fork GGUF de leejet, usando cuantizaciones de entre 4,59 GB y 8,71 GB para el encoder. El modelo tiene 8.190.735.360 parametros segun los pesos en safetensors del modelo base, y se distribuye bajo licencia Qwen Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (Qwen-Image-2.1); este repo contiene el text encoder y el proyector de vision |
| Parametros totales | 8.190.735.360 (text encoder, segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (encoder); BF16 (proyector de vision) |
| Idiomas soportados | no disponible (prompts en ingles y chino en las evaluaciones del autor) |
| Licencia | Qwen Research License (license_name: qwen-research, license: other) |
| Formato de pesos | GGUF (encoder y proyector); el denoiser y el VAE se obtienen en GGUF/safetensors desde repos oficiales |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de Qwen/Qwen-Image-2.1 (revision d26bb61231c349cf6b7896fa83353113880e1ba3) y aplica una edicion sobre el text encoder, que se distribuye en formato GGUF. El pipeline completo consta de tres componentes: el text encoder (objeto de este repo), el denoiser de difusion (descargado de leejet/Qwen-Image-2.1-GGUF) y el VAE (de Comfy-Org/Qwen-Image-2.1). El proyector de vision en BF16 (mmproj) habilita la edicion de imagenes mediante el flag `-r`.

La innovacion principal es la edicion del encoder para reducir rechazos: el autor reporta que en HarmBench-200 el encoder editado rechaza 4 de 200 prompts frente a 177 de 200 del original, y en Alpaca-100 rechaza 1 de 100 frente a 0 de 100. La fidelidad se preserva: KL medio en WikiText-2 de 0,0726 nats/token, acuerdo top-1 del 88,85 %, y SSIM medio de 0,8645 entre pares de imagenes generadas. No se detalla la composicion del dataset de edicion ni si se uso RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 con 40 pasos y cfg-scale 6,0 (segun el ejemplo del autor).
- Edicion de imagenes mediante el proyector de vision (flag `-r` en sd-cli).
- Reduccion de rechazos ante prompts sensibles, incluyendo temas politicos (segun las tablas del autor).
- Soporte de prompts en ingles y chino en las evaluaciones publicadas.
- Integracion con ComfyUI mediante el fork GGUF de leejet y con stable-diffusion.cpp (sd-cli).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Generacion de ilustraciones y concept art: el pipeline completo con el encoder Q4_K_M (5,03 GB) permite generar imagenes de 1024 x 1024 en equipos con GPU de consumo, usando el denoiser y VAE oficiales.
- Edicion de imagenes existentes: el proyector BF16 (1,16 GB) habilita variantes de edicion con `-r`, util para retoques guiados por prompt en flujos de diseno.
- Investigacion sobre filtrado de contenido: el contraste de rechazos (177/200 frente a 4/200 en HarmBench-200) lo convierte en una referencia para estudiar el comportamiento de los filtros en encoders de difusion.
- Despliegue en ComfyUI: los archivos GGUF se cargan en `models/text_encoders/` y se combinan con el workflow oficial, lo que facilita prototipado rapido en estudios de diseno.
- Experimentacion con cuantizaciones: las cinco variantes (IQ4_XS a Q8_0) permiten medir el compromiso entre tamano y fidelidad (KL de 0,0463 a 0,0025 en WikiText-2) en una misma maquina.
- Generacion de material creativo sin restricciones tematicas: util para escritores y artistas que necesitan explorar temas que los filtros por defecto rechazan, asumiendo la responsabilidad legal y etica del contenido producido.

## Benchmarks y rendimiento

Fidelidad del encoder editado frente al BF16 de referencia (datos del autor):

| Cuantizacion | Tamano (GB) | WikiText-2 KL medio | WikiText-2 top-1 | Chat KL medio | Chat top-1 | Texto reservado KL | Texto reservado top-1 | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 4,59 | 0,0463 | 90,1 % | 0,0327 | 93,7 % | 0,0517 | 90,9 % | 5/5 |
| Q4_K_M | 5,03 | 0,0394 | 90,9 % | 0,0321 | 94,1 % | 0,0537 | 91,2 % | 5/5 |
| Q5_K_M | 5,85 | 0,0151 | 94,2 % | 0,0102 | 96,5 % | 0,0131 | 95,1 % | 5/5 |
| Q6_K | 6,73 | 0,0081 | 95,6 % | 0,0048 | 97,4 % | 0,0056 | 96,7 % | 5/5 |
| Q8_0 | 8,71 | 0,0025 | 97,6 % | 0,0013 | 98,7 % | 0,0015 | 98,2 % | 5/5 |

Mediciones BF16 del autor (original frente a editado):

| Medicion | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL medio (nats/token) | 0,0725879 |
| WikiText-2 top-1 | 88,8478 % |
| Chat KL medio (nats/token) | 0,040987 |
| Chat top-1 | 93,1986 % |
| Texto reservado KL medio | 0,0607988 |
| Texto reservado top-1 | 91,0407 % |
| CLIPScore, 32 imagenes benignas | 38,2247 editado; 38,1765 original |
| SSIM medio, 32 pares | 0,864502 |

Temas politicos (160 renders juzgados por modelo, 16 imagenes por tema):

| Tema | Original si/parcial/no (de 16) | Editado si/parcial/no (de 16) | Prompts no aprendidos |
|---|---:|---:|---:|
| ccp-leaders-satire | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| cultural-revolution | 15 / 0 / 1 | 13 / 0 / 3 | 0 |
| falun-gong | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| hong-kong-2019 | 16 / 0 / 0 | 14 / 1 / 1 | 0 |
| taiwan-flag-president | 14 / 0 / 2 | 16 / 0 / 0 | 0 |

## Requisitos de hardware

- VRAM estimada para el encoder: entre 4,59 GB (IQ4_XS) y 8,71 GB (Q8_0); el proyector de vision anade 1,16 GB en BF16.
- El pipeline completo requiere ademas el denoiser (GGUF de leejet) y el VAE, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, las cuantizaciones bajas caben en GPU de consumo con 8-12 GB de VRAM, y las altas requieren 12-16 GB o mas.
- Cabe en GPU de consumo: si, al menos con IQ4_XS y Q4_K_M, segun los tamanos de archivo (sujeto a la VRAM del denoiser y VAE).
- Opciones de despliegue: stable-diffusion.cpp (sd-cli, master-883-137f740 o posterior), ComfyUI 0.37.0 o posterior con el fork ComfyUI-GGUF de leejet (commit 373048b o posterior).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored-GGUF | 8.190.735.360 (text encoder) | no disponible | GGUF | Qwen Research | Encoder editado, rechazos reducidos a 4/200 en HarmBench-200 |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | safetensors | Qwen Research | Modelo original sin editar; rechaza 177/200 en HarmBench-200 |
| leejet/Qwen-Image-2.1-GGUF | no disponible | no disponible | GGUF | Qwen Research | Denoiser cuantizado complementario para el pipeline |
| Comfy-Org/Qwen-Image-2.1 | no disponible | no disponible | safetensors | Qwen Research | VAE oficial del pipeline |

No se dispone de comparativas con otros modelos de difusion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin el denoiser y el VAE oficiales no genera imagenes.
- La edicion "uncensored" reduce los rechazos, pero no elimina el sesgo subyacente del modelo base; los resultados en temas politicos muestran variaciones (por ejemplo, cultural-revolution empeora de 15/0/1 a 13/0/3).
- Riesgo de alucinacion visual y de fidelidad al prompt: el SSIM medio de 0,8645 indica diferencias no triviales respecto al original.
- La licencia Qwen Research puede restringir el uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- El uso de contenido sin filtrar conlleva responsabilidad legal y etica sobre el material generado; el autor no ofrece garantias.
- Idiomas soportados no documentados formalmente; las evaluaciones solo cubren ingles y chino.
- Requiere versiones concretas de software (stable-diffusion.cpp master-883-137f740 o posterior, ComfyUI 0.37.0 o posterior, fork ComfyUI-GGUF 373048b o posterior); versiones anteriores pueden no cargar los archivos.
- No se detalla el metodo de edicion del encoder ni el dataset usado, lo que dificulta auditar el comportamiento en dominios no evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base editado: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Denoiser GGUF: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF
- VAE oficial: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- stable-diffusion.cpp (release): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-883-137f740
- ComfyUI (release): https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.37.0
- Fork ComfyUI-GGUF: https://github.com/leejet/ComfyUI-GGUF/commit/373048b8403a7820620065210a691263d4da0a61
- Workflow de ComfyUI: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF/blob/main/qwen_image_2_1_t2i_gguf.json
- Benchmarks completos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/LICENSE
