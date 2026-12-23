# Lucasgitguy-co/Photo-Layer-2-MLX

## Resumen

Photo-Layer-2-MLX es la conversión al framework MLX (Apple Silicon) del modelo Photo-Layer-2, una red neuronal de segmentación de imágenes especializada en *matting* y descomposición en capas (foreground, background y máscara alfa). Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 0,1 GB e incluye dos checkpoints entrenados (`local/` y `modal/`) junto con un runtime en Python (`photo_runtime.py`) que ejecuta la red completa en MLX.

El modelo resuelve un problema clásico de visión por computador: separar el sujeto principal del fondo en fotografías para generar recortes con transparencia, sin necesidad de segmentación manual. Su relevancia radica en que ofrece una implementación nativa para el ecosistema MLX de Apple, lo que permite ejecutar la inferencia en hardware Apple Silicon (M1/M2/M3/M4) sin depender de PyTorch ni de CUDA, algo poco habitual en modelos de matting.

La información pública es limitada: no se especifican parámetros totales, longitud de contexto (no aplica, es un modelo de visión), idiomas ni datos de entrenamiento detallados. El autor verifica que los 240 tensores del repositorio son idénticos, valor a valor, al checkpoint original en PyTorch, por lo que los resultados del modelo base son aplicables sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación de imágenes (detalles de capas no disponibles; se mencionan convoluciones con formato channels-last para MLX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen hasta 1024x1024 en el ejemplo) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors en float32 y ficheros GGUF) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento

La arquitectura concreta no está descrita en la información disponible. La model card indica que `photo_runtime.py` ejecuta la red completa en MLX y que la salida de `PhotoLayers(path)(rgb)` son tres tensores: logits de matte, foreground y background. Se menciona que 28 de los 240 tensores están almacenados en un orden de ejes distinto (convoluciones channels-last) para adaptarse a MLX, lo que sugiere una red predominantemente convolucional.

No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (poco habitual en modelos de segmentación). El repositorio incluye una carpeta `training/` que explica cómo se entrenó el modelo y cómo hacer fine-tuning, y una carpeta `calibration/` con instrucciones de calibración. El autor señala que los pesos son idénticos a los del modelo original Photo-Layer-2 en el commit `55569ec`, por lo que el entrenamiento es el mismo que el del modelo base.

## Capacidades

- Segmentación de imágenes y *matting*: genera una máscara alfa (matte) que separa el sujeto del fondo.
- Descomposición en capas: devuelve explícitamente foreground y background además del matte.
- Generación de recortes con fondo transparente: el ejemplo de la model card produce un PNG RGBA a partir de una fotografía.
- Inferencia en Apple Silicon mediante MLX, con arrays float32 en rango 0..1 y forma `[batch, height, width, 3]`.
- Carga de pesos GGUF a través del mismo runtime (requiere el paquete `gguf`).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe ni vision-language.

## Casos de uso

- Recorte automático de producto para e-commerce: el modelo separa el artículo del fondo y devuelve un PNG con transparencia, listo para catálogos y fichas de producto, sin intervención manual.
- Edición fotográfica y composición: al obtener foreground y background por separado, un editor puede recolocar el sujeto sobre un fondo nuevo o aplicar efectos solo al fondo.
- Eliminación de fondo en aplicaciones móviles o de escritorio en macOS: al ejecutarse en MLX, puede integrarse en apps nativas de Apple Silicon sin GPU dedicada.
- Procesamiento por lotes de retratos o fotos de perfil: el runtime acepta tensores con dimensión de batch, lo que permite procesar varias imágenes en una sola llamada.
- Creación de assets para diseño gráfico y publicidad: generación de capas separadas para animaciones o composiciones en herramientas de diseño.
- Preprocesado en pipelines de visión por computador: usar el matte como máscara previa para tareas posteriores como clasificación, detección o reemplazo de fondo.
- Prototipado e investigación en segmentación: el repositorio incluye scripts de entrenamiento y calibración que permiten hacer fine-tuning sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, al ser los pesos idénticos al modelo original Photo-Layer-2, los resultados de la card de ese modelo son aplicables a esta copia MLX, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) al usar MLX. No se documenta soporte para GPUs NVIDIA o AMD.
- Cabe en consumer GPU: sí, en el sentido de que está diseñado para Apple Silicon de consumo; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: runtime propio `photo_runtime.py` sobre MLX; carga de GGUF mediante el paquete `gguf`. La model card advierte explícitamente de que llama.cpp no puede ejecutar esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-2-MLX | Matting / segmentación | MLX (safetensors) y GGUF | Apache 2.0 | Hugging Face |
| Photo-Layer-2 | Matting / segmentación | PyTorch (original) | Apache 2.0 | Hugging Face |
| Photo-Layer-2-GGUF | Matting / segmentación | GGUF | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de matting en la información proporcionada.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay datos de parámetros, arquitectura detallada, dataset de entrenamiento ni métricas de calidad.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí puede haber errores de segmentación en imágenes complejas (pelos, transparencias, fondos similares al sujeto); no se documenta su comportamiento en esos casos.
- La model card advierte de que llama.cpp no puede ejecutar esta arquitectura, lo que limita las opciones de despliegue fuera del runtime MLX propio.
- El uso de GGUF requiere instalar el paquete `gguf` adicional.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y del código del repositorio de GitHub asociado.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se especifican limitaciones de resolución de entrada más allá del ejemplo con `thumbnail((1024, 1024))`.

## Enlaces

- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/photo-layer-2
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
