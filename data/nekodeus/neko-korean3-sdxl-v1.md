# Nekodeus/neko-korean3-sdxl-v1

## Resumen

neko-korean3-sdxl-v1 es un adaptador LoRA de tipo personaje para Stable Diffusion XL, desarrollado por el usuario Nekodeus. Su funcion es inyectar en el modelo base stabilityai/stable-diffusion-xl-base-1.0 la identidad visual del actor surcoreano Kim Soo-hyun, de modo que el modelo pueda generar imagenes coherentes de ese rostro a partir de texto. Se trata, por tanto, de un modelo de difusion text-to-image especializado, no de un modelo de lenguaje.

El adaptador se ha entrenado sobre imagenes del actor con un token disparador dedicado (`korean3`), que debe incluirse en el prompt para activar el concepto aprendido. Forma parte de un conjunto mayor denominado Korean Top-10, con un dataset publico asociado (`nekodeus/korean-top10-v2`, subcarpeta `korean3/`). El entrenamiento se realizo integramente en GPU de Kaggle, de forma offline y sin coste de tokens.

Por su naturaleza, es un artefacto de nicho: un LoRA de 16 dimensiones de red sobre el UNet de SDXL, con licencia Apache 2.0 y publicado bajo la libreria diffusers. No incluye pesos completos del modelo base, sino unicamente el adaptador en formato safetensors, por lo que requiere cargar SDXL por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusion latente, text-to-image) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base SDXL tiene aproximadamente 2.600 M en el UNet y 817 M en el text encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el text encoder de SDXL admite prompts de hasta 77 tokens por chunk) |
| Tipos de cuantizacion | no disponible (el LoRA se distribuye en safetensors; el modelo base admite fp16, fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (los prompts se procesan mediante los text encoders CLIP de SDXL, predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean3.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado exclusivamente al UNet del modelo base SDXL. La red tiene dimension 16 y alpha 16, lo que da un escalado de 1.0, y se entreno con `sdxl_train_network.py` de kohya-ss, la herramienta de referencia para fine-tuning de SDXL. La resolucion de entrenamiento fue de 1024 px con bucketing entre 256 y 2048, 1500 pasos, learning rate 1e-4, optimizador Adafactor con batch 1, precision fp16, gradient checkpointing y atencion sdpa.

El dataset consta de 21 imagenes curadas del actor Kim Soo-hyun, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean3 person`). Este enfoque de caption corto y uniforme concentra toda la informacion de identidad en el token disparador, lo que simplifica el uso pero limita la capacidad de control fino sobre atributos como vestuario o expresion mediante texto. No se documenta el uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de imagenes fotorrealistas del rostro de Kim Soo-hyun a partir de prompts de texto, condicionada al token `korean3`.
- Transferencia de identidad sobre distintos estilos y escenas, en la medida en que el modelo base SDXL lo permita (retrato, iluminacion de estudio, etc.).
- Composicion con otros LoRA y con el ecosistema de SDXL (ControlNet, IP-Adapter, refinadores), al ser un adaptador estandar de diffusers.
- Integracion en pipelines text-to-image de diffusers y en flujos de ComfyUI mediante nodo de carga de LoRA.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de imagen.
- Capacidades multilingues no documentadas; el comportamiento dependera de los text encoders del modelo base.

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: usar el token `korean3` junto con descripciones de escena e iluminacion para obtener imagenes consistentes del actor en ilustracion, storyboards o maquetas visuales.
- Prototipado de personajes en produccion audiovisual: generar variaciones de vestuario y encuadre sobre una identidad fija antes de decidir el diseno final, aprovechando la coherencia facial que aporta el LoRA.
- Pruebas de concepto en moda o publicidad: componer al personaje en escenarios de estudio con prompts como `korean3 Kim Soo-hyun, portrait photo, studio lighting` para explorar direcciones de arte.
- Experimentacion academica sobre personalizacion de modelos de difusion: emplear este LoRA como caso de estudio de entrenamiento con dataset pequeno (21 imagenes) y caption uniforme, comparando la calidad de identidad frente a otros metodos.
- Integracion en flujos de ComfyUI para artistas: cargar `korean3.safetensors` en `models/loras/` y combinarlo con nodos de ControlNet para control de pose manteniendo la identidad.
- Generacion de material para fan art o contenido derivado, siempre que se respeten los derechos de imagen del actor y la legislacion aplicable sobre deepfakes y uso de la imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa muy poco espacio (adaptador de dimension 16 sobre el UNet), pero requiere cargar el modelo base SDXL completo para inferir.
- VRAM estimada para SDXL en fp16: en torno a 8-10 GB para generar a 1024x1024; con offloading o cuantizacion puede reducirse por debajo de 8 GB.
- GPU recomendadas: A100, H100 o L40S para produccion y lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso profesional en escritorio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores), con posibles ajustes de atencion y offloading.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline con `load_lora_weights`), ComfyUI, Automatic1111/Forge y otros frontends compatibles con LoRA de SDXL.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de la GPU y del numero de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-korean3-sdxl-v1 | LoRA de personaje | SDXL 1.0 | dim 16, alpha 16 (UNet) | 1024 px | Apache 2.0 | Hugging Face |
| LoRA de personaje tipico de la comunidad SDXL | LoRA de personaje | SDXL 1.0 | variable (dim 8-128) | 1024 px | variable segun autor | Hugging Face / Civitai |
| IP-Adapter FaceID | Adaptador de identidad por imagen de referencia | SDXL 1.0 | no disponible | 1024 px | Apache 2.0 (segun variante) | Hugging Face |
| DreamBooth SDXL (fine-tuning completo de UNet) | Fine-tuning de identidad | SDXL 1.0 | millones de parametros | 1024 px | Apache 2.0 (base) | Hugging Face |

La comparacion directa con otros LoRA concretos no esta disponible en la informacion proporcionada; la tabla recoge alternativas de la misma categoria funcional (personalizacion de identidad en SDXL).

## Limitaciones y advertencias

- Dataset muy pequeno (21 imagenes) y caption uniforme: la identidad puede generalizar de forma limitada a poses, angulos o expresiones no vistas, y el control fino por texto es escaso.
- Riesgo de sobreajuste al estilo de las imagenes de entrenamiento y de degradacion de la calidad cuando se combina con pesos de LoRA altos.
- Es un LoRA de una persona real: su uso para generar imagenes que puedan atribuirse falsamente al actor plantea riesgos legales y eticos (derecho de imagen, normativa sobre deepfakes en la UE).
- Licencia Apache 2.0 sobre el adaptador, pero el uso del modelo base SDXL y de la imagen del actor queda sujeto a sus propias condiciones y a la legislacion aplicable; verificar antes de uso comercial.
- Idiomas no documentados: los prompts en castellano pueden funcionar peor que en ingles, dado el comportamiento de los text encoders de SDXL.
- Sin benchmarks publicados ni validacion independiente; el rendimiento real no esta cuantificado.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni retroalimentacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean3-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (kohya-ss sd-scripts): https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
