# kefallrain/moss-turbo-z3

## Resumen

MOSS-Image-Base Turbo v1.1 es un conjunto de pesos de destilación (LoRA y variantes fusionadas) para MOSS-Image-Base, un modelo de difusión texto-a-imagen de OpenMOSS-Team, publicados por el usuario kefallrain. Su objetivo es reducir el coste de inferencia: permite generar imágenes en 6 a 10 pasos de muestreo en lugar de los 50 pasos que requiere el modelo base, manteniendo (y en algunos casos mejorando) la fidelidad estructural medida como SSIM frente a las salidas de 50 pasos con la misma semilla.

La versión 1.1 se organiza en dos niveles: `v1.1` (calidad, 10 pasos, recomendada para renders finales y escenas oscuras) y `v1.1-Fast` (8 pasos para uso diario o 6 pasos para borradores rápidos, con una reducción del tiempo de inferencia del DiT de aproximadamente el 16 % y el 32 % respectivamente). El repositorio se distribuye en formato diffusion-single-file para ComfyUI, con archivos INT8 y variantes con QKV fusionado o separado.

El interés práctico reside en que acelera de forma sustancial la generación de imágenes de alta resolución (hasta 1280×896) en GPU de consumo como la RTX 4060 Ti de 16 GB, donde un render completo de extremo a extremo con pila de LoRA de estilo tarda entre 7,96 y 9,44 segundos según el nivel elegido. La licencia Apache 2.0 facilita su integración en flujos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con flow matching (DiT, segun la model card); pesos de destilacion sobre MOSS-Image-Base |
| Parametros totales | No disponible (el repositorio ocupa 29,5 GB e incluye varios archivos, no un unico modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; la ventana relevante es la del codificador de texto Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantizacion | INT8 (archivo `moss_base_turbo_v1.1_int8_convrot.safetensors`, 5,06 GiB); versiones bf16/fp en los LoRA y variantes fusionadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file para ComfyUI); variantes fused QKV y split QKV |

## Arquitectura y entrenamiento

El modelo base MOSS-Image-Base emplea difusión con flow matching sobre un backbone de tipo DiT (Diffusion Transformer), segun las etiquetas y la model card. Sobre él se aplica una destilación de tipo DMD (Distribution Matching Distillation) que comprime la trayectoria de muestreo: el modelo original necesita 50 pasos con CFG 3.0 y SLG-22 para converger, mientras que esta versión turbo funciona en 10 pasos (o 8 y 6 en la variante Fast) con un esquema de pasos denominado "tail-dense p=1.4", que concentra más pasos cerca del final de la trayectoria.

Los pesos se presentan como LoRA adaptados sobre MOSS-Image-Base, más varias variantes fusionadas listas para cargar en ComfyUI (con QKV fusionado o separado, y una versión INT8). La model card indica que los pesos de aceleración para MOSS-Image-Base y para MOSS-Image-SFT no deben mezclarse, ya que la aceleración de SFT tiene su propio proyecto (`moss-sft-turbo-v1`). La evaluación de la destilación se ha hecho con un benchmark abierto de 32 prompts (retratos, manos, tipografía, LoRA de estilo y personaje no vistas) y un conjunto de test independiente de otros 32 prompts, comparando siempre las salidas con la misma semilla frente al base de 50 pasos.

## Capacidades

- Generación de imágenes texto-a-imagen de alta resolución (medidas realizadas a 1024×1024 y a 896×1280 / 1280×896).
- Muestreo acelerado en 10 pasos (v1.1), 8 pasos o 6 pasos (v1.1-Fast), frente a los 50 pasos del modelo base.
- Compatibilidad con LoRA de estilo y de personaje: la model card detalla pruebas con LoRA de estilo apilados sobre el modelo turbo.
- Fidelidad tipográfica y de señalización en las evaluaciones cualitativas de la model card (crops 1:1 de detalle de rostro, sombras y tipografía).
- Funcionamiento en ComfyUI como archivo single-file, con variantes fused QKV y split QKV.
- Versión INT8 para reducir el uso de VRAM.
- No es un modelo de lenguaje: no ofrece tool calling, agentes, razonamiento multi-turno ni capacidades de audio, salvo el codificador de prompts de texto (Qwen3.5-9B) que se menciona en las mediciones de extremo a extremo.

## Casos de uso

