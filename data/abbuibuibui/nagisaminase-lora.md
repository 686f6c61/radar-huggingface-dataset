# abbuibuibui/NagisaMinase-Lora

## Resumen

Nagisa Minase (Girlfriend, Girlfriend) es un LoRA de personaje no oficial para modelos Stable Diffusion XL (SDXL) de la familia Pony, publicado por el usuario abbuibuibui en Hugging Face. Reproduce a la personaje Nagisa Minase de la serie *Girlfriend, Girlfriend* mediante el token de activacion `nagisa` junto con descriptores fisicos como `purple twintails`, `white hair ribbons` y `purple eyes`.

El adaptador se ha entrenado sobre AutismMix Pony, un fine-tuning comunitario de SDXL orientado a estilo anime, y las imagenes de muestra se generaron con AutismMix Confetti. Esta pensado para flujos de generacion de imagen de personajes consistentes en pipelines de `diffusers` o ComfyUI/A1111.

El repositorio (3,2 GB) contiene actualmente solo la linea AutismMix Pony, en la subcarpeta `autism_pony/`. El autor indica que los archivos para WAI/Illustrious y MOSS-Image se añadiran mas adelante, y advierte de que los pesos actuales no deben cargarse en Illustrious ni en MOSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea Pony/AutismMix Pony); red de adaptadores de bajo rango sobre el UNet y el text encoder |
| Parametros totales | No disponible como cifra; rango 64 / alpha 32 en los adaptadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagen); resolucion de entrenamiento no disponible, ejemplos a 832x1216 |
| Tipos de cuantizacion | No disponible como lista oficial; al ser LoRA en safetensors, admite carga en fp16/bf16 y mezcla con bases SDXL cuantizadas (fp8, GGUF) segun el runtime |
| Idiomas soportados | Ingles y chino (etiquetas de prompt en ingles; README tambien en chino) |
| Licencia | CreativeML OpenRAIL-M (`creativeml-openrail-m`) |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje (adaptador de bajo rango, rank 64 / alpha 32) aplicado sobre una base SDXL de la linea Pony: AutismMix Pony para el entrenamiento y AutismMix Confetti para las imagenes de muestra. El objetivo es inyectar la identidad visual de Nagisa Minase sin reentrenar el modelo base.

Segun la model card, el entrenamiento uso 54 imagenes fijas con 3 repeticiones, 7 epocas y 378 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural y describen la ropa en el propio prompt; no existe un token separado para el atuendo. El token de identidad es `nagisa`, acompanado de los descriptores `purple twintails`, `white hair ribbons` y `purple eyes`. Los pasos de optimizador se exportaron como checkpoints E1 a E6 (`nagisa-000001` a `nagisa-000006`) mas un E7 sin numerar (`autism_pony/nagisa.safetensors`), que el autor no recomienda.

La receta de inferencia documentada para E6 a fuerza 1.0 es: prompt `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, nagisa, purple twintails, white hair ribbons, purple eyes, ...`, negativo con `source_pony, source_furry, monochrome, greyscale, extra person, 1boy, male, multiple girls, 2girls, pink hair, pink eyes, blonde hair, green eyes, silver hair, purple ribbons`, resolucion 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. En prompts con ojos cerrados se omite el color de ojos.

## Capacidades

