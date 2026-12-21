# NekoPatsu/Anima-Dynamic-Quant-ComfyUI

## Resumen

Anima Dynamic Quant V2 es una coleccion de checkpoints cuantizados del modelo de generacion de imagenes Anima (base `circlestone-labs/Anima`), publicados por el usuario NekoPatsu. No se trata de un modelo entrenado desde cero, sino de una familia de cuantizaciones de precision mixta calibradas con activaciones, construidas con ConvRot (rotacion de Hadamard), GPTQ y una asignacion dinamica de precision basada en sensibilidad de extremo a extremo. El objetivo es reducir la huella de VRAM del modelo original BF16 a menos del 65 %, menos del 50 % o menos del 35 % segun el tier, manteniendo la fidelidad visual y acelerando la inferencia en GPUs de consumo.

El paquete cubre cuatro variantes del modelo base (Anima Base V1.0 de 2B, Aesthetic V1.1 de 2B, Turbo V1.2b de 2B y un preview no oficial de 2.9B) y ofrece tres niveles de compresion (`quality`, `fast` y `compact`) con formatos nativos para `comfy-kitchen`. Su relevancia actual radica en que permite ejecutar un modelo de difusion de 2B-2.9B en GPUs NVIDIA de gama media sin plugins adicionales ni `bitsandbytes`, integrandose directamente en ComfyUI y Forge-Neo.

