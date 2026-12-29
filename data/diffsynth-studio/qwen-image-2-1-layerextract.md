# DiffSynth-Studio/Qwen-Image-2.1-LayerExtract

## Resumen
Qwen-Image-2.1-LayerExtract es un LoRA de extraccion de capas publicado por DiffSynth-Studio sobre el modelo base de generacion y edicion de imagen Qwen/Qwen-Image-2.1. Su funcion concreta es aislar un objeto o elemento indicado mediante prompt y devolverlo como imagen con fondo transparente, de modo que el resultado se pueda reutilizar directamente en flujos de edicion detallada (composicion, retoque por capas o generacion condicionada iterativa). El modelo se entrena con el framework DiffSynth-Studio y un dataset propio denominado PrismLayersPro, durante 60.000 pasos sobre 8 aceleradores ZW810 PPU.

El repositorio pesa aproximadamente 0,2 GB y los metadatos del Hub declaran 83.886.080 parametros en los pesos completos, cifra coherente con un adaptador LoRA acoplado a un nodo de difusion, no con un modelo autonomo. La licencia figura como "other" y el modelo hereda la dependencia del base model Qwen/Qwen-Image-2.1. No hay datos de descargas ni de likes en el momento de la consulta, y el modelo se actualizo el 29 de diciembre de 2026.

