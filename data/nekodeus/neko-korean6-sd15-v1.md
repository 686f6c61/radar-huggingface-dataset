# Nekodeus/neko-korean6-sd15-v1

## Resumen

Neko Korean6 SD1.5 v1 es un LoRA de personaje entrenado sobre Stable Diffusion 1.5 para generar imagenes de la actriz surcoreana Song Hye-kyo. Lo desarrolla el usuario Nekodeus como parte de un conjunto mayor denominado Korean Top-10, una coleccion de adaptadores de personaje centrados en figuras publicas coreanas. El modelo no es un modelo generativo autonomo: es un adaptador de bajo rango que se carga sobre los pesos de `stable-diffusion-v1-5/stable-diffusion-v1-5` y modifica el comportamiento del UNet y del text encoder para asociar el token `korean6` con la identidad facial de la actriz.

El problema que resuelve es concreto: conseguir consistencia de identidad en la generacion text-to-image con SD 1.5 sin necesidad de tecnicas mas costosas como DreamBooth o fine-tuning completo. Con solo 43 imagenes y 1500 pasos de entrenamiento, el autor obtiene un adaptador ligero (dimension de red 8, alpha 8) que se puede cargar y descargar dinamicamente en pipelines de diffusers o ComfyUI.

Es relevante para desarrolladores que construyen flujos de generacion de retratos con personajes recurrentes, ya que demuestra un pipeline reproducible y de bajo coste (entrenado en GPU de Kaggle, sin servicios de pago). El repositorio, sin embargo, aparece vacio en el momento de la consulta (tamano 0.0 GB, cero descargas y cero likes), lo que limita su utilidad practica inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y text encoder de Stable Diffusion 1.5 |
| Parametros totales | no disponible (el LoRA usa rango 8; el numero exacto de parametros entrenables no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el prompt se trunca a 77 tokens en SD 1.5) |
| Tipos de cuantizacion | no disponible (el LoRA se distribuye en safetensors fp16; admite carga sobre bases cuantizadas) |
| Idiomas soportados | no disponible (los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean6.safetensors`) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA para difusion: se insertan matrices de bajo rango en las capas de atencion del UNet y del text encoder de Stable Diffusion 1.5, con dimension de red 8 y alpha 8. El entrenamiento se realizo con `train_network.py` de kohya-ss, a resolucion 512, durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch de 2, precision fp16, gradient checkpointing y atencion sdpa. Todo el proceso se ejecuto en una GPU de Kaggle de forma offline.

El dataset consta de 43 imagenes de Song Hye-kyo verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean6 person`). El uso de un unico caption stub simplifica el entrenamiento pero limita la capacidad del adaptador para desacoplar atributos (pose, ropa, iluminacion) de la identidad. El conjunto completo forma parte del dataset publico `nekodeus/korean-top10-v2`, en la subcarpeta `korean6/`. No se documenta el uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de retratos e imagenes de la actriz Song Hye-kyo activadas por el token `korean6`.
- Composicion de la identidad con prompts de estilo, iluminacion y encuadre (por ejemplo, `korean6 Song Hye-kyo, portrait photo, studio lighting`).
- Integracion con el ecosistema diffusers mediante `load_lora_weights`.
- Integracion con ComfyUI colocando el safetensors en `models/loras/` y usando un nodo de carga de LoRA.
- Compatibilidad con cualquier pipeline que acepte LoRA sobre SD 1.5 (incluidos los que aplican ControlNet o img2img, aunque no se documenta explicitamente).
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un adaptador puramente visual.
- Capacidades multilingues: no documentadas; el entrenamiento usa captions en ingles.

## Casos de uso