- Generacion de imagenes de personaje anime en SDXL con identidad consistente de Nagisa Minase.
- Control de apariencia mediante tokens descriptivos (pelo morado en coletas, cintas blancas, ojos morados).
- Cambio de vestuario y escenario por prompt (camisa, chaqueta vaquera, escena nocturna) sin token de atuendo dedicado.
- Comprension de etiquetas de la linea Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`) y negativos especificos (`source_pony`, `source_furry`).
- Integracion con `diffusers` (libreria declarada) y con interfaces compatibles con LoRA SDXL.
- Soporte de prompts en ingles (el chino aparece como idioma del repositorio y de la documentacion, no como capacidad verificada de prompt).
- No soporta texto, codigo, tool calling, agentes, vision ni audio: es exclusivamente un modelo de difusion de imagen.

## Casos de uso

- Ilustracion de fan art de Nagisa Minase: cargar E6 en un flujo SDXL con AutismMix Pony y generar ilustraciones del personaje con vestuario y escenario arbitrarios mediante prompt en lenguaje natural.
- Creacion de hojas de personaje consistentes: usar el token `nagisa` mas los descriptores fijos para producir variantes de pose, ropa y fondo manteniendo el rostro.
- Prototipado de storyboards o paneles de comic amateur: generar escenas con el personaje en distintos entornos (exterior, noche) con resolucion 832x1216.
- Experimentos de investigacion sobre LoRA de personaje: el repositorio documenta receta de entrenamiento (54 imagenes, 7 epocas, rank 64/alpha 32) y checkpoints por epoca, lo que permite estudiar sobreajuste comparando E1-E6 frente a E7.
- Integracion en pipelines de `diffusers`: el formato safetensors y la libreria declarada permiten cargar el adaptador programaticamente para generacion por lotes.
- Material de referencia para artistas: las imagenes de muestra (camisa, chaqueta vaquera, noche) sirven como guia de parametros de prompt (CLIP skip 2, Euler a, CFG 6) para replicar el estilo.
- Uso en entornos con VRAM limitada: al ser un LoRA sobre SDXL, puede combinarse con bases SDXL cuantizadas (fp8/GGUF) segun el runtime elegido, aunque no hay datos oficiales de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta inspeccion visual cualitativa de tres imagenes seleccionadas (E6 a fuerza 1.0), sin matriz de evaluacion completa ni metricas comparativas. Datos verificables aportados por el autor: E6 (`autism_pony/nagisa-000006.safetensors`), SHA-256 `dda88c44ad392e864aff9333a10cefb5d952d2ddc9256ec26b64253e1d51fddb`, tamano 456 498 172 bytes; parametros de inferencia 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2.

## Requisitos de hardware

- VRAM estimada: LoRA de SDXL de ~456 MB por checkpoint (E6); la VRAM real la determina el modelo base AutismMix Pony/SDXL (aproximadamente 8-10 GB en fp16 a 832x1216, cifra no publicada por el autor y sujeta al runtime).
- GPU recomendadas: no indicadas por el autor; por el tamano de la base SDXL son razonables RTX 3090/4090 (24 GB), A100/H100 para lotes grandes, y tarjetas de 8-12 GB con base cuantizada.
- Cabe en GPU de consumo: si, con base SDXL en fp16 en tarjetas de 12 GB o mas; en 8 GB requiere cuantizacion o offload segun runtime.
- Opciones de despliegue: `diffusers` (libreria declarada), ComfyUI y Automatic1111/Forge (estandar para LoRA SDXL), antes que vLLM/TGI/llama.cpp, que no aplican a modelos de difusion salvo variantes GGUF de SDXL.
- Latencia y throughput: no disponibles; la receta de 24 pasos a 832x1216 es una referencia cualitativa, no una medida de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NagisaMinase-Lora (este) | LoRA SDXL, linea Pony | Adaptador rank 64 / alpha 32 (E6: 456 MB) | 832x1216 en ejemplos | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| AutismMix Pony / AutismMix Confetti | SDXL fine-tune (base) | No disponible en la info | SDXL | No disponible en la info | Modelo base de la comunidad en Civitai/HF |
| Otros LoRA de personaje de Girlfriend, Girlfriend | LoRA SDXL | No disponible en la info | SDXL | Habitualmente CreativeML OpenRAIL-M | No disponible en la info |

No hay resultados de benchmarks ni comparativas cuantitativas en la informacion proporcionada para diferenciar este LoRA de alternativas.

## Limitaciones y advertencias

- Es un producto fan-made no oficial: los derechos del personaje y de la obra original pertenecen a sus propietarios.
- Compatibility restringida: los pesos actuales solo funcionan en AutismMix Pony; el propio autor advierte explicitamente de no cargarlos en Illustrious ni en MOSS-Image.
- El checkpoint sin numerar `autism_pony/nagisa.safetensors` corresponde a E7 y no es el recomendado; usar E6 a fuerza 1.0.
- Entrenamiento con 54 imagenes fijas: riesgo de sobreajuste y de fabricar poses o fondos concretos del dataset; comparar E1-E6 frente a E7 para evaluarlo.
- Solo dos idiomas declarados (en, zh) y documentacion de prompts en ingles; los prompts en chino no estan verificados.
- Sin benchmarks publicados: el rendimiento es una inspeccion cualitativa de tres imagenes, no una evaluacion completa.
- La licencia CreativeML OpenRAIL-M incluye restricciones de uso de tipo OpenRAIL (comportamientos prohibidos y obligaciones de atribucion/reproduccion de la licencia); revisar los terminos antes de uso comercial.
- Los negativos recomendados incluyen `1boy, male, multiple girls, 2girls, pink hair, pink eyes, blonde hair, green eyes, silver hair, purple ribbons`, lo que limita composiciones con varios personajes o con rasgos cromaticos que colisionen con los de Nagisa.
- Repositorio recien creado con 0 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento demostrado.
- Modelo de difusion sin capacidades textuales, de razonamiento ni de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/NagisaMinase-Lora
- README en chino (referenciado en la model card): ./README_zh.md (dentro del repositorio)
- Ningun otro enlace (paper, blog, demo o repo adicional) esta disponible en la informacion proporcionada.
