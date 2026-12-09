# mervinpraison/sdxl-lora-sks-dog

## Resumen

SDXL LoRA "sks dog" es un adaptador LoRA de bajo rango (r=16, 89 MB) entrenado sobre el modelo base stabilityai/stable-diffusion-xl-base-1.0 para aprender la apariencia de un unico perro (un cachorro de corgi) a partir de 4 fotografias del dataset diffusers/dog-example. Lo desarrolla mervinpraison y su proposito declarado es servir como prueba de la herramienta de entrenamiento PraisonAI Train 0.2.14 (tarea `image`), no como producto final. No es un modelo de lenguaje: es un adaptador de difusion para generacion texto-a-imagen.

El adaptador se activa mediante el token desencadenante "sks dog" en el prompt. Se entreno con DreamBooth sobre SDXL a resolucion 1024, con 500 pasos, learning rate 1.0e-4, acumulacion de gradiente de 4 y precision mixta bf16, en una unica NVIDIA DGX Spark durante unos 25 minutos (26:23 de tiempo de pared, pico de RAM de 11,3 GB).

Su relevancia es limitada y de caracter demostrativo: el propio autor documenta sobreajuste severo (fondos que derivan hacia la pared beige de las fotos de entrenamiento, perdida del estilo Van Gogh solicitado, poses repetidas) y una caida en el seguimiento de prompt (CLIP-T de 27,6 a 25,2). Tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL base (UNet de difusion) |
| Parametros totales | no disponible (adaptador LoRA de r=16, 89 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso emplea fp16/bf16 |
| Idiomas soportados | no disponible (los prompts de texto dependen del codificador de texto de SDXL) |
| Licencia | openrail++ |
| Formato de pesos | no disponible de forma explicita; cargable con `load_lora_weights` de diffusers (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 inyectado sobre la UNet de Stable Diffusion XL base 1.0. El entrenamiento sigue un esquema DreamBooth: se parte de 5 fotos del dataset diffusers/dog-example (fotos de Alvan Nee en Unsplash), de las cuales una se reserva para la perdida del entrenador (`eval_size: 1`), sin captions, usando el prompt de instancia fijo "a photo of sks dog". La configuracion incluye resolucion 1024, `random_flip: true`, `train_batch_size: 1`, `gradient_accumulation_steps: 4`, `max_steps: 500`, `learning_rate: 1.0e-4`, `gradient_checkpointing: true` y `mixed_precision: bf16`.

El pipeline de entrenamiento es PraisonAI Train 0.2.14 con `task: image` e `image_family: sdxl`, ejecutado en una NVIDIA DGX Spark. El autor senala que 500 pasos con acumulacion de 4 sobre solo 4 fotos es un regimen excesivo y recomienda reentrenar con unos 150-250 pasos o reducir `lora_scale` a 0,6-0,8 en inferencia. No se documentan innovaciones tecnicas adicionales (ni decodificacion especulativa, ni atencion lineal, ni RLHF/DPO).

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token "sks dog" para reproducir la identidad de un corgi concreto.
- Personalizacion de sujeto (subject-driven generation) al estilo DreamBooth sobre SDXL.
- Composicion de escenas mediante prompt (playa, cubo, gorro rojo, nieve, estilo Van Gogh, sofa), aunque con fidelidad limitada segun el propio autor.
- Control de fuerza del adaptador en inferencia mediante `cross_attention_kwargs={"scale": ...}`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Prueba de humo de pipelines de entrenamiento LoRA: sirve para validar de extremo a extremo la herramienta PraisonAI Train en tareas de imagen, comprobando que el adaptador aprende el sujeto y que las metricas DINOv2/CLIP se calculan correctamente.
- Demostracion docente de DreamBooth y sobreajuste: util para explicar en clase o taller por que 500 pasos sobre 4 imagenes producen deriva de fondo y perdida de estilo, comparando hojas de contactos base frente a ajustada.
- Generacion de variaciones de un mismo sujeto para ilustracion interna: con `scale` reducido a 0,6-0,8 se obtienen imagenes reconocibles del corgi para bocetos no comerciales.
- Evaluacion comparativa de metricas de personalizacion: el model card aporta cifras DINOv2 (0,104 base frente a 0,722 con LoRA) y CLIP-T (27,6 frente a 25,2) que pueden reutilizarse como referencia en experimentos de subject fidelity.
- Prototipado de flujos de inferencia con diffusers: el snippet de carga con `load_lora_weights` y `cross_attention_kwargs` sirve como plantilla para integrar adaptadores en scripts propios.
- Investigacion sobre regimenes de entrenamiento: permite reproducir el efecto de distintos numeros de pasos (150-250 frente a 500) sobre la fidelidad al sujeto y el seguimiento de prompt.

## Benchmarks y rendimiento

Resultados publicados en la model card (6 prompts nuevos x 2 semillas = 12 imagenes, mismas semillas para base y LoRA, 30 pasos, guidance 7):

| Metrica | Fotos reales entre si (techo) | SDXL base | SDXL + este LoRA |
|---|---|---|---|
| Parecido al perro (DINOv2 frente a fotos reales) | 0,925 | 0,104 | 0,722 |
| Similitud de imagen CLIP | 0,955 | 0,685 | 0,751 |
| Seguimiento del prompt (CLIP-T) | no disponible | 27,6 | 25,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse sobre SDXL base en fp16/bf16 a 1024 px, se requiere el espacio del pipeline completo mas el adaptador (89 MB), no cuantificado en la informacion.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una NVIDIA DGX Spark.
- Cabe en GPU de consumo: no confirmado en la informacion; depende del pipeline SDXL base, no del adaptador.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline + `load_lora_weights`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 26:23 de tiempo de pared con pico de RAM de 11,3 GB.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores LoRA o modelos de personalizacion en la informacion disponible. Como referencia de categoria, el unico punto de comparacion documentado es el propio SDXL base sin adaptador, con los resultados de la tabla de benchmarks (DINOv2 0,104 frente a 0,722 y CLIP-T 27,6 frente a 25,2).

## Limitaciones y advertencias

- Sobreajuste severo documentado por el autor: imagenes granulosas, fondos que derivan hacia la pared beige de las fotos de entrenamiento, playa apenas reconocible y estilo Van Gogh mayormente perdido.
- Poses repetidas: la mayoria de las salidas muestran la misma pose frontal sentada.
- Caida del seguimiento de prompt: CLIP-T baja de 27,6 a 25,2 respecto al base.
- Entrenado con solo 4 fotos de un unico perro; no generaliza a otros sujetos ni a otras razas.
- Riesgo de alucinacion visual: el modelo puede generar detalles coherentes con el sujeto pero inconsistentes con la escena solicitada.
- Licencia openrail++: conviene revisar sus condiciones antes de cualquier uso comercial; el autor lo describe como prueba de herramienta, no como producto.
- Sin informacion sobre sesgos, idiomas de prompt ni robustez multilingue.
- Repositorio con 0 descargas y 0 likes; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/sdxl-lora-sks-dog
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/diffusers/dog-example
- Herramienta de entrenamiento PraisonAI Train: https://pypi.org/project/praisonai-train/
