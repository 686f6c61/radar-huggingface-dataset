# DeVilDoNia/HaDeS-MOSS-Sakuga8

## Resumen

HaDeS MOSS Sakuga8 v1.0 es un modelo de difusion texto-a-imagen especializado en estetica anime, derivado de MossYume v0.1 (un finetune anime de MOSS-Image-Base desarrollado por duongve) y publicado por DeVilDoNia. Se distribuye como un unico archivo safetensors autocontenido que ya incorpora dos LoRAs fusionados en los pesos de difusion: HaDeS MOSS Turbo Faithful 8-steps v0.1 y QwenLook Base, de modo que no es necesario cargar ningun LoRA adicional para generar imagenes en 8 pasos.

El modelo esta disenado especificamente para ComfyUI y sigue el pipeline de MOSS-Image, lo que implica que requiere un text encoder Qwen3.5 9B (en formato int8 convrot) y el VAE flux2, ambos distribuidos por separado por Comfy-Org. El archivo principal en BF16 pesa 10,16 GB, con variantes cuantizadas int8 ConvRot (5,41 GB) y HMS v1 (3,96 GB) orientadas a reducir el consumo de VRAM.

Su relevancia actual radica en que ofrece generacion de imagenes anime de alta fidelidad en solo 8 pasos de muestreo con CFG 3.5, lo que se traduce en unos 3 segundos por imagen a 864x1152 en una RTX 5090 (con la variante cuantizada). Ademas, el modelo demuestra capacidad para renderizar texto legible dentro de la imagen (titulos, caligrafia, numeros de pagina) en la misma pasada, una habilidad poco comun en modelos de difusion de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (MOSS-Image), single-file para ComfyUI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (texto-a-imagen); el text encoder Qwen3.5 9B gestiona el prompt |
| Tipos de cuantizacion | BF16, int8 ConvRot, HMS v1 (W4A8 / W6A8) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single file, solo difusion; sin text encoder ni VAE) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion de imagenes, construido sobre la arquitectura MOSS-Image. Se obtiene mediante un proceso de finetune en dos etapas: primero se parte de MossYume v0.1 en BF16 (finetune anime de MOSS-Image-Base), y despues se fusionan dos LoRAs directamente en los pesos de difusion: HaDeS MOSS Turbo Faithful 8-steps v0.1 (que habilita la generacion en 8 pasos) y QwenLook Base. La fusion se realiza con la herramienta MOSS Model Saver de HaDeS MOSS Suite 1.0.4, en BF16 con redondeo nearest.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente en difusion, pero no confirmado). La innovacion principal es la integracion del LoRA Turbo directamente en los pesos, eliminando la necesidad de cargar LoRAs separados y simplificando el flujo de trabajo en ComfyUI. El modelo requiere el text encoder Qwen3.5 9B y el VAE flux2, que no estan incluidos en el archivo.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime y estilos artisticos variados (ukiyo-e, sumi-e, acuarela, lapiz de color, oleo, pagina de manga, manuscrito iluminado, fotograma de pelicula pintado a mano de los anos 90).
- Generacion en 8 pasos de muestreo con CFG 3.5, sampler Euler y scheduler simple, con flow shift 9.
- Renderizado de texto legible dentro de la imagen (titulos, caligrafia latina, numeros de pagina) en la misma pasada de generacion.
- Reconocimiento de nombres de estilos, medios artisticos, personajes y artistas por nombre en el prompt.
- Soporte de prompts largos y detallados en lenguaje natural (el autor reporta prompts de 1.200 a 3.800 caracteres).
- Sensibilidad al negative prompt (a diferencia de MOSS-Image Base), util para reducir resultados realistas o 3D.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no disponible; los ejemplos y notas se centran en prompts en ingles.

## Casos de uso

- Ilustracion anime para publicaciones: el modelo genera ilustraciones con estetica anime coherente en 8 pasos, adecuado para bocetos rapidos y arte final de personajes en proyectos editoriales o de videojuegos.
- Creacion de paginas de manga: puede generar paginas en blanco y negro con paneles multiples y el mismo personaje recurrente, como demuestra el ejemplo de la model card, util para prototipado de guiones graficos.
- Diseno de posters con texto integrado: al renderizar titulos y caligrafia legibles en la misma pasada, sirve para generar posters, portadas y material promocional sin edicion posterior.
- Exploracion de estilos artisticos: permite generar la misma escena en multiples medios (acuarela, oleo, grafito, cel shading anime) para comparar direcciones artisticas en preproduccion.
- Generacion de arte tradicional japones: reproduce estilos como ukiyo-e o sumi-e con fidelidad, util para ilustraciones de tematica historica o cultural.
- Prototipado rapido en ComfyUI: con 3 segundos por imagen en RTX 5090 (variante cuantizada), es adecuado para iteracion rapida de conceptos en flujos de trabajo automatizados.
- Generacion de arte conceptual para animacion: la capacidad de mantener composiciones coherentes y estilos definidos lo hace util para moodboards y arte de referencia en produccion de animacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de difusion y no de un LLM. La model card proporciona mediciones internas de fidelidad entre variantes cuantizadas y BF16 sobre 12 prompts de prueba:

