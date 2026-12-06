# benndevx/corgy_dog_LoRA

## Resumen

corgy_dog_LoRA es un adaptador LoRA de tipo DreamBooth para el modelo base stabilityai/stable-diffusion-xl-base-1.0, publicado por el usuario benndevx en Hugging Face. Se trata de un ajuste fino ligero orientado a la generacion de imagenes text-to-image con un sujeto concreto: un perro de raza corgi, activado mediante la frase de disparo "a photo of TOK dog". No es un modelo fundacional nuevo, sino un conjunto de pesos de adaptacion que se cargan sobre SDXL Base 1.0 dentro del ecosistema diffusers.

El modelo se entrenó con DreamBooth, una tecnica de personalizacion que permite ensenar al modelo un concepto o instancia especifica a partir de un conjunto reducido de imagenes de referencia. En este caso, el LoRA afecta unicamente al bloque UNet del modelo base (el text encoder no fue entrenado con LoRA, segun indica la model card), y se utilizo el VAE madebyollin/sdxl-vae-fp16-fix durante el entrenamiento para evitar problemas de precision en fp16.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, y con una model card generada automaticamente que no documenta datos de entrenamiento, hiperparametros ni ejemplos de uso. Es util como referencia de como se estructura un LoRA DreamBooth para SDXL y como plantilla para personalizaciones similares, pero no constituye una aportacion tecnica significativa por si misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre UNet de SDXL (diffusion transformer/UNet) |
| Parametros totales | no disponible (pesos LoRA de bajo rango; el modelo base SDXL tiene ~2.600 M en UNet y ~817 M en text encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image; el prompt se tokeniza hasta 77 tokens en SDXL) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite carga en fp16/fp32 y cuantizaciones del ecosistema diffusers |
| Idiomas soportados | no disponible (los prompts de SDXL funcionan principalmente en ingles) |
| Licencia | openrail++ |
| Formato de pesos | safetensors |
| Modelo base | stabilityai/stable-diffusion-xl-base-1.0 |
| Tecnica de entrenamiento | DreamBooth |
| Text encoder LoRA | desactivado (False) |
| VAE de entrenamiento | madebyollin/sdxl-vae-fp16-fix |
| Frase de disparo | "a photo of TOK dog" |
| Tamano del repo | 0.0 GB (pesos ligeros de LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la arquitectura de difusion de SDXL Base 1.0, un modelo text-to-image compuesto por un UNet (con bloques de atencion cruzada hacia el text encoder), un text encoder dual (CLIP ViT-L y OpenCLIP ViT-bigG) y un VAE. El LoRA introduce matrices de bajo rango en las capas del UNet, lo que permite personalizar el modelo sin reentrenar los pesos completos. Segun la model card, el LoRA del text encoder se desactivo, de modo que la personalizacion recae exclusivamente en el UNet.

El entrenamiento se realizo mediante DreamBooth, una tecnica que asocia una frase de disparo ("a photo of TOK dog") con un conjunto de imagenes del sujeto. La model card no especifica el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la composicion del dataset; todos estos datos aparecen como TODO o no estan documentados. Tampoco se indica si hubo regularizacion con imagenes de clase (prior preservation) ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal, que en cualquier caso no aplican a un modelo de difusion.

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt, heredada de SDXL Base 1.0.
- Personalizacion de un sujeto concreto (perro corgi) mediante la frase de disparo "a photo of TOK dog".
- Composicion de escenas: al ser un LoRA sobre SDXL, conserva la capacidad del modelo base para generar escenas complejas, iluminacion y estilos variados.
- Control de estilo y composicion a traves del prompt de texto, con la salvedad de que el sujeto corgi se activa con la frase de disparo.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; SDXL esta entrenado principalmente con prompts en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones de mascotas: el LoRA permite producir imagenes de un corgi concreto en distintos escenarios (parque, playa, interior) manteniendo la identidad visual del sujeto, util para ilustracion editorial o contenido para redes.
- Creacion de material promocional para una marca de productos caninos: se pueden generar variaciones del corgi en contextos de producto (con correa, comedero, juguete) para campanas de marketing.
- Prototipado de personajes para animacion o videojuegos: el adaptador sirve como base para explorar el diseno de un personaje canino recurrente antes de pasar a un pipeline de produccion.
- Generacion de avatares y stickers personalizados: con la frase de disparo se obtienen imagenes del sujeto en estilos variados que pueden recortarse y usarse como stickers para mensajeria.
- Pruebas de concepto de personalizacion con DreamBooth: el LoRA es un ejemplo practico de como estructurar un adaptador de bajo rango para SDXL, util como referencia para desarrolladores que quieran replicar el flujo con otros sujetos.
- Generacion de fondos y escenas con un sujeto recurrente: para blogs o cuentas tematicas de mascotas, el LoRA permite mantener coherencia visual entre publicaciones sin reentrenar el modelo base.
- Educacion y demos de difusion: sirve para mostrar en talleres como un LoRA modifica el comportamiento de SDXL sin tocar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud de sujeto) ni comparaciones con otros LoRA de personalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un LoRA sobre SDXL Base 1.0, los requisitos son los del modelo base. En fp16, SDXL requiere aproximadamente 8-10 GB de VRAM para generar imagenes a 1024x1024; el adaptador anade una sobrecarga minima (decenas de MB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con lotes grandes; RTX 4090 (24 GB) para generacion a 1024x1024 con margen; RTX 3090 (24 GB) y RTX 4080 (16 GB) tambien son viables.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB) o superiores con fp16 y atencion eficiente; en GPUs de 8 GB puede requerir offloading o cuantizacion del UNet.
- Opciones de despliegue: diffusers (Pipeline con load_lora_weights), ComfyUI, Automatic1111/Forge, InvokeAI, y servidores de inferencia como Replicate o Modal. llama.cpp y Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, del numero de pasos y del scheduler. En una RTX 4090, SDXL a 1024x1024 con 30 pasos suele generar una imagen en el orden de 2-4 segundos, pero este dato no procede de la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benndevx/corgy_dog_LoRA | LoRA DreamBooth | SDXL Base 1.0 | 77 tokens (SDXL) | openrail++ | Hugging Face, 0 descargas |
| Otros LoRA de personalizacion SDXL (genericos) | LoRA DreamBooth | SDXL Base 1.0 | 77 tokens | variable (openrail++ o CreativeML) | Amplia en Hugging Face y Civitai |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo fundacional text-to-image | no aplica | 77 tokens | openrail++ | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo (FID, CLIP score, similitud de sujeto) para este LoRA frente a alternativas, por lo que la comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones TODO sin completar: no documenta datos de entrenamiento, hiperparametros ni ejemplos de uso.
- Sesgos conocidos: no documentados; al heredar SDXL Base 1.0, puede reproducir sesgos de genero, raza y cultura presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, texturas irreales o artefactos, especialmente en patas y ojos de animales.
- Limitaciones de contexto: el prompt se limita a 77 tokens en SDXL; prompts largos o muy detallados pueden perder informacion.
- Limitaciones de idioma: no se documentan idiomas soportados; SDXL funciona mejor con prompts en ingles.
- Restricciones de licencia: openrail++ permite uso comercial con condiciones (no usar para fines ilegales, no generar contenido danino, atribucion y cumplimiento de las clausulas de la licencia). Conviene revisar los terminos antes de produccion.
- Caveat de produccion: con cero descargas y sin validacion de la comunidad, no hay evidencia de calidad o estabilidad del adaptador; se recomienda evaluar cualitativamente antes de integrarlo en un pipeline.
- El LoRA solo afecta al UNet; si se necesita personalizar tambien el text encoder, este adaptador no lo cubre.

## Enlaces

- Hugging Face: https://huggingface.co/benndevx/corgy_dog_LoRA
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE de entrenamiento: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Paper de DreamBooth: https://dreambooth.github.io/
- Repositorio diffusers: https://github.com/huggingface/diffusers
- Licencia openrail++: https://huggingface.co/spaces/CompVis/stable-diffusion-license
