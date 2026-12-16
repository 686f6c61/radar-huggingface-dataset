# kefallrain/moss-turbo-z3

## Resumen

MOSS-Image-Base Turbo v1.1 es un modelo de difusión texto-a-imagen derivado por fine-tuning de `OpenMOSS-Team/MOSS-Image-Base`, publicado por el usuario kefallrain. Su objetivo es acelerar la generación de imágenes mediante destilación (DMD) sobre un backbone de flow-matching, reduciendo el número de pasos de muestreo de 50 (configuración base) a 10, 8 o 6 pasos según la variante. Se distribuye como LoRA en formato safetensors, con versiones empaquetadas para ComfyUI y una variante cuantizada a INT8 (ConvRot) de 5,06 GiB.

La relevancia del modelo radica en que mantiene fidelidad estructural y de detalle frente a la base de 50 pasos con una fracción del coste de inferencia: en una RTX 5080 de 16 GB el muestreo DiT a 1024×1024 tarda 1,72–1,74 s con 10 pasos, y en una RTX 4060 Ti de 16 GB baja de 5,72–5,94 s (10 pasos) a 3,90–4,05 s (6 pasos, variante Fast). No es un modelo de lenguaje, sino un acelerador de un pipeline de síntesis de imagen completo (codificador de prompt Qwen3.5-9B + DiT + VAE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con flow-matching (backbone DiT de MOSS-Image-Base), destilada con DMD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | INT8 (ConvRot, 5,06 GiB); pesos LoRA en BF16/FP16 (1,11–1,48 GiB) |
| Idiomas soportados | no disponible (los prompts se codifican con Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA split QKV y fused QKV para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por destilación del checkpoint base `OpenMOSS-Team/MOSS-Image-Base`, que emplea un transformer de difusión (DiT) con formulación de flow-matching. La destilación utiliza DMD (Distribution Matching Distillation) para colapsar el muestreo de 50 pasos con CFG 3.0 y SLG-22 en trayectorias de 10, 8 o 6 pasos con CFG 1.0, sampler euler, shift 5.0 y sin SLG, bajo un schedule sigma `tail-dense (p=1.4)`.

La versión v1.1 introduce una línea dual: la variante Quality (10 pasos) y la variante Fast (8 pasos para uso diario y 6 pasos para borradores). Frente a v1, v1.1 mejora SSIM en +0,034 (conjunto abierto) y +0,031 (held-out), y eleva la correlación de detalle de alta frecuencia (`rho_high`) un 29 % con la misma latencia de 10 pasos. La variante Fast de 8 pasos reduce el tiempo de DiT aproximadamente un 16 % respecto a 10 pasos y supera a v1 de 10 pasos en SSIM, `rho_high` y error de borde `S10`.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 y resoluciones no cuadradas como 896×1280 o 1280×896.
- Muestreo acelerado en 10, 8 o 6 pasos según la variante, con CFG 1.0 y sampler euler.
- Compatibilidad con LoRA de estilo y de personaje no vistos durante el entrenamiento (evaluados en el benchmark de 32 prompts).
- Preservación de texto en cartelería y tipografía en escenas con señalización.
- Rendimiento estable en escenas de tonos oscuros (métrica `q05 ΔL` de sombras).
- Integración con ComfyUI mediante pesos fused QKV y split QKV.
- Super-resolución 1K→4K disponible en el proyecto hermano `comfyui-moss-sr` (no incluida en este repositorio).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de imagen.

## Casos de uso

- Render final de ilustración y fotografía sintética: usar la variante v1.1 de 10 pasos con schedule `tail-dense p=1.4` para obtener la máxima fidelidad estructural (SSIM 0,568 en el benchmark abierto) en escenas de tonos oscuros y con tipografía.
- Iteración rápida de prompts y composición: la variante v1.1-Fast de 6 pasos reduce el tiempo de DiT un 32 % (3,90–4,05 s en RTX 4060 Ti a 1024×1024), adecuada para explorar layouts antes de un render final.
- Producción en ComfyUI: los ficheros `comfy_fused_qkv` (1,48 GiB) y `split_qkv` (1,11 GiB) se cargan como LoRA sobre el pipeline MOSS-Image-Base, permitiendo flujos con stack de LoRA de estilo sin reentrenar.
- Despliegue con VRAM limitada: la variante INT8 ConvRot de 5,06 GiB permite ejecutar el pipeline en GPUs consumer de 16 GB (RTX 5080, RTX 4060 Ti) con tiempos E2E de 4,17 s y 9,44 s respectivamente a 896×1280 con LoRA de estilo apilado.
- Generación de material gráfico con texto legible: el modelo mantiene texto de cartelería nítido, útil para mockups de señalización y banners.
- Borradores en lote para curación de datasets: la variante de 6 pasos permite generar grandes volúmenes de candidatos y filtrar por métricas antes de un render de calidad.
- Integración en pipelines de diseño asistido: al ser un LoRA sobre un base Apache 2.0, se puede versionar y combinar con otros LoRA de estilo en un flujo de CI de assets.

## Benchmarks y rendimiento

Benchmark abierto de 32 prompts (medianas frente a MOSS-Image-Base de 50 pasos):

| Variante | Pasos | Tiempo DiT rel. | q50 ΔL (medios) | q05 ΔL (sombras) | rho_high ↑ | S10 ↓ | SSIM ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| v1 | 10 | 1,00× | +1,56 | +2,65 | 0,139 | 14,90 | 0,534 |
| v1.1 (Quality) | 10 | 1,00× | +1,32 | +1,16 | 0,180 | 12,02 | 0,568 |
| v1.1-Fast (Daily) | 8 | 0,84× | +0,87 | +1,69 | 0,177 | 12,61 | 0,546 |
| v1.1-Fast (Draft) | 6 | 0,68× | -1,12 | +0,97 | 0,171 | 12,32 | 0,556 |

Conjunto de test held-out de 32 prompts:

| Variante | Pasos | Tiempo DiT rel. | q50 ΔL (medios) | q05 ΔL (sombras) | rho_high ↑ | S10 ↓ | SSIM ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| v1 | 10 | 1,00× | +1,53 | +1,47 | 0,120 | 13,72 | 0,510 |
| v1.1 (Quality) | 10 | 1,00× | +0,34 | +1,41 | 0,155 | 13,73 | 0,541 |
| v1.1-Fast (Daily) | 8 | 0,84× | +0,52 | +2,78 | 0,147 | 13,19 | 0,516 |
| v1.1-Fast (Draft) | 6 | 0,68× | -0,58 | +2,21 | 0,129 | 12,82 | 0,531 |

Tiempos medidos:

| Escenario | RTX 5080 16 GB | RTX 4060 Ti 16 GB |
|---|---|---|
| DiT 1024×1024, v1.1 10 pasos | 1,72–1,74 s | 5,72–5,94 s |
| DiT 1024×1024, v1.1-Fast 8 pasos | no disponible | 4,84–5,01 s |
| DiT 1024×1024, v1.1-Fast 6 pasos | no disponible | 3,90–4,05 s |
| E2E 896×1280 con LoRA de estilo, v1.1 10 pasos | 4,17 s | 9,44 s |
| E2E 896×1280 con LoRA de estilo, v1.1-Fast 8 pasos | 3,17 s | 7,96 s |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,5 GB por incluir todas las variantes; la inferencia solo requiere cargar la variante activa. La INT8 ConvRot ocupa 5,06 GiB de pesos y los LoRA 1,11–1,48 GiB, más el codificador de prompt Qwen3.5-9B y el VAE.
- GPUs validadas por el autor: RTX 5080 de 16 GB y RTX 4060 Ti de 16 GB, ambas con resultados medidos.
- Cabe en GPU consumer de 16 GB con la variante INT8; el dump BF16 de 9,5 GiB de v1 no se incluye en v1.1.
- Despliegue: ComfyUI (pesos fused QKV y split QKV) y pipeline `diffusers` (library_name: diffusers). No se documentan opciones para vLLM, llama.cpp ni Ollama por tratarse de un modelo de imagen.
- Latencia y throughput: ver tabla de benchmarks; el muestreo DiT a 1024×1024 va de 1,72 s (RTX 5080, 10 pasos) a 3,90–4,05 s (RTX 4060 Ti, 6 pasos). El tiempo E2E incluye codificación de prompt con Qwen3.5-9B, LoRA de estilo, decodificación VAE y guardado PNG.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Image-Base Turbo v1.1 (este) | LoRA destilado sobre MOSS-Image-Base | 10 / 8 / 6 | Apache 2.0 | Hugging Face, ComfyUI, Civitai |
| MOSS-Image-Base (50 pasos, CFG 3.0) | Modelo base flow-matching | 50 | no disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| kefallrain/moss-sft-turbo-v1 | LoRA destilado para MOSS-Image-SFT | 8 | no disponible en la informacion | Hugging Face |
| kefallrain/comfyui-moss-sr | Super-resolución 1K→4K | no disponible | no disponible en la informacion | Hugging Face |

Nota: el autor advierte explícitamente que los pesos de aceleración de Base y SFT no deben mezclarse; para checkpoints derivados de SFT debe usarse `moss-sft-turbo-v1`.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el backbone y el codificador de prompt de MOSS-Image-Base y Qwen3.5-9B, arrastra los sesgos de ambos.
- Alucinación visual: la destilación a pocos pasos puede degradar detalles finos; el benchmark muestra `rho_high` de 0,180 en v1.1 frente a la base de 50 pasos, y el error de borde `S10` es de 12,02–13,73, no cero.
- La variante de 6 pasos presenta `q50 ΔL` negativo (-1,12 en abierto, -0,58 en held-out), lo que indica desviación de luminancia en medios; no recomendada para render final.
- Restricción de mezcla: no combinar pesos de aceleración de Base con checkpoints derivados de SFT.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de prompt tienen sus propias condiciones que deben verificarse por separado.
- El repositorio de 29,5 GB incluye variantes redundantes (v1 y v1.1); en producción conviene descargar solo los ficheros de la variante elegida.
- No se documentan idiomas soportados ni evaluación multilingüe de los prompts.
- Los tiempos reportados son medianas en hardware concreto (RTX 5080 y RTX 4060 Ti); en otras GPUs la latencia variará.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/moss-turbo-z3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio GitHub: https://github.com/lepetitprince716-prog/moss-turbo-z3
- Documentación en chino: https://github.com/lepetitprince716-prog/moss-turbo-z3/blob/main/README.zh-CN.md
- Showcase interactivo: https://lepetitprince716-prog.github.io/moss-turbo-z3/
- ModelScope: https://modelscope.cn/models/mypr1nce/moss-turbo-z3
- Civitai checkpoint: https://civitai.com/models/3079834
- Civitai LoRA: https://civitai.com/models/3079814
- DOI: https://zenodo.org/badge/DOI/10.5281/zenodo.25059596.svg
- Colección MOSS: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- MOSS SFT Turbo v1: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- comfyui-moss-sr: https://huggingface.co/kefallrain/comfyui-moss-sr
