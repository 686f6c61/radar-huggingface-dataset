# lodestones/Kromoss

## Resumen

Kromoss es un modelo de difusion texto-a-imagen desarrollado por el usuario lodestones, consistente en un fine-tune completo del modelo base OpenMOSS-Team/MOSS-Image-Base a resolucion de 1024 px. Emplea la misma arquitectura, pipeline de inferencia, codificador de texto (Qwen3.5-9B) y VAE (decodificador pequeno de FLUX.2) que MOSS-Image-SFT, por lo que funciona como sustituto directo en flujos existentes. El modelo resuelve la generacion de imagenes fotorrealistas e ilustrativas de alta resolucion a partir de descripciones textuales en ingles.

El checkpoint principal recomendado es la version v3, denominada OPD-priming (actualizacion 69800 con pesos EMA), entrenada con leyendas generadas por GLM y prompts de maquetacion con cajas delimitadoras de MOSS. Se distribuye junto con LoRAs de destilacion DMD que permiten generar imagenes en 4-8 pasos con CFG 1, reduciendo drasticamente el coste de inferencia frente a los 50 pasos y CFG 3 del flujo estandar.

Con 5.082 millones de parametros, licencia Apache 2.0 y mas de 49.000 descargas, Kromoss se posiciona como una alternativa abierta y comercialmente permisiva en la categoria de difusion de alta resolucion, apoyada en un codificador de texto de gran tamano (Qwen3.5-9B) que aporta comprension semantica avanzada de las instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) con codificador de texto Qwen3.5-9B y VAE FLUX.2 small decoder; pipeline MOSS-Image |
| Parametros totales | 5.082.308.624 (transformer de difusion; el codificador de texto y el VAE se distribuyen por separado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin ventana de contexto declarada) |
| Tipos de cuantizacion | bf16 (principal); W8A8 int8 ConvRot (ficheros `*_int8_convrot*.safetensors`, ~5,4 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato diffusers `transformer/` y ficheros unicos para ComfyUI) |

## Arquitectura y entrenamiento

Kromoss es un fine-tune completo de MOSS-Image-Base a 1024 px. Mantiene la arquitectura del modelo base: un transformer de difusion con 168 capas lineales de bloque (`proj.{qkv,o,ffn_up_gate,ffn_down}`), un codificador de texto Qwen3.5-9B para la comprension del prompt y un VAE basado en el decodificador pequeno de FLUX.2 para la decodificacion latente a pixeles. El transformer y el codificador de texto operan en bfloat16, mientras que el VAE y el ruido inicial usan float32.

El entrenamiento de la version anterior (actualizacion 11000) se realizo sobre 704.000 imagenes con pesos EMA. La version v3 (OPD-priming, actualizacion 69800) se entreno con leyendas generadas por GLM y prompts de maquetacion con cajas delimitadoras de MOSS. La innovacion principal es la destilacion mediante LoRAs DMD (data-space DMD y DMD2 con etapa GAN) que permiten inferencia en 4-8 pasos con CFG 1 y sin rama negativa, frente a los 50 pasos con CFG 3 del flujo no destilado. El LoRA recomendado `opd-priming-8-steps-dmd-lora_cfg-static_46000` alcanza una puntuacion de 28,39 (8 pasos) y 28,33 (4 pasos) en PartiPrompts-100 con CLIP ViT-L/14.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion de 1024x1024 px.
- Comprension avanzada de prompts gracias al codificador de texto Qwen3.5-9B.
- Soporte de prompts de maquetacion con cajas delimitadoras (bounding-box layout prompts) heredado del entrenamiento v3.
- Generacion rapida en 4-8 pasos mediante LoRAs DMD destilados, con CFG 1.
- Generacion de mayor calidad en 50 pasos con CFG 3 mediante el flujo estandar.
- Compatibilidad con ComfyUI nativo y con diffusers (`MOSSImagePipeline`).
- Soporte de cuantizacion int8 W8A8 ConvRot para despliegue con menor huella de memoria.
- Capacidad de actuar como sustituto directo de MOSS-Image-SFT en flujos existentes.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM conversacional).

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el modelo produce imagenes de 1024 px coherentes con descripciones detalladas en ingles, adecuado para contenido editorial que requiere calidad visual sin coste de licencia.
- Creacion de assets para videojuegos y aplicaciones: con los LoRAs DMD de 4-8 pasos se pueden generar variaciones de personajes y escenarios en lote con latencia reducida, integrándose en pipelines automatizados.
- Prototipado rapido de conceptos de diseno: la generacion en 4 pasos con CFG 1 permite iterar sobre ideas visuales en segundos, util en fases de exploracion creativa.
- Maquetacion controlada por cajas: los prompts de layout con bounding boxes permiten posicionar elementos en la imagen, util para composiciones publicitarias o infografias.
- Generacion de imagenes de producto y mockups: el modelo maneja texto en la imagen (como demuestra el ejemplo del cartel "KROMOSS"), lo que sirve para pruebas de packaging y carteleria.
- Despliegue en produccion con ComfyUI: los ficheros unicos bf16 o int8 se cargan directamente en ComfyUI con los workflows de Comfy-Org, facilitando la integracion en estudios de generacion de imagen.
- Investigacion en destilacion de difusion: los LoRAs DMD y las ablaciones publicadas en `experimental/` sirven como referencia para estudiar tecnicas de few-step generation.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PartiPrompts-100 CLIP ViT-L/14, 8 pasos, CFG 1 (`opd-priming-8-steps-dmd-lora_cfg-static_46000`) | 28,39 |
| PartiPrompts-100 CLIP ViT-L/14, 4 pasos, CFG 1 (mismo LoRA) | 28,33 |