- Iteración rápida de prompts en ComfyUI: con v1.1-Fast a 6 pasos y unos 3,90–4,05 s de muestreo DiT en RTX 4060 Ti 16 GB, se pueden probar decenas de variaciones de prompt en pocos minutos antes de lanzar el render final a 10 pasos.
- Render final de imágenes de alta resolución: v1.1 a 10 pasos alcanza SSIM de 0,568 en el benchmark abierto y 0,541 en el conjunto de test, con un tiempo de extremo a extremo de 4,17 s en RTX 5080 16 GB (896×1280 con codificación de prompt, LoRA de estilo y decodificación VAE).
- Producción con LoRA de estilo o personaje: los pesos turbo admiten pilas de LoRA de estilo apiladas sin reentrenamiento, lo que permite mantener una identidad visual consistente en una serie de imágenes generadas con presupuestos de paso reducidos.
- Generación en GPU de gama media: en una RTX 4060 Ti de 16 GB, el render completo con codificador Qwen3.5-9B, LoRA turbo, LoRA de estilo y VAE tarda entre 7,96 s (v1.1-Fast, 8 pasos) y 9,44 s (v1.1, 10 pasos), lo que hace viable un servicio de generación de imágenes por lotes en hardware de consumo.
- Prototipado de interfaces de generación de imágenes: la reducción del 32 % en tiempo de DiT con 6 pasos permite integrar el modelo en herramientas interactivas o demos web donde la latencia perceptible es crítica.
- Evaluación comparativa de modelos de difusión: al ser un checkpoint destilado con métricas SSIM públicas frente al base de 50 pasos, sirve como referencia para estudiar el compromiso entre calidad estructural y número de pasos de muestreo.
- Escenas oscuras y tipografía legible: v1.1 está recomendado por el autor para escenas de tono oscuro y la máxima fidelidad estructural, útil en cartelería o rótulos generados.

## Benchmarks y rendimiento

**Rendimiento (medido en GPU reales, 1024×1024, medianas sobre 32 prompts, solo muestreo DiT):**

| GPU | Version | Pasos | Tiempo DiT |
|---|---|---:|---|
| RTX 5080 16 GB | v1.1 | 10 | 1,72–1,74 s |
| RTX 4060 Ti 16 GB | v1.1 | 10 | 5,72–5,94 s |
| RTX 4060 Ti 16 GB | v1.1-Fast | 8 | 4,84–5,01 s (-15 % a -16 %) |
| RTX 4060 Ti 16 GB | v1.1-Fast | 6 | 3,90–4,05 s (-32 %) |

**Rendimiento extremo a extremo (896×1280 / 1280×896, codificación de prompt Qwen3.5-9B, LoRA turbo, LoRA de estilo, VAE y guardado PNG):**

| GPU | Version | Pasos | Tiempo E2E |
|---|---|---:|---|
| RTX 5080 16 GB | v1.1 | 10 | 4,17 s |
| RTX 5080 16 GB | v1.1-Fast | 8 | 3,17 s |
| RTX 4060 Ti 16 GB | v1.1 | 10 | 9,44 s |
| RTX 4060 Ti 16 GB | v1.1-Fast | 8 | 7,96 s (-15,7 %) |

**Calidad estructural frente al base de 50 pasos (SSIM, misma semilla):**

| Version | Pasos | Tiempo rel. | SSIM (32 prompts abiertos) | SSIM (32 prompts test) |
|---|---:|---:|---:|---:|
| v1 | 10 | 1,00× | 0,534 | 0,510 |
| v1.1 | 10 | 1,00× | 0,568 | 0,541 |
| v1.1-Fast | 8 | 0,84× | 0,546 | 0,516 |
| v1.1-Fast | 6 | 0,68× | 0,556 | 0,531 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, etc.) en la informacion disponible; las métricas anteriores son las reportadas por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta en la model card; el archivo INT8 ocupa 5,06 GiB y los archivos safetensors de LoRA/fusionados 1,11–1,48 GiB, a lo que hay que sumar el modelo base y el codificador de texto Qwen3.5-9B.
- GPU recomendadas segun las mediciones del autor: RTX 5080 de 16 GB (mejor rendimiento) y RTX 4060 Ti de 16 GB (referencia de gama media).
- Cabe en GPU de consumo: si, las pruebas publicadas se han realizado precisamente en RTX 5080 16 GB y RTX 4060 Ti 16 GB con renders de hasta 1280×896.
- Opciones de despliegue: ComfyUI mediante archivos diffusion-single-file (variantes fused QKV, split QKV e INT8). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: DiT a 1024×1024 en 1,72–1,74 s (RTX 5080) y 3,90–5,94 s (RTX 4060 Ti) segun versión y pasos; extremo a extremo entre 3,17 y 4,17 s (RTX 5080) y entre 7,96 y 9,44 s (RTX 4060 Ti).
- La model card advierte que el archivo INT8 único produce imágenes ligeramente más granulosas que las variantes LoRA.

