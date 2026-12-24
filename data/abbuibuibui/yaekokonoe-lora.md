# abbuibuibui/YaeKokonoe-Lora

## Resumen
YaeKokonoe-Lora es un LoRA de personaje no oficial para Yae Kokonoe, personaje de la serie *In Another World With My Smartphone*, desarrollado por el usuario abbuibuibui. Se trata de una adaptacion de bajo rango (rank 64, alpha 32) disenada para la linea de modelos base SDXL de la familia Pony (concretamente AutismMix Pony), no un modelo generativo autonomo. Su proposito es permitir la generacion fiable de imagenes del personaje en modelos de difusion ya existentes mediante un token disparador (`yae_kokonoe`) y captions descriptivas en lenguaje natural.

El repositorio (3,2 GB) contiene en la actualidad unicamente los pesos correspondientes a la linea AutismMix Pony, ubicados en la carpeta `autism_pony/`. El autor indica que mas adelante publicara archivos para WAI/Illustrious en la raiz y para MOSS-Image en `moss/`, por lo que otras familias de modelos base no son compatibles con los archivos presentes hoy. El archivo recomendado es `yae_kokonoe-000006.safetensors` (epoca 6, 456.497.220 bytes), y no el archivo sin numerar `yae_kokonoe.safetensors` (epoca 7).

El modelo resulta relevante en el contexto de personalizacion de difusion: demuestra un flujo de entrenamiento ligero (60 imagenes fijas, 2 repeticiones, 7 epocas, 294 pasos del optimizador) que produce pesos pequenos y desplegables sobre checkpoints SDXL-Pony ya disponibles, con licencia CreativeML OpenRAIL-M. No obstante, al asentarse sobre una obra de terceros, su uso comercial esta sujeto a las condiciones del titular de los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango reducido sobre SDXL (linea Pony / AutismMix Pony) |
| Parametros totales | No disponible (rank 64 / alpha 32; tamano de archivo recomendado: 456.497.220 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no LM) |
| Tipos de cuantizacion | No disponible; pesos en precision nativa del formato safetensors para diffusers |
| Idiomas soportados | en, zh (idiomas de la documentacion y metadatos; los prompts se aportan en lenguaje natural) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (biblioteca diffusers) |

Otros datos tecnicos relevantes: el archivo cuenta con hash SHA-256 `2b20c3dadcb52fcd48970e2a5206e2b7bcae25b826083baf7fd09f81a11da906`; el token disparador es `yae_kokonoe`; los rasgos identidad canonicos en caption son "long black hair, brown eyes, red hair bow".

## Arquitectura y entrenamiento
El modelo es un LoRA (Low-Rank Adaptation) aplicado sobre las capas de atencion de un modelo base SDXL de la linea Pony (AutismMix Pony). No contiene una red neuronal independiente: se inyecta como peso adicional en el UNet del checkpoint base cuando se carga con `diffusers` o interfaces compatibles. Configuracion de entrenamiento declarada: rank 64, alpha 32, 7 epocas, 2 repeticiones por imagen y 294 pasos del optimizador sobre un conjunto de 60 imagenes fijas.

Las captions se redactaron como prosa en lenguaje natural y describen atributos visuales (pelo, ojos, ropa) sin tokens de vestuario independientes: la indumentaria debe explicitarse en el prompt. En prompts con ojos cerrados se omite el color de ojos. Las imagenes de muestra fueron renderizadas sobre AutismMix Confetti, y la receta recomendada es 832x1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2, con el archivo de epoca 6 cargado a fuerza 1.0.

## Capacidades
- Generacion de imagenes del personaje Yae Kokonoe como LoRA aplicable a checkpoints SDXL-Pony.
- Disparo fiable mediante el token `yae_kokonoe`, con atributos canonicos de pelo negro largo, ojos marrones y lazo rojo.
- Control de indumentaria y escena por descripcion en lenguaje natural (sin token de outfit dedicado).
- Soporte de prompts negativos especificos para evitar deriva hacia otras lineas Pony o personajes (por ejemplo `source_pony`, `source_furry`, y rasgos de personajes tipicos de la serie como pelo plateado o dorado, heterocromia).
- Capacidades multilingues: la documentacion esta en ingles y chino; los prompts se recomiendan en ingles por su uso con modelos SDXL.
- No incluye tool calling, agentes, razonamiento de multiples pasos ni capacidades de vision o audio: es un adaptador de generacion de imagenes.

## Casos de uso
- Ilustracion de fan-art consistente: aplicar el LoRA sobre AutismMix Pony con el token `yae_kokonoe` y prompts descriptivos para generar imagenes reproducibles del personaje con la identidad visual fijada por las captions.
- Escenas tematicas (kimono, calle, interiores): el LoRA permite variar ropa y entorno describiendolos en el prompt sin token de vestuario adicional, util para series de ilustraciones ambientadas en el universo de la serie.
- Creacion de sprites o retratos para proyectos comunitarios: con resolucion 832x1216 y receta recomendada (Euler a, 24 pasos, CFG 6, CLIP skip 2) se obtienen retratos de medio cuerpo reutilizables en narrativas visuales amateur.
- Prototipado rapido de material para webs o wikis de fans: pesos de 456 MB cargables en la linea de tooling de diffusers/comfyUI sin desplegar infraestructura adicional.
- Experimentacion de fine-tuning ligero: su configuracion (rank 64, alpha 32, 60 imagenes, 294 pasos) sirve como referencia reproducible para entrenar nuevos LoRA de personaje sobre SDXL-Pony.
- Generacion condicionada con prompts negativos: los casos donde hay que evitar deriva hacia otras series o rasgos concretos se benefician de la lista negativa que aporta el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos imagenes de muestra renderizadas con E6 a fuerza 1.0 sobre AutismMix Confetti (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2), sin matriz de evaluacion ni metricas cuantitativas (FID, CLIP score, similitud de personaje).

