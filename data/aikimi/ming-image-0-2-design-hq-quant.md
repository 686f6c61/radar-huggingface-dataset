# Aikimi/Ming-Image-0.2-Design-HQ-Quant

## Resumen

Ming-Image 0.2 Design HQ Quant es una cuantización del modelo de difusión texto-a-imagen inclusionAI/Ming-Image-0.2-Design, publicada por el usuario Aikimi. El objetivo es permitir la ejecución del modelo original (pensado para GPUs de gama alta con alrededor de 80 GB de VRAM en BF16) en tarjetas gráficas de 24 GB y 16 GB, manteniendo la mayor fidelidad posible respecto al original. Se distribuye como un conjunto de pesos en formato safetensors listos para cargar en ComfyUI, sin necesidad de nodos personalizados.

El paquete incluye dos perfiles de cuantización mutuamente excluyentes: `vram24g_hq` (DiT en 8/16 bit y text encoder MoE en 5/6 bit, unos 26,7 GB en total) y `vram16g_hq` (DiT en 8/16 bit y text encoder MoE en 3/4 bit, unos 18,2 GB). Ambos comparten el mismo VAE en BF16 (0,26 GB). Frente a la cuantización estándar RTN, el autor aplica GPTQ por bloques con información de Hessiano y búsqueda de escalas para reducir el error de reconstrucción.

La relevancia de esta ficha radica en que permite evaluar el modelo base Ming-Image 0.2 Design en hardware de consumo, con métricas objetivas de degradación (PSNR, SSIM, LPIPS, Alpha MAE) publicadas por el autor para cuatro escenarios representativos: diseño de portada con texto en japonés, fotografía de personas, stickers con canal alfa y edición guiada por imagen de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (DiT) con text encoder MoE; detalles internos del original no disponibles |
| Parametros totales | No disponible (el original BF16 ocupa unos 52,9 GB entre DiT, text encoder y VAE) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen); longitud de prompt no disponible |
| Tipos de cuantizacion | DiT en 8/16 bit; text encoder MoE en 5/6 bit (perfil 24 GB) o 3/4 bit (perfil 16 GB); VAE en BF16; capas sensibles (embeddings, normalización, capa final) en BF16 |
| Idiomas soportados | No disponible (la model card muestra ejemplos con texto en japonés) |
| Licencia | MIT (idéntica al modelo original) |
| Formato de pesos | safetensors (ComfyUI: `models/diffusion_models/`, `models/text_encoders/`, `models/vae/`) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ming-Image-0.2-Design, un modelo de difusión texto-a-imagen con arquitectura DiT (Diffusion Transformer) y un text encoder de tipo Mixture of Experts (MoE), según se deduce de la nomenclatura de los ficheros (`ling_mini_2.0` para el text encoder). El VAE opera en BF16 y produce salidas con canal alfa, lo que habilita la generación de stickers transparentes en formato RGBA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

Esta publicación concreta no reentrena el modelo, sino que aplica un pipeline de cuantización post-entrenamiento. El DiT se cuantiza en una mezcla de 8 y 16 bits, mientras que el text encoder MoE recibe una asignación diferenciada por perfil: 5/6 bit para el perfil de 24 GB y 3/4 bit para el de 16 GB. La innovación técnica destacable es el uso de GPTQ por bloques con matriz de Hessiano y búsqueda de escalas, en lugar de la cuantización round-to-nearest (RTN) estándar de comfy-kitchen. El autor conserva en BF16 las capas de mayor impacto (embeddings, normalizaciones y capa final) y documenta en `manifest.json` la revisión de origen (`3538f4c`), el formato de cuantización de cada capa, los SHA-256 y los valores de evaluación.

## Capacidades

