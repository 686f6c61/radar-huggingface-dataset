# DishaRawat/data266-team30-p2-lora-r32

## Resumen

El modelo `DishaRawat/data266-team30-p2-lora-r32` es un adaptador LoRA (Low-Rank Adaptation) de rango 32 entrenado sobre Stable Diffusion 1.5 para generar imagenes con estilo anime inspirado en Naruto. Lo desarrolla el usuario DishaRawat en el contexto de la asignatura DATA 266 (Lab 2, equipo 30), y se publica como un ejercicio academico de ajuste fino eficiente de modelos de difusion texto-a-imagen.

El problema que resuelve es acotado: adaptar un modelo base generico de 512x512 pixeles a un estilo visual concreto sin reentrenar los pesos completos. El adaptador anade 6.377.472 parametros entrenables sobre las proyecciones de atencion del UNet (`to_k`, `to_q`, `to_v`, `to_out.0`) y se distribuye como un unico fichero safetensors de aproximadamente 0,1 GB, lo que permite cargarlo sobre el checkpoint base con `diffusers` en pocas lineas de codigo.

Es relevante como referencia practica de un pipeline LoRA completo: define el dataset (1099 imagenes de entrenamiento y 122 de test derivadas de `lambdalabs/naruto-blip-captions`), los hiperparametros (AdamW con lr 0,0001, 1000 pasos, batch 2 con acumulacion de gradiente 2, fp16) y una evaluacion cuantitativa con KID, CLIP score y LPIPS frente al modelo base y a un LoRA de rango 4. No es un modelo de proposito general ni compite en la categoria de los grandes generadores texto-a-imagen: es un adaptador de estilo de ambito muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | 6.377.472 parametros entrenables en el adaptador (el modelo base SD 1.5 no se incluye en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de tokens de texto) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en fp16; el modelo base admite fp16 y fp32) |
| Idiomas soportados | no disponibles (las prompts de entrenamiento son en ingles via BLIP) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) para `diffusers` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 1.5, un modelo de difusion latente con un autoencoder VAE, un text encoder CLIP y un UNet como red de denoising. La tecnica LoRA inserta matrices de baja descomposicion en las proyecciones de atencion del UNet, en concreto en `to_k`, `to_q`, `to_v` y `to_out.0`, con rango 32 y alpha 32. El entrenamiento congela el modelo base y solo actualiza esos 6,38 millones de parametros, lo que reduce el coste a 0,193 GPU-horas en una NVIDIA L4 con un pico de memoria de 4,06 GB.

Los datos provienen del dataset `lambdalabs/naruto-blip-captions`, con 1099 imagenes de entrenamiento tras eliminar corruptas y duplicadas, y 122 imagenes de test en una particion 90/10 con semilla 266. Las captions son generadas por BLIP y son genericas, sin nombres de personajes. El entrenamiento usa AdamW con learning rate 0,0001, scheduler coseno con 50 pasos de warm-up, 1000 pasos totales, batch efectivo de 4 (batch 2 x acumulacion de gradiente 2) y autocast en fp16, con semilla 266. No se documenta uso de RLHF ni DPO, algo esperable en un adaptador de difusion de este tipo.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 pixeles con estetica anime inspirada en Naruto.
- Transferencia de estilo: reproduce paletas, lineas y composiciones propias del anime de referencia.
- Composicion de prompts en ingles con sujetos genericos (por ejemplo, "a man with spiky blond hair and an orange jacket").
- Integracion con el ecosistema `diffusers` mediante `load_lora_weights`, combinable con otros adaptadores LoRA.
- Compatibilidad con samplers rapidos como DPMSolver++ a 30 pasos y CFG 7.5, usados en la evaluacion.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues no documentadas; el entrenamiento se realizo con captions en ingles.

## Casos de uso