Su interes practico reside en que resuelve una tarea de segmentacion guiada por lenguaje natural sin necesidad de mascaras manuales ni de modelos de segmentacion dedicados: dado un prompt del tipo "Extract the following object: xxx" sobre una imagen de entrada, genera la capa del objeto solicitado con canal alfa. Es util para pipelines de diseno grafico, edicion fotografica y preparacion de datasets de composicion por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modulo de difusion (transformer/diT) de Qwen-Image-2.1 |
| Parametros totales | 83.886.080 (pesos del adaptador, segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | other (heredada del modelo base Qwen/Qwen-Image-2.1) |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento
El artefacto no es un modelo completo, sino un adaptador LoRA entrenado sobre el modelo base Qwen-Image-2.1, que en la inferencia se compone de tres modulos cargados por separado: el transformer de difusion, el text encoder y el VAE. El adaptador se inyecta en el modulo de difusion (`pipe.dit`) y se activa mediante carga en caliente (`enable_lora_hot_loading`), lo que permite alternar entre la extraccion de capas y otras tareas del base model sin recargar los pesos principales.

El entrenamiento se realizo con DiffSynth-Studio sobre el dataset PrismLayersPro, con 60.000 pasos y 8 ZW810 PPU como recursos de computo. La model card no detalla la composicion del dataset, si los prompts fueron sinteticos o generados a partir de anotaciones de objetos, ni si se empleo condicionamiento adicional por mascara. La unica especificacion de interaccion publicada es la plantilla de prompt "Extract the following object: xxx", que sugiere un formato instructivo unico sin variantes documentadas.

## Capacidades
- Extraccion de objetos concretos de una imagen a partir de un prompt en lenguaje natural, con salida en imagen con fondo transparente (canal alfa).
- Extraccion jerarquica: el mismo objeto puede aislarse completo o por partes, como muestra el ejemplo de la "chica con alas" frente a la extraccion solo de las alas.
- Extraccion de atributos y prendas en imagenes con multiples objetos y con packing parcial, segun los ejemplos de "a yellow hat" y "a girl holding two boxes".
- Condicionamiento de la generacion por imagen de entrada (`edit_image`) con resolucion de trabajo de 1024x1024 en el ejemplo publicado.
- Integracion en un pipeline de difusion con composicion de LoRA, lo que permite reutilizar el base model para otras tareas despues de limpiar el adaptador (`clear_lora`).
- No se documentan capacidades de texto generativo, tool calling, agentes ni procesamiento de audio.

## Casos de uso
- Composicion publicitaria por capas: extraer un producto o una prenda de una foto concreta y devolverlo con fondo transparente para montarlo sobre un fondo nuevo, manteniendo la iluminacion y la perspectiva original del objeto extraido.
- Flujos de retoque por capas en diseno grafico: aislar elementos independientes (por ejemplo, las alas o el sombrero de un personaje) para editarlos o animarlos sin regenerar la imagen completa, gracias a que la salida conserva el canal alfa.
- Preparacion de datasets de composicion: generar capas etiquetadas a partir de imagenes existentes para entrenar modelos de segmentacion o de inpainting, con el prompt como etiqueta textual del objeto extraido.
- Edicion iterativa con inpainting y outpainting: extraer el objeto, modificar el fondo con el base model y recomponer la capa, lo que reduce el numero de generaciones completas necesarias por iteracion.
- Automatizacion de catalogos de e-commerce: aislar articulos del fondo de fotos de producto con prompts especificos y producir imagenes listas para marketplace con transparencia.
- Limpieza de plates para videojuegos y motion graphics: extraer personajes o utileria de capturas y fondos generados para reutilizarlos como sprites o assets 2D con canal alfa.
- Preseleccion en pipelines de video por imagen: aislar un elemento de un fotograma clave para aplicar transformaciones posteriores sin afectar al resto de la escena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla cualitativa de ejemplos (imagen de entrada, prompt y resultado) sin metrica cuantitativa de segmentacion (IoU, mIoU, LPIPS) ni comparativa frente a otros modelos.

## Requisitos de hardware
- El adaptador LoRA pesa unos 0,2 GB en disco, pero la inferencia exige cargar el modelo base Qwen-Image-2.1 completo (transformer, text encoder y VAE), por lo que la VRAM vendra determinada por el base model y no por el LoRA.
- La configuracion de ejemplo usa `torch.bfloat16` en CUDA con `offload_dtype: disk` y `onload_dtype: disk`, es decir, prevision de descarga a disco para caber en tarjetas con VRAM limitada; el script ajusta el limite a `mem_get_info - 0,5 GB`.
- VRAM estimada para el modelo completo: no disponible en la informacion proporcionada. Para el adaptador en si, la cifra es despreciable frente al base model (0,2 GB). No hay tabla de requisitos por cuantizacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 8 ZW810 PPU; no se publican pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado por el autor. El mecanismo de offload a disco existente en el pipeline es la via prevista para reducir VRAM, pero no se indican umbrales concretos.
- Opciones de despliegue: DiffSynth-Studio (instalacion con `pip install -e .`), pipeline `QwenImage21Pipeline` y carga del LoRA via `pipe.load_lora`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `seed=0` y resolucion 1024x1024, sin cifras de tiempo.

## Comparativa con modelos similares

| Aspecto | Qwen-Image-2.1-LayerExtract | Qwen-Image-2.1 (base) | Modelos de segmentacion por prompt (SAM/Grounding) |
|---|---|---|---|
| Tipo | LoRA de extraccion de capas con alfa | Modelo de generacion y edicion de imagen | Modelos de segmentacion guiada por texto |
| Parametros | 83.886.080 (adaptador) | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | no publicado | no publicado | no publicado |
| Licencia | other | no disponible en la ficha | no disponible |
| Salida | PNG con transparencia | Imagen RGB | Mascara de segmentacion |

No se dispone de datos cuantitativos para comparar rendimiento con alternativas; la comparacion recogida en la tabla se limita al tipo de artefacto, la licencia y el formato de salida.

## Limitaciones y advertencias
- Es un adaptador LoRA: no funcional sin descargar y cargar el modelo base Qwen/Qwen-Image-2.1 completo, con el coste de almacenamiento y VRAM que implica.
- La licencia es "other" y no se detalla en la informacion disponible; el uso comercial depende de los terminos del modelo base Qwen/Qwen-Image-2.1 y de DiffSynth-Studio, que habra que revisar antes de desplegar.
- La salida es una imagen generada, no una mascara exacta: el contorno del objeto puede diferir del real y el canal alfa puede presentar bordes imprecisos. No es sustituible de forma directa por una segmentacion de proposito general si la metrica es IoU.
- La unica plantilla de prompt documentada es "Extract the following object: xxx" en ingles; el comportamiento con prompts en otro idioma o con instrucciones compuestas no esta documentado.
- Riesgo de alucinacion relevante en la generacion de la capa: el modelo puede completar o reimaginar partes ocluidas del objeto en lugar de limitarse a copiar los pixeles visibles de la imagen original.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no se puede estimar su fiabilidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 29 de diciembre de 2026: es un artefacto reciente y sin validacion externa.
- No se documentan sesgos, comportamiento multilingue ni limitaciones de resolucion maxima mas alla del ejemplo de 1024x1024.

## Enlaces
- Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-2.1-LayerExtract
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen-Image-2.1
- Dataset PrismLayersPro: https://www.modelscope.cn/datasets/artplus/PrismLayersPro
- Framework DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