No se han publicado resultados de benchmarks adicionales (FID, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer de 5.082 millones de parametros en bf16 ocupa aproximadamente 10 GB; sumando el codificador de texto Qwen3.5-9B (unos 18 GB en bf16) y el VAE, el pipeline completo en bf16 requiere del orden de 28-30 GB de VRAM.
- La version int8 ConvRot del transformer reduce el peso a unos 5,4 GB, lo que rebaja el total del pipeline.
- GPU recomendadas: A100 40/80 GB, H100, L40S para el pipeline completo en bf16; RTX 4090 (24 GB) puede requerir offloading del codificador de texto o el uso de la variante int8.
- En GPU de consumo: cabe en RTX 4090 con cuantizacion int8 y gestion de memoria; en tarjetas de 16 GB o menos sera necesario offloading a CPU.
- Opciones de despliegue: diffusers (`MOSSImagePipeline`), ComfyUI nativo (soporte en master actual), con ficheros unicos bf16 o int8.
- Latencia y throughput: no disponibles de forma oficial; con LoRAs DMD de 8 pasos la generacion es sustancialmente mas rapida que el flujo de 50 pasos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kromoss | 5.082 M (transformer) + Qwen3.5-9B | 1024 px | texto en ingles | Apache 2.0 | Hugging Face, ComfyUI |
| MOSS-Image-SFT (base) | misma arquitectura | 1024 px | texto en ingles | segun model card del base | Hugging Face |
| FLUX.2 (referencia de VAE) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos con otros modelos de difusion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles como idioma de prompt; el rendimiento con otros idiomas no esta garantizado.
- Riesgo de alucinacion visual: puede generar texto ilegible o elementos incoherentes en imagenes complejas.
- Sesgos presentes en los datos de entrenamiento (704.000 imagenes) que pueden reflejarse en las generaciones.
- El flujo estandar requiere 50 pasos con CFG 3, lo que implica mayor coste computacional; la generacion rapida depende de los LoRAs DMD, que deben emparejarse con el checkpoint correcto (el LoRA OPD-priming no funciona con el checkpoint de la actualizacion 11000).
- El codificador de texto Qwen3.5-9B eleva considerablemente los requisitos de VRAM del pipeline completo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MOSS-Image-Base.
- El repositorio ocupa 284,1 GB, lo que exige planificacion de almacenamiento al descargar todas las variantes.
- No es un modelo conversacional ni soporta tool calling; su uso esta limitado a generacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lodestones/Kromoss
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Ficheros ComfyUI de referencia: https://huggingface.co/Comfy-Org/MOSS-Image
- Ablaciones y checkpoints experimentales: https://huggingface.co/lodestones/Kromoss/tree/main/experimental
