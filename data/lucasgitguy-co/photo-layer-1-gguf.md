# Lucasgitguy-co/Photo-Layer-1-GGUF

## Resumen

Photo-Layer-1-GGUF es la versión en formato GGUF de Photo-Layer-1, un modelo de segmentación de imagen orientado a matting y descomposición en capas (imagen de primer plano, fondo y máscara de opacidad). Lo desarrolla el usuario Lucasgitguy-co y se publica bajo licencia Apache 2.0 con pipeline `image-segmentation`.

El modelo no es un modelo de lenguaje: es una red de visión que recibe una imagen RGB normalizada (float32, rango 0-1) y devuelve logits de matte, primer plano y fondo. La model card indica que la arquitectura no puede ejecutarse en llama.cpp y que la inferencia se realiza mediante un runtime propio en MLX (`photo_runtime.py`), cargando los ficheros GGUF con el paquete `gguf`.

Su relevancia radica en que ofrece una alternativa ligera y portable (el repositorio ocupa 0,1 GB) para tareas de recorte y separación de capas en local, con pesos verificados tensorialmente idénticos al checkpoint original de Photo-Layer-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de visión para matting y descomposición en capas; no compatible con llama.cpp) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | GGUF (ficheros en `local/` y `modal/`; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (228 tensores en 2 ficheros), con runtime MLX en Python |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Se sabe que el modelo produce tres salidas: logits de matte (antes de aplicar sigmoide), primer plano y fondo, a partir de una entrada RGB en formato `[batch, height, width, 3]` con valores en 0..1. El runtime de referencia está implementado en MLX (`PhotoLayers(path)(rgb)`), y los ficheros GGUF se cargan a través del mismo runtime usando el paquete `gguf`.

El repositorio incluye dos checkpoints entrenados (`local/` y `modal/`), scripts de entrenamiento y evaluación en el repositorio de GitHub del autor, además de documentación de calibración (`calibration/README.md`) y de fine-tuning (`training/`). No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Matting de imagen: genera una máscara de opacidad (matte) a partir de una imagen RGB.
- Descomposición en capas: devuelve primer plano y fondo separados, permitiendo guardar recortes con fondo transparente en RGBA.
- Segmentación de imagen como pipeline principal (`image-segmentation`).
- Entrada de imagen RGB normalizada en float32 (rango 0-1), con redimensionado sugerido a un máximo de 1024x1024 píxeles.
- Ejecución local mediante runtime MLX en Python, con carga de pesos GGUF.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Recorte automático de producto en e-commerce: el modelo separa el objeto del fondo y devuelve un PNG con transparencia, útil para generar fichas de catálogo de forma masiva sin intervención manual.
- Edición fotográfica y composición: la salida de primer plano y fondo permite recolocar sujetos sobre nuevos fondos o aplicar retoques selectivos por capa.
- Generación de miniaturas y avatares: al redimensionar la imagen a 1024x1024 y aplicar el matte, se obtienen recortes limpios para perfiles y tarjetas sociales.
- Preprocesado para pipelines de visión por computador: la máscara de matte puede alimentar etapas posteriores de detección, clasificación o reemplazo de fondo en flujos automatizados.
- Sustitución de fondo en vídeo o fotografía de estudio: procesando fotogramas individuales con el runtime MLX se obtiene una capa alfa utilizable en herramientas de composición.
- Prototipado en local en equipos Apple Silicon: al ejecutarse con MLX y pesar 0,1 GB, permite experimentar con matting sin depender de servicios en la nube.
- Verificación de integridad de pesos: el repositorio incluye scripts (`verify_container.py`, `verify_pair.py`) para comprobar que los tensores GGUF coinciden con el checkpoint original, útil en auditorías de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, al ser los 228 tensores idénticos valor a valor al checkpoint original de Photo-Layer-1 (commit `d5dd9cf`), los resultados de la tarjeta de Photo-Layer-1 aplican sin cambios a esta copia GGUF, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo pequeño, pero no se confirma el tamaño de los pesos ni el consumo en inferencia.
- GPU recomendadas: no disponible. El runtime de referencia es MLX, orientado a Apple Silicon (chips M1/M2/M3/M4).
- Compatibilidad con GPU consumer: no confirmada; el flujo documentado depende de MLX y del paquete `gguf` en Python.
- Opciones de despliegue: runtime propio `photo_runtime.py` sobre MLX; llama.cpp no puede ejecutar esta arquitectura según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con alternativas de matting (por ejemplo, modelos tipo U2-Net o BackgroundMattingV2) dentro de la información proporcionada. Los datos disponibles se limitan a las variantes del propio modelo:

| Modelo | Formato | Repositorio | Licencia |
|---|---|---|---|
| Photo-Layer-1 | Original (PyTorch) | Lucasgitguy-co/Photo-Layer-1 | Apache 2.0 |
| Photo-Layer-1-GGUF | GGUF | Lucasgitguy-co/Photo-Layer-1-GGUF | Apache 2.0 |
| Photo-Layer-1-MLX | MLX | Lucasgitguy-co/Photo-Layer-1-MLX | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- La arquitectura no es compatible con llama.cpp, lo que restringe las opciones de despliegue a runtimes específicos (MLX en el flujo documentado).
- La documentación no detalla el número de parámetros, los niveles de cuantización GGUF ni los requisitos de memoria, lo que dificulta planificar el despliegue en producción.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- No se han publicado métricas de calidad (IoU, SAD, MSE) en la información disponible, por lo que no es posible evaluar su precisión frente a alternativas.
- El modelo tiene pocas descargas (287) y ningún like, lo que indica una adopción muy limitada y poca validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los checkpoints incluidos (`local/` y `modal/`).
- El procesado está pensado para imágenes redimensionadas a 1024x1024; imágenes de mayor resolución requerirán redimensionado previo con posible pérdida de detalle en bordes finos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-model
- Scripts de verificación de pesos: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