| Variante | Tamano | Diferencia media de pixel vs BF16 | Texto citado | Tiempo por imagen (864x1152, RTX 5090) |
|---|---|---|---|---|
| BF16 | 10,16 GB | referencia | ambos correctos | no disponible |
| int8 ConvRot | 5,41 GB | 7,7 / 255 (2,1 % a tamano miniatura) | ambos correctos | ~3 s |
| HMS v1 | 3,96 GB | 12,2 / 255 (3,5 %) | uno de los dos perdio una letra | ~3 s |

Estas mediciones corresponden a una semilla por prompt y no representan una tasa de exito. No se han medido otros conteos de pasos, otros tamanos, CFG fuera de 3-4, otros samplers ni negative prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo BF16 pesa 10,16 GB, el int8 ConvRot 5,41 GB y el HMS v1 3,96 GB, a lo que hay que sumar el text encoder Qwen3.5 9B int8 y el VAE flux2.
- GPU recomendadas: RTX 5090 (medido por el autor, ~3 s por imagen con variantes cuantizadas a 864x1152); GPU de gama alta con suficiente VRAM para el encoder y el modelo de difusion.
- Cabe en consumer GPU: probablemente en GPU con 24 GB o mas de VRAM usando las variantes cuantizadas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ComfyUI (Load Diffusion Model o MOSS Loader de HaDeS MOSS Suite); requiere el text encoder qwen3.5_9b_int8_convrot.safetensors y el VAE flux2-vae.safetensors de Comfy-Org/MOSS-Image.
- Latencia y throughput: ~3 s por imagen a 864x1152 en RTX 5090 con variantes cuantizadas; ~5 s por imagen con CFG superior a 1 (el modelo se ejecuta dos veces por paso al usar negative prompt). No medido en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaDeS MOSS Sakuga8 v1.0 | no disponible | no aplica | 8 pasos, ~3 s/imagen en RTX 5090 (cuantizado) | Apache 2.0 | Hugging Face (DeVilDoNia) |
| MossYume v0.1 (base) | no disponible | no aplica | finetune anime de MOSS-Image-Base; requiere LoRA Turbo separado | no disponible | Hugging Face (duongve) |
| MOSS-Image-Base | no disponible | no aplica | modelo base; el negative prompt no es tan relevante | no disponible | Hugging Face (OpenMOSS-Team) |
| HaDeS MOSS Shutter8 | no disponible | no aplica | variante de fotografia del mismo autor | Apache 2.0 | Hugging Face (DeVilDoNia) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo anime, puede reflejar sesgos esteticos y de representacion del dataset de entrenamiento.
- Riesgo de alucinacion: en difusion se traduce en artefactos visuales, anatomia incorrecta o texto mal renderizado; el autor senala que ocasionalmente aparecen imagenes realistas o 3D pese al negative prompt.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; los ejemplos y notas se centran en prompts en ingles. El rendimiento con otros idiomas no esta medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base MossYume y de MOSS-Image-Base, cuyas licencias no se detallan en la informacion disponible.
- Caveats para produccion: el modelo solo contiene los pesos de difusion; requiere text encoder y VAE externos. No se han medido otros conteos de pasos, tamanos, CFG fuera de 3-4, samplers ni negative prompts. La variante HMS v1 puede perder letras en el texto renderizado. Las mediciones se basan en una semilla por prompt y no representan tasas de exito.
- El modelo es de noviembre/diciembre de 2026 segun metadatos, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Sakuga8
- Modelo base MossYume v0.1: https://huggingface.co/duongve/MossYume
- MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA HaDeS MOSS Turbo: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- Repositorio HaDeS MOSS Suite: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Resultados de cuantizacion: https://github.com/Devildonia/HaDeS-MOSS-Suite/blob/main/tools/RESULTS.md
- Text encoder y VAE (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image
