# CCP6/DopeRef

## Resumen

DopeRef es un modelo híbrido de generación de vídeo derivado de MiniMax H3, publicado por el usuario CCP6 en Hugging Face. Se construye mediante una fusión selectiva de dos checkpoints de Comfy-Org: la variante FL2VA (orientada a movimiento limpio) y la variante Ref2VA (orientada al seguimiento de referencias visuales mediante etiquetas de imagen y vídeo). El objetivo declarado es conservar la calidad de movimiento de FL2VA y, al mismo tiempo, reducir los artefactos de tipo "celofán arrugado" y el ghosting en movimiento rápido que presenta Ref2VA, sin perder la capacidad de condicionamiento por referencias.

El modelo se distribuye en cuatro formatos: dos LoRA de diferencia (3,95 GB en mixto BF16/F16/F8 y 6,31 GB en F16 nativo) pensadas para aplicarse sobre los checkpoints podados de FL2VA, y dos checkpoints independientes (20,97 GB en int8_convrot y 40,23 GB en bf16). La ficha técnica se centra en el pipeline de image-to-video y en el ecosistema ComfyUI, que es el entorno para el que está diseñado.

La relevancia de DopeRef es práctica: ofrece una receta de fusión reproducible (99 tensores modificados) que permite a los usuarios de MiniMax H3 obtener un comportamiento híbrido sin necesidad de nodos personalizados, cargando simplemente una LoRA con `LoraLoaderModelOnly` a fuerza 1.0 sobre la base podada. No se trata de un modelo entrenado desde cero, sino de un merge quirúrgico de pesos existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniMax H3 (transformer de difusión para vídeo, base FL2VA/Ref2VA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8_tensorwise con convrot (groupsize=256), bf16, f16, f8_e5m2 (en deltas de atención de la LoRA mixta) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a la licencia original de MiniMax H3) |
| Formato de pesos | safetensors (LoRA diff y checkpoints standalone) |

## Arquitectura y entrenamiento

DopeRef no es un modelo entrenado, sino una fusión de pesos (weight merge) entre dos checkpoints podados de MiniMax H3: FL2VA y Ref2VA. La receta afecta a 99 tensores con una distribución muy concreta: 19 tensores de `token_refiner` y `condition_proj` tomados al 100% de Ref2VA (para conservar el condicionamiento nativo por etiquetas de imagen y vídeo antes del bloque 0); los bloques 0 a 24 y `video_patch_proj` al 100% de FL2VA (para preservar el movimiento limpio); 50 tensores `adaln_proj` de los bloques 25 a 49 al 100% de Ref2VA, pero rebasados sobre la base temporal `adaln_t_table` de FL2VA; y 30 tensores de `attn.qkv_proj` y `attn.out_proj` de los bloques 35 a 49 con una mezcla dispersa de Ref2VA (solo el 10% superior de los deltas, a fuerza 0.5).