- Prototipado academico de LoRA: sirve como ejemplo reproducible de ajuste fino eficiente de SD 1.5 con un coste inferior a 0,2 GPU-horas, util en cursos y laboratorios de generacion.
- Generacion de ilustraciones de estilo anime para bocetos y storyboards: el adaptador desplaza la estetica del modelo base hacia el estilo Naruto con una tasa de victoria humana del 72,0 % en estilo frente al base.
- Pruebas de concepto de pipelines texto-a-imagen en investigacion: permite comparar rangos LoRA (r4 frente a r32) con metricas KID, CLIP y LPIPS ya publicadas.
- Generacion de avatares y retratos de personajes genericos de estetica anime, siempre que no se soliciten personajes con nombre propio, ya que las captions no los contienen.
- Benchmarking de tecnicas de adaptacion: util como linea base para estudiar el equilibrio entre fidelidad al dominio (KID mas bajo) y diversidad (LPIPS mas bajo).
- Educacion sobre licencias y derechos de autor en IA generativa: el modelo ilustra las restricciones de uso de material con copyright y la aplicacion de la licencia CreativeML OpenRAIL-M.

## Benchmarks y rendimiento

Resultados publicados en la model card con 20 prompts y semillas 0 y 1, sampler DPMSolver++ a 30 pasos y CFG 7.5:

| Modelo | KID in-domain (menor es mejor) | CLIP score (mayor es mejor) | LPIPS diversity (mayor es mejor) |
|---|---|---|---|
| base | 0,0938 ± 0,0130 | 32,25 | 0,816 |
| lora-r4 | 0,0534 ± 0,0101 | 31,59 | 0,798 |
| lora-r32 | 0,0474 ± 0,0083 | 31,18 | 0,759 |

Comparacion humana a ciegas frente al modelo base con 3 evaluadores: tasa de victoria en estilo del 72,0 % y tasa de victoria en seguimiento de prompt del 50,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,1 GB; el modelo base SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM en total.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento, pico de 4,06 GB), A100 o H100 para lotes grandes; tambien funciona en RTX 4090 y RTX 3090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en fp16, como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` y `load_lora_weights`; tambien es compatible con ComfyUI y Automatic1111/Forge mediante carga de LoRA en formato safetensors.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento consumo 0,193 GPU-horas en L4, lo que da una idea del bajo coste computacional del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data266-team30-p2-lora-r32 | 6,38 M entrenables (LoRA r32) | 512x512 | KID 0,0474; CLIP 31,18; LPIPS 0,759 | creativeml-openrail-m | Hugging Face, 34 descargas |
| lora-r4 (mismo equipo) | no disponible (rango 4) | 512x512 | KID 0,0534; CLIP 31,59; LPIPS 0,798 | creativeml-openrail-m | Referenciado en la model card |
| Stable Diffusion 1.5 base | 860 M (UNet) | 512x512 | KID 0,0938; CLIP 32,25; LPIPS 0,816 | creativeml-openrail-m | Hugging Face, ampliamente disponible |
| Otros LoRA de estilo anime sobre SD 1.5 | no disponible | 512x512 | no disponible | variable | variable |

## Limitaciones y advertencias

- Las captions BLIP son genericas y no incluyen nombres de personajes, por lo que no se pueden solicitar personajes concretos con fiabilidad.
- El adaptador arrastra prompts fuera de dominio y con multiples personajes hacia rostros anime unicos, degradando la composicion.
- El dataset de entrenamiento esta sesgado hacia personajes masculinos.
- El KID se calcula sobre solo 20 imagenes generadas, por lo que la metrica es ruidosa y poco robusta.
- Riesgo de alucinacion visual: el modelo puede generar detalles anatomicos o de vestuario inconsistentes al forzar el estilo.
- Las imagenes de entrenamiento son personajes de Naruto con copyright; el uso previsto es exclusivamente investigacion y educacion no comercial.
- Se aplican las restricciones de uso de la licencia CreativeML OpenRAIL-M del modelo base, que prohibe usos daninos y requiere cumplir sus clausulas de uso.
- Las salidas se filtraron con el safety checker de Stable Diffusion, pero no se garantiza la ausencia de contenido inapropiado.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DishaRawat/data266-team30-p2-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Libreria diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
