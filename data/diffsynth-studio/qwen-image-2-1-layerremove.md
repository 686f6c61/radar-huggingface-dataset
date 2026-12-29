# DiffSynth-Studio/Qwen-Image-2.1-LayerRemove

## Resumen

Qwen-Image-2.1-LayerRemove es un LoRA de edicion de imagen desarrollado por DiffSynth-Studio sobre el modelo base Qwen/Qwen-Image-2.1. Su funcion especifica es eliminar elementos concretos de una imagen: el usuario aporta una imagen original y una segunda imagen de referencia que indica que objeto o region eliminar, y el modelo devuelve la imagen original sin ese elemento. Ademas, las capas eliminadas se guardan como imagenes con fondo transparente, lo que facilita flujos de edicion por capas.

El adaptador se entreno con el framework DiffSynth-Studio sobre el dataset PrismLayersPro durante 60.000 pasos, empleando 8 ZW810 PPUs como recursos de computo. El repo pesa 0,2 GB y los metadatos del Hub reportan 83.886.080 parametros en los pesos, coherente con un adaptador LoRA de un modelo de difusion, no con un modelo independiente.

Su relevancia practica es acotada pero util: evita montar un pipeline propio de segmentacion mas inpainting, porque el LoRA permite eliminar por referencia visual sin generar mascara manual, y ademas devuelve la capa extraida con transparencia, algo que no suelen dar los modelos generalistas de edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Qwen-Image-2.1 (transformer de difusion mas text encoder y VAE) |
| Parametros totales | 83.886.080 en los pesos del adaptador (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el codigo de ejemplo usa bfloat16 con offload a disco |
| Idiomas soportados | No disponibles; los prompts del ejemplo estan en ingles |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo publicado no es una red completa, sino un adaptador LoRA pensado para cargarse sobre el modelo base Qwen/Qwen-Image-2.1. Segun el codigo de inferencia, el pipeline `QwenImage21Pipeline` carga tres componentes del modelo base: el transformer de difusion (`transformer/diffusion_pytorch_model*.safetensors`), el text encoder (`text_encoder/model*.safetensors`) y el VAE (`vae/diffusion_pytorch_model*.safetensors`), ademas del processor. El LoRA se inyecta en el transformer mediante `pipe.load_lora(pipe.dit, ...)`, con soporte de carga en caliente (`enable_lora_hot_loading`). No se detalla en la informacion disponible el tipo exacto de atencion, el numero de bloques ni la dimension de los rangos LoRA.

El entrenamiento se realizo con DiffSynth-Studio sobre el dataset PrismLayersPro y consta de 60.000 pasos usando 8 ZW810 PPUs. El dataset, por el nombre y por los ejemplos de la model card, aporta pares de imagen original con su capa a eliminar y la imagen resultante sin esa capa. No se documentoinformacion sobre metodos de alineacion (RLHF, DPO), composicion detallada del dataset ni recetas de optimizacion.

## Capacidades

- Eliminacion de elementos por referencia visual: recibe dos imagenes (`edit_image=[imagen_original, imagen_de_capa]`) y un prompt del tipo "Remove the object from Figure 2 in Figure 1", y devuelve la imagen original sin el objeto indicado.
- Extraccion de capas con fondo transparente: los ejemplos de la model card muestran capas de una chica con alas, solo las alas, la chica y un sombrero, que pueden reutilizarse en flujos de edicion o composicion.
- Edicion guiada por prompt en ingles: los prompts de ejemplo estan en ingles y referencia las dos figuras por posicion ("Figure 1", "Figure 2"); no hay evidencia de soporte multilingue.
- Integracion con el pipeline Qwen-Image-2.1: comparte text encoder, VAE y transformer del modelo base, por lo que hereda las capacidades de generacion y edicion de este.
- Compatibilidad con carga y descarga dinamica de LoRA (`load_lora`, `clear_lora`), lo que permite alternar este adaptador con otros sobre el mismo pipeline.
- No se documenta soporte de tool calling, agentes, vision adicional, audio ni razonamiento multi-paso: es un modelo de difusion, no un LLM.

## Casos de uso

- Edicion de fotografia de producto: se marca el producto o un elemento del fondo en una imagen de referencia y el modelo devuelve la escena limpia, util para catalogos y retoque sin mascara manual.
- Composicion por capas en diseno grafico: al obtener capas con fondo transparente, el disenador puede reordenar o reutilizar objetos extraidos en otro lienzo, algo que el propio ejemplo del sombrero y las alas ilustra.
- Limpieza de imagenes de usuario en aplicaciones de edicion tipo "borrar objeto": el flujo de dos imagenes resulta natural para una UI donde el usuario recorta el objeto que desea eliminar.
- Generacion de fondos limpios para mockups: se elimina el sujeto principal de una imagen para obtener un fondo reutilizable con el mismo encuadre e iluminacion.
- Reciclado de assets en pipeline de marketing: al aislar y eliminar figuras de una pieza grafica, se pueden reutilizar los elementos restantes en variantes de formato o idioma.
- Prototipado rapido de variantes de escena: combinado con el modelo base, el LoRA permite crear una version sin objeto y comparar con la original para iterar sobre composicion.
- Integracion en pipelines de datos: como LoRA ligero (83,9 M de parametros en el adaptador, 0,2 GB), puede cargarse y descargarse en servidor con `load_lora`/`clear_lora` sin recargar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de ejemplos cualitativos (cuatro pares de entrada y salida) sin metricas numericas como FID, PSNR, SSIM o LPIPS.

## Requisitos de hardware

- No se publica VRAM especifica para el LoRA; el coste dominante es el modelo base Qwen-Image-2.1 (transformer, text encoder y VAE).
- El codigo de ejemplo configura `offload_dtype`/`offload_device` a disco (`"disk"`) y `onload_dtype` a disco, con `preparing_dtype` y `computation_dtype` en bfloat16 sobre CUDA, y limita con `vram_limit` a la VRAM libre menos 0,5 GB. Esto indica que el autor asume ejecucion con memoria limitada y descarga progresiva desde disco.
- GPU recomendadas: no disponibles en la model card; no se mencionan A100, H100 ni RTX 4090.
- Ejecucion en GPU de consumo: no confirmada con datos numericos; el diseno con offload a disco sugiere que es posible en GPUs modestas, pero el modelo base no permite estimar un minimo con la informacion dada.
- Opciones de despliegue: DiffSynth-Studio (`pip install -e .` desde el repo de modelscope), con `QwenImage21Pipeline`. No se indican soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. El ejemplo usa resolucion 1024x1024 y `seed=0`, sin tiempos reportados.
- Recursos de entrenamiento documentados (no de inferencia): 8 ZW810 PPUs y 60.000 pasos.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones de modelos competidores en la informacion proporcionada que permitan una comparacion cuantitativa fiable. Como referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-LayerRemove | LoRA de edicion de imagen | 83.886.080 (adaptador) | No disponible | other | Hugging Face y ModelScope (dataset) |
| Qwen/Qwen-Image-2.1 | Modelo de difusion base | No disponible | No disponible | No disponible | Hugging Face / ModelScope |
| Alternativas de inpainting o eliminacion de objetos | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con el propio modelo base, del que este LoRA es un fine-tune especializado en eliminar capas mediante dos imagenes de entrada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos de uso comercial ni las restricciones; hay que consultar la licencia del modelo base Qwen/Qwen-Image-2.1 antes de uso en produccion.
- La funcionalidad esta limitada a eliminacion y extraccion de elementos; no se documentan capacidades de generacion desde cero ni de edicion que no impliquen borrar una region.
- Los prompts de ejemplo son en ingles y siguen un formato muy concreto ("Remove the object from Figure 2 in Figure 1"); no hay evidencia de robustez con prompts en espanol ni con descripciones abiertas.
- Riesgo de artefactos o de borrado incompleto: el objeto lo identifica una imagen de referencia, y si la referencia no coincide con precision con el objeto de la original, el resultado puede afectar regiones adyacentes o dejar restos. No hay metricas publicadas que cuantifiquen esta tasa de fallo.
- No se documentan sesgos, filtros de contenido ni comportamiento con imagenes sensibles.
- Con 0 descargas y 0 likes en el Hub y una actualizacion del mismo dia de creacion, el modelo tiene nulo rodaje comunitario: no hay informes independientes de calidad ni issues conocidos.
- La model card contiene erratas y una columna mal etiquetada ("Imput Image 2"), lo que sugiere documentacion poco revisada; conviene validar el pipeline con casos propios antes de integrarlo.
- Depende completamente de DiffSynth-Studio y de ModelScope para descargar el modelo base, el LoRA y los assets de ejemplo; el codigo usa `snapshot_download` de `modelscope`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-2.1-LayerRemove
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen-Image-2.1
- Dataset de entrenamiento (PrismLayersPro): https://www.modelscope.cn/datasets/artplus/PrismLayersPro
- Framework DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