## Comparativa con modelos similares

| Modelo | Relación | Pasos de muestreo | SSIM vs base 50 pasos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MOSS-Image-Base (50 pasos) | Modelo base | 50 | Referencia | No disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| `kefallrain/moss-turbo-z3` v1 | Version anterior en el mismo repo | 10 | 0,534 / 0,510 | Apache 2.0 | Hugging Face |
| `kefallrain/moss-turbo-z3` v1.1 | Esta ficha | 10 | 0,568 / 0,541 | Apache 2.0 | Hugging Face |
| `kefallrain/moss-turbo-z3` v1.1-Fast | Esta ficha | 8 o 6 | 0,546 / 0,516 (8 pasos) | Apache 2.0 | Hugging Face |
| `kefallrain/moss-sft-turbo-v1` | Acelerador para MOSS-Image-SFT (no compatible con Base) | 8 | No disponible | No disponible | Hugging Face |
| `kefallrain/comfyui-moss-accel` | LoRA guia de 17 NFE y workflows ComfyUI | 17 | No disponible | No disponible | Hugging Face |

No se dispone de datos de comparativas con otros modelos de difusión externos (SDXL, Flux, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Brillo excesivo: la model card advierte que las imágenes de v1.1 salen más brillantes que el base de 50 pasos y más que v1 (media de +4,7 frente a +2,1 en una escala 0–255). El texto de la model card queda cortado en ese punto, por lo que no se detalla la magnitud para v1.1-Fast.
- Granulado en cuantización INT8: el autor indica que el archivo INT8 único es ligeramente más granoso que los LoRA.
- Incompatibilidad de mezcla: los pesos turbo de Base y los de SFT no deben combinarse; para MOSS-Image-SFT hay que usar `moss-sft-turbo-v1`.
- Menor fidelidad estructural a menor número de pasos: SSIM baja de 0,568 (10 pasos) a 0,546 (8 pasos) y 0,556 (6 pasos) en el benchmark abierto, y de 0,541 a 0,516 y 0,531 en el conjunto de test; no es un descenso monotónico, pero los pasos reducidos implican menor fidelidad global.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en elementos generados (manos, texto en imagenes): las pruebas mencionan prompts de retratos, manos y tipografia, pero no se publican tasas de fallo concretas.
- Idiomas: no disponible; el comportamiento multilingue de los prompts no se ha documentado.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base MOSS-Image-Base se distribuye bajo la licencia de OpenMOSS-Team, que no se detalla en la model card y conviene verificar antes de uso comercial.
- Codificador de texto: las mediciones de extremo a extremo usan Qwen3.5-9B, lo que anade peso y requisitos de VRAM no cuantificados en la informacion disponible.
- El repositorio ocupa 29,5 GB porque conserva todos los archivos de la version 1 para reproducibilidad; en produccion conviene descargar solo los safetensors necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/moss-turbo-z3
- DOI (Zenodo): https://zenodo.org/badge/DOI/10.5281/zenodo.25059596.svg
- Mirror en ModelScope: https://modelscope.cn/models/mypr1nce/moss-turbo-z3
- Repositorio GitHub: https://github.com/lepetitprince716-prog/moss-turbo-z3
- Documentacion en chino (GitHub): https://github.com/lepetitprince716-prog/moss-turbo-z3/blob/main/README.zh-CN.md
- Showcase interactivo: https://github.com/lepetitprince716-prog/moss-turbo-z3/
- Checkpoint en Civitai: https://civitai.com/models/3079834
- LoRA en Civitai: https://civitai.com/models/3079814
- Informe tecnico PDF (v1): MOSS_Image_Base_Turbo_v1_TechReport.pdf (referenciado en la model card)
- Coleccion MOSS Suite en HF: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- comfyui-moss-accel (LoRA guia 17 NFE): https://huggingface.co/kefallrain/comfyui-moss-accel
- MOSS SFT Turbo v1: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- comfyui-moss-sr (superresolucion 1K a 4K): https://huggingface.co/kefallrain/comfyui-moss-sr