- Generación de imágenes a partir de prompts de texto, con énfasis en diseño gráfico (portadas, carteles, composiciones tipográficas).
- Generación de fotografía de personas con composición y color próximos al modelo original en el perfil de 24 GB.
- Salida con canal alfa (RGBA) para stickers y elementos gráficos transparentes.
- Edición de imágenes guiada por referencia: el modelo acepta una imagen de entrada y la transforma según las instrucciones.
- Renderizado de texto en la imagen, con limitaciones: el propio autor señala que los subtítulos pequeños no se generan correctamente ni siquiera en el modelo original.
- Compatibilidad con flujos de ComfyUI sin nodos personalizados, incluyendo carga por perfiles de VRAM.
- Integración con la herramienta Aikimi Forge Neo para descarga y verificación automática de pesos mediante `aikimi-ming-image-setup.bat --profile vram24g_hq` o `--profile vram16g_hq`.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Diseño de portadas y carteles: el modelo mantiene en el perfil de 24 GB una fidelidad de 30,74 dB PSNR y 0,984 SSIM frente al original en composiciones con titulares, lo que permite generar variantes de portada con texto grande de forma iterativa en una GPU de 24 GB.
- Producción de stickers y assets con transparencia: la salida RGBA con Alpha MAE de 0,0060 en el perfil de 24 GB hace viable generar packs de stickers para mensajería o tiendas de aplicaciones sin post-procesado manual de máscaras.
- Edición de imágenes por referencia en estudios pequeños: con 36,61 dB PSNR y 0,988 SSIM en el caso de edición con imagen de referencia, el perfil de 24 GB sirve para tareas de retoque guiado (cambiar materiales, iluminación o acabados) donde se requiere consistencia con la imagen de entrada.
- Generación de fotografía de personas para mockups: aunque el PSNR baja a 21,33 dB por artefactos puntuales (aparición de una guitarra no solicitada en el hombro), la estructura y el color se conservan, lo que permite usar el modelo para bocetos fotográficos que se retocan después.
- Despliegue en estaciones de trabajo con RTX 4090 o similar: el perfil `vram24g_hq` está dimensionado para 24 GB de VRAM con un pico medido de 19,8 GiB en PyTorch a 512×512 con offload de ComfyUI, lo que encaja en una única GPU de consumo.
- Prototipado en portátiles con GPU de 16 GB: el perfil `vram16g_hq` (pico medido de 14,1 GiB a 512×512) permite validar prompts y composiciones en hardware limitado antes de escalar al perfil de mayor calidad.
- Automatización de pipelines de contenido gráfico: al cargarse como safetensors estándar en ComfyUI y verificarse por SHA-256, el modelo se puede integrar en flujos por lotes con control de integridad de pesos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad respecto al BF16 original (más alto es mejor en PSNR y SSIM; más bajo es mejor en LPIPS y Alpha MAE), generando a 512×512, 12 pasos, sampler Euler/simple y CFG 1 con la misma semilla:

| Evaluación | vram24g_hq PSNR / SSIM / LPIPS | vram16g_hq PSNR / SSIM / LPIPS |
|---|---|---|
| Portada de diseño | 30,74 dB / 0,984 / 0,010 | 25,06 dB / 0,937 / 0,061 |
| Fotografía de personas | 21,33 dB / 0,876 / 0,087 | 19,12 dB / 0,783 / 0,128 |
| Sticker transparente | 29,49 dB / 0,963 / 0,017 (Alpha MAE 0,0060) | 21,10 dB / 0,867 / 0,056 (Alpha MAE 0,0198) |
| Edición con referencia | 36,61 dB / 0,988 / 0,005 | 29,89 dB / 0,960 / 0,016 |

Mejora frente a la cuantización RTN estándar con la misma asignación de bits (valores positivos indican mejora):

