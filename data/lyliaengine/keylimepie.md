# LyliaEngine/KeyLimePie

## Resumen

KeyLimePie es un LoRA de generacion de imagen texto-a-imagen perteneciente a la coleccion "Pie Models", un conjunto de adaptadores entrenados sobre el modelo base OnomaAIResearch/Illustrious-xl-early-release-v0. El adaptador esta publicado por el usuario LyliaEngine en Hugging Face y su model card lo vincula al creador de la coleccion original en Civitai (mommymia). Su proposito es aplicar un estilo estetico concreto, descrito por el autor como "semi-real (soft lustre)", sobre el modelo SDXL derivado de Illustrious.

El repositorio ocupa 7.0 GB y esta etiquetado como `diffusion-lora` con plantilla de diffusers, lo que indica que se distribuye en el formato de pesos del ecosistema Diffusers y se carga como adaptador sobre el modelo base, no como un modelo autonomo. Se publica bajo licencia CDLA-Permissive-2.0 y acumula 553 descargas desde su creacion el 27 de diciembre de 2026.

Es relevante para desarrolladores e investigadores que trabajen en generacion de imagen con SDXL/Illustrious y necesiten incorporar un estilo visual consistente sin reentrenar el modelo base, aprovechando los parametros de muestreo recomendados (DPM++ 2M, Karras, 30 pasos, CFG 5, Hi-Res Fix y Adetailer opcional). No se dispone de datos sobre idiomas soportados, parametros del adaptador ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de difusion) sobre un modelo base SDXL/Illustrious de tipo difusion latente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; se distribuye en el formato de pesos del ecosistema Diffusers |
| Idiomas soportados | no disponible (los prompts del modelo base son predominantemente en ingles) |
| Licencia | CDLA-Permissive-2.0 |
| Formato de pesos | Diffusers (repositorio de 7.0 GB) |

## Arquitectura y entrenamiento

KeyLimePie es un LoRA de difusion, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base OnomaAIResearch/Illustrious-xl-early-release-v0, un modelo de generacion de imagen basado en la arquitectura SDXL. El adaptador modifica el comportamiento estilistico del modelo base sin alterar sus pesos originales, de modo que la generacion se realiza cargando el modelo base y aplicando el LoRA por encima. La model card no detalla la arquitectura interna del adaptador, el rango (rank), la tasa de aprendizaje ni el numero de pasos de entrenamiento.

La informacion disponible no indica el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino adicionales como DPO o RLHF. La coleccion Pie Models se presenta como una familia de adaptadores con distintos esteticos (desde anime 2D hasta semi-realistas); KeyLimePie corresponde a la variante "Semi-Real (Soft Lustre)". Los hiperparametros de inferencia recomendados por el autor son DPM++ 2M con programador Karras, 30 pasos, CFG 5, Hi-Res Fix activado y Adetailer opcional. La model card indica que el trigger word es `None`, es decir, no se requiere una palabra clave especifica para activar el estilo.

## Capacidades

- Generacion de imagen texto-a-imagen con un estilo semi-realista de lustre suave, condicionado por el modelo base Illustrious.
- Aplicacion de un estilo estetico concreto sobre el modelo base sin necesidad de reentrenar.
- Compatibilidad con prompts positivos y negativos extensos, incluidos prompts negativos detallados para corregir anatomia, calidad y artefactos.
- Soporte de Hi-Res Fix para generar a mayor resolucion con refinamiento posterior.
- Soporte de Adetailer para corregir detalles como manos y rostros cuando el autor lo indica como opcional.
- Compatibilidad con el ecosistema Diffusers y con las herramientas de interfaz habituales que cargan LoRAs (el autor proporciona parametros de muestreo para interfaces tipo A1111/Forge).
- No soporta generacion de texto, codigo, tool calling, agentes, vision, audio ni razonamiento multi-paso, por tratarse de un adaptador de imagen.

## Casos de uso