La innovación técnica principal es esa mezcla dispersa y el rebasado temporal de los AdaLN, que permite combinar componentes de dos modelos con bases temporales distintas sin romper la coherencia. La LoRA de diferencia contiene los 99 deltas: 69 en BF16/F16 sin pérdida y 30 deltas de atención dispersa en F8_E5M2. La versión F16 nativa reconstruye bit a bit los deltas de atención dispersa a BF16 y los 50 AdaLN rebasados a F16, con un error máximo de peso del 0,00006% en los 19 tensores de refiner y `condition_proj`. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que el modelo hereda los de MiniMax H3.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) y de texto (T2V), según los ejemplos de comparación de la model card.
- Condicionamiento por referencias visuales mediante etiquetas `<Picture i>` y `<Video i>`, heredado de Ref2VA a través de `token_refiner` y `condition_proj`.
- Reducción de artefactos de movimiento rápido: la model card documenta menos ghosting y menos pliegues tipo "celofán arrugado" frente a Ref2VA en movimiento rápido.
- Compatibilidad con el ecosistema ComfyUI: `UNETLoader`, `LoraLoaderModelOnly`, `SageAttention`, `MiniMaxH3Cache`, text encoder Qwen3-VL 32B, Video VAE y Audio VAE.
- Soporte de audio: el pipeline incluye Audio VAE, lo que sugiere generación o condicionamiento de audio junto al vídeo (no se detalla el alcance exacto).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo de vídeo, no un LLM de propósito general.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Producción de vídeo publicitario con referencia de producto: se carga una imagen del producto como `<Picture 1>` y el modelo genera tomas en movimiento conservando la identidad visual gracias al condicionamiento de Ref2VA, con la ventaja de un movimiento más limpio que Ref2VA puro.
- Animación de personajes a partir de un still: útil para estudios pequeños que necesitan animar ilustraciones o fotogramas clave sin reentrenar, usando la LoRA de 3,95 GB sobre la base podada de FL2VA en ComfyUI.
- Previsualización rápida en flujos de preproducción: la variante int8_convrot de 20,97 GB permite iterar con menos VRAM que el checkpoint bf16 de 40,23 GB, manteniendo el condicionamiento por referencias.
- Integración en pipelines de ComfyUI existentes: al no requerir nodos personalizados, se puede añadir a un grafo ya montado con `LoraLoaderModelOnly` a fuerza 1.0, sin reescribir el flujo de trabajo.
- Generación de vídeo con audio sincronizado: el uso del Audio VAE en el pipeline permite producir clips con pista de audio en una sola pasada, adecuado para prototipos de contenido social.
- Investigación sobre fusiones de modelos: la receta `DopeRef_recipe.json` y la separación entre deltas sin pérdida y deltas FP8 sirven como caso de estudio reproducible para quienes investigan weight merging en modelos de difusión de vídeo.
- Creación de variaciones controladas de movimiento: al conservar los bloques 0 a 24 de FL2VA, se obtiene un movimiento más estable en escenas de acción rápida, útil para deportes o danza donde Ref2VA genera artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otras métricas estándar) en la información disponible. La model card únicamente aporta comparaciones cualitativas mediante vídeos e imágenes de muestra (comparativa Ref2VA vs DopeRef con semilla 48, 20 pasos, sampler euler/simple, Cache OFF, 0 LoRAs), sin métricas numéricas de calidad, FVD, CLIP score ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaños de archivo, el checkpoint int8_convrot ocupa 20,97 GB y el bf16 40,23 GB, por lo que la inferencia en bf16 requiere previsiblemente más de 40 GB de VRAM solo para los pesos, además del text encoder Qwen3-VL 32B y los VAE.
- La ruta LoRA (3,95 GB o 6,31 GB) se aplica sobre la base podada de FL2VA (`int8_convrot` o `bf16`), reduciendo el coste de almacenamiento pero no el de cómputo en inferencia.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el checkpoint bf16 no cabe en GPU de consumo de 24 GB; el int8_convrot de 20,97 GB tampoco deja margen para el resto del pipeline en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: no se confirma; los tamaños de pesos sugieren que no es viable en tarjetas de 24 GB o menos sin cuantización adicional u offloading.
- Opciones de despliegue: ComfyUI es el entorno documentado (`UNETLoader`, `LoraLoaderModelOnly`, `SageAttention`, `MiniMaxH3Cache`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles. La model card indica 20 pasos con sampler euler/simple y Cache OFF en los ejemplos, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Base | Condicionamiento por referencia | Tamaño de checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DopeRef | Fusión FL2VA + Ref2VA (MiniMax H3) | Sí (`<Picture>` / `<Video>`) | 20,97 GB int8 / 40,23 GB bf16 / LoRA 3,95 GB | other (MiniMax H3) | Hugging Face (CCP6/DopeRef) |
| MiniMax H3 FL2VA (Comfy-Org, podado) | MiniMax H3 | No (solo FL2VA) | no disponible en la información | other (MiniMax H3) | Comfy-Org |
| MiniMax H3 Ref2VA (Comfy-Org, podado) | MiniMax H3 | Sí (`<Picture>` / `<Video>`) | no disponible en la información | other (MiniMax H3) | Comfy-Org |
| MiniMax H3 base sin podar | MiniMax H3 | no disponible | 66 GB (según nota de la model card) | other (MiniMax H3) | Comfy-Org |

No se dispone de datos de rendimiento comparativo numérico entre estas variantes; la comparación de la model card es cualitativa (vídeos e imágenes de muestra).

## Limitaciones y advertencias

- La licencia es "other" y remite a los términos originales de MiniMax H3; es imprescindible revisar esa licencia antes de cualquier uso comercial.
- La LoRA requiere una base FL2VA **podada**; no funciona sobre el checkpoint sin podar de 66 GB, lo que limita su portabilidad.
- El modelo hereda los sesgos y riesgos de alucinación visual de MiniMax H3; no se documentan evaluaciones de sesgo.
- Los artefactos de movimiento rápido se reducen pero no se eliminan necesariamente; la evidencia es cualitativa y basada en una sola semilla (48) y configuración (20 pasos, euler/simple).
- No hay información sobre idiomas soportados ni sobre el comportamiento del condicionamiento textual en distintas lenguas.
- El tamaño del repo (71,5 GB) y de los checkpoints implica requisitos de almacenamiento y VRAM elevados; no es apto para entornos de consumo sin cuantización adicional.
- La fusión se basa en una receta concreta (99 tensores) sin validación publicada más allá de los ejemplos del autor; la reproducibilidad depende de la disponibilidad exacta de los checkpoints de Comfy-Org.
- No se documentan métricas de calidad objetivas, latencia ni throughput, lo que dificulta la comparación rigurosa con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CCP6/DopeRef
- Receta de fusión: https://huggingface.co/CCP6/DopeRef/blob/main/DopeRef_recipe.json
- Comparativa Ref2VA vs DopeRef (vídeo): https://huggingface.co/CCP6/DopeRef/resolve/main/comparisons/Ref2VA_vs_DopeRef_ActionKick_int8_Seed48.mp4
- Comparativa Ref2VA vs DopeRef (imagen de pliegues): https://huggingface.co/CCP6/DopeRef/resolve/main/comparisons/Ref2VA_vs_DopeRef_ActionKick_CreaseZoom.jpg
- Comparativa T2V a cuatro bandas: https://huggingface.co/CCP6/DopeRef/resolve/main/comparisons/01_Vanilla_T2V_SamuraiDuel_4Way_Seed42.mp4
- Comparativa con referencia `<Picture 1>`: https://huggingface.co/CCP6/DopeRef/resolve/main/comparisons/02_Vanilla_PicRef_AstroKatana_4Way_Seed42.mp4
- Comfy-Org (checkpoints base): no disponible en la información proporcionada
- Paper de MiniMax H3: no disponible en la información proporcionada
