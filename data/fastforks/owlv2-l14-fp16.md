# fastforks/owlv2-l14-fp16

## Resumen

`fastforks/owlv2-l14-fp16` es una conversión a precisión mixta FP16 del checkpoint `google/owlv2-large-patch14-ensemble`, el modelo de detección de objetos de vocabulario abierto (open-vocabulary object detection) desarrollado por Google DeepMind. No se ha reentrenado: FastForks ha transformado únicamente los pesos del checkpoint original para reducir su huella en disco y en memoria, manteniendo en FP32 los tensores sensibles a la precisión (cabezas de cajas, de clase, de objectness, proyecciones visuales y sesgos de caja) y almacenando en FP16 los embeddings de tokens de texto.

El modelo base OWLv2 es un transformer de visión-lenguaje que combina un encoder visual ViT-L/14 con un encoder de texto basado en CLIP y una arquitectura de detección tipo DETR, lo que le permite localizar objetos descritos mediante prompts de texto libre sin necesidad de un conjunto cerrado de clases. Esta conversión concreta está pensada para el runtime CUDA FP16 de FastForks y no incluye los ficheros complementarios del checkpoint original, que se descargan por separado.

Su relevancia práctica es acotada: se trata de un artefacto de distribución optimizado (de 1750,52 MB a 898,40 MB, un 48,7 % menos) para entornos donde el peso del checkpoint y el ancho de banda de descarga son críticos, validado en una NVIDIA RTX 5060 Ti con salidas idénticas a las del checkpoint fuente en modo CUDA FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión-lenguaje para detección open-vocabulary (ViT-L/14 + encoder de texto CLIP + cabezas de detección tipo DETR) |
| Parametros totales | no disponible (el modelo base es `owlv2-large-patch14-ensemble`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; la longitud de prompt de texto no se especifica en la información proporcionada) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precisión mixta) |
| Idiomas soportados | no disponible (los prompts de texto se procesan con el encoder de texto CLIP del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`owlv2-l14-fp16.safetensors`, 898,40 MB) |

## Arquitectura y entrenamiento

El checkpoint base `google/owlv2-large-patch14-ensemble` es un modelo de detección de objetos de vocabulario abierto de Google DeepMind. Combina un backbone visual ViT-L/14 con un encoder de texto derivado de CLIP y un decodificador de detección tipo DETR que produce cajas y puntuaciones de objectness condicionadas por las representaciones de texto. La variante "ensemble" del nombre del checkpoint indica que se agregan predicciones de varias cabezas o pasadas del modelo base.

Esta versión de FastForks no introduce ningún cambio arquitectónico ni de entrenamiento: es una conversión de precisión. Según la model card, los vectores y los tensores sensibles a la precisión (`box_head.`, `class_head.`, `objectness_head.`, `owlv2.visual_projection.`, `box_bias`) permanecen en FP32, mientras que los embeddings de tokens de texto se almacenan en FP16 porque el runner CUDA los convierte antes de usarlos. La conversión se realizó con el script `convert_fp16.py` del repositorio FastForks y el SHA-256 esperado del fichero resultante es `87c992cf94f3228a1180f1519f8eac2ef0d4faaa41695aa484049207a2ffbd5f`.

La validación reportada por el autor se hizo en una NVIDIA RTX 5060 Ti: tanto en modo `portable` como en modo `kernels`, con 519 tensores y 1 llamada de referencia, se obtuvieron tensores materializados del runner e salidas de referencia idénticos al cargar el checkpoint fuente y el convertido para inferencia CUDA FP16.

## Capacidades

- Detección de objetos de vocabulario abierto: localiza instancias descritas mediante prompts de texto libre, sin un conjunto fijo de clases predefinido.
- Localización con cajas delimitadoras y puntuaciones de objectness y de clase por instancia.
- Procesamiento de prompts de texto mediante el encoder de texto CLIP del modelo base.
- Inferencia en CUDA FP16 con el runtime FastForks (modos `portable` y `kernels`).
- No se documentan en la información disponible capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa ni audio: el modelo es exclusivamente de detección visual.

## Casos de uso

