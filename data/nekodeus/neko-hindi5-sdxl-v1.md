# Nekodeus/neko-hindi5-sdxl-v1

## Resumen

`Nekodeus/neko-hindi5-sdxl-v1` es una LoRA de personaje para Stable Diffusion XL entrenada por el usuario Nekodeus para generar imagenes del actor indio Amitabh Bachchan. No se trata de un modelo base autonomo, sino de un adaptador de bajo rango (dim/alpha 16) que se carga sobre `stabilityai/stable-diffusion-xl-base-1.0` y modifica unicamente las capas del UNet para asociar el token disparador `hindi5` con la identidad facial del actor. El repositorio ocupa 0.2 GB, coherente con un unico fichero `hindi5.safetensors` de pesos LoRA.

El modelo resuelve un problema acotado: la generacion consistente de un rostro concreto en un pipeline text-to-image SDXL sin reentrenar el modelo completo. Es relevante para quien necesite integrar retratos de esa figura publica en flujos creativos, ilustracion o prototipado visual, siempre con las cautelas legales y eticas que implica generar la imagen de una persona real.

La ficha se elabora a partir exclusivamente de la model card y los metadatos de Hugging Face; no se han publicado resultados de benchmarks ni metricas cuantitativas de calidad de generacion. El modelo esta etiquetado como parte de un conjunto mayor denominado "Hindi Top-10".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusion latente) |
| Parametros totales | no disponible (adaptador LoRA; dim/alpha 16, solo UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento 1024 px, buckets 256-2048) |
| Tipos de cuantizacion | no disponible (pesos LoRA en fp16; el modelo base admite fp16/fp32) |
| Idiomas soportados | no disponible (los prompts se procesan en ingles segun los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`hindi5.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 (dim 16, alpha 16) aplicada exclusivamente al UNet de SDXL, no al text encoder. Se entreno con la herramienta `kohya-ss` (`sdxl_train_network.py`) durante 1500 pasos, con learning rate 1e-4, optimizador Adafactor, batch size 1, precision fp16, gradient checkpointing y atencion sdpa, en una GPU de Kaggle en modo completamente offline. La resolucion de entrenamiento fue 1024 px con bucketing entre 256 y 2048.

El dataset consta de 38 imagenes de Amitabh Bachchan verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi5 person`). El conjunto forma parte del dataset publico `nekodeus/hindi-top10-v2`, subcarpeta `hindi5/`. El entrenamiento no incluye RLHF ni DPO, al ser un modelo generativo de imagen. La innovacion tecnica es minima: se trata de un ajuste de bajo rango estandar para personalizacion de identidad.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad del actor mediante el token `hindi5`.
- Personalizacion de identidad facial sobre SDXL sin reentrenar el modelo base.
- Compatible con pipelines `diffusers` (`load_lora_weights`) y con ComfyUI mediante nodo LoRA loader.
- Composicion con otros prompts de estilo (iluminacion, encuadre, vestuario) al ser un adaptador ligero.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidad multilingue de prompts: no documentada; los ejemplos usan ingles.

## Casos de uso

- Prototipado de retratos: generar variaciones de un rostro concreto para bocetos de personaje o storyboards, usando el token `hindi5` junto a descripciones de encuadre e iluminacion.
- Ilustracion editorial: crear imagenes de acompanamiento para articulos sobre cine indio, siempre que se respeten derechos de imagen.
- Pruebas de concepto en diseno grafico: evaluar composiciones con una identidad fija antes de producir material final.
- Investigacion en personalizacion de difusion: usar la LoRA como caso de estudio de ajuste de identidad con datasets pequenos (38 imagenes).
- Integracion en ComfyUI: incorporar el adaptador en flujos de trabajo con otros nodos (ControlNet, upscalers) para escenas mas elaboradas.
- Educacion y demos: mostrar como funciona una LoRA de personaje en talleres sobre SDXL y `diffusers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base SDXL en fp16, aproximadamente 8-12 GB; la LoRA anade una sobrecarga minima (adaptador de 0.2 GB).
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para comodidad a 1024 px; A100/H100 para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando fp16 y atencion eficiente; con 6 GB puede requerir offloading.
- Opciones de despliegue: `diffusers` (Python), ComfyUI, Automatic1111/Forge con soporte SDXL; no aplica llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; dependen del hardware y del sampler.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi5-sdxl-v1 | LoRA de personaje | SDXL 1.0 | dim/alpha 16 (UNet) | 1024 px | apache-2.0 | Hugging Face |
| Otras LoRA de personaje SDXL | LoRA de personaje | SDXL 1.0 | variable | 1024 px | variable | Hugging Face / Civitai |
| SDXL base 1.0 | Modelo base | — | ~2.6 B (UNet) | 1024 px | openrail++ | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (38 imagenes), lo que puede provocar sobreajuste y menor robustez ante prompts fuera de distribucion.
- Riesgo de generar representaciones inexactas o distorsionadas del rostro, especialmente en angulos o expresiones no vistas en entrenamiento.
- Generar imagenes de una persona real plantea implicaciones legales y eticas (derechos de imagen, deepfakes); la licencia apache-2.0 no exime de esas obligaciones.
- Captions uniformes (`a photo of hindi5 person`) limitan el control fino sobre atributos como vestuario o contexto.
- Sin documentacion sobre sesgos demograficos del adaptador; el modelo base SDXL tiene sesgos propios conocidos.
- Sin benchmarks publicados ni validacion cuantitativa de fidelidad de identidad.
- Uso comercial permitido por licencia, pero sujeto a las restricciones del modelo base y a la legislacion sobre imagen de personas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi5-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
