# Lucasgitguy-co/Photo-Layer-2-GGUF

## Resumen

Photo-Layer-2-GGUF es la version en formato GGUF de Photo-Layer-2, un modelo de segmentacion de imagenes orientado a matting y descomposicion en capas (separacion de primer plano y fondo a partir de una imagen RGB). Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de extraer una mascara alfa (matte) y una capa de primer plano limpia de una fotografia, una tarea clasica en edicion de imagen, generacion de recortes y pipelines de composicion.

La relevancia de esta variante concreta es que empaqueta los pesos originales en contenedores GGUF (dos ficheros, 240 tensores en total) manteniendo identidad valor a valor con el checkpoint original en PyTorch, lo que permite reutilizar el mismo runtime de inferencia sin reentrenar. El repositorio ocupa aproximadamente 0,1 GB. No se dispone de datos sobre arquitectura interna, numero de parametros ni longitud de contexto en la informacion proporcionada; el modelo no es un modelo de lenguaje y no procesa texto.

Es importante senalar que, aunque los ficheros usan el contenedor GGUF, el autor indica explicitamente que llama.cpp no puede ejecutar esta arquitectura: la inferencia requiere el runtime propio `photo_runtime.py` en MLX junto con el paquete `gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de segmentacion/matting de imagen; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | GGUF (dos ficheros, 240 tensores); no se detallan niveles de cuantizacion |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor); checkpoint original en PyTorch y variante MLX disponibles en repos separados |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (tipo de backbone, capas, mecanismos de atencion o convolucion). Lo que si se documenta es la interfaz de ejecucion: `PhotoLayers(path)(rgb)` recibe un array MLX de tipo float32 con forma `[batch, height, width, 3]` en el rango 0..1 y devuelve tres salidas: logits del matte, primer plano (foreground) y fondo (background). El matte se convierte en mascara alfa aplicando una sigmoide, y el primer plano se combina con esa alfa para generar un PNG RGBA con fondo transparente.

Respecto al entrenamiento, el repositorio incluye una carpeta `training/` que explica como se entreno el modelo y como hacer fine-tuning, y una carpeta `calibration/` con instrucciones de calibracion, pero los detalles concretos (numero de imagenes, composicion del dataset, si hubo tecnicas de refinamiento) no estan disponibles en la informacion proporcionada. Se mencionan dos checkpoints entrenados en las carpetas `local/` y `modal/`. La verificacion publicada el 2026-12-08 confirma que los 240 tensores de los dos ficheros GGUF son identicos, valor a valor, al checkpoint original de Photo-Layer-2 en el commit `55569ec`, por lo que el comportamiento numerico es el mismo que el del modelo base.

## Capacidades

- Matting de imagen: genera una mascara alfa (matte) a partir de una imagen RGB, devuelta como logits antes de la sigmoide.
- Descomposicion en capas: produce simultaneamente una capa de primer plano (foreground) y una capa de fondo (background).
- Segmentacion de imagenes: la etiqueta de pipeline es `image-segmentation`.
- Generacion de recortes con transparencia: combinando foreground y sigmoide del matte se obtiene un PNG RGBA listo para composicion.
- Entrada flexible en resolucion: el ejemplo de la model card redimensiona la imagen a un maximo de 1024x1024, lo que sugiere soporte para distintas resoluciones de entrada.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Recorte automatico de productos para comercio electronico: el modelo separa el objeto del fondo y devuelve un PNG con transparencia, util para catalogos y fichas de producto donde se necesita fondo blanco o transparente de forma consistente.
- Edicion fotografica y retoque: el matte permite aplicar ajustes de color, desenfoque o reemplazo de fondo solo sobre el primer plano, manteniendo el fondo intacto, sin mascaras manuales.
- Composicion y montaje creativo: al obtener foreground y background por separado, se pueden recombinar capas con nuevos fondos, sombras o efectos en herramientas de diseno.
- Pipeline de generacion de avatares o retratos: extraer la persona del fondo para integrarla en plantillas, marcos o escenas virtuales de forma automatizada.
- Preprocesado para modelos de vision posteriores: la mascara alfa y las capas separadas sirven como entrada limpia para clasificadores, detectores o modelos generativos que se benefician de un primer plano aislado.
- Procesamiento por lotes en local en equipos Apple Silicon: al ejecutarse con MLX y pesos GGUF de ~0,1 GB, es viable procesar carpetas de imagenes en un Mac sin depender de servicios en la nube.
- Herramientas de accesibilidad o documentacion: aislar figuras de fotografias para ilustraciones, diagramas o material divulgativo con fondos uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, al ser los pesos identicos valor a valor al checkpoint original de Photo-Layer-2, los resultados de la tarjeta de Photo-Layer-2 aplican sin cambios a esta copia GGUF, pero no se incluyen cifras concretas (como metricas de matting tipo SAD, MSE o IoU) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, lo que sugiere un modelo pequeno que cabe holgadamente en memoria de cualquier GPU moderna o en memoria unificada de Apple Silicon.
- GPU recomendadas: no se especifican; el runtime documentado es MLX, orientado a Apple Silicon (chips M1/M2/M3/M4). No hay datos de ejecucion en GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma con cifras de VRAM.
- Opciones de despliegue: runtime propio `photo_runtime.py` en MLX con el paquete `gguf` y `pillow`; llama.cpp no puede ejecutar esta arquitectura segun el autor. Existe tambien una variante MLX en repositorio separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de matting o segmentacion con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- llama.cpp no es compatible con esta arquitectura: los ficheros GGUF solo se cargan a traves del runtime MLX incluido en el repositorio, lo que limita el despliegue a entornos con MLX y el paquete `gguf`.
- Dependencia de un runtime propio y poco estandar: `photo_runtime.py` debe importarse desde la carpeta descargada, lo que anade friccion de integracion en produccion.
- Documentacion tecnica escasa: no se detallan arquitectura, numero de parametros, datos de entrenamiento ni metricas de calidad en la informacion disponible.
- Riesgo de artefactos en bordes y mattes: como en cualquier modelo de matting, los contornos finos (pelo, transparencias, objetos semitransparentes) pueden requerir revision manual; no hay datos publicados que cuantifiquen este comportamiento.
- Entrada limitada a RGB: no se documenta soporte de canales alfa de entrada ni de otras modalidades.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; conviene conservar el fichero de licencia y las notas de atribucion al redistribuir.
- Modelo con muy poca traccion (409 descargas, 0 likes en el momento de la consulta): menor probabilidad de soporte comunitario o mantenimiento continuado.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse para tareas de texto, agentes o razonamiento.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Modelo original (PyTorch): https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/photo-layer-2
- Scripts de verificacion de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
