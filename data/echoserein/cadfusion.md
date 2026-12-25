# EchoSerein/CADFusion

## Resumen

CADFusion es una red de fusión de imágenes infrarrojas y visibles diseñada para operar sobre escenas degradadas (desenfoque, niebla, lluvia, ruido y bandas de ruido). Lo desarrolla un equipo académico liderado por Hongwei Yu y publicado en AAAI 2027 (Oral). Se trata de una red estudiante ligera destilada a partir de un modelo grande de edición de imágenes, Qwen/Qwen-Image-Edit, que actúa como profesor.

El modelo resuelve un problema concreto: la fusión tradicional de imágenes infrarrojas y visibles asume entradas limpias, pero en condiciones reales ambas modalidades llegan degradadas. CADFusion aplica una destilación con conciencia de consistencia para recuperar las degradaciones mientras fusiona ambas fuentes en una única imagen de salida. La red estudiante tiene unos 412M parámetros en float32 y no incluye el VAE ni el codificador Qwen2.5-VL, que se toman del modelo base.

Es relevante porque demuestra que una red estudiante pequeña puede heredar capacidades de restauración generativa de un modelo de edición de imágenes mucho mayor, con licencia Apache 2.0 y pesos publicados en Hugging Face. El repositorio ocupa 3,3 GB e incluye dos checkpoints específicos por dataset: MSRS (480x640) y M3FD (768x1024).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estudiante destilada de Qwen/Qwen-Image-Edit (image-to-image) |
| Parametros totales | ~412M (solo red estudiante, float32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (entrada multimodal imagen + prompt de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | .bin (checkpoints: cadfusion_msrs.bin, cadfusion_m3fd.bin) |

## Arquitectura y entrenamiento

CADFusion es una red estudiante destilada de Qwen/Qwen-Image-Edit, un modelo de edición de imágenes. La destilación se realiza con un mecanismo de "consistency-aware distillation", según el título del artículo. El estudiante no incluye el VAE ni el codificador Qwen2.5-VL, que se cargan desde el modelo base. Los pesos publicados son únicamente los de la red estudiante, en float32, con unos 412M parámetros.

El entrenamiento se realiza por dataset: hay un checkpoint para MSRS a 480x640 y otro para M3FD a 768x1024. El modelo recibe dos imágenes (visible e infrarroja) y prompts de texto que describen la degradación a eliminar, por ejemplo "Remove the haze degradation" o "Remove the stripe noise degradation". No se dispone de información sobre el número de tokens, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Fusión de imágenes infrarrojas y visibles en una única imagen de salida.
- Restauración de degradaciones: desenfoque, niebla, lluvia, ruido y bandas de ruido.
- Entrada multimodal: dos imágenes (visible e infrarroja) más prompts de texto que especifican la degradación.
- Pipeline image-to-image.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- Capacidades multilingües: no disponibles; los prompts de ejemplo están en inglés.
- No se documentan modos especiales como thinking, visión o audio más allá de la entrada de imagen.

## Casos de uso

- Vigilancia nocturna en condiciones adversas: el modelo fusiona la imagen infrarroja (que ve en oscuridad) con la visible y elimina niebla o lluvia, produciendo una imagen única utilizable por sistemas de detección de personas o vehículos.
- Conducción autónoma en climatología degradada: se aplica a pares de cámaras visible e infrarroja para generar una representación fusionada limpia que alimente módulos de percepción, gracias a los checkpoints específicos para M3FD a 768x1024.
- Sistemas de ayuda a la conducción (ADAS) en túneles o carreteras con bandas de ruido: el prompt de eliminación de "stripe noise" permite recuperar la imagen antes de la fusión.
- Monitorización industrial y agrícola: fusión de cámaras térmicas y visibles en entornos con polvo o humedad, usando el checkpoint MSRS a 480x640 para escenas de menor resolución.
- Investigación en fusión de imágenes: el modelo sirve como línea base reproducible para comparar métodos de fusión con restauración de degradaciones, con pesos abiertos y licencia Apache 2.0.
- Generación de datasets sintéticos limpios: a partir de pares degradados se obtienen imágenes fusionadas restauradas que pueden usarse para entrenar o validar otros modelos de percepción.
- Aplicaciones de salvamento y búsqueda: en escenarios con humo o niebla, la fusión restaurada facilita la localización de personas mediante cámaras térmicas y visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de la red estudiante son ~412M parámetros en float32 (aproximadamente 1,6 GB solo de pesos). Hay que sumar el VAE y el codificador Qwen2.5-VL de Qwen/Qwen-Image-Edit, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (Qwen-Image-Edit) se requiere una GPU con VRAM suficiente para el modelo de edición de imágenes completo; no se especifica cuál.
- Cabe en GPU de consumo: no disponible; depende del modelo base cargado.
- Opciones de despliegue: el autor indica un script `infer.py` en el repositorio de GitHub (pendiente de publicación) y descarga de pesos con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CADFusion | ~412M (estudiante) | no disponible | no disponible | Apache 2.0 | Pesos en HF, código pendiente |
| Qwen/Qwen-Image-Edit (profesor) | no disponible | no disponible | no disponible | Apache 2.0 | Disponible en HF |
| X2Edit | no disponible | no disponible | no disponible | Apache 2.0 | Repositorio GitHub |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: al ser un modelo generativo de imagen destilado de un modelo de edición, puede introducir artefactos o contenido no presente en las entradas; no se documenta su magnitud.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Qwen/Qwen-Image-Edit (también Apache 2.0) y de X2Edit; hay que verificar el cumplimiento de ambas licencias al redistribuir.
- Los pesos publicados no incluyen el VAE ni el codificador Qwen2.5-VL; es obligatorio descargar el modelo base para ejecutar la inferencia.
- El código de inferencia no está publicado todavía ("coming soon"), lo que impide una reproducción inmediata.
- Los checkpoints están especializados por dataset y resolución (MSRS 480x640, M3FD 768x1024); usarlos fuera de esas resoluciones o dominios puede degradar el resultado.
- No se documentan cuantizaciones ni formatos alternativos a float32.

## Enlaces

- Hugging Face: https://huggingface.co/EchoSerein/CADFusion
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit
- Repositorio de código (pendiente): https://github.com/yuhongwei22/CADFusion
- X2Edit: https://github.com/OPPO-Mente-Lab/X2Edit
- Qwen-Image: https://github.com/QwenLM/Qwen-Image
