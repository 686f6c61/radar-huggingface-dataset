# goofyai/my_loras

## Resumen

`goofyai/my_loras` es un repositorio agregado de adaptadores LoRA para modelos de difusion text-to-image, mantenido por el usuario goofyai. No se trata de un modelo base con pesos completos, sino de una coleccion de cientos de LoRAs individuales en formato `.safetensors` que cubren estilos artisticos, personajes, conceptos y prendas de vestir sobre distintas familias de checkpoints: SDXL, Pony XL, Illustrious, Anima, Tensor.art, Moss Image y Z-Image Turbo.

El repositorio ocupa 22,8 GB y segun la model card contiene 9 LoRAs para SDXL, 27 para Pony XL, 164 para Illustrious, 15 para Tensor.art, 2 para Anima, 1 para Moss Image y 1 para Z-Image Turbo. Cada fila de la galeria enlaza directamente a su archivo `.safetensors` dentro del arbol del repositorio.

Es relevante para desarrolladores e investigadores que construyan pipelines de generacion de imagen por la escala de la coleccion (mas de 200 LoRAs) y porque agrupa en un solo artefacto adaptadores compatibles con varios checkpoints distintos, lo que simplifica la gestion de estilos sin tener que descargar cada LoRA por separado. La fuerza de aplicacion recomendada por el autor es de 0,6 a 1,0. No dispone de descargas ni likes en el momento de la consulta y el repositorio se creo el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (Low-Rank Adaptation) sobre modelos de difusion text-to-image del tipo SDXL, Pony XL, Illustrious, Anima, Tensor.art, Moss Image y Z-Image Turbo |
| Parametros totales | No disponible (depende de cada LoRA individual; el repositorio completo ocupa 22,8 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en `safetensors` con precision no especificada en la model card |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no estandar, sin texto detallado en la informacion) |
| Formato de pesos | safetensors |
| Fuerza de aplicacion recomendada | 0,6 - 1,0 |
| Tamano del repositorio | 22,8 GB |
| Numero de LoRAs incluidos | SDXL: 9; Pony XL: 27; Illustrious: 164; Tensor.art: 15; Anima: 2; Moss Image: 1; Z-Image Turbo: 1 (total: 219) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo de difusion entrenado desde cero, sino adaptadores LoRA que se aplican sobre checkpoints base preentrenados. La model card desglosa las categorias por checkpoint: Illustrious (26 personajes, 38 prendas, 41 conceptos, 59 estilos), Pony XL (8 personajes, 1 prenda, 9 conceptos, 9 estilos), SDXL (1 personaje, 5 conceptos, 3 estilos), Tensor.art (1 prenda, 4 conceptos, 10 estilos), Anima (2 estilos), Moss Image (1 prenda) y Z-Image Turbo (1 estilo).

No se detallan en la model card los datos de entrenamiento, el numero de imagenes, el learning rate, el rango LoRA, el optimizador ni si se aplico algun tipo de regularizacion o dataset de captions. La model card se limita a listar los adaptadores, enlazarlos y recomendar un rango de fuerza de 0,6 a 1,0. No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, attention linear ni tecnicas analogas, propias de modelos de lenguaje, no aplicables aqui).

## Capacidades

