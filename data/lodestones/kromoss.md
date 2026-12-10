# lodestones/Kromoss

## Resumen

Kromoss es un fine-tune completo del modelo de difusion MOSS-Image-Base, desarrollado por el usuario lodestones y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de imagenes texto-a-imagen que reutiliza la misma arquitectura, pipeline de inferencia, codificador de texto (Qwen3.5-9B) y VAE (decodificador pequeno de FLUX.2) que MOSS-Image-SFT, por lo que funciona como reemplazo directo en los flujos de trabajo existentes. El modelo resuelve la generacion de imagenes fotorrealistas y estilizadas a partir de descripciones textuales en ingles, con soporte para resolucion de 1024 px.

El modelo tiene 5.082.308.624 parametros y un repositorio de 262,1 GB que incluye multiples checkpoints, LoRAs de destilacion y pesos en distintos formatos. La version recomendada actual es Kromoss v3 (denominada OPD-priming, actualizacion 69800 EMA), entrenada con subtitulos generados por GLM y prompts de layout con cajas delimitadoras de MOSS, que se empareja con una LoRA DMD de 8 pasos para generacion rapida con CFG 1.

Su relevancia actual radica en que ofrece un fine-tune de alta calidad sobre una arquitectura reciente (MOSS-Image) con soporte nativo en ComfyUI, versiones cuantizadas int8 (W8A8) de 5,4 GB y LoRAs de destilacion que permiten inferencia en 4-8 pasos, lo que reduce drasticamente los requisitos de computo frente a los 50 pasos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) basado en MOSS-Image, con codificador de texto Qwen3.5-9B y VAE FLUX.2 small decoder |
| Parametros totales | 5.082.308.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16, int8 W8A8 (ConvRot) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers y single-file para ComfyUI) |

## Arquitectura y entrenamiento

Kromoss es un fine-tune completo (full fine-tune) de MOSS-Image-Base a 1024 px. Mantiene la arquitectura del modelo base: un transformer de difusion con proyecciones qkv fusionadas, codificador de texto Qwen3.5-9B y VAE derivado del decodificador pequeno de FLUX.2. El transformer y el codificador de texto operan en bfloat16, mientras que el VAE y el ruido inicial usan float32. La version raiz del repositorio (carpeta `transformer/` y `diffusion_models/kromoss_bf16.safetensors`) corresponde a la actualizacion 11000 del fine-tune anterior, con pesos EMA y 704.000 imagenes de entrenamiento.

La version recomendada, Kromoss v3 (OPD-priming, actualizacion 69800 EMA), fue entrenada con subtitulos generados por GLM y prompts de layout con cajas delimitadoras de MOSS. El repositorio incluye dos LoRAs de destilacion de 8 pasos: `8-steps-dmd-lora` (destilacion DMD en espacio de datos) y `8-steps-dmd2-lora` (que anade la etapa GAN de DMD2 contra imagenes reales). Ademas, la LoRA `opd-priming-8-steps-dmd-lora_cfg-static_32000` esta destilada directamente del checkpoint OPD-priming con CFG estatico, permitiendo generacion en 8 o 4 pasos con CFG 1 y scheduler euler/simple con shift 5. El repositorio incluye un script `convert_to_comfy.py` que convierte cualquier carpeta `transformer/` de diffusers de MOSS-Image al formato single-file de ComfyUI.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion de 1024x1024 píxeles.
- Generacion rapida con LoRAs de destilacion DMD: 8 pasos (o 4 pasos con la LoRA cfg-static) frente a los 50 pasos del modelo base.
- Soporte de prompts de layout con cajas delimitadoras (bounding-box layout prompts) en la version v3.
- Compatibilidad directa con ComfyUI mediante pesos single-file en formato bf16 e int8.
- Compatibilidad con diffusers mediante `DiffusionPipeline` y el custom pipeline `pipeline_moss_image`.
- Soporte de CFG (classifier-free guidance) con `uncond_skip_layers` configurable.
- Generacion determinista mediante semilla (`torch.Generator`).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el modelo produce imagenes de 1024 px a partir de descripciones textuales, adecuado para cabeceras y material visual de publicaciones tecnicas.
- Prototipado rapido de conceptos visuales: con la LoRA de 8 pasos y CFG 1, se pueden generar variantes en pocos pasos, lo que permite iterar sobre ideas de diseno en segundos.
- Creacion de assets para videojuegos y aplicaciones: la licencia Apache 2.0 permite uso comercial de las imagenes generadas y la integracion en pipelines de produccion.
- Generacion de imagenes con composicion controlada: la version v3 acepta prompts de layout con cajas delimitadoras, util para maquetas donde se requiere posicionar elementos en zonas concretas.
- Despliegue en entornos con GPU de consumo: la version int8 W8A8 de 5,4 GB y las LoRAs de destilacion reducen los requisitos de VRAM y el numero de pasos, permitiendo inferencia en tarjetas consumer.
- Integracion en flujos de ComfyUI: los pesos single-file se cargan directamente con el nodo Load Diffusion Model y se combinan con el codificador de texto Qwen3.5-9B y el VAE FLUX.2 en los workflows nativos de MOSS-Image.
- Fine-tunes derivados: al ser un reemplazo directo de MOSS-Image-SFT y mantener el mismo layout de repositorio, sirve como base para nuevos fine-tunes que pueden convertirse al formato ComfyUI con `convert_to_comfy.py`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| PartiPrompts-100 CLIP ViT-L/14 (8 pasos, CFG 1, LoRA cfg-static_32000) | 28,38 |
| PartiPrompts-100 CLIP ViT-L/14 (4 pasos, CFG 1, LoRA cfg-static_32000) | 28,36 |