El repositorio ocupa 45,8 GB en total y no especifica licencia ni idiomas. La pipeline declarada es `text-to-image`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 2B (variantes Base V1.0, Aesthetic V1.1, Turbo V1.2b) y 2,9B (preview no oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | BF16, INT8, W6A8, W5A8, W4A8, W3A8, W4A4 (GPTQ con ConvRot y asignacion dinamica de precision) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (layouts nativos de `comfy-kitchen`) |

## Arquitectura y entrenamiento

El modelo subyacente es Anima, un generador text-to-image de 2B parametros (con un preview no oficial de 2,9B). Esta ficha no describe la arquitectura interna del modelo base (tipo de backbone, mecanismo de atencion o VAE), solo el proceso de cuantizacion aplicado. El modelo utiliza como componentes auxiliares obligatorios un text encoder `qwen_3_06b_base.safetensors` y un VAE `qwen_image_vae.safetensors`.

La innovacion tecnica principal es el pipeline de cuantizacion: ConvRot aplica rotaciones de Hadamard para reducir outliers, seguido de GPTQ para cuantizacion post-entrenamiento con calibracion de activaciones, y una asignacion dinamica de precision (DP) guiada por sensibilidad de extremo a extremo. Esto produce mezclas de precision por capa: el tier `quality` usa BF16 + ConvRot-GPTQ INT8 sin capas por debajo de 8 bits; `fast` combina BF16 + INT8 + ConvRot-W4A4; y `compact` usa BF16 + INT8 + W6A8/W5A8/W4A8/W3A8 simetricos con signo. No se mencionan datos de entrenamiento, RLHF ni DPO, ya que el trabajo es exclusivamente de cuantizacion.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural.
- Tres niveles de compromiso entre fidelidad y tamano: `quality` (<65 % del BF16), `fast` (<50 %) y `compact` (<35 %).
- Inferencia acelerada por hardware en kernels INT8/INT4 sobre GPUs NVIDIA Turing (RTX 20-series) o superiores.
- Integracion nativa con ComfyUI (nodo `Load Diffusion Model` con `weight_dtype = default` y `Shift = 3.0`) y Forge-Neo.
- Compatibilidad con LoRA, recomendando parcheo on-the-fly en FP16 en lugar de fusion offline en pesos INT8.
- Soporte de variantes Turbo (V1.2b) para generacion en menos pasos.
- No soporta CPU, MPS ni XPU para los kernels INT8/INT4.

## Casos de uso

- Generacion de ilustracion y arte digital en equipos de consumo: el tier `compact` de 1,35 GiB (2B) permite ejecutar Anima en GPUs con 6-8 GB de VRAM manteniendo composicion nitida, ideal para artistas con hardware limitado.
- Prototipado rapido de prompts en ComfyUI: el tier `fast` reduce la latencia un 31 % en el modelo de 2,9B, adecuado para iterar sobre prompts y estilos antes de renderizar la version final en `quality`.
- Produccion de assets para videojuegos o contenido editorial: el tier `quality` iguala o supera la fidelidad de FP16 completo (22,2-24,3 dB en 2B) con menor huella de memoria, permitiendo lotes mayores en una sola GPU.
- Despliegue en servidores con multiples instancias: al reducir el peso a ~1,35-2,52 GiB por checkpoint, se pueden cargar varias copias o modelos en una misma GPU para servir peticiones concurrentes.
- Flujos de trabajo con LoRA personalizados: la recomendacion de parcheo on-the-fly en FP16 permite aplicar LoRA de estilo o personaje sobre los checkpoints cuantizados sin perder fidelidad.
- Integracion en pipelines automatizados de generacion de imagenes (por ejemplo, variaciones de producto o fondos) mediante Forge-Neo, aprovechando que no requiere plugins adicionales ni `bitsandbytes`.

## Benchmarks y rendimiento

| Variante | Tier | Tamano (2B / 2,9B) | Metrica reportada |
|---|---|---|---|
| Base/Aesthetic/Turbo 2B | `quality` | ~2,52 GiB (<65 %) | 22,2-24,3 dB |
| Base/Aesthetic/Turbo 2B | `fast` | ~1,94 GiB (<50 %) | No disponible |
| Base/Aesthetic/Turbo 2B | `compact` | ~1,35 GiB (<35 %) | No disponible |
| 2.9B preview | `quality` | ~3,45 GiB (<65 %) | 23,55 dB / MAE 7,45 |
| 2.9B preview | `fast` | ~2,71 GiB (<50 %) | 18,91 dB; -31 % latencia |
| 2.9B preview | `compact` | ~1,90 GiB (<35 %) | No disponible |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible; las cifras anteriores son metricas de reconstruccion/fidelidad reportadas por el autor.

## Requisitos de hardware

- VRAM estimada: entre ~1,35 GiB (2B `compact`) y ~3,45 GiB (2,9B `quality`) solo para los pesos; hay que sumar el text encoder `qwen_3_06b_base` y el VAE `qwen_image_vae`, mas las activaciones durante la inferencia.
- GPU recomendadas: NVIDIA con arquitectura Turing (RTX 20-series) o superior; se requiere CUDA. No hay soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de gama media y alta (RTX 20-series en adelante) gracias a los tiers `compact` y `fast`.
- Opciones de despliegue: ComfyUI y Forge-Neo con `comfy-kitchen >= 0.2.42`; no requiere nodos personalizados, plugins de compresion ni `bitsandbytes`.
- Latencia y throughput: el tier `fast` del modelo 2,9B reporta una reduccion de latencia del 31 %; no se proporcionan cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano minimo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima Dynamic Quant V2 (esta ficha) | 2B / 2,9B | BF16, INT8, W6A8-W3A8, W4A4 | ~1,35 GiB (2B compact) | No disponible | Hugging Face (NekoPatsu) |
| Anima original (`circlestone-labs/Anima`) | 2B | BF16 | ~4 GiB (BF16) | No disponible | Hugging Face |
| Alternativas de difusion cuantizada (p. ej. SDXL/SD3 en INT8/FP8) | No disponible | INT8/FP8 | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria; los datos de rendimiento de terceros no estan disponibles.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base `circlestone-labs/Anima`.
- Los kernels INT8/INT4 solo funcionan en GPU NVIDIA CUDA (Turing o superior); no hay soporte para CPU, MPS ni XPU.
- Requiere archivos auxiliares especificos (`qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors`) que deben obtenerse por separado.
- En ComfyUI no se debe forzar `fp8` ni `fp16` en `weight_dtype`; hacerlo puede degradar el resultado.
- Al aplicar LoRA sobre pesos cuantizados, la fusion offline en INT8 reduce la fidelidad; se recomienda parcheo on-the-fly en FP16.
- El modelo de 2,9B es un preview no oficial y puede presentar mayor inestabilidad o menor calidad que las variantes de 2B.
- El tier `compact` usa cuantizacion agresiva (hasta W3A8) y puede perder detalle fino en composiciones complejas, aunque el autor reporta que mantiene la composicion nitida.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusion; no se documentan evaluaciones de sesgo en la informacion disponible.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Imagen de ejemplo: https://cdn-uploads.huggingface.co/production/uploads/6975b4f66f132f397f55fcd6/D4EXpY64tsjkvNKgNw7HU.png
