# Nekodeus/neko-tamil3-sd15-v1

## Resumen

Neko-tamil3-sd15-v1 es un adaptador LoRA de tipo personaje (character LoRA) entrenado sobre Stable Diffusion 1.5, publicado por el usuario Nekodeus en Hugging Face. Su objetivo es reproducir el rostro y la apariencia del actor indio Ajith Kumar mediante un token disparador (`tamil3`) que se incorpora al prompt de texto. Forma parte del conjunto denominado "Tamil Top-10", una coleccion de LoRAs de personajes del cine tamil, y el dataset de entrenamiento publico asociado es `nekodeus/tamil-top10-v2` (subcarpeta `tamil3/`).

El modelo no es un modelo generativo autonomo, sino un adaptador de bajo rango que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5`. Por tanto, hereda la arquitectura UNet + VAE + text encoder CLIP de SD1.5, trabaja a 512x512 pixeles y su calidad final depende del checkpoint base y del resto de LoRAs que se combinen en el pipeline.

Es relevante en el nicho de generacion de imagenes de personajes concretos con recursos muy limitados: se entreno en una GPU de Kaggle, de forma totalmente offline y sin tokens de API, con solo 64 imagenes curadas y 1500 pasos. Su licencia Apache 2.0 facilita su uso comercial, aunque con las cautelas habituales sobre derechos de imagen de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (red de bajo rango) sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | No disponible (el LoRA usa dim/alpha 8; el numero exacto de pesos del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el prompt de texto esta limitado por el tokenizador CLIP de SD1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite fp16/fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | No disponible (los prompts de entrenamiento estan en ingles: "a photo of tamil3 person") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil3.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de dimension 8 y alpha 8 aplicado sobre la UNet de Stable Diffusion 1.5. Se entreno con la herramienta `train_network.py` de kohya-ss, a resolucion 512, durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch de 2, precision fp16, gradient checkpointing y atencion sdpa. Todo el proceso se ejecuto en una GPU de Kaggle, de forma offline.

El dataset consta de 64 imagenes curadas de Ajith Kumar, verificadas facialmente con OpenCV y etiquetadas con una caption uniforme ("a photo of tamil3 person"). No se menciona el uso de RLHF, DPO ni tecnicas de preferencia; es un ajuste supervisado clasico de LoRA sobre pares imagen-texto. La innovacion tecnica es minima: se trata de un entrenamiento estandar de bajo coste orientado a capturar la identidad facial de un personaje concreto.

## Capacidades

- Generacion de imagenes text-to-image de retratos y escenas del personaje Ajith Kumar a 512x512.
- Activacion mediante el token disparador `tamil3` en el prompt (por ejemplo, "tamil3 Ajith Kumar, portrait photo, studio lighting").
- Integracion con pipelines de diffusers mediante `load_lora_weights`.
- Compatibilidad con ComfyUI colocando `tamil3.safetensors` en `models/loras/` y usando un nodo LoRA loader.
- Combinable con otros LoRAs y con el checkpoint base SD1.5 (estilos, poses, iluminacion).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de difusion para imagen.
- Capacidad multilingue no documentada; el entrenamiento se hizo con captions en ingles.

## Casos de uso

- Generacion de retratos de personaje para fan art: usar el token `tamil3` junto con descripciones de iluminacion y encuadre para obtener retratos consistentes del actor en distintos estilos.
- Creacion de storyboards o ilustraciones para proyectos audiovisuales: combinar el LoRA con LoRAs de estilo para producir escenas coherentes con la identidad del personaje a bajo coste.
- Prototipado rapido de personajes en pipelines de diseno: cargar el adaptador en diffusers y generar variaciones en 512x512 para explorar direcciones visuales antes de encargar arte final.
- Pruebas de concepto en entornos con hardware modesto: al ser un LoRA pequeno sobre SD1.5, cabe en GPUs de consumo y permite iterar rapido en local.
- Investigacion sobre LoRAs de personajes: sirve como caso de estudio de entrenamiento de bajo coste (64 imagenes, 1500 pasos) con dataset publico reproducible.
- Composicion en ComfyUI para flujos de trabajo de difusion: integrar el adaptador en grafos junto con controlnets y upscalers para generar material grafico tematico.
- Educacion y demos: ilustrar el funcionamiento de los tokens disparadores y de los adaptadores de bajo rango en charlas o talleres sobre difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa muy pocos megabytes; el requisito real lo marca el checkpoint base SD1.5, en torno a 4-6 GB en fp16 a 512x512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema (las de gama alta sobredimensionadas para esta tarea).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; con cuantizacion del base puede bajar a 4 GB.
- Opciones de despliegue: diffusers (Python), ComfyUI, Automatic1111/Forge y otros frontends que carguen LoRAs de SD1.5; llama.cpp, Ollama y TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del checkpoint base, la GPU y el sampler empleado.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-tamil3-sd15-v1 | SD1.5 | LoRA de personaje | dim/alpha 8 (no disponible exacto) | 77 tokens de prompt CLIP | Apache 2.0 | Hugging Face |
| Otros LoRAs de personaje SD1.5 | SD1.5 | LoRA de personaje | variable (habitualmente 4-128 dim) | 77 tokens de prompt CLIP | variable segun autor | Hugging Face / Civitai |
| SDXL LoRAs de personaje | SDXL | LoRA de personaje | variable | 77 tokens por encoder | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento cuantitativos para comparar con alternativas concretas; la comparacion se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 64 imagenes de una sola persona, puede sobrerrepresentar poses, iluminaciones y encuadres presentes en el dataset, y fallar en angulos o expresiones no vistos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes, artefactos en manos y ojos, o mezclar identidades cuando se combina con otros LoRAs.
- Limitaciones de contexto e idioma: el prompt esta limitado a 77 tokens de CLIP y las captions de entrenamiento estan en ingles; el comportamiento con prompts en otros idiomas no esta documentado.
- Restricciones de licencia: la licencia Apache 2.0 cubre el adaptador, pero el uso comercial de la imagen de una persona real (Ajith Kumar) puede requerir derechos de imagen o publicidad; el autor no ofrece garantias al respecto.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; el tamano del repo es de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o ser muy pequenos; conviene verificar la integridad de `tamil3.safetensors` antes de usarlo.
- Dependencia del checkpoint base: la calidad final depende de `stable-diffusion-v1-5/stable-diffusion-v1-5` y de los demas adaptadores cargados; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-tamil3-sd15-v1
- Checkpoint base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Repositorio de diffusers: https://github.com/huggingface/diffusers
- Herramienta de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
