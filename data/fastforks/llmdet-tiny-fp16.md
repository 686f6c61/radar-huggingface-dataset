# fastforks/llmdet-tiny-fp16

## Resumen

`fastforks/llmdet-tiny-fp16` es una conversión a FP16 del checkpoint `iSEE-Laboratory/llmdet_tiny`, un modelo de detección de objetos con grounding por texto (open-vocabulary detection) desarrollado por iSEE Laboratory y derivado de MM-Grounding-DINO. No es un modelo de lenguaje generativo: es un detector visual que localiza objetos en imágenes a partir de descripciones textuales, por lo que su uso se orienta a visión por computador y no a generación de texto.

La conversión la ha realizado el usuario `fastforks` el 17 de diciembre de 2026 sin reentrenamiento: se ha reducido la precisión de los tensores seleccionados a FP16 manteniendo en FP32 los vectores y los tensores sensibles a la precisión (torres de texto y proyección de texto). El resultado reduce el tamaño del checkpoint de 692,02 MB a 565,54 MB, lo que facilita la descarga y el almacenamiento en despliegues de inferencia con CUDA FP16.

Su relevancia es práctica: permite ejecutar el detector original con menor huella de disco y memoria manteniendo, según la validación del autor, salidas de referencia idénticas a las del checkpoint fuente en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector visual basado en MM-Grounding-DINO (transformer de grounding visual-textual, derivado de Grounding DINO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (checkpoint convertido); tensores de texto y proyección de texto en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (565,54 MB) |

## Arquitectura y entrenamiento

El modelo base `llmdet_tiny` es un detector de objetos con grounding textual desarrollado por iSEE Laboratory (Fu et al.), fine-tuneado a partir de MM-Grounding-DINO, que a su vez deriva de la familia Grounding DINO de OpenMMLab. La arquitectura combina un backbone visual con un codificador de texto y un módulo de fusión multimodal que permite localizar regiones de la imagen correspondientes a consultas en lenguaje natural (detección open-vocabulary).

Esta versión concreta no ha sido reentrenada: es una conversión de precisión realizada por `fastforks` el 17 de diciembre de 2026. Se han pasado a FP16 los tensores seleccionados y se han mantenido en FP32 los vectores y los tensores sensibles a la precisión (`model.text_backbone.`, `model.text_projection.`, `bbox_embed.`). El script de conversión (`convert_fp16.py`) está publicado en el repositorio de FastForks bajo Apache-2.0, y el `config.json` de la conversión incluye las URL fijadas y los hashes SHA-256 de los ficheros complementarios originales.

## Capacidades

- Detección de objetos open-vocabulary: localiza en imágenes las regiones correspondientes a consultas textuales arbitrarias.
- Grounding visual-textual: asocia cajas delimitadoras (bounding boxes) con descripciones en lenguaje natural.
- Inferencia en precisión mixta FP16/FP32 compatible con CUDA.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento conversacional ni soporta tool calling.
- No dispone de modo thinking, visión generativa, audio ni capacidades multimodales más allá de la detección visual con prompting textual.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Detección open-vocabulary en pipelines de visión: usar el modelo para localizar objetos descritos por texto sin reentrenar, aprovechando que el checkpoint FP16 ocupa 565,54 MB y cabe en GPUs de consumo.
- Anotación automática de datasets: generar cajas delimitadoras preliminares sobre imágenes para acelerar el etiquetado humano en proyectos de visión por computador.
- Búsqueda visual por descripción: integrar el detector en un sistema que, dada una consulta textual, devuelva las regiones de la imagen que coinciden con esa descripción.
- Despliegue en edge o en equipos con VRAM limitada: la reducción de tamaño frente al checkpoint original (692,02 MB a 565,54 MB) facilita empaquetar el modelo en contenedores o dispositivos con almacenamiento restringido.
- Prototipado de sistemas de robótica o automatización industrial: localizar piezas u objetos descritos por texto en imágenes de cámara para tareas de manipulación o inspección.
- Validación de conversiones de precisión: usar el par de checkpoints (original y FP16) para verificar que la conversión no altera las salidas de referencia en inferencia CUDA FP16, como hizo el autor sobre una RTX 5060 Ti.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada por el autor es de equivalencia numérica entre el checkpoint fuente y el convertido en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti:

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 1039 | 1 |
| kernels | 1075 | 1 |

En ambos modos se obtuvieron tensores materializados del runner y salidas de referencia idénticos entre el checkpoint original y el convertido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 565,54 MB en disco, por lo que la huella en memoria es del orden de cientos de MB más las activaciones.
- GPU recomendadas: el autor ha validado la inferencia CUDA FP16 en una NVIDIA RTX 5060 Ti; por el tamaño del modelo, es razonable esperar funcionamiento en GPUs de consumo con soporte CUDA FP16 (gama RTX 30/40/50), aunque no se han publicado mediciones para otras tarjetas.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: el modelo se distribuye con la librería `fastforks`; la model card indica que una versión de FastForks que liste este fichero lo selecciona automáticamente en descargas CUDA FP16 nuevas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del checkpoint | Licencia | Notas |
|---|---|---|---|---|
| `fastforks/llmdet-tiny-fp16` | Detector open-vocabulary (FP16) | 565,54 MB | Apache-2.0 | Conversión FP16 de `llmdet_tiny`; validada en CUDA FP16 |
| `iSEE-Laboratory/llmdet_tiny` | Detector open-vocabulary (original) | 692,02 MB | Apache-2.0 | Checkpoint fuente, precisión completa |
| MM-Grounding-DINO | Detector open-vocabulary | no disponible | Apache-2.0 (según OpenMMLab) | Modelo del que deriva `llmdet_tiny` |
| Grounding DINO | Detector open-vocabulary | no disponible | Apache-2.0 | Arquitectura base de la familia |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse como LLM; su tarea es detección visual con prompting textual.
- La conversión a FP16 puede introducir diferencias numéricas frente al checkpoint original en entornos distintos al validado (CUDA FP16 en RTX 5060 Ti); para precisión completa debe usarse el checkpoint fuente.
- Los datos de entrenamiento tienen términos separados de la licencia Apache-2.0 del modelo; la model card indica que no se redistribuyen imágenes ni anotaciones.
- El autor de la conversión no ha publicado métricas de precisión (mAP u otras) para esta versión FP16.
- No hay información sobre sesgos, cobertura de idiomas ni comportamiento fuera de dominio.
- La librería `fastforks` es necesaria para el flujo de descarga recomendado; el uso fuera de ese ecosistema requiere gestionar manualmente los ficheros complementarios cuyas URL y hashes figuran en `config.json`.
- Riesgo de alucinación en el sentido de detecciones falsas positivas en consultas textuales ambiguas: no se han publicado análisis al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/llmdet-tiny-fp16
- Modelo base: https://huggingface.co/iSEE-Laboratory/llmdet_tiny
- Checkpoint fuente (safetensors): https://huggingface.co/iSEE-Laboratory/llmdet_tiny/resolve/d05199165a19320a9236396e20fca0a5e065189c/model.safetensors
- Repositorio del proyecto LLMDet: https://github.com/iSEE-Laboratory/LLMDet/tree/53366243fba758ad3d7a042c0c1457dee91a02b2
- Script de conversión FP16 de FastForks: https://github.com/kleinicke/fastforks/blob/b4c50e7a3b2d0773a4b055c273dc20f98d2e35f8/tools/convert_fp16.py