- Generacion de retratos consistentes de un personaje recurrente: usar `korean6` junto con descripciones de vestuario e iluminacion para producir variaciones de una misma identidad en una serie de ilustraciones o storyboards.
- Prototipado rapido de personajes en estudios de diseno: cargar el LoRA en ComfyUI y generar paneles de referencia con distintos encuadres antes de pasar a un modelo de mayor calidad.
- Pruebas de concepto en pipelines de difusion: servir como ejemplo reproducible de entrenamiento LoRA en Kaggle para equipos que quieran replicar el flujo con otros personajes.
- Composicion con img2img o inpainting: sustituir rostros o integrar la identidad en escenas existentes usando el adaptador sobre SD 1.5, aprovechando que es un LoRA ligero y desacoplable.
- Educacion y divulgacion: demostrar en talleres como funciona un LoRA de personaje con solo 43 imagenes y 1500 pasos, comparando resultados con y sin el adaptador.
- Generacion de material editorial ficticio: crear ilustraciones de estilo fotografico para blogs o articulos, siempre que se respeten los derechos de imagen de la persona real representada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un LoRA sobre SD 1.5, el requisito es el de la base, aproximadamente 4-6 GB en fp16 a 512x512, mas un incremento marginal por el adaptador (rango 8, muy pequeno).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no aportan ventaja significativa para este tamano.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: diffusers (con `load_lora_weights`), ComfyUI, Automatic1111/Forge y cualquier frontend que soporte LoRA sobre SD 1.5. No se documenta soporte para vLLM, TGI ni llama.cpp, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles; dependeran de la GPU y del sampler. En una RTX 4090 se espera del orden de decenas de imagenes por minuto a 512x512, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko Korean6 SD1.5 v1 | SD 1.5 | LoRA de personaje | rango 8 (no disponible exacto) | 77 tokens de prompt | Apache 2.0 | Repo vacio, 0 descargas |
| LoRA de personaje tipico en Civitai | SD 1.5 / SDXL | LoRA de personaje | rango 4-128 | 77 tokens (SD1.5) / 77+ (SDXL) | variable | Amplia |
| DreamBooth de personaje | SD 1.5 | Fine-tuning completo | ~860 M (UNet) | 77 tokens | variable | Requiere pesos completos |
| IP-Adapter FaceID | SD 1.5 / SDXL | Adaptador de imagen | no disponible | no aplica | Apache 2.0 / otras | Publico en HF |

La comparativa es cualitativa: no hay benchmarks publicados para este adaptador y las alternativas no son equivalentes en coste de entrenamiento ni en calidad. Frente a DreamBooth, el LoRA es mucho mas ligero y desacoplable; frente a IP-Adapter FaceID, no requiere imagen de referencia en inferencia pero depende de un token especifico.

## Limitaciones y advertencias

- El repositorio figura con tamano 0.0 GB y cero descargas; es posible que los pesos no esten disponibles o que el repo se haya creado sin subir el safetensors. Verificar antes de integrarlo.
- El entrenamiento con un unico caption stub (`a photo of korean6 person`) reduce el control fino sobre atributos y puede provocar que el token `korean6` arrastre rasgos no deseados del dataset.
- Dataset muy pequeno (43 imagenes) y 1500 pasos: riesgo de sobreajuste a poses, encuadres e iluminacion presentes en las imagenes de entrenamiento.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes en angulos no vistos o cuando se combina con prompts muy alejados del dominio de entrenamiento.
- Representa a una persona real: el uso comercial o la generacion de contenido difamatorio puede infringir derechos de imagen y normativa de proteccion de datos, independientemente de la licencia Apache 2.0 del adaptador.
- La licencia Apache 2.0 se aplica al adaptador, pero el modelo base SD 1.5 tiene sus propias condiciones; revisar la licencia de CreativeML OpenRAIL-M para uso comercial.
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio del dataset mas alla de la verificacion facial con OpenCV.
- Sin soporte documentado para SDXL ni para pipelines de video; limitado a SD 1.5 y resolucion 512.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean6-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Repositorio de kohya-ss: https://github.com/kohya-ss/sd-scripts
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
