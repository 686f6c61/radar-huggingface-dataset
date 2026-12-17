# fastforks/grounding-dino-tiny-fp16

## Resumen

Grounding DINO Tiny es un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary object detection) desarrollado por IDEA Research (Liu et al.) que combina un backbone de vision con un codificador de texto para localizar objetos descritos mediante lenguaje natural. La variante aqui documentada, `fastforks/grounding-dino-tiny-fp16`, es una conversion a precision FP16 realizada por el autor fastforks sin reentrenamiento, pensada para reducir el peso del checkpoint y facilitar el despliegue en inferencia CUDA FP16.

La conversion reduce el tamano del checkpoint de 689,36 MB a 564,20 MB manteniendo en FP32 los tensores sensibles a la precision (vectores, torre de texto y proyeccion de texto). El modelo base es el Grounding DINO Tiny oficial de IDEA-Research, con arquitectura transformer multimodal vision-lenguaje y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de imagen + encoder de texto + decoder de grounding) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (con tensores seleccionados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Grounding DINO es un detector de objetos de vocabulario abierto basado en transformer que fusiona caracteristicas de imagen y texto mediante atencion cruzada. El modelo combina un backbone de vision (Swin Transformer en la variante Tiny) con un codificador de texto tipo BERT y un decoder que predice cajas delimitadoras y puntuaciones de similitud con las frases de texto proporcionadas como prompt. Esta variante concreta es una conversion de precision realizada por fastforks sobre el checkpoint oficial `IDEA-Research/grounding-dino-tiny` (commit `a2bb814`), sin reentrenamiento ni cambios en los pesos mas alla de la conversion a FP16.

La conversion mantiene en FP32 los tensores `model.text_backbone.`, `model.text_projection.` y `bbox_embed.` para preservar la precision en las partes sensibles. Segun la model card, la validacion se realizo en una NVIDIA RTX 5060 Ti comparando los tensores materializados y las salidas de referencia entre el checkpoint original y el convertido en inferencia CUDA FP16, obteniendo resultados identicos en los modos "portable" (1032 tensores) y "kernels" (1068 tensores). El script de conversion y los metadatos estan disponibles en el repositorio del autor.

## Capacidades

- Deteccion de objetos de vocabulario abierto: localiza objetos descritos mediante texto libre, sin necesidad de clases predefinidas.
- Grounding de frases: asocia regiones de la imagen con frases o conceptos especificos proporcionados como prompt.
- Generacion de cajas delimitadoras con puntuaciones de confianza.
- Procesamiento conjunto de imagen y texto (multimodal vision-lenguaje).
- Inferencia en precision FP16 en GPU CUDA, con reduccion de huella de almacenamiento y memoria.
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades de agentes.

## Casos de uso

- Deteccion de objetos personalizada sin reentrenamiento: el modelo permite detectar categorias descritas en texto (por ejemplo, "casco de seguridad" o "senal de stop") sin necesidad de entrenar un detector especifico, lo que acelera prototipos y despliegues.
- Anotacion automatica de datasets: se puede usar para preetiquetar imagenes con cajas delimitadoras a partir de prompts textuales, reduciendo el trabajo manual en pipelines de etiquetado.
- Analisis de imagenes en comercio electronico: localizacion de productos o atributos descritos en texto dentro de fotografias de catalogo.
- Moderacion de contenido visual: deteccion de elementos especificos descritos mediante prompts en imagenes subidas por usuarios.
- Robotica y vision artificial: localizacion de objetos referidos por instrucciones en lenguaje natural para tareas de manipulacion o navegacion.
- Sistemas de busqueda visual: combinacion con indices de imagenes para recuperar y localizar regiones que coincidan con consultas textuales.
- Despliegue en entornos con recursos limitados: la version FP16 reduce el almacenamiento a 564,20 MB, adecuada para GPUs de consumo y entornos edge con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada en la model card es la equivalencia de salidas entre el checkpoint original y el convertido en inferencia CUDA FP16 sobre una RTX 5060 Ti, con 1032 tensores en modo portable y 1068 en modo kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint FP16 ocupa 564,20 MB en disco, por lo que la inferencia en FP16 requiere del orden de 1-2 GB de VRAM incluyendo activaciones, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validacion se realizo en una RTX 5060 Ti.
- Cabe en GPU de consumo: si, al ser un modelo Tiny en FP16.
- Opciones de despliegue: el modelo esta empaquetado para la libreria `fastforks`; la model card indica que una descarga CUDA FP16 selecciona automaticamente esta copia y que FastForks obtiene los archivos complementarios del repositorio original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/grounding-dino-tiny-fp16 | no disponible | no disponible | Apache-2.0 | Hugging Face (fastforks) |
| IDEA-Research/grounding-dino-tiny | no disponible | no disponible | Apache-2.0 | Hugging Face (oficial) |
| Grounding DINO Base (IDEA-Research) | no disponible | no disponible | Apache-2.0 | Hugging Face (oficial) |

La diferencia principal frente al checkpoint oficial es el formato FP16 y la reduccion de tamano (564,20 MB frente a 689,36 MB), manteniendo equivalencia de salidas segun la validacion del autor.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: hereda todas las limitaciones del Grounding DINO Tiny original.
- Los tensores de texto y proyeccion permanecen en FP32, por lo que la ganancia de memoria es parcial.
- Requiere la libreria `fastforks` y una version que liste este archivo en la model card; no es un checkpoint autonomo para frameworks estandar sin conversion.
- Los datos de entrenamiento del modelo base tienen terminos separados de la licencia Apache-2.0; no se redistribuyen imagenes ni anotaciones.
- Riesgo de alucinacion en detecciones: como detector de vocabulario abierto, puede producir cajas con falsos positivos ante prompts ambiguos.
- No se documentan sesgos especificos ni cobertura de idiomas en la informacion disponible.
- Para precision completa debe usarse el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/grounding-dino-tiny-fp16
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Repositorio Grounding DINO: https://github.com/IDEA-Research/GroundingDINO
- Script de conversion: https://github.com/kleinicke/fastforks/blob/41615d216a64c6692268d61e4db7f10fc5137f86/tools/convert_fp16.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
