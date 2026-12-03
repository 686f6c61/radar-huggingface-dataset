# LyliaEngine/MatureFemaleSlider

## Resumen

MatureFemaleSlider es un adaptador LoRA de tipo slider para generacion de imagenes text-to-image, desarrollado por el usuario LyliaEngine y publicado en Hugging Face bajo licencia CDLA-Permissive-2.0. Se trata de un adaptador de bajo rango (rank 32 segun la nomenclatura del archivo de pesos) que se aplica sobre el modelo base OnomaAIResearch/Illustrious-xl-early-release-v0, un modelo de difusion de la familia SDXL orientado a ilustracion y estetica anime. El adaptador modifica un atributo concreto de la generacion (un "slider" o control continuo de un rasgo visual) en lugar de introducir un concepto nuevo, de modo que su efecto se regula mediante el peso de aplicacion del LoRA en el prompt.

El modelo resuelve el problema de controlar de forma continua y gradual un atributo estilistico sin necesidad de reentrenar el modelo base ni de recurrir a prompts largos y fragiles. Es relevante para flujos de trabajo de generacion de imagenes que requieren un control fino del resultado, ya que el rango de pesos recomendado por el autor (0-6) permite interpolar entre el extremo minimo y maximo del atributo. El repositorio es muy pequeno (0,1 GB) y cuenta con 242 descargas en el momento de la consulta.

La informacion publicada por el autor es escasa: no se detallan datos de entrenamiento, numero de pasos, composicion del dataset ni resultados de evaluacion. La model card se limita a la descripcion del slider, prompts negativos recomendados, un upscaler sugerido y la referencia al modelo original en Civitai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion SDXL (Illustrious XL) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se distribuye en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el prompt se tokeniza segun el encoder del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en el formato del repo; el modelo base admite las cuantizaciones habituales de SDXL) |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder del modelo base, tipicamente ingles) |
| Licencia | CDLA-Permissive-2.0 |
| Formato de pesos | safetensors (formato habitual de diffusers para LoRA; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32, segun se deduce del nombre del archivo de pesos incluido en los ejemplos de la model card (`MatureFemaleSliderIXL_alpha16.0_rank32_full_last`). Se aplica sobre OnomaAIResearch/Illustrious-xl-early-release-v0, un checkpoint SDXL especializado en ilustracion. La tecnica LoRA congela los pesos del modelo base e inyecta matrices de baja dimensionalidad en las capas de atencion, lo que permite modificar el comportamiento del modelo con un coste de almacenamiento minimo (0,1 GB frente a los varios GB de un checkpoint completo).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, los pasos de entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion. Tampoco se documenta el metodo de construccion del slider (por ejemplo, interpolacion de direcciones latentes o entrenamiento supervisado con pares de imagenes). La model card no incluye innovaciones tecnicas adicionales mas alla del propio mecanismo de slider.

## Capacidades

- Generacion de imagenes text-to-image mediante difusion, heredando las capacidades del modelo base Illustrious XL.
- Control continuo de un atributo visual concreto mediante el peso del LoRA en el prompt (rango recomendado 0-6).
- Compatibilidad con el ecosistema diffusers y con interfaces que cargan LoRA sobre checkpoints SDXL.
- Aplicacion combinada con otros LoRA y con el prompt negativo recomendado por el autor.
- Soporte de prompts con etiquetas de calidad habituales en el ecosistema anime (`masterpiece, best quality`).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento (no aplica a un modelo de difusion).
- Capacidades multilingues: no documentadas; el text encoder del modelo base determina el idioma efectivo de los prompts.

## Casos de uso

- Ilustracion profesional con control de atributos: el LoRA permite ajustar de forma gradual un rasgo visual concreto mientras se mantiene el estilo del modelo base, util para briefs de cliente que exigen variaciones controladas.
- Prototipado rapido de personajes: al ser un adaptador ligero, se puede cargar y descargar en memoria en segundos dentro de un pipeline diffusers, lo que agiliza la iteracion sobre variantes de un mismo personaje.
- Generacion por lotes con interpolacion de pesos: automatizar barridos del peso del LoRA (de 0 a 6) para producir hojas de contacto o grids de comparacion que ayuden a elegir el ajuste optimo.
- Integracion en herramientas de edicion tipo A1111/ComfyUI: el formato de pesos y la nomenclatura son compatibles con los nodos y extensiones habituales de LoRA en SDXL, lo que facilita su uso en flujos ya existentes.
- Creacion de assets para videojuegos o narrativa visual: combinado con el upscaler recomendado (2x-AnimeSharpV4), permite generar ilustraciones de calidad suficiente para fondos o retratos de personajes.
- Experimentacion en investigacion sobre control de atributos: sirve como caso de estudio de un slider LoRA de rango 32 para analizar como el peso de aplicacion afecta a la distribucion de salidas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el requisito real lo determina el modelo base Illustrious XL (SDXL), que en fp16 requiere del orden de 8-10 GB de VRAM para inferencia y mas para entrenamiento o resoluciones altas.
- GPU recomendadas: RTX 3060 12 GB o superior para inferencia en fp16; RTX 4090 o A100/H100 para generacion por lotes a alta resolucion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas, especialmente con cuantizacion del modelo base o tecnicas de offloading.
- Opciones de despliegue: diffusers (carga de LoRA via `load_lora_weights`), ComfyUI, Automatic1111/Forge, InvokeAI y otros frontends compatibles con SDXL.
- Latencia y throughput: no disponibles; dependen del modelo base, la GPU y la resolucion de salida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatureFemaleSlider (este) | LoRA slider sobre Illustrious XL | no disponible (rank 32) | no aplica | CDLA-Permissive-2.0 | Hugging Face, 242 descargas |
| Modelo base Illustrious XL early release | Checkpoint SDXL | no disponible en la informacion | no aplica | no disponible en la informacion | Hugging Face (OnomaAIResearch) |
| Otros LoRA slider de la comunidad | LoRA sobre SDXL/Illustrious | variable | no aplica | variable | Civitai, Hugging Face |

No se dispone de datos de rendimiento ni de evaluacion comparativa que permitan establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un adaptador sobre un modelo anime, hereda los sesgos de representacion del modelo base; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: en difusion se traduce en artefactos anatomicos o de composicion; el autor recomienda un prompt negativo concreto para reducirlos.
- Limitaciones de contexto o idioma: no documentadas; el idioma efectivo depende del text encoder del modelo base.
- Restricciones de licencia: CDLA-Permissive-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Illustrious XL, que puede imponer condiciones adicionales.
- Caveats para produccion: la model card es minima (sin dataset, sin evaluacion, sin ficha de uso responsable); el efecto del slider depende del peso elegido y puede degradar la calidad fuera del rango 0-6.
- El contenido del slider tiene una tematica concreta; el uso en produccion debe alinearse con las politicas de contenido de la plataforma de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/LyliaEngine/MatureFemaleSlider
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Fuente original en Civitai: https://civitai.red/models/2118055/mature-slider?modelVersionId=2396030
- Credito al autor del slider: https://civitai.red/user/Maruhashi
- Upscaler recomendado: https://openmodeldb.info/models/2x-AnimeSharpV4