Los datos corresponden a la version v3 (OPD-priming) emparejada con la LoRA `opd-priming-8-steps-dmd-lora_cfg-static_32000`. No se han publicado en la informacion disponible resultados de benchmarks para la version anterior (update 11000) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la version int8 W8A8 ocupa 5,4 GB en disco y la version bf16 requiere mas memoria, pero no se especifica la VRAM total necesaria (incluye transformer, codificador de texto Qwen3.5-9B y VAE).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: la existencia de versiones int8 de 5,4 GB y LoRAs de 4-8 pasos sugiere viabilidad en GPU consumer, pero no se confirma el modelo concreto ni la VRAM necesaria.
- Opciones de despliegue: diffusers (con `pipeline_moss_image` y `trust_remote_code=True`), ComfyUI (soporte nativo en master actual), formato single-file para `models/diffusion_models/`.
- Latencia y throughput estimados: no disponible; se sabe que la generacion puede reducirse a 4-8 pasos frente a 50, lo que reduce el coste computacional proporcionalmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kromoss | 5.082.308.624 | no disponible | Apache 2.0 | Hugging Face (diffusers, ComfyUI) |
| MOSS-Image-SFT (OpenMOSS-Team) | no disponible | no disponible | no disponible | Hugging Face |
| MOSS-Image-Base (OpenMOSS-Team) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre Kromoss y MOSS-Image-SFT/Base en la informacion proporcionada. Kromoss se presenta como un fine-tune completo de MOSS-Image-Base con el mismo layout que MOSS-Image-SFT, por lo que es un reemplazo directo de este ultimo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- Riesgo de alucinacion visual: como modelo generativo, puede producir imagenes que no correspondan fielmente al prompt, especialmente en composiciones complejas o texto dentro de la imagen.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al entrenarse con 704.000 imagenes y subtitulos generados por GLM, puede heredar sesgos de esos datos.
- La version recomendada (OPD-priming) debe emparejarse con su LoRA especifica (`opd-priming-8-steps-dmd-lora_*`); usar la LoRA equivocada con el checkpoint incorrecto degrada los resultados.
- Las LoRAs de 8 pasos requieren CFG 1, scheduler euler/simple, shift 5 y strength 1; no usan rama negativa.
- El repositorio es muy grande (262,1 GB) e incluye multiples checkpoints y archivos experimentales; es necesario seleccionar cuidadosamente los archivos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- No se especifican requisitos minimos de VRAM ni latencias, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lodestones/Kromoss
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pesos para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Carpeta experimental (ablaciones y LoRAs): https://huggingface.co/lodestones/Kromoss/tree/main/experimental
