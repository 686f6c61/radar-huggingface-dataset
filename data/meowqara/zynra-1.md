# Meowqara/zynra-1

## Resumen

Zynra 1 es un adaptador LoRA de rango 8 entrenado sobre Stable Diffusion 1.5 por Meowqara (MeowSamOPDZN Studio), un estudio bajo la marca MNAI. No es un modelo generativo completo: se distribuye como un adaptador PEFT de aproximadamente 1,59 millones de parametros entrenables que se fusiona sobre el UNet de 860 millones de parametros de SD 1.5. Su proposito es especializar el modelo base en dos dominios concretos: fotografias de escenas cotidianas y sprites de pixel art, manteniendo la velocidad de muestreo reducido mediante LCM-LoRA.

El entrenamiento se realizo en una unica GPU Kaggle T4 durante 1.000 pasos con learning rate 1e-4, combinando 3.000 imagenes de COCO captions con 1.000 imagenes de pixel-art-atlas. El adaptador incorpora un disparador textual propietario, `/hyperdetail`, que activa la variante de mayor detalle del modelo sin necesidad de configuracion adicional en la aplicacion de inferencia.

Es relevante para desarrolladores que necesiten un generador de imagenes ligero y rapido (8 pasos con LCM-LoRA) para prototipado de assets de pixel art o imagenes cuadradas y panoramicas, con la salvedad de que hereda todas las limitaciones de SD 1.5 y de que el repositorio pesa 0.0 GB porque solo contiene el adaptador, no los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | 1.594.368 en el adaptador LoRA; UNet base de 860M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin limite documentado) |
| Tipos de cuantizacion | no disponible (se infiere fp16 para el pipeline; el adaptador es safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos base SD 1.5 en safetensors |
| Rango LoRA / alpha | 8 / 8 |
| Pasos de entrenamiento | 1.000 |
| Learning rate | 1e-4 |
| Resoluciones de entrenamiento | 512x512, 768x432 (16:9), 432x768 (9:16) |
| Disparador | `/hyperdetail` |
| Acelerador de muestreo | LCM-LoRA (latent-consistency/lcm-lora-sdv1-5), 8 pasos |
| Tamano del repositorio | 0.0 GB (solo adaptador, ~6.4 MB) |

## Arquitectura y entrenamiento

Zynra 1 es un ajuste fino mediante LoRA de rango 8 y alpha 8 aplicado exclusivamente al UNet de Stable Diffusion 1.5. El adaptador se guardo con PEFT y debe cargarse con `PeftModel.from_pretrained` y fusionarse con `merge_and_unload` antes de la inferencia, segun el ejemplo de la model card. El pipeline resultante es un modelo de difusion latente clasico con scheduler LCM para muestreo en 8 pasos y `guidance_scale=1.0`.

El entrenamiento se realizo durante 1.000 pasos con learning rate 1e-4 en una GPU Kaggle T4. El dataset combina 3.000 fotografias generales con caption humano (Multimodal-Fatima/COCO_captions_train) y 1.000 imagenes de pixel art con caption (Angais/pixel-art-atlas-1.4m), distribuidas en tres buckets de aspecto: 512x512, 768x432 y 432x768. El bucket vertical conto con solo 664 imagenes frente a 2.130 del horizontal, lo que explica su menor calidad relativa. El disparador `/hyperdetail` se entreno dentro del modelo y se activa escribiendolo en cualquier posicion del prompt. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes text-to-image en tres formatos: cuadrado (512x512), panoramico 16:9 (768x432) y vertical 9:16 (432x768).
- Generacion de sprites y personajes de pixel art, gracias al dataset pixel-art-atlas.
- Generacion de escenas fotograficas cotidianas (perros, gatos, parques, interiores) a partir de captions de COCO.
- Modo de alto detalle activable mediante el disparador textual `/hyperdetail` en el prompt.
- Muestreo rapido en 8 pasos con LCM-LoRA y guidance scale 1.0.
- Compatibilidad con el ecosistema diffusers y PEFT para integracion en pipelines Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Prototipado de assets de pixel art para videojuegos indie: el modelo genera sprites y personajes en estilo pixel art a partir de descripciones textuales, adecuado para iterar rapidamente sobre conceptos antes de encargar arte final.
- Generacion de imagenes de catalogo en formato 16:9 para banners y cabeceras web: el bucket 768x432 es el mejor entrenado (2.130 imagenes) y produce resultados mas consistentes que el vertical.
- Creacion de ilustraciones cuadradas para redes sociales o avatares: el formato 512x512 es uno de los buckets de entrenamiento y funciona de forma estable.
- Generacion rapida de bocetos en local con GPU de consumo: al requerir 8 pasos y un UNet de 860M en fp16, cabe en tarjetas con 6-8 GB de VRAM y permite iteracion interactiva.
- Aumento de datos para entrenamiento de clasificadores de pixel art: el modelo puede sintetizar variaciones de sprites con el disparador `/hyperdetail` para ampliar datasets pequenos.
- Pruebas de concepto de pipelines text-to-image en entornos con recursos limitados: el adaptador de 6.4 MB se carga y fusiona rapidamente, lo que facilita experimentar con distintos prompts y schedulers sin descargar modelos grandes.
- Integracion en herramientas de diseno asistido por IA que necesiten un generador ligero y de licencia permisiva (CreativeML Open RAIL-M) para uso comercial con restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 para el pipeline SD 1.5 completo (UNet 860M mas VAE y text encoder); el adaptador anade un coste despreciable tras la fusion.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el entrenamiento se realizo en una Kaggle T4, lo que indica que una T4 es suficiente para inferencia.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090 y equivalentes con 6 GB o mas.
- Opciones de despliegue: diffusers con PEFT y LCMScheduler (metodo documentado); al ser un adaptador SD 1.5, es compatible con ecosistemas que acepten LoRA de SD 1.5, aunque la model card solo documenta diffusers.
- Latencia y throughput estimados: con 8 pasos y LCM, la generacion es de las mas rapidas del ecosistema SD 1.5; no se publican cifras concretas de latencia o imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zynra 1 (LoRA) | 1,59M adaptador + 860M UNet | 512x512, 768x432, 432x768 | Sin benchmarks publicados | creativeml-openrail-m | Hugging Face (adaptador) |
| Stable Diffusion 1.5 (base) | 860M UNet + 123M text encoder | 512x512 nativo | Benchmarks publicos de SD 1.5 | creativeml-openrail-m | Hugging Face |
| LCM-LoRA SD 1.5 (acelerador) | Adaptador pequeno | 512x512 | Sin benchmarks propios; reduce pasos a 4-8 | creativeml-openrail-m | Hugging Face |

La comparativa con alternativas especializadas en pixel art (por ejemplo, PixelArt-Diffusion u otros LoRA de pixel art) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El formato vertical 9:16 es el mas debil: solo 664 imagenes de entrenamiento frente a 2.130 del horizontal, lo que provoca rostros y detalles inconsistentes en imagenes altas.
- Hereda todas las limitaciones de Stable Diffusion 1.5: sesgos del dataset original, dificultad con texto en imagenes, manos y anatomia compleja, y riesgo de alucinacion visual en escenas poco representadas.
- Solo soporta prompts en ingles; no hay capacidades multilingues documentadas.
- El repositorio contiene unicamente el adaptador LoRA (~6.4 MB); es imprescindible descargar los pesos base de SD 1.5 por separado.
- El disparador `/hyperdetail` es propietario y solo funciona con este adaptador; no es un token estandar del ecosistema.
- La licencia CreativeML Open RAIL-M impone restricciones de uso (prohibicion de usos daninos descritos en el anexo de la licencia) y requiere incluir el aviso de licencia en redistribuciones; conviene revisarla antes de uso comercial.
- El modelo se entreno con solo 1.000 pasos y 4.000 imagenes, un volumen muy reducido, por lo que la especializacion es limitada y puede degradar el conocimiento general del modelo base.
- No hay benchmarks publicados que permitan validar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meowqara/zynra-1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LCM-LoRA para SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Dataset COCO captions: https://huggingface.co/datasets/Multimodal-Fatima/COCO_captions_train
- Dataset pixel-art-atlas: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Libreria diffusers: https://github.com/huggingface/diffusers
- Libreria PEFT: https://github.com/huggingface/peft
