# mobilint/poolformer_s12_sail_in1k

## Resumen

`mobilint/poolformer_s12_sail_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes PoolFormer S12 entrenado sobre ImageNet-1k, publicado por Mobilint dentro de su catálogo de modelos compilados para su plataforma de aceleración `aries-rb`. El modelo original procede de la librería `timm` (huggingface/pytorch-image-models) y corresponde a la variante S12 de la arquitectura PoolFormer, que sustituye los bloques de atención por operaciones de pooling como mecanismo de mezcla espacial.

El artefacto publicado no contiene pesos en formato estándar (safetensors o GGUF), sino un fichero MXQv7 de aproximadamente 19,45 MB (19 458 802 bytes) destinado al runtime de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`. La evaluación de la release check 1.5.1 sobre las 50 000 imágenes de validación de ImageNet reporta una precisión top-1 de 0,76772, con una retención del 99,39 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un clasificador de imágenes pequeño y eficiente orientado a despliegue en hardware específico. Resulta útil para quien necesite una referencia de precisión de PoolFormer S12 en el stack de Mobilint, o para integraciones de clasificación de imágenes en entornos con aceleradores `aries-rb`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PoolFormer (variante S12), red convolucional-like con pooling espacial en lugar de self-attention |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible; empaquetado en formato MXQv7 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 19 458 802 bytes, SHA-256 `d1f81dd4c59a1cf89cecf4602af0f5d2359f5972cf270dc17e2067c9a62e4d57`) |

## Arquitectura y entrenamiento

PoolFormer es una arquitectura de visión alternativa a ViT en la que los bloques Transformer se reemplazan por un bloque "MetaFormer" que aplica una operación de pooling espacial (sin parámetros) como token mixer, seguida de un MLP y normalización. La variante S12 corresponde al modelo pequeño de la familia, con 12 bloques y dimensión de embedding reducida, pensada para eficiencia computacional. No se dispone en la información proporcionada del número exacto de parámetros ni de la configuración detallada de canales por etapa.

El entrenamiento se realizó sobre ImageNet-1k, según la model card del checkpoint original (`timm/poolformer_s12.sail_in1k`). El sufijo `sail_in1k` indica el protocolo de entrenamiento de `timm` sobre ImageNet-1k. No se documentan en la información disponible detalles sobre número de épocas, aumentos de datos, uso de destilación, regularización o técnicas de optimización adicionales. La conversión publicada por Mobilint no añade entrenamiento: es un empaquetado del checkpoint de `timm` para el runtime MXQv7, con modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes de propósito general sobre las 1000 clases de ImageNet-1k.
- Inferencia en modo single y en modos multi/global4/global8, orientados a procesamiento por lotes o paralelismo en el acelerador `aries-rb`.
- Extracción de características de imagen (representaciones intermedias) si el runtime lo permite; no documentado explícitamente en la información disponible.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.
- No soporta visión generativa ni descripción de imágenes: únicamente clasificación.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware `aries-rb`: el modelo se integra mediante el runtime de Mobilint y devuelve una etiqueta ImageNet-1k por imagen, adecuado para pipelines de etiquetado automático con latencia baja gracias a sus ~19 MB de peso.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en categorías amplias de ImageNet para descartar o enrutar contenido antes de un modelo más costoso.
- Preetiquetado en pipelines de anotación: usar el modelo como primer paso para asignar etiquetas preliminares a grandes volúmenes de imágenes y reducir el trabajo manual de revisión.
- Clasificación en el borde (edge) con recursos limitados: el tamaño reducido del artefacto y la arquitectura PoolFormer, más ligera que ViT, permiten despliegue en dispositivos con memoria restringida si el runtime `aries-rb` está disponible.
- Benchmarking y validación de toolchains: el modelo sirve como referencia reproducible (top-1 0,76772 sobre 50 000 muestras de ImageNet) para verificar la corrección de una compilación o de una actualización del runtime MXQv7.
- Búsqueda y organización de catálogos de imágenes: clasificación masiva para indexar bibliotecas de imágenes por clase ImageNet y habilitar búsqueda por etiqueta.
- Evaluación comparativa de modelos de visión: punto de partida para comparar precisión y throughput frente a otras arquitecturas de tamaño similar en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,76772 | 50 000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-2cb46f56`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,386 % | 50 000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados adicionales de benchmarks (top-5, throughput, latencia) ni comparativas con otros modelos en el mismo documento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 19 458 802 bytes (~18,6 MiB), por lo que el peso en memoria es reducido, pero el runtime puede requerir buffers adicionales no documentados.
- GPU recomendadas: no disponible; el modelo está orientado al acelerador `aries-rb` de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; al estar en formato MXQv7 y no en safetensors/GGUF/ONNX estándar, no se puede ejecutar directamente con llama.cpp, Ollama, vLLM ni TGI sin una conversión previa no documentada.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. Para el checkpoint original de `timm` se podría usar PyTorch o exportar a ONNX, pero esa ruta no está documentada en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/poolformer_s12_sail_in1k | no disponible | Imagen (clasificación) | Top-1 0,76772 en ImageNet-1k | Apache-2.0 | MXQv7 en Hugging Face |
| timm/poolformer_s12.sail_in1k | no disponible | Imagen (clasificación) | Referencia del que deriva (retención 99,39 %) | Apache-2.0 | Pesos `timm` en Hugging Face |
| Otras variantes PoolFormer (S24, S36, M36, M48) | no disponible | Imagen (clasificación) | No disponible en esta información | Apache-2.0 (timm) | Pesos `timm` en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas como DeiT, ResNet o ConvNeXt.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7, específico del runtime de Mobilint; no es directamente utilizable con frameworks estándar sin conversión.
- La licencia Apache-2.0 se declara en la model card del checkpoint original; la model card de esta publicación remite a la licencia de `timm` (Apache-2.0) y no otorga derechos adicionales. Verificar términos del dataset ImageNet-1k para uso comercial, ya que la model card indica que no se registró un hallazgo de términos del dataset.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de clasificación errónea fuera de la distribución de ImageNet-1k o en clases ambiguas.
- El modelo solo cubre las 1000 clases de ImageNet-1k; no es adecuado para clasificación abierta ni para dominios especializados (médico, industrial, etc.) sin fine-tuning.
- No hay información sobre sesgos: al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y cobertura de ese dataset.
- No se documentan requisitos de memoria, latencia ni compatibilidad con versiones concretas del runtime; validar en el entorno de destino antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o que la métrica no se ha actualizado; comprobar la integridad del fichero con el SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/poolformer_s12_sail_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/poolformer_s12.sail_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformer_s12_sail_in1k
