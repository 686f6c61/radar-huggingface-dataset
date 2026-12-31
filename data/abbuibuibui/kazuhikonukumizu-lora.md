# abbuibuibui/KazuhikoNukumizu-Lora

## Resumen

Kazuhiko Nukumizu (Makeine) es un LoRA de personaje no oficial creado por el usuario abbuibuibui para representar al protagonista masculino de *Makeine: Too Many Losing Heroines!*. El adaptador se ha entrenado sobre el modelo AutismMix Pony, una variante de Stable Diffusion XL orientada a anime, y se distribuye en formato Diffusers a traves de Hugging Face.

El repositorio (3,2 GB) contiene en la actualidad unicamente la linea de pesos AutismMix Pony, ubicada en la carpeta `autism_pony/`. Los archivos correspondientes a las variantes WAI/Illustrious y MOSS-Image se publicaran mas adelante en la raiz y en la carpeta `moss/`, respectivamente, segun indica la model card. El LoRA no es un modelo generativo autonomo, sino un adaptador que debe cargarse junto con su modelo base compatible.

El autor recomienda el checkpoint E6 (`autism_pony/nukumizu-000006.safetensors`, 456.493.228 bytes) con un peso de 1,0, entrenado con 61 imagenes fijas, 2 repeticiones, 7 epocas, rango 64 y alpha 32 (287 pasos optimizador). La identidad visual capturada se describe como pelo negro corto, ahoge y ojos marrones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (linea AutismMix Pony) |
| Parametros totales | No disponible (adaptador de rango 64; el archivo E6 pesa 456.493.228 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; compatible con cuantizacion del modelo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Safetensors (Diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre AutismMix Pony, un checkpoint derivado de Stable Diffusion XL especializado en generacion de imagenes anime. El LoRA modifica los pesos de atencion del modelo base con rango 64 y alpha 32, y se aplica en inferencia junto con el checkpoint base sin reentrenar toda la red.

El conjunto de entrenamiento consta de 61 imagenes fijas con 2 repeticiones por imagen durante 7 epocas, totalizando 287 pasos de optimizador. Las leyendas (captions) estan redactadas en prosa en lenguaje natural: la identidad se activa con la palabra clave `nukumizu` y los rasgos fijos (pelo negro corto, ahoge, ojos marrones), mientras que la ropa se describe directamente en el prompt sin token de prenda independiente. En prompts con ojos cerrados se omite el color de ojos. La model card no reporta datos sobre tecnica de regularizacion, uso de DreamBooth o fine-tuning diferencial, ni sobre composicion exacta del dataset.

## Capacidades

- Generacion de imagenes de personaje (Kazuhiko Nukumizu) en estilos anime propios de la linea Pony/SDXL.
- Control de atuendo mediante descripcion en texto (uniforme escolar, camisa oscura, pajarita verde, etc.), sin tokens de prenda dedicados.
- Control de encuadre, pose y expresion a traves de prompts en lenguaje natural.
- Consistencia de rasgos faciales y de peinado (pelo negro corto, ahoge, ojos marrones) gracias al entrenamiento de identidad.
- Etiquetas de calidad propias de Pony (`score_9`, `score_8_up`, `score_7_up`) y de clasificacion de origen (`source_anime`).
- Prompt negativo curado para evitar contaminacion de identidad (personajes femeninos, rasgos de otros personajes de la obra).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustracion de fan art de *Makeine*: generar imagenes consistentes del personaje con distintos atuendos y encuadres usando el prompt de activacion `nukumizu` junto con el modelo base AutismMix Pony.
- Creacion de avatares y banners para comunidades de la serie: el LoRA mantiene los rasgos faciales clave (pelo negro corto, ahoge, ojos marrones) en planos medios y primeros planos.
- Paneles de comic o viñetas: combinar el LoRA con prompts de escena (uniforme escolar, biblioteca, interior) permite producir ilustraciones coherentes del personaje en contexto narrativo.
- Prototipado de merchandising o diseno grafico derivado: generar bocetos de fundas, posters o camisetas con el personaje antes de un diseno final.
- Datasets sinteticos de personajes para investigacion de generacion de imagen: el LoRA actua como caso de estudio de adaptacion de identidad con pocos datos (61 imagenes).
- Pruebas comparativas de adaptadores de personaje sobre la linea Pony: sirve como referencia para evaluar el efecto de rango, epocas y leyendas en la consistencia de identidad.
- Generacion de contenido para proyectos no comerciales de fans: la licencia OpenRAIL-M permite uso amplio con restricciones de uso malintencionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye tres imagenes de muestra (uniforme, biblioteca y camisa oscura) generadas con el checkpoint E6 a peso 1,0, resolucion 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2, pero no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: el LoRA pesa unos 456 MB en el checkpoint E6; el consumo total depende del modelo base SDXL AutismMix Pony, situado tipicamente en torno a 6-8 GB en fp16 y por debajo de 4 GB con cuantizacion de 8 bits o mediante offload.
- GPU recomendadas: NVIDIA RTX 3060 12 GB o superior para SDXL en fp16; RTX 4090, A100 o H100 para lotes mayores y generacion mas rapida.
- Consumer GPU: cabe en GPUs de 8 GB mediante cuantizacion o carga por capas (Diffusers con `enable_model_cpu_offload`); en 12 GB o mas funciona sin trucos.
- Opciones de despliegue: libreria Diffusers (declarada como `library_name`), Automatic1111/Forge, ComfyUI y otras interfaces compatibles con LoRA SDXL/Pony.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kazuhiko Nukumizu LoRA (este) | LoRA de personaje | AutismMix Pony (SDXL) | Generacion de imagen de un personaje concreto | CreativeML OpenRAIL-M | Hugging Face, en abbuibuibui/KazuhikoNukumizu-Lora |
| AutismMix Pony (base) | Checkpoint SDXL anime | SDXL | Generacion anime generalista | CreativeML OpenRAIL-M | Publico en Hugging Face y Civitai |
| Otros LoRA de personajes de Makeine | LoRA de personaje | SDXL/Pony u otras | Generacion de otros personajes de la serie | Variable segun autor | Comunidades de Civitai y Hugging Face; no verificable en esta fuente |

No se dispone de datos de rendimiento cuantitativos para establecer una comparativa numerica frente a otras alternativas.

## Limitaciones y advertencias

- Es un derivado no oficial hecho por fans; los derechos del personaje y de la obra pertenecen a sus titulares.
- Los pesos solo son validos para la linea AutismMix Pony; la model card advierte explicitamente de no cargarlos en Illustrious ni en MOSS.
- El archivo sin numerar `autism_pony/nukumizu.safetensors` corresponde a E7 y no es el recomendado; usar E6 (`nukumizu-000006.safetensors`).
- Dataset de entrenamiento muy reducido (61 imagenes fijas), lo que puede limitar la generalizacion a poses, angulos y estilos no vistos.
- Riesgo de contaminacion de identidad por los personajes femeninos de la serie; por eso se incluye prompt negativo extenso.
- No hay datos sobre sesgos, alucinacion ni evaluaciones de calidad mas alla de tres imagenes de muestra.
- Idiomas soportados: en y zh; los prompts en otros idiomas no estan garantizados.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos malintencionados o ilegales), aunque permite uso comercial dentro de esos limites.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/KazuhikoNukumizu-Lora
- README en chino (referenciado en la model card): https://huggingface.co/abbuibuibui/KazuhikoNukumizu-Lora/blob/main/README_zh.md
- Carpeta de pesos AutismMix Pony: https://huggingface.co/abbuibuibui/KazuhikoNukumizu-Lora/tree/main/autism_pony
- Checkpoint recomendado E6: https://huggingface.co/abbuibuibui/KazuhikoNukumizu-Lora/blob/main/autism_pony/nukumizu-000006.safetensors
- Imagenes de muestra: https://huggingface.co/abbuibuibui/KazuhikoNukumizu-Lora/tree/main/showcase_autism_pony
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