- Ilustracion de personajes con estetica semi-realista: el LoRA aplica un acabado de "soft lustre" sobre el modelo base para retratos y figuras de estilo anime semi-real, util en proyectos de narrativa visual o portadas.
- Generacion de arte conceptual para videojuegos o animacion: permite producir variaciones de un mismo personaje manteniendo un estilo coherente cargando el LoRA junto al modelo base Illustrious.
- Prototipado rapido de assets visuales: al no requerir trigger word, se puede combinar con otros LoRAs de la misma coleccion para explorar direcciones esteticas antes de fijar un estilo definitivo.
- Creacion de contenido para redes sociales o publicaciones: con Hi-Res Fix y Adetailer se obtienen imagenes a mayor resolucion y con manos y rostros corregidos, listas para su difusion.
- Integracion en pipelines de Diffusers: el repositorio usa la libreria diffusers y la plantilla `diffusion-lora`, por lo que puede cargarse mediante `pipe.load_lora_weights()` dentro de un script de generacion por lotes.
- Exploracion de estilos en investigacion: util para comparar el efecto de distintos LoRAs de la coleccion Pie Models sobre el mismo modelo base con hiperparametros constantes (DPM++ 2M, Karras, 30 pasos, CFG 5).
- Refinamiento de imagenes existentes mediante img2img o inpainting: el adaptador puede aplicarse a flujos de trabajo que combinen el modelo base con el LoRA para reestilizar imagenes ya generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparaciones con otros LoRAs), y solo aporta una galeria de imagenes de ejemplo y parametros de muestreo recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA. Al ser un adaptador, los requisitos vienen determinados por el modelo base Illustrious/SDXL, que tipicamente requiere del orden de 6 a 12 GB de VRAM segun la precision y la resolucion de generacion; el propio LoRA anade una sobrecarga reducida.
- GPU recomendadas: no disponibles en la informacion proporcionada; por la naturaleza del modelo base SDXL, cabe esperar GPUs con al menos 8 GB de VRAM para resoluciones estandar, aunque no se aportan cifras oficiales.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el adaptador no indica requisitos propios.
- Opciones de despliegue: ecosistema Diffusers (el repositorio usa la libreria diffusers y la plantilla `diffusion-lora`), interfaces de generacion de imagen compatibles con LoRAs de SDXL y flujos de trabajo que carguen el modelo base OnomaAIResearch/Illustrious-xl-early-release-v0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyLimePie (LyliaEngine/KeyLimePie) | LoRA de difusion | OnomaAIResearch/Illustrious-xl-early-release-v0 | No aplica | CDLA-Permissive-2.0 | Hugging Face (553 descargas) |
| Otros LoRAs de la coleccion Pie Models | LoRA de difusion | Illustrious (coleccion) | No aplica | no disponible | Civitai (enlace en model card) |
| Modelo base Illustrious-xl-early-release-v0 | Modelo de difusion completo | no aplica | No aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros comparables para establecer una comparacion cuantitativa. La principal diferencia frente al modelo base es que KeyLimePie es un adaptador de estilo que debe aplicarse sobre este; frente a otros LoRAs de la misma coleccion, la diferencia es la direccion estetica (semi-real con lustre suave).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; el comportamiento depende en gran medida del modelo base Illustrious y del dataset con el que se entreno.
- Riesgo de alucinacion y artefactos visuales: como cualquier modelo de difusion, puede generar anatomias incorrectas, manos deformadas o artefactos; el autor recomienda prompts negativos extensos y Adetailer para mitigarlo.
- La model card menciona prompts para contenido "adult, mature" en un ejemplo, por lo que conviene revisar la idoneidad del contenido generado antes de su uso publico o comercial.
- No se especifican trigger words: el autor indica usar `None`; utilizar palabras clave inventadas puede alterar el resultado.
- La licencia CDLA-Permissive-2.0 permite el uso comercial del adaptador, pero las condiciones del modelo base OnomaAIResearch/Illustrious-xl-early-release-v0 no se detallan en la informacion proporcionada y deben verificarse antes de produccion.
- El idioma de los prompts recomendados es el ingles; no hay informacion sobre el rendimiento del LoRA con prompts en castellano.
- El repositorio es reciente (creado el 27 de diciembre de 2026) y no tiene likes ni validaciones independientes; el enlace de creditos apunta a un recurso externo (Civitai) cuya disponibilidad y condiciones pueden variar.
- Al ser un LoRA, no funciona de forma autonoma: requiere cargar el modelo base y respetar los hiperparametros recomendados para obtener el estilo previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LyliaEngine/KeyLimePie
- Perfil del autor en Civitai: https://civitai.red/user/mommymia/models?sort=Newest
- Coleccion Pie Models en Civitai: https://civitai.red/models/1593793/pie-models?modelVersionId=2692143
- Modelo base en Hugging Face: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