## Requisitos de hardware
- VRAM: no hay mediciones publicadas; el LoRA pesa 456 MB en disco y se suma a la VRAM del checkpoint base SDXL (habitualmente 8-12 GB en FP16 para 1024x1024, dependiendo del sampler y del backend).
- GPU recomendadas: cualquier GPU capaz de ejecutar SDXL (RTX 3060 12 GB o superior, RTX 4090, A100/H100 para lotes grandes). No es un modelo independiente: los requisitos reales los fija el checkpoint base Pony.
- GPU de consumo: cabe en GPUs de consumo con 10-12 GB de VRAM; con cuantizacion del checkpoint base y VAE en precision reducida puede bajar a 8 GB, aunque no es un dato declarado por el autor.
- Despliegue: `diffusers` (biblioteca declarada), ComfyUI, Automatic1111/Forge o cualquier backend SDXL-Pony compatible con LoRA en safetensors.
- Latencia y throughput: no disponibles; dependen exclusivamente del checkpoint base, la GPU y los parametros de muestreo (el ejemplo del autor usa 24 pasos, inferencia de un solo lote).

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de inventario de LoRA comparables en la informacion proporcionada. A modo de contexto estructural (sin metricas):

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YaeKokonoe-Lora (este) | AutismMix Pony (SDXL) | LoRA r64/a32, 456 MB | no aplica | creativeml-openrail-m | Hugging Face, repo abbuibuibui/YaeKokonoe-Lora |
| Otros LoRA de personaje para Pony | SDXL-Pony | no disponible | no aplica | variable por autor | ecosistema Civitai/HF |
| LoRA de personaje para Illustrious | SDXL/Illustrious | no disponible | no aplica | variable por autor | no compatible con estos pesos |
| LoRA de personaje para MOSS-Image | MOSS-Image | no disponible | no aplica | no disponible | anunciado para carpeta `moss/`, no publicado |

El punto diferencial practico de este repositorio es la especificidad de receta (epocas con hash sha256 identificado, token disparador y prompts negativos) mas que una mejora medida frente a alternativas.

## Limitaciones y advertencias
- Compatibilidad restringida: los pesos actuales solo funcionan sobre AutismMix Pony y checkpoints de la linea Pony; el autor advierte explicitamente de no cargarlos en Illustrious ni en MOSS-Image.
- Archivo recomendado: el fichero sin numerar `autism_pony/yae_kokonoe.safetensors` es la epoca 7 y no es el recomendado; la seleccion documentada es `yae_kokonoe-000006.safetensors` a fuerza 1.0.
- Sobreajuste y sobreentrenamiento: son 294 pasos sobre 60 imagenes; los valores de fuerza distintos de 1.0 no estan evaluados en la informacion disponible.
- Sensibilidad al prompt: la identidad visual depende de captions en lenguaje natural; prompts con ojos cerrados deben omitir el color de ojos, y la ropa debe detallarse porque no existe token de vestuario.
- Riesgo de deriva de estilo: se recomienda usar los prompts negativos del autor para evitar estilos de otras lineas Pony o rasgos de personajes de la serie.
- Restricciones legales: el propio autor aclara que es un derivado hecho por fans y no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares. La licencia CreativeML OpenRAIL-M impone condiciones de uso, y la publicacion comercial de imagenes del personaje puede requerir autorizacion adicional del titular.
- Datos ausentes: no hay informacion sobre sesgos, evaluaciones cuantitativas, licencia comentada del checkpoint base ni soporte para los idiomas `en`/`zh` como capacidad real del modelo (solo metadatos de la tarjeta). Los archivos de las otras lineas no estan publicados.

## Enlaces
- Hugging Face: https://huggingface.co/abbuibuibui/YaeKokonoe-Lora
- README en chino (referenciado en la tarjeta): https://huggingface.co/abbuibuibui/YaeKokonoe-Lora/blob/main/README_zh.md
- Carpeta de pesos Pony (referenciada): https://huggingface.co/abbuibuibui/YaeKokonoe-Lora/tree/main/autism_pony
- Archivo recomendado (E6, 456.497.220 bytes, sha256 2b20c3dadcb52fcd48970e2a5206e2b7bcae25b826083baf7fd09f81a11da906): https://huggingface.co/abbuibuibui/YaeKokonoe-Lora/blob/main/autism_pony/yae_kokonoe-000006.safetensors
- Galeria de muestra del autor (carpeta referenciada): https://huggingface.co/abbuibuibui/YaeKokonoe-Lora/tree/main/showcase_autism_pony
