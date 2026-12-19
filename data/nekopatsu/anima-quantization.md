# NekoPatsu/Anima-Quantization

## Resumen

Anima-Quantization es una coleccion de checkpoints cuantizados del modelo de difusion text-to-image Anima (desarrollado originalmente por circlestone-labs), publicada por el usuario NekoPatsu. El proposito es reducir la huella de memoria de Anima (2B y 2.9B parametros) para que pueda ejecutarse en GPUs de consumo sin sacrificar fidelidad visual, empleando una mezcla de precisiones calibrada por activaciones.

La cuantizacion combina rotacion de Hadamard (ConvRot), GPTQ y una asignacion dinamica de precision basada en sensibilidad de extremo a extremo, con layouts nativos para `comfy-kitchen`. Se ofrecen tres niveles (quality, fast y compact) que reducen el peso entre un 65% y un 35% respecto a BF16, cubriendo variantes Base V1.0, Aesthetic V1.1, Turbo V1.2b y un preview 2.9B.

Es relevante porque permite inferencia de un modelo de difusion de ~2B en GPUs Turing o superiores sin plugins adicionales ni `bitsandbytes`, manteniendo composicion y detalle incluso en el tier compacto de ~1.35 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (detalles internos no disponibles) |
| Parametros totales | 2B (Base/Aesthetic/Turbo) y 2.9B (preview) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, W6A8, W5A8, W4A8, W3A8, W4A4, BF16, ConvRot-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) de los checkpoints oficiales de Anima, no de un modelo entrenado desde cero. El pipeline de cuantizacion usa rotacion de Hadamard (ConvRot) para reducir valores atipicos, GPTQ para la asignacion de pesos de baja precision y una asignacion dinamica de precision guiada por sensibilidad de extremo a extremo. Los tiers mezclan capas en BF16 con capas en INT8 o en formatos ternarios W4A4 segun su impacto en la salida.

Los checkpoints se empaquetan en layouts nativos de `comfy-kitchen`, lo que permite cargarlos directamente en ComfyUI o Forge-Neo sin nodos personalizados ni plugins de compresion. No se dispone de informacion sobre datos de entrenamiento del modelo base, proceso de RLHF/DPO ni innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de imagenes text-to-image en cuatro variantes: Base V1.0, Aesthetic V1.1, Turbo V1.2b y preview 2.9B.
- Tres niveles de cuantizacion (quality, fast, compact) con distintos compromisos de fidelidad y velocidad.
- Compatibilidad nativa con ComfyUI (nodo `Load Diffusion Model`, `weight_dtype = default`, `Shift = 3.0`) y Forge-Neo.
- Soporte de LoRA mediante parcheo en vuelo (on-the-fly / FP16) sin fusionar offline en pesos INT8.
- Requiere archivos auxiliares oficiales de Anima: `qwen_3_06b_base.safetensors` (text encoder) y `qwen_image_vae.safetensors` (VAE).
- Ejecucion en GPUs NVIDIA CUDA (RTX 20-series / Turing o superior); no soporta CPU, MPS ni XPU para los kernels INT8/INT4.

## Casos de uso

- Generacion de imagenes en equipos con VRAM limitada: el tier compacto (~1.35 GiB en 2B) permite generar composiciones nitidas en GPUs de consumo de 6-8 GB, algo inviable con el modelo BF16 completo.
- Prototipado rapido en ComfyUI: cargando el checkpoint con `Load Diffusion Model` y `weight_dtype = default`, se obtiene una inferencia acelerada sin instalar nodos adicionales ni `bitsandbytes`.
- Produccion con LoRA: el parcheo en vuelo de LoRA sobre pesos cuantizados permite aplicar estilos o personajes sin perder fidelidad ni re-cuantizar.
- Flujos con Turbo LoRA: la variante Turbo V1.2b combinada con LoRA Turbo reduce pasos de muestreo, adecuada para generacion interactiva.
- Despliegue en entornos con `comfy-kitchen >= 0.2.42`: al usar layouts nativos, se integra en pipelines existentes sin plugins externos.
- Seleccion de calidad frente a velocidad: el tier fast (-31% de latencia en 2.9B) sirve para previsualizaciones; quality para entregas finales con fidelidad cercana a FP16.

## Benchmarks y rendimiento

| Tier | Tamano 2B / 2.9B | Precision | Metrica reportada |
|---|---|---|---|
| dynamic_v2_quality | ~2.52 GiB / 3.45 GiB (<65%) | BF16 + ConvRot-GPTQ INT8 | 22.2-24.3 dB (2B), 23.55 dB / MAE 7.45 (2.9B) |
| dynamic_v2_fast | ~1.94 GiB / 2.71 GiB (<50%) | BF16 + INT8 + ConvRot-W4A4 | 18.91 dB (2.9B), -31% latencia (2.9B) |
| dynamic_v2_compact | ~1.35 GiB / 1.90 GiB (<35%) | BF16 + INT8 + W6A8/W5A8/W4A8/W3A8 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score, etc.) en la informacion disponible; las cifras anteriores son metricas internas del autor (dB y MAE) sin metodologia detallada.

## Requisitos de hardware

- VRAM estimada: desde ~1.35 GiB (compact 2B) hasta ~3.45 GiB (quality 2.9B), mas el text encoder y el VAE auxiliares.
- GPU recomendadas: NVIDIA CUDA RTX 20-series (Turing) o superior; no soporta CPU, MPS ni XPU para kernels INT8/INT4.
- Cabe en GPUs de consumo: si, incluso en tarjetas de 6-8 GB en el tier compacto.
- Opciones de despliegue: ComfyUI y Forge-Neo con `comfy-kitchen >= 0.2.42`; no requiere `bitsandbytes` ni nodos personalizados.
- Latencia/throughput: el tier fast reduce la latencia un 31% en 2.9B respecto al tier quality (dato del autor); no se aportan cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima-Quantization (NekoPatsu) | 2B / 2.9B | no disponible | metricas internas (dB/MAE) | no disponible | Hugging Face |
| Anima base (circlestone-labs) | 2B / 2.9B | no disponible | referencia BF16 | no disponible | Hugging Face |
| Alternativas text-to-image cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de difusion cuantizados equivalentes (por ejemplo, variantes GGUF/INT8 de SDXL o Flux); la informacion proporcionada no incluye metricas comparativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base `circlestone-labs/Anima` antes de produccion.
- Requiere archivos auxiliares externos (text encoder y VAE oficiales de Anima) que no estan incluidos en el repo.
- Solo funciona en NVIDIA CUDA; sin soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- Las metricas reportadas (dB, MAE) carecen de metodologia publica y no son comparables con benchmarks estandar.
- El tier compacto usa precisiones muy bajas (hasta W3A8) que pueden degradar detalle fino en escenas complejas.
- Al aplicar LoRA sobre checkpoints cuantizados se recomienda parcheo en vuelo; fusionar offline en INT8 puede reducir fidelidad.
- Riesgo de sesgos y alucinacion visual inherente al modelo base; no se documentan en la informacion disponible.
- El modelo 2.9B es un preview no oficial, con menor validacion que las variantes 2B.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Quantization
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Carpeta de versiones antiguas: `Old_V1/` dentro del repo