- Generacion de imagenes text-to-image mediante aplicacion de LoRA sobre checkpoints SDXL, Pony XL, Illustrious, Anima, Tensor.art, Moss Image y Z-Image Turbo.
- Reproduccion de estilos artisticos especificos (categoria mayoritaria: 59 estilos en Illustrious y 10 en Tensor.art).
- Representacion de personajes concretos, incluidos personajes de videojuegos y anime (por ejemplo Firefly de Honkai Star Rail, Hiyuki de Wuthering Waves, Holo de Spice and Wolf, Hagakure Toru).
- Aplicacion de conceptos visuales (poses, expresiones faciales, objetos) y prendas de vestir.
- Aplicable en composicion con otros LoRAs del mismo repositorio sobre un mismo checkpoint.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Produccion de ilustracion anime con identidad de estilo coherente: aplicar el LoRA de estilo correspondiente al checkpoint Illustrious con fuerza 0,6-1,0 para obtener una estetica consistente en una serie de imagenes sin reentrenar el modelo base.
- Generacion de personajes con apariencia fiel a la referencia: usar los LoRAs de personaje (por ejemplo los de Pony XL o Illustrious) combinados con prompts descriptivos para mantener rasgos de diseno concretos en merchandising, fan art o tarjetas de personaje.
- Creacion de variaciones de vestuario sobre un mismo personaje: encadenar LoRA de personaje y LoRA de prenda (por ejemplo crop top style o prendas de la categoria clothing) sobre el mismo checkpoint para generar variantes de vestimenta.
- Control de expresiones y poses en retratos: aplicar LoRAs de concepto como la expresion "disgusted face" o la pose "amen pose" para fijar la pose o expresion facial en una composicion.
- Prototipado rapido de pipelines de generacion de imagen con soporte SDXL: integrar los `.safetensors` del repositorio en un pipeline ComfyUI o Diffusers y validar flujos de carga, mezcla y renderizado de LoRAs multiplos.
- Generacion de assets para proyectos de fans o contenido de redes sociales: reutilizar adaptadores de estilo de Tensor.art o Z-Image Turbo segun el checkpoint base disponible para producir visuales con un estilo concreto a bajo coste computacional.
- Flujos de generacion con contenido para adultos (los previews 18+ estan solo en la pestana Files): usar los LoRAs marcados como NSFW en entornos privados con la fuerza recomendada. Este caso requiere revisar licencia y politicas del checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de adaptadores LoRA de imagen, no aplican benchmarks de lenguaje tipo MMLU, HumanEval o GSM8K. La model card no incluye FID, CLIP score ni comparativas cuantitativas de calidad de imagen.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Cada LoRA individual anade una carga marginal de parametros sobre el checkpoint base; el requisito dominante es el del checkpoint SDXL o Pony/Illustrious asociado (tipicamente 6-10 GB en fp16 para inferencia en ComfyUI/Diffusers, dato no confirmado en la model card).
- Almacenamiento: el repositorio completo requiere 22,8 GB en disco; conviene descargar solo los LoRAs necesarios del arbol de ficheros.
- GPU recomendadas: no especificadas por el autor. Por compatibilidad con checkpoints SDXL/Illustrious/Pony, funcionarian GPUs con 8-16 GB como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090; GPUs de datacenter como A100 o H100 son sobredimensionadas para este tipo de inferencia.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB si el checkpoint base se ejecuta con tecnicas de ahorro de memoria.
- Opciones de despliegue: ComfyUI, Automatic1111/Forge, Diffusers de Hugging Face, InvokeAI. No aplica vLLM, llama.cpp, Ollama ni TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Repositorio / alternativa | Tipo | Numero de adaptadores | Checkpoints soportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goofyai/my_loras | Coleccion LoRA imagen | 219 (segun model card) | SDXL, Pony XL, Illustrious, Anima, Tensor.art, Moss Image, Z-Image Turbo | other | Hugging Face (0 descargas) |
| goofyai/Lora-collection | Coleccion LoRA SD 1.5 | No disponible | SD 1.5 | other (segun enlace de autor) | Hugging Face, enlazado desde la model card |
| Civitai (perfil Goofy_Ai) | Plataforma de distribucion de LoRAs | Variable | SDXL, Pony, Illustrious y otros | Variable por modelo | https://civitai.com/user/Goofy_Ai |
| Tensor.art | Plataforma de distribucion | Variable | Mencionada como categoria propia en la model card | Variable | https://tensor.art |

No se han identificado en la informacion proporcionada otras alternativas directas con datos cuantitativos comparables.

## Limitaciones y advertencias

- Licencia "other": no se proporciona el texto de la licencia en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; es obligatorio consultar el archivo de licencia antes de desplegar.
- El repositorio agrupa LoRAs de multiples checkpoints incompatibles entre si; aplicar un LoRA de Illustrious sobre un checkpoint Pony XL o SDXL producira resultados degenerados. Es necesario respetar la carpeta/checkpoint al que pertenece cada `.safetensors`.
- Contenido para adultos: el autor indica que los previews 18+ estan solo en la pestana Files, lo que implica que algunos LoRAs generan contenido NSFW. Requiere filtrado y politicas de uso en produccion.
- Riesgo de reproduccion de personajes con derechos de propiedad intelectual: los LoRAs de personajes de videojuegos y anime pueden entrar en conflicto con derechos de marca o copyright si se usan comercialmente.
- Al ser adaptadores LoRA y no modelos completos, la calidad final depende por completo del checkpoint base y de los hiperparametros de muestreo; no hay garantias de calidad reportadas ni benchmarks.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, por lo que no se puede evaluar el sesgo de los adaptadores.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta y se creo hace pocos dias, por lo que no existe validacion comunitaria del contenido.
- Riesgo de alucinacion en el sentido de artefactos visuales (anatomia incorrecta, coherencia de estilo pobre) no mitigado por metricas objetivas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goofyai/my_loras
- Pestana Files (previews 18+): https://huggingface.co/goofyai/my_loras/tree/main
- Coleccion LoRA SD 1.5 del mismo autor: https://huggingface.co/goofyai/Lora-collection
- Perfil de Civitai del autor: https://civitai.com/user/Goofy_Ai
- Tensor.art: https://tensor.art
- Ejemplo de fichero LoRA (estilo Illustrious): https://huggingface.co/goofyai/my_loras/blob/main/illustrious/styles/5t_style_ilxl_goofy.safetensors
- Ejemplo de fichero LoRA (concepto Pony): https://huggingface.co/goofyai/my_loras/blob/main/pony/concept/amen_pose_pdxl_goofy.safetensors
- Ejemplo de fichero LoRA (personaje SDXL): https://huggingface.co/goofyai/my_loras/blob/main/SDXL/character/hagakure_tooru_xl_v1_goofy.safetensors
