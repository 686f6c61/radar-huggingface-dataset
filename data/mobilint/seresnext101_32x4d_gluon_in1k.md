# mobilint/seresnext101_32x4d_gluon_in1k

## Resumen

`seresnext101_32x4d_gluon_in1k` es un modelo de clasificación de imágenes de tipo convolutional, concretamente una variante SE-ResNeXt-101 con cardinalidad 32 y ancho 4d, publicado por mobilint como conversión del checkpoint original de `timm` (`seresnext101_32x4d.gluon_in1k`). El modelo original fue entrenado sobre ImageNet-1k con las recetas de GluonCV y redistribuido en la librería `pytorch-image-models` (timm). mobilint lo empaqueta en su formato propietario MXQv7 (MXQ) para su cadena de herramientas de compilación y despliegue en hardware acelerador propio (la etiqueta `aries-rb` hace referencia a esa plataforma).

El modelo resuelve la tarea clásica de clasificación de imagen a 1000 clases de ImageNet, con una precisión top-1 de 0,8074 sobre las 50 000 muestras de validación. Su relevancia es práctica: es un backbone convolucional maduro, bien conocido y ampliamente usado como extractor de características en pipelines de visión por computador, ahora disponible en un formato compilado y verificado por mobilint con modos de ejecución `single`, `multi`, `global4` y `global8`.

Al tratarse de una conversión y no de un modelo nuevo, no hay información sobre arquitectura de lenguaje, tokenizador, contexto ni capacidades generativas: es exclusivamente un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques residuales y Squeeze-and-Excitation (SE-ResNeXt-101, cardinalidad 32, ancho 4d) |
| Parametros totales | no disponible (el tamaño del repositorio es de 0,1 GB en formato MXQ) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se detallan esquemas de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (MXQ), 136 053 348 bytes; SHA-256 `f9bd305c42cfb63fc671f2eb84269f1dbd86ab60dee8493a1f5d6eebcb7e6ca6` |

## Arquitectura y entrenamiento

La arquitectura es SE-ResNeXt-101 32x4d: una red convolucional residual con agregación de grupos (cardinalidad 32) y módulos Squeeze-and-Excitation que recalibran canales mediante atención global. Es la variante "101" de profundidad con ancho 4d por grupo, un diseño de la familia ResNeXt popularizado por GluonCV y timm. No es un transformer ni un modelo híbrido; no hay mecanismos de atención secuencial ni decodificación especulativa.

El entrenamiento original corresponde al checkpoint `seresnext101_32x4d.gluon_in1k` de timm, entrenado sobre ImageNet-1k (1000 clases). La model card no detalla el número de épocas, el optimizador, el esquema de aumento de datos ni si hubo técnicas de regularización específicas más allá de las recetas estándar de GluonCV. mobilint no ha reentrenado el modelo: lo ha convertido al formato MXQv7 y lo ha validado con su release check 1.5.1 (run `20261205T111608Z-655f7cd7`, toolchain `2ce0bc8a4676`), obteniendo una retención de precisión top-1 del 99,84 % respecto al checkpoint de referencia.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet (top-1 de 0,8074 en validación).
- Extracción de características visuales mediante el backbone convolucional (útil para transferencia a otras tareas de visión).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` definidos por la cadena de herramientas de mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de "thinking" ni de etiquetas think; es un modelo puramente discriminativo.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías con una precisión top-1 de 0,8074, adecuado para pipelines de moderación de contenido o catalogación automática donde se requiera un backbone convolucional probado.
- Extracción de características para transferencia: al ser un SE-ResNeXt-101 preentrenado en ImageNet-1k, se puede usar como backbone congelado o fine-tuneado para tareas de detección, segmentación o clasificación de dominio específico.
- Despliegue en hardware acelerador de mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están pensados para compilar y ejecutar en la plataforma `aries-rb`, lo que permite integrar el clasificador en dispositivos edge con aceleración dedicada.
- Verificación de pipelines de compilación: el repositorio incluye el release check con hashes de datos y métricas, útil como caso de prueba reproducible para validar toolchains de conversión de modelos.
- Búsqueda y filtrado visual: combinado con un índice de embeddings extraídos del backbone, permite recuperación de imágenes por similitud en catálogos o archivos fotográficos.
- Control de calidad en líneas de fabricación: clasificación de defectos o categorías visuales en inspección automática, aprovechando la naturaleza convolucional y la baja latencia esperada de un modelo de 0,1 GB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8074 | 50 000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-655f7cd7` |
| ImageNet-1k | Retención top-1 | 99,84 % | — | Respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQ ocupa 136 053 348 bytes (aproximadamente 130 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible; el formato MXQv7 está orientado a la plataforma `aries-rb` de mobilint, no a GPU convencionales.
- Cabe en GPU consumer: no disponible; no se especifica compatibilidad con CUDA ni con GPUs NVIDIA.
- Opciones de despliegue: cadena de herramientas de mobilint (librería `mobilint`, modos `single`, `multi`, `global4`, `global8`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/seresnext101_32x4d_gluon_in1k | no disponible (MXQ de 130 MiB) | no aplica | Top-1 0,8074 en ImageNet-1k | Apache-2.0 | Hugging Face (mobilint) |
| timm/seresnext101_32x4d.gluon_in1k | no disponible en la información | no aplica | Checkpoint de referencia del que deriva | Apache-2.0 (según model card) | Hugging Face (timm) |
| Otras variantes SE-ResNeXt de timm | no disponible | no aplica | no disponible | Apache-2.0 (código timm) | Hugging Face (timm) |

La comparativa se limita al checkpoint original de timm, ya que no se han proporcionado datos de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo con ImageNet-1k, hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y la publicación no concede derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k), lo que conviene revisar antes de un uso comercial.
- Caveats para producción: el formato MXQv7 es propietario de mobilint y requiere su toolchain; no hay evidencia de soporte en ecosistemas estándar como ONNX Runtime o PyTorch. El repositorio tiene 0 descargas y 0 likes, y las fechas de creación y actualización son de diciembre de 2026, por lo que la madurez y el soporte comunitario son limitados.
- No se dispone de información sobre cuantización, latencia ni requisitos de hardware más allá del tamaño del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext101_32x4d_gluon_in1k
- Checkpoint original en timm: https://huggingface.co/timm/seresnext101_32x4d.gluon_in1k/blob/6418daeeeda128efbaef21093351a731fb9149dd/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext101_32x4d_gluon_in1k
