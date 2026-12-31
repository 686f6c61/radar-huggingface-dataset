# MATLOWAI/MOSS-Image-SFT-DeBand-int8

## Resumen
MOSS-Image SFT DeBand (int8) es una familia de pesos fusionados en un solo archivo para generación de imagen a partir de texto (text-to-image), publicada por el usuario MATLOWAI sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT (con capas tomadas de MOSS-Image-Base). Resuelve un defecto concreto del modelo SFT original: la aparición de bandas verticales de color ("banding") en degradados suaves como cielos, niebla o fondos lisos. El resultado son tres variantes listas para usar en ComfyUI con el nodo estándar Load Diffusion Model, sin LoRAs ni nodos personalizados.

Cada archivo pesa 5,4 GB en formato int8 (`int8_convrot`), el mismo que emplea Comfy-Org, y el repositorio completo ocupa 16,2 GB. La propuesta es pragmática: arreglar el banding en cuantización de 8 bits, con tres niveles de intensidad (DeBand, DeBand+ y DeBand Fast con un LoRA DMD de 8 pasos horneado al 0,35). Su relevancia actual radica en que permite ejecutar el pipeline en GPUs de consumo con 25 pasos (o 10 en la variante rápida) manteniendo una similitud SSIM media del 91-93 % frente a los pesos en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (detalles internos de la arquitectura base no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (`int8_convrot`, per-channel int8 con ConvRot 256) |
| Idiomas soportados | No disponible (prompts en texto, sin lista de idiomas publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento
No se han publicado detalles de la arquitectura interna del modelo base MOSS-Image (tipo de backbone, número de bloques, mecanismo de atención) en la información disponible. Se sabe que es un modelo de difusión text-to-image que funciona con un codificador de texto Qwen 3.5 de 9B en int8 y un VAE derivado de FLUX.2 (`flux2-vae.safetensors`), ambos distribuidos por Comfy-Org.

El proceso de creación de estas variantes no implica entrenamiento nuevo, sino fusión de pesos por capas: DeBand copia las capas 37-41 (y DeBand+ las capas 32-41) desde el int8 de MOSS-Image-Base dentro del int8 de MOSS-Image-SFT, sin recuantizar (cada tensor procede directamente de los archivos de Comfy-Org). DeBand Fast parte del SFT en bf16, incorpora las capas 37-41 de Base y añade el LoRA DMD de 8 pasos de lodestones al 0,35, todo cuantizado al mismo formato int8. El autor indica que esta receta reproduce el archivo int8 SFT de Comfy-Org con una tolerancia no especificada en el texto disponible. Los ajustes de inferencia recomendados son sampler ER-SDE, CFG 3, Temporal Score Rescaling y skip-layer guidance en las capas 22 y 24.

## Capacidades
- Generación de imágenes a partir de texto con el nodo estándar Load Diffusion Model de ComfyUI.
- Corrección de banding vertical en gradientes suaves (cielos, niebla, fondos lisos), con tres intensidades: DeBand, DeBand+ y DeBand Fast.
- Funcionamiento en imágenes anchas: DeBand+ se mantiene limpio a 1536 y 2048 px de ancho, mientras DeBand muestra bandas tenues en esos tamaños.
- Generación rápida: DeBand Fast permite 10 pasos (frente a los 25 de DeBand y DeBand+); el autor menciona presets Turbo de 4-8 pasos en el repositorio principal, aunque requieren nodos personalizados rapid-moss y solo funcionan cerca de 1 MP.
- Compatibilidad con flujos de trabajo existentes de MOSS-Image: basta sustituir el modelo y ajustar los pasos.
- Sin dependencias de LoRAs ni nodos personalizados en el caso base.
- No se documentan capacidades de edición de imagen, inpainting, control por estructura ni tool calling.

## Casos de uso
- Ilustración de cielos y paisajes amplios: DeBand+ evita las bandas verticales en degradados de gran superficie a 1536-2048 px, escenario donde el SFT original falla y donde las variantes Turbo tiling no son viables.
- Generación de fondos lisos para web y publicidad: los fondos con degradado suave son el caso típico de banding; el modelo corregido reduce la puntuación de banding de 2,09 (SFT int8) a 1,15-1,36 de media, lo que permite usar la imagen sin retoque posterior.
- Prototipado rápido en ComfyUI: DeBand Fast con 10 pasos y un único archivo simplifica la iteración sobre prompts en equipos pequeños sin necesidad de instalar nodos personalizados.
- Producción de material visual para producto (botes de perfume, vidrio, superficies mates): los ejemplos publicados incluyen un bote de perfume y una naturaleza muerta al óleo, donde el control de bandas en reflejos y fondos lisos es crítico.
- Integración en estudios con VRAM limitada: el int8 de 5,4 GB permite cargar el modelo en GPUs de consumo compatibles con ComfyUI, manteniendo una similitud SSIM media de 91-93 % respecto a bf16.
- Reproducibilidad en pipelines: el autor publica un workflow JSON (`moss_deband_int8.json`) con semilla y parámetros fijos, útil como base de pipelines de generación por lotes con resultados estables.

## Benchmarks y rendimiento
El autor publica una tabla de calidad específica: puntuación de banding (más bajo es mejor, ~1,0 = limpio) y similitud SSIM frente al mismo ajuste en bf16, en cinco prompts. No hay resultados de benchmarks generales de text-to-image (FID, CLIP score, etc.) en la información disponible.

| Modelo | Fog forest | Fjord sky | Goose | Oil still life | Perfume bottle | Media |
|---|---|---|---|---|---|---|
| SFT int8 (sin arreglo) | 2,48 · 95 % | 2,38 · 98 % | 2,19 · 83 % | 2,07 · 93 % | 1,34 · 98 % | 2,09 · 93 % |
| DeBand | 1,15 · 93 % | 1,64 · 99 % | 1,29 · 73 % | 1,44 · 93 % | 1,28 · 98 % | 1,36 · 91 % |
| DeBand+ | 1,04 · 97 % | 0,94 · 99 % | 1,22 · 76 % | 1,35 · 98 % | 1,20 · 96 % | 1,15 · 93 % |
| DeBand Fast | 1,22 · 69 % | 1,39 · 84 % | 1,21 · 40 % | 1,07 · 68 % | 1,12 · 81 % | 1,20 · 68 % |

Notas del autor: DeBand y DeBand+ se acercan a bf16 tanto como el int8 SFT de Comfy-Org frente al bf16 SFT, y sus puntuaciones de banding coinciden con los presets bf16 (1,39 y 1,09 de media). DeBand Fast se aleja más de bf16 Fast porque a 10 pasos pequeñas diferencias de pesos desplazan el detalle como haría una semilla cercana, aunque la calidad y el arreglo de banding se mantienen.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo del modelo ocupa 5,4 GB en int8; a ello se suma el codificador de texto Qwen 3.5 de 9B en int8 y el VAE. No se publica un requisito total de VRAM; como orientación, el conjunto exige más que el peso del UNet por separado.
- GPU recomendadas: no disponibles en la información proporcionada. El formato int8 y la integración en ComfyUI apuntan a GPUs de consumo, pero el autor no lista modelos concretos.
- Encaje en GPU de consumo: no confirmado explícitamente; el tamaño de 5,4 GB por archivo es compatible con tarjetas de gama alta de consumo, pero no se ha publicado una tabla de compatibilidad.
- Opciones de despliegue: ComfyUI con el nodo Load Diffusion Model (flujo oficial recomendado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión.
- Latencia y throughput: no disponibles. Se conocen los pasos por variante (25 para DeBand y DeBand+, 10 para DeBand Fast), pero no tiempos medidos.
- Componentes adicionales: `qwen3.5_9b_int8_convrot.safetensors` (text encoder) y `flux2-vae.safetensors` (VAE), ambos de Comfy-Org/MOSS-Image.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Pasos | Banding (media) | Similitud SSIM media | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (DeBand+) | text-to-image MOSS-Image | int8 convrot | 25 | 1,15 | 93 % | Apache 2.0 |
| MOSS-Image-SFT int8 (Comfy-Org) | text-to-image MOSS-Image | int8 convrot | 25 | 2,09 | referencia | Apache 2.0 (según base) |
| MOSS-Image SFT DeBand (repo principal) | LoRAs bf16 | bf16 | 25 | coincide con presets bf16 | n/a | Apache 2.0 |
| FLUX.2 / Qwen-Image | otros text-to-image | no aplicable | no disponible | no disponible | no disponible | no disponible |

Los comparables más directos son el propio SFT int8 de Comfy-Org (sin arreglo de banding) y el repositorio de LoRAs del mismo autor; ambos son la misma base MOSS-Image con estrategias distintas de corrección. No hay datos publicados que permitan comparar con otros modelos de generación de imagen de arquitectura distinta.

## Limitaciones y advertencias
- Las puntuaciones de banding y SSIM son mediciones del autor sobre cinco prompts concretos, no un conjunto de evaluación exhaustivo.
- DeBand Fast se aleja notablemente de bf16 (SSIM media 68 %, con mínimos del 40 % en el prompt "Goose"); no es un sustituto fiel del modelo a 25 pasos.
- Los presets Turbo de 4-8 pasos no están incluidos en estos archivos y requieren nodos personalizados rapid-moss; además, al superar ~1 MP producen tiling.
- DeBand (sin el signo +) muestra bandas tenues en anchos de 1536-2048 px; para imágenes anchas el autor recomienda DeBand+.
- El modelo depende de componentes externos (text encoder y VAE de Comfy-Org): la calidad final puede variar según las versiones de esos archivos.
- No se documenta el comportamiento multilingüe de los prompts ni sesgos del modelo; al ser una fusión de pesos de terceros, hereda las limitaciones y sesgos del original.
- Licencia Apache 2.0 declarada por el autor, sin advertencias adicionales de uso comercial en la información disponible, aunque no hay verificación independiente de los pesos base.

## Enlaces
- Repositorio del modelo: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8
- Repositorio principal (LoRAs y documentación): https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand
- Archivo DeBand: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8/resolve/main/moss_image_sft_deband_int8_convrot.safetensors
- Archivo DeBand+: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8/resolve/main/moss_image_sft_deband_plus_int8_convrot.safetensors
- Archivo DeBand Fast: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8/resolve/main/moss_image_sft_deband_fast_dmd035_int8_convrot.safetensors
- Workflow ComfyUI: https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand-int8/resolve/main/workflows/moss_deband_int8.json
- Componentes de Comfy-Org (text encoder y VAE): https://huggingface.co/Comfy-Org/MOSS-Image
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
