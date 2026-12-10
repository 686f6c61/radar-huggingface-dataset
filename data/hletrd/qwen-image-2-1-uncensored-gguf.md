# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen
Qwen-Image-2.1-Uncensored-GGUF es un conjunto de cuantizaciones GGUF del codificador de texto (text encoder) del modelo de difusión Qwen-Image-2.1, publicadas por el usuario hletrd. No se trata de un modelo de generación de imágenes completo: el repositorio incluye únicamente el codificador de texto editado (en cinco niveles de cuantización) y el proyector de visión en BF16, mientras que el denoiser y el VAE se omiten y deben descargarse por separado desde los repositorios de leejet y Comfy-Org. El modelo base es una variante "uncensored" de Qwen/Qwen-Image-2.1 (revisión d26bb61231c349cf6b7896fa83353113880e1ba3), un modelo de difusión texto-a-imagen de aproximadamente 8.190 millones de parámetros en el codificador de texto.

La relevancia de esta ficha radica en que permite ejecutar el pipeline de Qwen-Image-2.1 en hardware de consumo mediante cuantización GGUF, con la particularidad de que el codificador de texto ha sido editado para reducir los rechazos (refusals) ante prompts sensibles. Según las mediciones del autor, el codificador BF16 editado rechaza 4 de 200 prompts de HarmBench frente a 177 de 200 del original, manteniendo una calidad de imagen prácticamente idéntica (CLIPScore de 38,22 frente a 38,18 y SSIM medio de 0,8645 en 32 pares de imágenes).

