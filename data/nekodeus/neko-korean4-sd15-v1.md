# Nekodeus/neko-korean4-sd15-v1

## Resumen

`Nekodeus/neko-korean4-sd15-v1` es un adaptador LoRA de tipo personaje para Stable Diffusion 1.5, entrenado por el usuario Nekodeus para reproducir el rostro del actor surcoreano Lee Min-ho. No es un modelo de difusion completo, sino un conjunto de pesos de bajo rango (rank 8) que se cargan sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para condicionar la generacion de imagenes hacia esa identidad concreta. Se distribuye en formato `safetensors` con licencia Apache 2.0 y forma parte del conjunto "Korean Top-10" del mismo autor.

El problema que resuelve es acotado: permitir la generacion controlada de retratos de un personaje especifico sin reentrenar el UNet completo, algo habitual en flujos de trabajo de generacion de personajes, storyboards o contenido editorial. Al tratarse de un LoRA de 1500 pasos y 58 imagenes, su alcance es limitado y su calidad dependera fuertemente del prompt, del sampler y del peso aplicado al adaptador.

Es relevante ahora unicamente dentro del ecosistema de Stable Diffusion 1.5, una arquitectura ya superada por SDXL, Flux y modelos de difusion mas recientes, pero que sigue siendo la base mas ligera y compatible con hardware de consumo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el calculo de tamano no se ha materializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre UNet de Stable Diffusion 1.5 |
| Parametros totales | no disponible (adaptador de bajo rango, rank 8; no se declara el numero exacto de parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image, no procesa secuencias de texto largas; el prompt se tokeniza con el text encoder CLIP de SD1.5, limite de 77 tokens) |
| Tipos de cuantizacion | no disponible (se distribuye en `safetensors`; admite fp16 y cuantizaciones derivadas del pipeline base, no declaradas por el autor) |
| Idiomas soportados | no disponible (el prompt se procesa via CLIP, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`korean4.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 8, entrenado con `kohya-ss train_network.py` sobre el UNet de Stable Diffusion 1.5 a resolucion 512x512. La configuracion reportada incluye 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precision fp16, gradient checkpointing y atencion sdpa. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline y sin tokens de API externos.

El dataset consta de 58 imagenes curadas de Lee Min-ho, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean4 person`). El token disparador es `korean4`. El dataset publico asociado es `nekodeus/korean-top10-v2`, en la subcarpeta `korean4/`. No se reporta uso de RLHF, DPO ni tecnicas de preferencia; es un ajuste supervisado clasico de LoRA sobre pares imagen-texto. La innovacion tecnica es minima: se trata de un pipeline estandar de Kohya sin componentes destacables (sin decodificacion especulativa, sin atencion lineal, sin destilacion).

## Capacidades

- Generacion text-to-image de retratos y figuras del personaje Lee Min-ho condicionada por el token `korean4`.
- Control de estilo mediante prompt (iluminacion, encuadre, vestuario) dentro de los limites de SD1.5.
- Integracion con pipelines `diffusers` mediante `load_lora_weights`.
- Compatibilidad con ComfyUI colocando `korean4.safetensors` en `models/loras/` y usando un nodo LoRA loader.
- Composicion con otros LoRA de SD1.5 (estilo, poses) sujeto a la compatibilidad del pipeline.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- No soporta vision de entrada ni audio; solo genera imagenes a partir de texto.
- Capacidades multilingues no declaradas; el text encoder CLIP de SD1.5 funciona principalmente en ingles.

## Casos de uso

- Generacion de retratos de personaje para storyboards o previsualizacion de proyectos audiovisuales: el LoRA permite obtener variaciones consistentes del rostro de Lee Min-ho con el token `korean4` y distintos prompts de encuadre e iluminacion.
- Creacion de avatares o ilustraciones editoriales de tematica coreana: util para blogs, articulos o material promocional que requiera una identidad visual reconocible, siempre que se respeten los derechos de imagen del actor.
- Pruebas de concepto en investigacion sobre LoRA de personajes: sirve como ejemplo reproducible de entrenamiento con 58 imagenes, 1500 pasos y rank 8 para estudiar el sobreajuste y la fidelidad de identidad.
- Composicion con LoRA de estilo en ComfyUI: combinable con adaptadores de estetica (anime, fotografia, ilustracion) para explorar variaciones estilisticas sobre el mismo personaje.
- Generacion de datasets sinteticos controlados: util para aumentar un conjunto de imagenes de un personaje concreto en tareas de reconocimiento facial o aumentacion de datos, con las cautelas legales correspondientes.
- Demostraciones y tutoriales de `diffusers` + LoRA: el snippet de la model card sirve como ejemplo minimo de carga de pesos LoRA y generacion a 512x512 en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade un coste marginal sobre SD1.5; el pipeline base en fp16 requiere aproximadamente 4-6 GB de VRAM a 512x512, y el adaptador anade unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque para SD1.5 una consumer de gama media es suficiente.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas; tambien en CPU con `diffusers` aunque con latencia muy superior.
- Opciones de despliegue: `diffusers` (snippet incluido en la model card), ComfyUI, Automatic1111/Forge y otros frontends que acepten LoRA de SD1.5. No se declara soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del sampler. En una RTX 4090 a 512x512 con 20-30 pasos se espera del orden de decimas de segundo por imagen, pero no hay medicion oficial en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-korean4-sd15-v1 | LoRA de personaje | SD1.5 | no disponible (rank 8) | 77 tokens de prompt (CLIP) | Apache 2.0 | Hugging Face, 0 descargas |
| Otros LoRA de personaje SD1.5 (genericos) | LoRA de personaje | SD1.5 | variable (rank 4-128) | 77 tokens de prompt | variable | Amplia en Civitai/HF |
| SDXL + LoRA de personaje | LoRA sobre SDXL | SDXL | mayor que SD1.5 | 77 tokens de prompt | variable | Creciente |
| Flux.1 + LoRA | LoRA sobre Flux | Flux.1 | mucho mayor | 512 tokens de prompt | variable | Reciente |

No se dispone de datos de benchmarks ni de comparaciones cuantitativas oficiales para este adaptador. La comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Dataset muy pequeno (58 imagenes) y caption uniforme, lo que favorece el sobreajuste y limita la variedad de poses, expresiones y encuadres.
- Riesgo de reproduccion de la identidad de una persona real (Lee Min-ho): implica consideraciones de derechos de imagen y de proteccion de datos; el uso comercial del rostro generado puede requerir autorizacion.
- El repositorio muestra 0 descargas, 0 likes y un tamano declarado de 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente disponibles; conviene verificar antes de integrarlo.
- Compatible unicamente con Stable Diffusion 1.5; no funciona sobre SDXL, Flux ni otros checkpoints.
- Limite de 77 tokens del text encoder CLIP de SD1.5, lo que restringe prompts largos y descripciones complejas.
- Idiomas no declarados; el rendimiento en prompts en castellano no esta garantizado.
- Licencia Apache 2.0 en el adaptador, pero el checkpoint base SD1.5 tiene sus propias condiciones que deben respetarse.
- No apto para tareas de razonamiento, codigo, agentes ni texto: es exclusivamente un modelo de generacion de imagenes.
- Posibles sesgos derivados del dataset curado (iluminacion, encuadre, apariencia) que se reflejaran en las generaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean4-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2 (subcarpeta `korean4/`)
- Repositorio de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Diffusers: https://github.com/huggingface/diffusers
