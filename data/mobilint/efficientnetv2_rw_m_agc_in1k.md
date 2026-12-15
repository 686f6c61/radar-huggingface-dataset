# mobilint/efficientnetv2_rw_m_agc_in1k

## Resumen

`mobilint/efficientnetv2_rw_m_agc_in1k` es una conversión a formato MXQ (MXQv7) del conocido clasificador de imágenes EfficientNetV2-RW-M de la librería `timm`, publicada por Mobilint para su ecosistema de compilación y despliegue en hardware propio (referenciado como `aries-rb`). No es un modelo de lenguaje: es una red convolucional de clasificación de imágenes entrenada sobre ImageNet-1k, empaquetada para inferencia optimizada en la toolchain de Mobilint.

El interés de esta ficha radica en que documenta un artefacto de despliegue concreto: un checkpoint de 71,8 MB en formato MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, verificado con una precisión top-1 de 0,84508 sobre las 50 000 muestras de validación de ImageNet. La retención respecto al modelo original es del 99,63 %, lo que indica una cuantización/compilación prácticamente sin pérdida de precisión.

La licencia declarada es Apache-2.0, heredada del checkpoint original de `timm`, lo que facilita su uso comercial. La relevancia actual es limitada fuera del stack de Mobilint: para uso general conviene recurrir al checkpoint original de `timm`, mientras que esta versión interesa a quien despliegue en el runtime `mobilint` o en el hardware `aries-rb`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-RW-M (CNN con convoluciones factorizadas y entrenamiento con AGC, según la nomenclatura del checkpoint) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el fichero MXQ pesa 71 819 407 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propio de Mobilint; no se detalla el esquema numérico) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX como tag de librería; fichero de 71,8 MB con SHA-256 `0ac7b758...f56c`) |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientNetV2-RW-M, una variante de la familia EfficientNetV2 de Google Research, en la implementación de `timm` (`efficientnetv2_rw_m.agc_in1k`). Se trata de una red neuronal convolucional con bloques MBConv/Fused-MBConv y escalado compuesto de profundidad, anchura y resolución. El sufijo `agc` indica que el entrenamiento utilizó Adaptive Gradient Clipping, y `in1k` que el conjunto de datos es ImageNet-1k (1000 clases).

Los datos de entrenamiento, según la model card, son ImageNet-1k. No se documenta en la información disponible el número de épocas, el esquema de aumentos, el optimizador ni si hubo destilación. La innovación técnica relevante de esta publicación no está en el modelo sino en el empaquetado: la conversión a MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), verificada con la toolchain `2ce0bc8a4676` y la release check 1.5.1 (run `20261205T111608Z-56a30189`).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) para tareas posteriores de detección, segmentación o recuperación, siempre que el runtime exponga dichas salidas.
- Inferencia por lotes y modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) orientados a distintos niveles de paralelismo o agrupación en el hardware `aries-rb`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el runtime `mobilint` y el hardware `aries-rb`, por lo que se integra directamente en pipelines de inferencia en el borde con una precisión top-1 de 0,845 sobre ImageNet.
- Moderación de contenido visual: clasificación rápida de imágenes entrantes en 1000 categorías como primera etapa de filtrado, con un coste de cómputo bajo (71,8 MB de pesos).
- Etiquetado automático de catálogos de producto: asignación de categorías visuales a imágenes de inventario, usando el modelo como clasificador base y afinándolo después si se requiere una taxonomía propia.
- Preprocesado para sistemas de búsqueda visual: generación de embeddings o etiquetas previas a un índice vectorial, aprovechando que el modelo es una CNN compacta y rápida.
- Validación de pipelines de despliegue: el artefacto incluye métricas de release check y hashes verificables, lo que lo hace útil como caso de prueba reproducible para comprobar que la toolchain de Mobilint funciona correctamente.
- Investigación en eficiencia de modelos: comparación de la precisión retenida (99,63 %) tras la conversión a MXQv7 frente al checkpoint original de `timm`, como referencia para estudios de cuantización y compilación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,84508 | ImageNet val (50 000 muestras) | Release check 1.5.1, run `20261205T111608Z-56a30189` |
| Retención top-1 | 99,625 % | ImageNet val | Respecto al checkpoint original de `timm` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 71,8 MB, por lo que la huella en memoria es del orden de decenas o pocos cientos de MB según el tamaño de lote y las activaciones.
- GPU recomendadas: no disponible. El artefacto está orientado al hardware `aries-rb` de Mobilint y a su runtime `mobilint`; no se documenta compatibilidad con GPU genéricas.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero la información disponible no confirma que el formato MXQv7 sea ejecutable fuera del runtime de Mobilint.
- Opciones de despliegue: runtime `mobilint` (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/efficientnetv2_rw_m_agc_in1k` | no disponible (71,8 MB en MXQv7) | no aplica | Top-1 0,84508 en ImageNet val | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/efficientnetv2_rw_m.agc_in1k` | no disponible en la información | no aplica | Checkpoint de referencia del que deriva este artefacto | Apache-2.0 | Hugging Face, pesos PyTorch/safetensors |
| Otras variantes EfficientNetV2 (S, M, L) de `timm` | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo original de `timm`, ya que la información proporcionada no incluye datos de otras alternativas. La diferencia principal es el formato: MXQv7 compilado para Mobilint frente a pesos estándar de PyTorch.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- No es un modelo de lenguaje: no admite prompts de texto, razonamiento, tool calling ni generación.
- El formato MXQv7 es propietario de Mobilint; la portabilidad a otros runtimes no está documentada y probablemente requiera reconvertir desde el checkpoint original de `timm`.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el código y los pesos originales de `timm`, que mantienen su propia licencia.
- No se documentan sesgos del dataset ImageNet-1k ni riesgos de alucinación (no aplica en sentido estricto a un clasificador, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución).
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-15): no hay evidencia de uso en producción ni validación comunitaria.
- La información sobre cuantización, número exacto de parámetros y compatibilidad de hardware es escasa; conviene verificar el repositorio `mblt-model-arxiv` antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnetv2_rw_m_agc_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/efficientnetv2_rw_m.agc_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnetv2_rw_m_agc_in1k