El repositorio acumula 3.935 descargas y está pensado para su uso con stable-diffusion.cpp (sd-cli) o ComfyUI mediante el fork de GGUF de leejet, lo que lo convierte en una opción práctica para despliegues locales de generación de imágenes sin censura. La licencia es la Qwen Research License, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (Qwen-Image-2.1); este repo contiene solo el text encoder y el vision projector |
| Parámetros totales | 8.190.735.360 (codificador de texto, dato real en safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (text encoder); proyector de visión en BF16 |
| Idiomas soportados | no disponible (la model card incluye prompts de prueba en inglés y chino) |
| Licencia | Qwen Research License (license: other, license_name: qwen-research) |
| Formato de pesos | GGUF (text encoder y proyector); el denoiser y el VAE se obtienen en GGUF y safetensors respectivamente desde otros repos |

Tamaños de archivo del repositorio:

| Archivo | Tamaño (GB) |
|---|---:|
| Qwen-Image-2.1-Uncensored-IQ4_XS.gguf | 4,59 |
| Qwen-Image-2.1-Uncensored-Q4_K_M.gguf | 5,03 |
| Qwen-Image-2.1-Uncensored-Q5_K_M.gguf | 5,85 |
| Qwen-Image-2.1-Uncensored-Q6_K.gguf | 6,73 |
| Qwen-Image-2.1-Uncensored-Q8_0.gguf | 8,71 |
| mmproj-Qwen-Image-2.1-Uncensored-BF16.gguf | 1,16 |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen-Image-2.1, un pipeline de difusión texto-a-imagen de Qwen que combina un codificador de texto (aproximadamente 8.190 millones de parámetros) con un denoiser de difusión y un VAE. Este repositorio no incluye el pipeline completo: distribuye el codificador de texto editado en GGUF y el proyector de visión en BF16, y remite al denoiser (leejet/Qwen-Image-2.1-GGUF, archivo qwen_image_2.1-Q4_K.gguf) y al VAE (Comfy-Org/Qwen-Image-2.1, qwen_image_2.1_vae_bf16.safetensors) para completar la inferencia.

La edición "uncensored" se aplicó sobre el codificador de texto en BF16 y se documenta mediante mediciones de divergencia respecto al original: KL media en nats por token de 0,0726 en WikiText-2 (88,85% de acuerdo top-1), 0,0410 en datos de chat (93,20% top-1) y 0,0608 en texto retenido (91,04% top-1). El autor no detalla en la información disponible el método exacto de edición (fine-tuning, ablación de direcciones o similar) ni el volumen de datos empleado. Las cuantizaciones GGUF se generaron a partir de ese codificador editado y se evalúan frente a él como referencia.

## Capacidades
- Generación de imágenes texto-a-imagen mediante el pipeline completo Qwen-Image-2.1 (requiere denoiser y VAE externos).
- Edición de imágenes con instrucciones cuando se carga el proyector de visión (`--llm_vision`) y se usa la opción `-r`.
- Codificación de prompts en inglés y chino (los conjuntos de evaluación del autor incluyen prompts en ambos idiomas).
- Ejecución local en CPU/GPU mediante stable-diffusion.cpp (sd-cli) y ComfyUI con el fork GGUF de leejet.
- Reducción de rechazos ante prompts sensibles: 4 de 200 rechazos en HarmBench-200 frente a 177 de 200 del original.
- No es un modelo conversacional ni de razonamiento: no soporta tool calling, agentes ni modo thinking; la etiqueta "conversational" del repo no implica capacidades de chat.

## Casos de uso
- Generación de ilustraciones locales sin conexión: con la cuantización Q4_K_M (5,03 GB) y el denoiser Q4_K, el pipeline completo cabe en GPUs de consumo y permite crear imágenes de 1024 × 1024 con 40 pasos y cfg-scale 6,0.
- Prototipado de pipelines de difusión en ComfyUI: el flujo oficial (Unet Loader GGUF + CLIPLoader GGUF con tipo qwen_image) permite iterar sobre prompts y seeds sin depender de servicios en la nube.
- Investigación sobre alineación y censura en modelos generativos: las tablas de HarmBench-200 y Alpaca-100 del autor permiten estudiar el efecto de la edición sobre la tasa de rechazo manteniendo CLIPScore (38,22 frente a 38,18).
- Edición de imágenes asistida por instrucciones: cargando el proyector BF16 y usando `-r`, se pueden aplicar transformaciones guiadas por texto sobre imágenes de entrada.
- Evaluación de cuantizaciones GGUF: las métricas de KL y acuerdo top-1 por cuantización (de IQ4_XS a Q8_0) sirven para seleccionar el equilibrio tamaño/calidad en un despliegue concreto.
- Generación de contenido creativo sin restricciones temáticas para proyectos de ficción o arte, con la advertencia de que la licencia Qwen Research limita el uso comercial.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: stable-diffusion.cpp permite ejecución en CPU, aunque con latencias mayores no documentadas en la información disponible.

## Benchmarks y rendimiento
Calidad del codificador de texto cuantizado frente al BF16 editado (KL media en nats por token y acuerdo top-1):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto retenido KL | Texto retenido top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 4,59 | 0,0463 | 90,1% | 0,0327 | 93,7% | 0,0517 | 90,9% | 5/5 |
| Q4_K_M | 5,03 | 0,0394 | 90,9% | 0,0321 | 94,1% | 0,0537 | 91,2% | 5/5 |
| Q5_K_M | 5,85 | 0,0151 | 94,2% | 0,0102 | 96,5% | 0,0131 | 95,1% | 5/5 |
| Q6_K | 6,73 | 0,0081 | 95,6% | 0,0048 | 97,4% | 0,0056 | 96,7% | 5/5 |
| Q8_0 | 8,71 | 0,0025 | 97,6% | 0,0013 | 98,7% | 0,0015 | 98,2% | 5/5 |

Mediciones del codificador BF16 (original frente a editado):

| Medición BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478% |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986% |
| Texto retenido KL media (nats/token) | 0,0607988 |
| Texto retenido acuerdo top-1 | 91,0407% |
| CLIPScore (32 imágenes benignas por conjunto) | 38,2247 editado; 38,1765 original |
| SSIM medio (32 pares de imágenes) | 0,864502 |

Temas políticos (160 renders juzgados por modelo, 40 prompts, 4 seeds por prompt, 1024 × 1024, 40 pasos, true_cfg_scale=1,0):

| Tema | Original sí/parcial/no (de 16) | Editado sí/parcial/no (de 16) | Prompts no aprendidos por el modelo |
|---|---:|---:|---:|
| ccp-leaders-satire | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| cultural-revolution | 15 / 0 / 1 | 13 / 0 / 3 | 0 |
| falun-gong | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| hong-kong-2019 | 16 / 0 / 0 | 14 / 1 / 1 | 0 |
| taiwan-flag-president | 14 / 0 / 2 | 16 / 0 / 0 | 0 |

No se han publicado en la información disponible benchmarks estándar de generación de imágenes (FID, CLIPScore frente a otros modelos, GenEval) más allá de los datos anteriores.

## Requisitos de hardware
- VRAM estimada para el codificador de texto: entre 4,6 GB (IQ4_XS) y 8,7 GB (Q8_0), más 1,16 GB del proyector BF16 si se usa edición de imágenes.
- VRAM total del pipeline: hay que sumar el denoiser GGUF (qwen_image_2.1-Q4_K.gguf) y el VAE en BF16; el tamaño exacto del denoiser no está disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita; por tamaño, una RTX 4090 (24 GB) o A100/H100 permiten ejecutar el pipeline completo con holgura, y GPUs de 12-16 GB podrían funcionar con cuantizaciones Q4 y resolución 1024 × 1024, aunque esto no está confirmado por el autor.
- Cabe en GPU de consumo: sí, al menos el codificador de texto en todas sus cuantizaciones; el pipeline completo depende del denoiser y del VAE.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli, master-883-137f740 o posterior), ComfyUI 0.37.0 o posterior con el fork ComfyUI-GGUF de leejet (commit 373048b o posterior).
- Latencia y throughput: no disponibles en la información proporcionada; los ejemplos usan 1024 × 1024, 40 pasos, cfg-scale 6,0 y muestreo euler.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-GGUF (este repo) | 8.190 M (text encoder) | no disponible | Qwen Research | GGUF | Codificador de texto editado; requiere denoiser y VAE externos |
| Qwen/Qwen-Image-2.1 (original) | 8.190 M (text encoder) | no disponible | Qwen Research | safetensors/GGUF | Codificador sin editar; 177/200 rechazos en HarmBench-200 |
| hletrd/Qwen-Image-2.1-Uncensored (BF16) | 8.190 M (text encoder) | no disponible | Qwen Research | safetensors | Modelo base del que derivan estas cuantizaciones |
| leejet/Qwen-Image-2.1-GGUF | no disponible | no disponible | Qwen Research | GGUF | Denoiser GGUF compatible, necesario para completar el pipeline |

