# Nekodeus/neko-korean9-sd15-v1

## Resumen

`neko-korean9-sd15-v1` es un LoRA de personaje para Stable Diffusion 1.5, publicado por el usuario Nekodeus en Hugging Face. No se trata de un modelo generativo completo, sino de un adaptador de bajo rango (LoRA) que se carga sobre los pesos de `stable-diffusion-v1-5/stable-diffusion-v1-5` para especializar el modelo base en la generacion de imagenes de la actriz surcoreana Han So-hee. El adaptador se activa mediante el token disparador `korean9` incluido en el prompt.

El modelo resuelve un problema muy concreto: la generacion consistente de un rostro concreto en text-to-image sin necesidad de reentrenar el modelo base. Forma parte del conjunto "Korean Top-10" del autor, una coleccion de LoRAs de personajes coreanos, y se entrena de forma completamente offline en una GPU de Kaggle, sin dependencias de servicios externos ni tokens de API.

Por su naturaleza, la relevancia es limitada: es un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para aficionados al retrato fotorrealista con SD 1.5. No incorpora innovaciones arquitectonicas propias; su interes tecnico esta en la receta de entrenamiento (kohya-ss, dim/alpha 8, 1500 pasos) y en la curacion del dataset (39 imagenes verificadas facialmente con OpenCV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (el LoRA usa rango 8; el numero exacto de parametros del adaptador no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image; el prompt text encoder CLIP de SD 1.5 admite 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp16; el modelo base admite las cuantizaciones habituales de SD 1.5) |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean9.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (network dim 8, alpha 8) inyectado en las capas del UNet de Stable Diffusion 1.5. Se entreno a resolucion 512 px durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precision fp16, gradient checkpointing y atencion sdpa. El tooling empleado es `train_network.py` de kohya-ss, la implementacion de referencia para el entrenamiento de LoRAs en el ecosistema SD.

El dataset consta de 39 imagenes curadas de Han So-hee, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean9 person`). El dataset publico asociado es `nekodeus/korean-top10-v2`, subcarpeta `korean9/`. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline. No se menciona uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un LoRA de difusion.

## Capacidades

- Generacion text-to-image de retratos fotorrealistas de Han So-hee condicionada por el token `korean9`.
- Transferencia de identidad facial consistente a traves de prompts descriptivos (iluminacion, encuadre, vestuario).
- Compatible con el ecosistema diffusers mediante `load_lora_weights`.
- Compatible con ComfyUI mediante nodo LoRA loader.
- Composicion con otros LoRAs y con ControlNet propios de SD 1.5 (no documentado por el autor, pero inherente al formato).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidad multilingue limitada por el text encoder CLIP de SD 1.5; el autor no documenta idiomas.

## Casos de uso

- Generacion de retratos de personaje para ilustracion editorial: usar el prompt `korean9 Han So-hee, portrait photo, studio lighting` con variaciones de estilo para producir cabeceras o ilustraciones de articulos sobre cultura coreana.
- Prototipado de personajes en preproduccion audiovisual: generar hojas de personaje con distintas expresiones e iluminaciones para validar el diseno antes de un rodaje o de un proyecto de animacion.
- Creacion de avatares y assets para videojuegos o redes sociales: el LoRA permite mantener la identidad del rostro en decenas de imagenes generadas con el mismo seed y prompt base.
- Experimentacion academica con LoRAs de personaje: el repo incluye las imagenes de entrenamiento en `samples/` y una receta reproducible, lo que lo hace util como caso de estudio de sobreajuste y fidelidad de identidad en SD 1.5.
- Composicion en pipelines de diseno grafico: integrar el LoRA en ComfyUI junto a nodos de upscaling y ControlNet para generar material grafico de un personaje concreto de forma iterativa.
- Fines educativos y de investigacion sobre sesgos en modelos de difusion: analizar como un dataset pequeno (39 imagenes) y un caption uniforme afectan a la diversidad de poses, etnias y contextos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade un coste marginal sobre SD 1.5; en fp16 el pipeline completo requiere aproximadamente 4-6 GB de VRAM, y en fp32 alrededor de 8-10 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas (RTX 2060 en adelante, e incluso GPUs integradas con suficiente memoria compartida mediante cuantizacion).
- Opciones de despliegue: diffusers (recomendado por el autor), ComfyUI, Automatic1111/Forge, InvokeAI. No aplica vLLM ni llama.cpp por ser un modelo de difusion, aunque existe soporte experimental de SD en algunos runners.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del sampler. En una RTX 4090 se esperan del orden de 1-2 segundos por imagen a 512x512 con 20-30 pasos, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-korean9-sd15-v1 | LoRA de personaje | SD 1.5 | rango 8 (no disponible) | 77 tokens (CLIP) | Apache 2.0 | Hugging Face, 0 descargas |
| LoRAs de personaje de Civitai (p. ej. de celebridades) | LoRA de personaje | SD 1.5 / SDXL | variable | 77 tokens (CLIP) | variable, a menudo restrictiva | Civitai |
| IP-Adapter (Tencent) | Adaptador de imagen | SD 1.5 / SDXL | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 base | Modelo completo | — | ~860 M (UNet) | 77 tokens (CLIP) | CreativeML OpenRAIL-M | Hugging Face, muy extendido |

La comparativa con LoRAs de Civitai es cualitativa: no hay benchmarks publicados que permitan comparar fidelidad de identidad entre adaptadores. IP-Adapter resuelve el mismo problema (identidad de personaje) mediante una imagen de referencia en lugar de un token, lo que lo hace mas flexible pero tambien mas costoso en inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de 39 imagenes de una sola persona implica un sesgo fuerte hacia esa identidad y hacia el estilo fotografico de las imagenes de entrenamiento; es probable que el modelo reproduzca poses, encuadres y expresiones muy similares a las del dataset.
- Riesgo de alucinacion: alto en el sentido de que el LoRA puede forzar el rostro de Han So-hee en contextos donde el prompt no lo pide, especialmente si el token `korean9` aparece junto a otros conceptos.
- Limitaciones de contexto e idioma: el text encoder CLIP de SD 1.5 limita el prompt a 77 tokens y esta optimizado para ingles; prompts largos o en castellano pueden degradar la calidad.
- Restricciones de licencia: la licencia Apache 2.0 del repo no cubre los derechos de imagen de la persona retratada; el uso comercial de la identidad de Han So-hee puede requerir autorizacion adicional. El modelo base SD 1.5 tiene su propia licencia (CreativeML OpenRAIL-M) con restricciones de uso.
- Caveat para produccion: con 0 descargas y 0 likes, no hay validacion de la comunidad; el autor no documenta evaluaciones cuantitativas de fidelidad de identidad ni de calidad de imagen.
- El repo tiene un tamano de 0.0 GB segun los metadatos, lo que sugiere que los pesos pueden no estar correctamente subidos o que el repositorio esta incompleto; conviene verificar antes de integrarlo en un pipeline.
- Riesgo etico y legal: la generacion de imagenes de personas reales sin consentimiento explicito plantea problemas de derechos de imagen y de posibles usos abusivos (deepfakes), aunque el modelo este orientado a retratos no explicitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean9-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Repositorio de kohya-ss (tooling de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Documentacion de diffusers para LoRA: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