| Perfil | Evaluación | PSNR (dB) | SSIM | Reducción edge MAE | Reducción alpha MAE |
|---|---|---:|---:|---:|---:|
| vram24g_hq | Portada | +0,40 | -0,0002 | +0,0002 | +0,0000 |
| vram24g_hq | Personas | +0,23 | +0,0076 | +0,0004 | +0,0000 |
| vram24g_hq | Transparente | +4,27 | +0,0278 | +0,0018 | +0,0045 |
| vram24g_hq | Referencia | +0,93 | +0,0034 | +0,0004 | +0,0000 |
| vram16g_hq | Portada | +4,88 | +0,0420 | +0,0047 | +0,0001 |
| vram16g_hq | Personas | +1,26 | +0,0435 | +0,0010 | +0,0000 |
| vram16g_hq | Transparente | +1,49 | +0,0210 | +0,0011 | +0,0047 |
| vram16g_hq | Referencia | -0,43 | -0,0080 | -0,0002 | -0,0000 |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, GenEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: perfil `vram24g_hq` con un total de pesos de unos 26,7 GB y pico de reserva de PyTorch medido de hasta 19,8 GiB a 512×512 con offload de ComfyUI; perfil `vram16g_hq` con unos 18,2 GB de pesos y pico medido de hasta 14,1 GiB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40 GB o H100 para el perfil de 24 GB; RTX 4080, RTX 4070 Ti Super, RTX 4060 Ti 16 GB o A4000 para el perfil de 16 GB.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o 24 GB de VRAM, siempre con offload de ComfyUI activado.
- Despliegue: ComfyUI (flujo nativo, sin nodos personalizados); Aikimi Forge Neo para descarga y verificación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor no publica tiempos por imagen ni imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image 0.2 Design HQ Quant (esta ficha) | No disponible; 52,9 GB en BF16, 26,7 GB (24 GB) y 18,2 GB (16 GB) cuantizado | No aplica | Fidelidad publicada frente al BF16 original (PSNR/SSIM/LPIPS) | MIT | Hugging Face, ComfyUI |
| inclusionAI/Ming-Image-0.2-Design (original) | No disponible; 52,9 GB en BF16 | No aplica | Referencia de calidad completa | MIT | Hugging Face |
| Cuantización RTN estándar de comfy-kitchen (misma asignación de bits) | Equivalente en tamaño a cada perfil | No aplica | Inferior al HQ en 7 de 8 comparaciones; peor en el caso de referencia del perfil de 16 GB | Depende del pipeline | comfy-kitchen |

No se dispone de datos sobre otros modelos de difusión comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base y a la cuantización RTN.

## Limitaciones y advertencias

- El renderizado de texto pequeño es limitado incluso en el modelo original: el autor confirma que los subtítulos de la portada de ejemplo no se generan correctamente y que esto no es un defecto de la cuantización.
- El perfil de 16 GB degrada notablemente la fidelidad frente al original (25,06 dB PSNR en portada y 21,10 dB en stickers transparentes), por lo que no es adecuado para producción final si se dispone de 24 GB.
- En fotografía de personas, el perfil de 24 GB puede introducir elementos no solicitados (en el ejemplo, parte de una guitarra en el hombro) que reducen el PSNR a 21,33 dB; requiere revisión manual.
- En el perfil de 16 GB, el caso de edición con referencia obtiene una mejora negativa frente a RTN (-0,43 dB PSNR), es decir, el HQ no siempre supera a la cuantización estándar en ese escenario.
- Las métricas publicadas cubren solo cuatro casos de evaluación y el propio autor advierte que no garantizan la calidad en cualquier prompt.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas; la información disponible no permite evaluarlos.
- La licencia MIT permite uso comercial, pero se hereda del modelo original y conviene verificar las condiciones del autor de inclusionAI antes de desplegar en producción.
- El uso real de VRAM depende del tamaño de imagen, del número de imágenes de referencia y de la configuración de offload, por lo que los picos medidos son orientativos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que implica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Aikimi/Ming-Image-0.2-Design-HQ-Quant
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Herramienta Aikimi Forge Neo: https://github.com/AiWithYou/aikimi-forge-neo