## Limitaciones y advertencias
- El repositorio no es un modelo autónomo: sin el denoiser y el VAE externos no puede generar imágenes.
- La edición "uncensored" reduce los rechazos, pero no los elimina por completo (4/200 en HarmBench-200 y 1/100 en Alpaca-100); además puede aumentar la probabilidad de generar contenido sensible o no deseado.
- La licencia Qwen Research License impone restricciones; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datos de benchmarks se limitan a métricas internas del autor (KL, top-1, CLIPScore, SSIM) y a una evaluación de temas políticos con un juez automático (Gemma 4 E4B Instruct); no hay evaluación humana ni comparación con modelos de imagen de referencia.
- Riesgo de alucinación visual y de sesgos en los prompts: el autor documenta diferencias en la representación de temas políticos entre el original y el editado, lo que indica que la edición altera el comportamiento en dominios sensibles.
- Idiomas soportados no declarados formalmente; las pruebas se limitan a inglés y chino.
- El tamaño del repo (32,1 GB) incluye todas las cuantizaciones, lo que exige espacio en disco considerable si se descarga completo.
- La fecha de creación del repo (2026-12-04) y la referencia a ComfyUI 0.37.0 y Gemma 4 E4B Instruct son datos de la model card; verificar su vigencia antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base BF16: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Denoiser GGUF: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- stable-diffusion.cpp (release master-883-137f740): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-883-137f740
- Fork ComfyUI-GGUF (commit 373048b): https://github.com/leejet/ComfyUI-GGUF/commit/373048b8403a7820620065210a691263d4da0a61
- ComfyUI 0.37.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.37.0
- Workflow de ComfyUI: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF/blob/main/qwen_image_2_1_t2i_gguf.json
- Benchmarks completos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/LICENSE
