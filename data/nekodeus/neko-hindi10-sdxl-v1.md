# Nekodeus/neko-hindi10-sdxl-v1

## Resumen

Neko-hindi10-sdxl-v1 es un adaptador LoRA (Low-Rank Adaptation) para Stable Diffusion XL, desarrollado por el usuario Nekodeus, orientado a la generacion de imagenes de un actor hindi concreto. No es un modelo de lenguaje ni un modelo fundacional: se trata de un peso adicional de bajo rango que se carga sobre `stabilityai/stable-diffusion-xl-base-1.0` para especializar el modelo base en un rostro y estilo fotografico determinados. El repositorio ocupa 0,2 GB y contiene el fichero `hindi10.safetensors` junto con imagenes de muestra del conjunto de entrenamiento.

El modelo resuelve un problema acotado de personalizacion visual: reproducir de forma consistente la identidad de una persona concreta (un actor de la industria hindi) en generaciones texto-a-imagen a 1024 px. Es relevante dentro del ecosistema de LoRAs de personaje para SDXL, un flujo de trabajo habitual en ilustracion, prototipado de contenido y experimentacion con difusion. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline y sin tokens, con 1500 pasos sobre 31 imagenes curadas.

La ficha describe un adaptador de difusion, no un LLM, por lo que varios campos de la plantilla estandar (parametros activos, contexto, tool calling) no aplican y se marcan como no disponibles o se reinterpretan en terminos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusion latente, transformer convolucional) |
| Parametros totales | no disponible (el adaptador LoRA tiene rango 16; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; resolucion de salida 1024 px) |
| Tipos de cuantizacion | fp16 para el adaptador; el modelo base admite fp16, fp32 y cuantizaciones de comunidad |
| Idiomas soportados | no disponible (los prompts de entrenamiento estan en ingles: "a photo of hindi10 person") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`hindi10.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el UNet de Stable Diffusion XL, un modelo de difusion latente que combina un autoencoder variational, un text encoder dual (CLIP y OpenCLIP) y un UNet con bloques de atencion. La LoRA aplica descomposiciones de bajo rango exclusivamente al UNet, con dimension de red y alpha de 16, learning rate 1e-4, optimizador Adafactor, batch 1, precision fp16, gradient checkpointing y atencion sdpa. El entrenamiento se ejecuto con la herramienta `kohya-ss/sdxl_train_network.py` durante 1500 pasos a resolucion 1024 px con bucketing entre 256 y 2048.

El conjunto de datos consta de 31 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme ("a photo of hindi10 person"). Forma parte del conjunto Hindi Top-10, con el dataset publico `nekodeus/hindi-top10-v2` en la subcarpeta `hindi10/`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado puro de personalizacion visual.

## Capacidades

- Generacion texto-a-imagen de retratos fotorrealistas del actor objetivo mediante el token disparador `hindi10`.
- Especializacion de identidad facial consistente en prompts de retrato, con iluminacion de estudio y encuadres fotograficos.
- Integracion como adaptador sobre el pipeline `StableDiffusionXLPipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad con ComfyUI cargando el fichero en `models/loras/` y usando un nodo LoRA loader.
- Control de composicion y estilo delegado al modelo base SDXL (prompt engineering, negative prompts, samplers).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo (no es un LLM).
- Capacidad multilingue de prompts no documentada; el entrenamiento uso captions en ingles.

## Casos de uso

- Prototipado de personajes para narrativa audiovisual: generar variaciones de retrato del actor con el token `hindi10` para explorar vestuario, iluminacion y encuadre antes de una produccion real, aprovechando la coherencia de identidad que aporta la LoRA.
- Creacion de contenido editorial simulado: producir imagenes de estilo fotografico de estudio para maquetas de revista o blogs, usando prompts como "hindi10 Hindi actor, portrait photo, studio lighting".
- Pruebas de pipeline de difusion: servir como ejemplo reproducible de entrenamiento LoRA a 1024 px con kohya-ss en hardware modesto (Kaggle), util para validar flujos de entrenamiento antes de escalar a datasets mayores.
- Integracion en ComfyUI para flujos de trabajo con multiples LoRAs: combinar este adaptador con LoRAs de estilo o iluminacion para estudiar interacciones entre adaptadores sobre SDXL.
- Investigacion sobre personalizacion de identidad: comparar la fidelidad facial de una LoRA de rango 16 entrenada con 31 imagenes frente a otros metodos (DreamBooth, IP-Adapter) en tareas de retrato.
- Generacion de avatares y assets para demos: crear retratos sinteticos de un personaje ficticio inspirado en el actor para videojuegos o prototipos de aplicaciones, con la advertencia legal correspondiente sobre derechos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de fidelidad facial (FID, CLIP score, similitud coseno de embeddings faciales) ni comparaciones con otras LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline SDXL completo en fp16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade un coste marginal (menos de 1 GB).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para generacion a 1024 px con margen; RTX 3060 de 12 GB puede funcionar con atencion optimizada o `enable_model_cpu_offload`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando fp16 y offloading parcial.
- Opciones de despliegue: diffusers (pipeline Python), ComfyUI, Automatic1111/Forge con soporte LoRA SDXL, y otros frontends compatibles con safetensors.
- Latencia y throughput: no disponibles; dependen del sampler, pasos y GPU. El entrenamiento se realizo en una GPU de Kaggle, lo que sugiere que el ajuste es viable en hardware de gama media.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-hindi10-sdxl-v1 | LoRA de personaje | SDXL 1.0 | rango 16 (UNet) | 1024 px | apache-2.0 | Hugging Face |
| Otras LoRAs de personaje SDXL | LoRA de personaje | SDXL 1.0 | rango variable (8-128) | 1024 px | variable | Hugging Face / Civitai |
| DreamBooth SDXL | Ajuste completo o textual inversion | SDXL 1.0 | miles de millones (UNet completo) | 1024 px | variable | Repositorios de comunidad |
| IP-Adapter | Adaptador de imagen | SDXL 1.0 | no disponible | 1024 px | apache-2.0 (segun version) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (31 imagenes) y caption uniforme, lo que puede provocar sobreajuste y poca generalizacion a poses, expresiones o iluminaciones no vistas.
- Riesgo de reproduccion de sesgos del modelo base SDXL y del conjunto de imagenes de entrenamiento.
- La fidelidad de identidad no esta cuantificada; no hay benchmarks publicados que validen la similitud facial.
- Capacidad multilingue de prompts no documentada; el entrenamiento uso ingles, por lo que prompts en otros idiomas pueden degradar el resultado.
- Uso comercial permitido por la licencia apache-2.0 del adaptador, pero el modelo base SDXL tiene su propia licencia (CreativeML Open RAIL++-M) que impone restricciones adicionales; verificar antes de desplegar.
- Riesgo legal por derechos de imagen: generar retratos de una persona real identificable requiere consentimiento y cumple las normativas aplicables (RGPD, derechos de imagen).
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validacion de la comunidad ni issues documentados.
- El modelo no es un LLM: no soporta razonamiento, codigo, tool calling ni agentes; cualquier uso en esos contextos es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi10-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