- Detección de objetos con clases definidas en tiempo de ejecución: en lugar de reentrenar un detector cerrado, se envían prompts de texto con las categorías de interés (por ejemplo, "casco", "chaleco reflectante") y el modelo devuelve cajas y puntuaciones, lo que permite adaptar el catálogo sin tocar los pesos.
- Moderación de contenido visual: se consultan prompts con categorías de contenido no deseado y se usan las puntuaciones de objectness como señal de filtrado previo en pipelines de revisión de imágenes.
- Análisis de inventario y estanterías en retail: detección de productos mediante prompts textuales sobre imágenes de cámara, aprovechando la naturaleza open-vocabulary para cubrir referencias nuevas sin reentrenamiento.
- Etiquetado asistido de datasets: generación automática de cajas candidatas para acelerar la anotación humana en proyectos de visión por computador, con revisión posterior.
- Búsqueda visual por descripción: indexación de imágenes mediante detecciones condicionadas por texto para recuperar imágenes que contengan objetos descritos en lenguaje natural.
- Despliegue en entornos con restricciones de almacenamiento o ancho de banda: el checkpoint reducido a 898,40 MB frente a los 1750,52 MB del original facilita la distribución en nodos edge o contenedores con cuotas de imagen ajustadas, siempre que se use el runtime FastForks que lista este fichero.
- Reproducción de pipelines de detección existentes: al validarse salidas idénticas a las del checkpoint fuente en CUDA FP16, puede sustituir al original en inferencia FP16 sin cambios en los resultados esperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada por el autor es de equivalencia numérica frente al checkpoint fuente en CUDA FP16 (519 tensores, 1 llamada de referencia, modos `portable` y `kernels`, salidas idénticas), no de precisión de detección sobre conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 898,40 MB en FP16, por lo que el modelo cabe holgadamente en GPUs consumer de 8 GB o más una vez sumados activaciones y ficheros complementarios.
- GPU recomendadas: el autor valida en una NVIDIA RTX 5060 Ti; por tamaño del checkpoint es viable en GPUs consumer con soporte CUDA FP16 (RTX 3060, 4060, 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema de capacidad.
- Cabe en GPU consumer: sí, el checkpoint convertido pesa menos de 1 GB.
- Opciones de despliegue: runtime FastForks con backend CUDA FP16 (modos `portable` y `kernels`); la model card indica que se debe usar una versión de FastForks que liste este fichero y que los ficheros complementarios del checkpoint original se descargan por separado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/owlv2-l14-fp16` (esta ficha) | no disponible | no disponible | equivalencia numérica con el checkpoint fuente en CUDA FP16; sin benchmarks de detección publicados | Apache-2.0 | Hugging Face, runtime FastForks |
| `google/owlv2-large-patch14-ensemble` | no disponible | no disponible | referencia del anterior; sin benchmarks en la información disponible | Apache-2.0 | Hugging Face, checkpoint de 1750,52 MB |
| Alternativas de detección open-vocabulary (p. ej. Grounding DINO, GLIP) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al checkpoint fuente: misma arquitectura y mismas salidas en CUDA FP16, con un tamaño de 898,40 MB frente a 1750,52 MB. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del checkpoint base `google/owlv2-large-patch14-ensemble`, cuya model card original es la referencia para uso previsto, evaluación y limitaciones.
- La conversión está optimizada para el runner CUDA FP16 de FastForks; no se garantiza su funcionamiento en otros runtimes que esperen el formato o la precisión del checkpoint original.
- Los ficheros complementarios del checkpoint original no están incluidos y se descargan por separado; el `config.json` de conversión lista sus URLs fijadas y hashes.
- Para precisión completa debe usarse el checkpoint original.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un detector, los errores se manifiestan como detecciones falsas o cajas imprecisas, no como texto inventado.
- Idiomas soportados: no disponibles; el comportamiento multilingüe de los prompts depende del encoder de texto CLIP del modelo base y no está documentado aquí.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería declarada es `fastforks`, lo que implica dependencia de ese ecosistema.
- No se han publicado benchmarks de precisión de detección para esta conversión; la validación se limita a equivalencia numérica en una única GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/owlv2-l14-fp16
- Modelo base: https://huggingface.co/google/owlv2-large-patch14-ensemble
- Model card del modelo base: https://huggingface.co/google/owlv2-large-patch14-ensemble/blob/95e26936e865f87db1742128404b3c035d47d89d/README.md
- Checkpoint fuente: https://huggingface.co/google/owlv2-large-patch14-ensemble/resolve/95e26936e865f87db1742128404b3c035d47d89d/model.safetensors
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/41615d216a64c6692268d61e4db7f10fc5137f86/tools/convert_fp16.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
