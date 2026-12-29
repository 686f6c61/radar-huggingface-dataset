# Lucasgitguy-co/Photo-Layer-1-MLX

## Resumen

Photo-Layer-1-MLX es la conversión a formato MLX del modelo Photo-Layer-1, desarrollado por el usuario Lucasgitguy-co. Se trata de una red de segmentación de imágenes especializada en matting (separación de primer plano y fondo) y descomposición en capas, orientada a ejecutarse en hardware de Apple mediante el framework MLX. El modelo resuelve el problema de extraer recortes con canal alfa y capas separadas a partir de fotografías RGB, devolviendo logits de matte, primer plano y fondo.

La relevancia de esta versión reside en que reproduce los 228 tensores del checkpoint original con valores idénticos (24 de ellos reordenados a ejes channels-last para convoluciones en MLX), lo que permite ejecutar el modelo de forma nativa en silicio de Apple sin depender de PyTorch. El repositorio ocupa 0,1 GB e incluye dos checkpoints entrenados (carpetas `local/` y `modal/`) junto con el runtime `photo_runtime.py`. La conversión también es compatible con los archivos GGUF del repositorio hermano, siempre que se instale el paquete `gguf`.

El modelo no es un modelo de lenguaje: no tiene parámetros totales publicados en la información disponible ni ventana de contexto en el sentido habitual. Su licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `image-segmentation`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para matting y descomposición de capas (detalles internos no disponibles) |
| Parámetros totales | no disponible (228 tensores en 2 archivos, tamaño del repo 0,1 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el ejemplo usa miniaturas de hasta 1024×1024) |
| Tipos de cuantización | no disponible (pesos en safetensors; se mencionan exportaciones GGUF en el repo hermano) |
| Idiomas soportados | no disponibles (no es un modelo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, channels-last en 24 tensores) y GGUF en el repo hermano |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una red completa implementada en MLX mediante la clase `PhotoLayers`, que acepta un tensor float32 con forma `[batch, height, width, 3]` en el rango 0..1 y devuelve tres salidas: logits de matte, primer plano y fondo. El matte se obtiene antes de aplicar sigmoide, y el ejemplo de la model card aplica `mx.sigmoid` sobre la salida de matte para construir el canal alfa. La arquitectura exacta (número y tipo de capas, mecanismos de atención o convolución) no se detalla en la información proporcionada.

El entrenamiento se describe como idéntico al del modelo original Photo-Layer-1, con dos checkpoints entrenados (`local/` y `modal/`). No se especifican el número de tokens ni la composición del dataset, ya que no es un modelo de lenguaje. La model card remite a la carpeta `training/` del repositorio de código para detalles de entrenamiento y fine-tuning, y a `calibration/README.md` para las calibraciones aplicables. La verificación realizada el 2026-12-08 confirma que los 228 tensores son idénticos valor a valor al checkpoint original en el commit `d5dd9cf`, con 24 tensores reordenados a channels-last.

## Capacidades

- Matting de imágenes: separa primer plano y fondo devolviendo logits de matte, primer plano y fondo.
- Generación de recortes con transparencia: combinando `sigmoid(matte)` con el primer plano se obtiene una imagen RGBA con fondo transparente.
- Descomposición en capas: la salida incluye explícitamente capa de primer plano y capa de fondo.
- Procesamiento por lotes: el runtime acepta tensores con dimensión de batch.
- Ejecución nativa en Apple Silicon mediante MLX.
- Compatibilidad con pesos GGUF a través del mismo runtime (requiere el paquete `gguf`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Recorte automático de producto para comercio electrónico: el modelo genera un PNG con fondo transparente a partir de una fotografía RGB, listo para catálogos y fichas de producto, aprovechando la salida directa de matte y primer plano.
- Edición fotográfica en aplicaciones de escritorio en Mac: al ejecutarse en MLX, puede integrarse en apps nativas de Apple Silicon para sustituir fondos sin enviar imágenes a la nube.
- Composición de capas en pipelines de diseño gráfico: la salida separada de primer plano y fondo permite recomponer escenas o aplicar efectos solo al sujeto.
- Preprocesado para modelos de visión posteriores: el matte sirve para aislar objetos antes de pasarlos a clasificadores o detectores, reduciendo ruido de fondo.
- Herramientas de vídeo fotograma a fotograma: procesando cada frame con el runtime MLX se pueden generar máscaras de sujeto para efectos de posproducción.
- Investigación en segmentación de imágenes: la verificación de identidad de pesos con el checkpoint original permite reproducir resultados del modelo PyTorch en un entorno MLX sin cambios numéricos.
- Automatización de fondos en aplicaciones de retrato: el ejemplo de la model card con miniaturas de hasta 1024×1024 muestra un flujo práctico para generar recortes de retrato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, al ser los pesos idénticos al checkpoint original, los resultados de la tarjeta de Photo-Layer-1 se aplican sin cambios a esta copia MLX, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo pequeño apto para memoria unificada de Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M); no se especifican modelos concretos.
- Consumer GPU: el runtime MLX está orientado a Apple Silicon; en GPU NVIDIA o AMD sería necesario usar el checkpoint PyTorch o GGUF del repo hermano con otro runtime.
- Opciones de despliegue: MLX (runtime `photo_runtime.py` incluido en el repo); los archivos GGUF se cargan con el mismo runtime instalando el paquete `gguf`. La model card advierte explícitamente de que llama.cpp no puede ejecutar esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Contexto/entrada | Notas |
|---|---|---|---|---|
| Photo-Layer-1-MLX | safetensors MLX | Apache 2.0 | Imágenes RGB (ejemplo hasta 1024×1024) | Versión MLX con pesos idénticos al original |
| Photo-Layer-1 | PyTorch (original) | Apache 2.0 | Imágenes RGB | Checkpoint de referencia, commit `d5dd9cf` |
| Photo-Layer-1-GGUF | GGUF | Apache 2.0 | Imágenes RGB | Requiere el runtime `photo_runtime.py` con paquete `gguf`; no ejecutable en llama.cpp |

No se dispone de información sobre otros modelos de matting comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que llama.cpp no puede ejecutar esta arquitectura; los GGUF solo funcionan con el runtime propio.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.
- El repositorio tiene solo 40 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los detalles de arquitectura, dataset de entrenamiento y métricas de calidad no están publicados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del repositorio de código asociado.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero no hay datos publicados sobre errores de segmentación en casos límite (cabello, transparencias, fondos complejos).

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/photo-layer-model
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
